"""
Presence AI — Training Page (V2)
===================================
ML training dashboard with configuration and live monitoring.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
import joblib
import json
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from config import (DATASET_DIR, CNN_MODEL_PATH, LABEL_ENCODER_PATH,
                     TRAINING_METRICS_PATH, BATCH_SIZE, EPOCHS, FACE_IMG_SIZE)
from recognition import build_cnn_model
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.cards import metric_card
from frontend.components.data_display import empty_state
from frontend.theme.colors import Colors


def _augment_image(image: np.ndarray) -> list:
    """Create augmented copies of a face image."""
    import cv2
    augmented = [image]
    augmented.append(cv2.flip(image, 1))
    bright = np.clip(image * 1.2, 0, 1).astype(np.float32)
    augmented.append(bright)
    h, w = image.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 10, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    augmented.append(rotated)
    return augmented


def _load_dataset(progress_callback=None):
    """Load and augment the face dataset."""
    import cv2
    images, labels = [], []
    if not DATASET_DIR.exists():
        return None, None, None
    student_folders = [s for d in DATASET_DIR.iterdir() if d.is_dir()
                       for s in d.iterdir() if s.is_dir()]
    if len(student_folders) < 2:
        return None, None, None

    for i, folder in enumerate(student_folders):
        sid = folder.name
        for img_path in folder.glob("*.jpg"):
            img = cv2.imread(str(img_path))
            if img is None:
                continue
            img = cv2.resize(img, FACE_IMG_SIZE)
            img = img.astype(np.float32) / 255.0
            aug_images = _augment_image(img)
            images.extend(aug_images)
            labels.extend([sid] * len(aug_images))
        if progress_callback:
            progress_callback((i + 1) / len(student_folders))

    if not images:
        return None, None, None
    X = np.array(images, dtype=np.float32)
    le = LabelEncoder()
    y = le.fit_transform(labels)
    return X, y, le


def render_training_page(db: DatabaseManager):
    """Render the ML training dashboard."""
    page_header("Machine Learning Dashboard",
                "Configure parameters and monitor deep learning training.",
                "brain")

    metrics = db.get_latest_training_metrics()

    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        # ── Configuration Panel ──
        section_header("Training Configuration", "sliders")
        with ui_card():
            epochs = st.slider("Epochs", 10, 100, EPOCHS)
            batch_size = st.selectbox("Batch Size", [16, 32, 64, 128], index=1)
            start_btn = st.button("Initialize Training", type="primary",
                                   use_container_width=True, icon=":material/play_arrow:")

        spacer("16px")

        # ── Last Model Stats ──
        if metrics:
            section_header("Last Model Stats", "check-circle")
            metric_card("Accuracy", f"{metrics['accuracy']*100:.1f}%", "target", status="success")
            spacer("8px")
            metric_card("F1 Score", f"{metrics['f1']:.4f}", "activity", status="info")

    with col2:
        # ── Training Monitor ──
        section_header("Training Monitor", "monitor")
        with ui_card():
            status_ui = st.empty()
            progress_ui = st.empty()
            log_ui = st.empty()
    
            if start_btn:
                _train_classifier(db, epochs, batch_size, progress_ui, status_ui, log_ui)
            else:
                status_ui.info("Ready. Press 'Initialize Training' to build a new model.",
                              icon=":material/info:")


def _train_classifier(db: DatabaseManager, epochs: int, batch_size: int,
                      progress_bar, status_text, log_text):
    """Execute the training pipeline with live UI updates."""
    status_text.markdown("**Loading dataset...**")

    def prog_cb(pct):
        progress_bar.progress(pct * 0.2)

    X, y, le = _load_dataset(prog_cb)
    if X is None:
        status_text.error("Failed to load dataset. Need at least 2 students.",
                         icon=":material/error:")
        return False

    num_classes = len(le.classes_)
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    device = torch.device("cpu")
    model = build_cnn_model(num_classes).to(device)

    # Convert numpy HWC to torch CHW tensors
    X_train_t = torch.from_numpy(X_train).permute(0, 3, 1, 2)
    y_train_t = torch.from_numpy(y_train).long()
    X_val_t = torch.from_numpy(X_val).permute(0, 3, 1, 2)
    y_val_t = torch.from_numpy(y_val).long()

    train_ds = TensorDataset(X_train_t, y_train_t)
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    logs_data = []

    for epoch in range(epochs):
        model.train()
        running_correct = 0
        running_total = 0

        for batch_x, batch_y in train_loader:
            batch_x, batch_y = batch_x.to(device), batch_y.to(device)
            optimizer.zero_grad()
            outputs = model(batch_x)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()

            preds = torch.argmax(outputs, dim=1)
            running_correct += (preds == batch_y).sum().item()
            running_total += batch_y.size(0)

        train_acc = running_correct / running_total

        # Validation
        model.eval()
        with torch.no_grad():
            val_outputs = model(X_val_t.to(device))
            val_preds = torch.argmax(val_outputs, dim=1)
            val_acc = (val_preds == y_val_t.to(device)).float().mean().item()

        # Update UI
        pct = 0.2 + (0.8 * ((epoch + 1) / epochs))
        progress_bar.progress(pct)
        status_text.markdown(
            f"**Epoch {epoch+1}/{epochs}** — Acc: {train_acc:.4f}"
        )
        logs_data.append({
            "Epoch": epoch + 1,
            "Accuracy": train_acc,
            "Val Accuracy": val_acc,
        })
        df = pd.DataFrame(logs_data)
        fig = px.line(df, x="Epoch", y=["Accuracy", "Val Accuracy"],
                      template="plotly_white",
                      color_discrete_sequence=[Colors.PRIMARY, Colors.ACCENT])
        fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=250)
        log_text.plotly_chart(fig, use_container_width=True)

    # Final evaluation
    status_text.markdown("**Evaluating model...**")
    model.eval()
    with torch.no_grad():
        val_outputs = model(X_val_t.to(device))
        y_pred = torch.argmax(val_outputs, dim=1).cpu().numpy()

    acc = accuracy_score(y_val, y_pred)
    prec = precision_score(y_val, y_pred, average="weighted", zero_division=0)
    rec = recall_score(y_val, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_val, y_pred, average="weighted", zero_division=0)

    torch.save(model.state_dict(), str(CNN_MODEL_PATH))
    joblib.dump(le, str(LABEL_ENCODER_PATH))

    metrics = {
        "accuracy": round(acc, 4), "precision": round(prec, 4),
        "recall": round(rec, 4), "f1_score": round(f1, 4),
        "num_classes": num_classes, "total_images": len(X), "epochs_run": epochs,
    }
    with open(str(TRAINING_METRICS_PATH), "w") as f:
        json.dump(metrics, f, indent=2)
    db.log_training_run(acc, prec, rec, f1, num_classes, len(X), epochs, str(CNN_MODEL_PATH))

    status_text.success(f"Training complete! Accuracy: {acc*100:.1f}%",
                       icon=":material/check_circle:")
    return True

