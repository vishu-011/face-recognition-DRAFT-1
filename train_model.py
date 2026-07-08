import streamlit as st
import cv2
import numpy as np
import tensorflow as tf
import joblib
import json
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import DATASET_DIR, CNN_MODEL_PATH, LABEL_ENCODER_PATH, TRAINING_METRICS_PATH, BATCH_SIZE, EPOCHS, FACE_IMG_SIZE
from recognition import build_cnn_model
from database import DatabaseManager
from utils.logger import get_logger

log = get_logger("training")

def augment_image(image: np.ndarray) -> list:
    """Generate slightly augmented copies of the face to improve training."""
    augmented = [image]
    
    # 1. Flip horizontally
    augmented.append(cv2.flip(image, 1))
    
    # 2. Adjust brightness slightly
    bright = np.clip(image * 1.2, 0, 1).astype(np.float32)
    augmented.append(bright)
    
    # 3. Add slight rotation
    h, w = image.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 10, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    augmented.append(rotated)
    
    return augmented

def load_dataset(progress_callback=None):
    """
    Load images from the dataset folder and prepare them for training.
    Expected structure: dataset/<department>/<student_id>/*.jpg
    """
    images = []
    labels = []
    
    if not DATASET_DIR.exists():
        log.error("Dataset folder is missing.")
        return None, None, None

    student_folders = []
    for dept in DATASET_DIR.iterdir():
        if dept.is_dir():
            for student in dept.iterdir():
                if student.is_dir():
                    student_folders.append(student)

    if len(student_folders) < 2:
        log.error("Need at least 2 registered students to train the model.")
        return None, None, None

    total_students = len(student_folders)
    
    for i, student_folder in enumerate(student_folders):
        student_id = student_folder.name
        
        for img_path in student_folder.glob("*.jpg"):
            img = cv2.imread(str(img_path))
            if img is None:
                continue
                
            # Resize image to standard size for CNN
            img = cv2.resize(img, FACE_IMG_SIZE)
            img = img.astype(np.float32) / 255.0
            
            # Add augmented versions
            aug_images = augment_image(img)
            images.extend(aug_images)
            labels.extend([student_id] * len(aug_images))
            
        if progress_callback:
            progress_callback((i + 1) / total_students)

    if not images:
        return None, None, None
        
    X = np.array(images, dtype=np.float32)
    le = LabelEncoder()
    y = le.fit_transform(labels)
    
    return X, y, le

def train_classifier(db: DatabaseManager, progress_bar=None, status_text=None):
    """Train the CNN on the captured faces and save the model."""
    if status_text:
        status_text.markdown("🔄 **Loading dataset...**")
        
    def prog_cb(pct):
        if progress_bar:
            progress_bar.progress(pct * 0.3) # first 30% is loading
            
    X, y, le = load_dataset(prog_cb)
    
    if X is None:
        if status_text:
            status_text.error("Failed to load dataset. Make sure you have at least 2 students registered with images.")
        return False
        
    num_classes = len(le.classes_)
    
    # Split into train and validation sets
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    
    if status_text:
        status_text.markdown(f"🧠 **Training CNN on {len(X_train)} images...**")
        
    model = build_cnn_model(num_classes)
    
    # Custom callback to update Streamlit UI during training
    class StreamlitCallback(tf.keras.callbacks.Callback):
        def on_epoch_end(self, epoch, logs=None):
            pct = 0.3 + (0.7 * ((epoch + 1) / EPOCHS))
            if progress_bar:
                progress_bar.progress(pct)
            if status_text:
                status_text.markdown(f"🧠 **Training CNN... (Epoch {epoch+1}/{EPOCHS})** - Acc: {logs['accuracy']:.2f}")

    callbacks = [StreamlitCallback()]
    
    history = model.fit(
        X_train, y_train,
        validation_data=(X_val, y_val),
        batch_size=BATCH_SIZE,
        epochs=EPOCHS,
        callbacks=callbacks,
        verbose=0
    )
    
    if status_text:
        status_text.markdown("📊 **Evaluating model...**")
        
    # Evaluate performance
    y_pred = np.argmax(model.predict(X_val, verbose=0), axis=1)
    acc = accuracy_score(y_val, y_pred)
    prec = precision_score(y_val, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_val, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_val, y_pred, average="weighted", zero_division=0)
    
    # Save the model and label encoder for future recognition
    model.save(str(CNN_MODEL_PATH))
    joblib.dump(le, str(LABEL_ENCODER_PATH))
    
    metrics = {
        "accuracy": round(acc, 4),
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1_score": round(f1, 4),
        "num_classes": num_classes,
        "total_images": len(X),
        "epochs_run": EPOCHS
    }
    
    with open(str(TRAINING_METRICS_PATH), "w") as f:
        json.dump(metrics, f, indent=2)
        
    db.log_training_run(acc, prec, rec, f1, num_classes, len(X), EPOCHS, str(CNN_MODEL_PATH))
    
    if status_text:
        status_text.success(f"✅ Training completed! Accuracy: {acc*100:.1f}%")
        
    return True
