import numpy as np
import torch
import torch.nn as nn
from pathlib import Path
from typing import Optional, List, Tuple
from ultralytics import YOLO
import joblib
import streamlit as st

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import FACE_IMG_SIZE, CNN_MODEL_PATH, LABEL_ENCODER_PATH, CLAHE_CLIP_LIMIT, CLAHE_GRID_SIZE
from utils.logger import get_logger

log = get_logger("recognition")

# ──────────────────────────────────────────────
# PyTorch CNN Model (mirrors original TF architecture)
# ──────────────────────────────────────────────

class FaceCNN(nn.Module):
    """CNN for face recognition — 3 conv blocks → global avg pool → dense → softmax."""

    def __init__(self, num_classes: int):
        super().__init__()
        self.features = nn.Sequential(
            # Block 1
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            nn.BatchNorm2d(32),
            # Block 2
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
            # Block 3
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),
        )
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),      # global average pooling
            nn.Flatten(),
            nn.Linear(128, 128),
            nn.ReLU(inplace=True),
            nn.Dropout(0.5),
            nn.Linear(128, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.features(x)
        x = self.classifier(x)
        return x


def build_cnn_model(num_classes: int) -> FaceCNN:
    """Build a fresh CNN architecture."""
    return FaceCNN(num_classes)


class FaceRecognizer:
    """Handles face detection (YOLOv8) and recognition (PyTorch CNN)."""

    def __init__(self):
        import cv2
        # Initialize YOLOv8 for detection (using standard nano model)
        # Suppress ultralytics verbose logging
        self.yolo_model = YOLO("yolov8n.pt", verbose=False)
        self.cnn_model: Optional[FaceCNN] = None
        self.label_encoder = None
        self.device = torch.device("cpu")

        # Image enhancement
        self.clahe = cv2.createCLAHE(clipLimit=CLAHE_CLIP_LIMIT, tileGridSize=CLAHE_GRID_SIZE)

        self.load_models()

    def load_models(self):
        """Load trained CNN and LabelEncoder if they exist."""
        if CNN_MODEL_PATH.exists() and LABEL_ENCODER_PATH.exists():
            try:
                self.label_encoder = joblib.load(str(LABEL_ENCODER_PATH))
                num_classes = len(self.label_encoder.classes_)
                model = FaceCNN(num_classes)
                model.load_state_dict(torch.load(str(CNN_MODEL_PATH), map_location=self.device, weights_only=True))
                model.eval()
                self.cnn_model = model
                log.info(f"Loaded recognition models. Classes: {num_classes}")
            except Exception as e:
                log.error(f"Failed to load CNN models: {e}")

    def detect_faces(self, image: np.ndarray) -> List[Tuple[int, int, int, int, float]]:
        """
        Detect faces using YOLOv8. 
        Since yolov8n detects 'persons', we heuristically crop the top 20% of the bounding box.
        """
        results = self.yolo_model(image, classes=[0], verbose=False) # class 0 is 'person'
        faces = []

        if not results or len(results) == 0:
            return faces

        boxes = results[0].boxes
        if boxes is None:
            return faces

        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
            conf = float(box.conf[0].cpu().numpy())

            w = x2 - x1
            h = y2 - y1

            # Heuristic: the face is typically in the upper 20-30% of a person bounding box
            # We crop a rough square region at the top
            face_h = int(h * 0.3)
            face_w = int(w * 0.6)

            # Center it horizontally
            cx = x1 + (w / 2)
            fx1 = max(0, int(cx - face_w / 2))
            fx2 = min(image.shape[1], int(cx + face_w / 2))

            fy1 = max(0, int(y1))
            fy2 = min(image.shape[0], int(y1 + face_h))

            if (fx2 - fx1) > 10 and (fy2 - fy1) > 10:
                faces.append((fx1, fy1, fx2 - fx1, fy2 - fy1, conf))

        return faces

    def preprocess_image(self, image: np.ndarray, face_box: Tuple[int, int, int, int]) -> Optional[np.ndarray]:
        """Crop, resize, and normalize the face image for CNN input."""
        import cv2
        x, y, w, h = face_box

        # Add slight padding
        pad_w, pad_h = int(w * 0.1), int(h * 0.1)
        x1, y1 = max(0, x - pad_w), max(0, y - pad_h)
        x2, y2 = min(image.shape[1], x + w + pad_w), min(image.shape[0], y + h + pad_h)

        face_crop = image[y1:y2, x1:x2]
        if face_crop.size == 0:
            return None

        # Resize
        face_resized = cv2.resize(face_crop, FACE_IMG_SIZE, interpolation=cv2.INTER_AREA)

        # CLAHE (Contrast enhancement)
        lab = cv2.cvtColor(face_resized, cv2.COLOR_BGR2LAB)
        lab[:, :, 0] = self.clahe.apply(lab[:, :, 0])
        enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

        # Normalize
        normalized = enhanced.astype(np.float32) / 255.0
        return normalized

    def recognize_student(self, image: np.ndarray) -> List[dict]:
        """Detect and recognize all students in the frame."""
        faces = self.detect_faces(image)
        results = []

        for (x, y, w, h, conf) in faces:
            # If CNN is not trained yet, just return detections
            if self.cnn_model is None or self.label_encoder is None:
                results.append({
                    "box": (x, y, w, h),
                    "confidence": conf,
                    "student_id": "Unknown",
                    "recognition_conf": 0.0
                })
                continue

            face_img = self.preprocess_image(image, (x, y, w, h))
            if face_img is None:
                continue

            # Predict — convert HWC numpy to CHW torch tensor
            tensor = torch.from_numpy(face_img).permute(2, 0, 1).unsqueeze(0).to(self.device)
            with torch.no_grad():
                logits = self.cnn_model(tensor)
                probs = torch.softmax(logits, dim=1)[0]

            class_idx = int(torch.argmax(probs))
            rec_conf = float(probs[class_idx])
            student_id = self.label_encoder.inverse_transform([class_idx])[0]

            results.append({
                "box": (x, y, w, h),
                "confidence": conf,
                "student_id": student_id,
                "recognition_conf": rec_conf
            })

        return results

@st.cache_resource
def get_face_recognizer():
    return FaceRecognizer()


