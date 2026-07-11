import cv2
import numpy as np
import tensorflow as tf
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

class FaceRecognizer:
    """Handles face detection (YOLOv8) and recognition (TensorFlow CNN)."""

    def __init__(self):
        # Initialize YOLOv8 for detection (using standard nano model)
        # Suppress ultralytics verbose logging
        self.yolo_model = YOLO("yolov8n.pt", verbose=False)
        self.cnn_model = None
        self.label_encoder = None
        
        # Image enhancement
        self.clahe = cv2.createCLAHE(clipLimit=CLAHE_CLIP_LIMIT, tileGridSize=CLAHE_GRID_SIZE)
        
        self.load_models()

    def load_models(self):
        """Load trained CNN and LabelEncoder if they exist."""
        if CNN_MODEL_PATH.exists() and LABEL_ENCODER_PATH.exists():
            try:
                self.cnn_model = tf.keras.models.load_model(str(CNN_MODEL_PATH))
                self.label_encoder = joblib.load(str(LABEL_ENCODER_PATH))
                log.info(f"Loaded recognition models. Classes: {len(self.label_encoder.classes_)}")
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
                
            # Predict
            face_batch = np.expand_dims(face_img, axis=0)
            preds = self.cnn_model.predict(face_batch, verbose=0)[0]
            
            class_idx = int(np.argmax(preds))
            rec_conf = float(preds[class_idx])
            student_id = self.label_encoder.inverse_transform([class_idx])[0]
            
            results.append({
                "box": (x, y, w, h),
                "confidence": conf,
                "student_id": student_id,
                "recognition_conf": rec_conf
            })
            
        return results

def build_cnn_model(num_classes: int) -> tf.keras.Model:
    """Build a fresh CNN architecture."""
    inputs = tf.keras.Input(shape=(FACE_IMG_SIZE[0], FACE_IMG_SIZE[1], 3))
    
    x = tf.keras.layers.Conv2D(32, (3, 3), padding="same", activation="relu")(inputs)
    x = tf.keras.layers.MaxPooling2D((2, 2))(x)
    x = tf.keras.layers.BatchNormalization()(x)
    
    x = tf.keras.layers.Conv2D(64, (3, 3), padding="same", activation="relu")(x)
    x = tf.keras.layers.MaxPooling2D((2, 2))(x)
    
    x = tf.keras.layers.Conv2D(128, (3, 3), padding="same", activation="relu")(x)
    x = tf.keras.layers.MaxPooling2D((2, 2))(x)
    
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dense(128, activation="relu")(x)
    x = tf.keras.layers.Dropout(0.5)(x)
    
    outputs = tf.keras.layers.Dense(num_classes, activation="softmax")(x)
    
    model = tf.keras.Model(inputs=inputs, outputs=outputs)
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return model

@st.cache_resource
def get_face_recognizer():
    return FaceRecognizer()

