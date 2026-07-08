"""
Presence AI — Global Configuration
====================================
Central configuration for all paths, model hyperparameters, camera settings,
and UI theme constants. Auto-creates required directories on import.
"""

from pathlib import Path
from typing import Dict, Any

# ──────────────────────────────────────────────
# Base Paths
# ──────────────────────────────────────────────
BASE_DIR: Path = Path(__file__).resolve().parent
DATABASE_DIR: Path = BASE_DIR / "database"
DATASET_DIR: Path = BASE_DIR / "dataset"
MODELS_DIR: Path = BASE_DIR / "models"
EXPORTS_DIR: Path = BASE_DIR / "exports"
ASSETS_DIR: Path = BASE_DIR / "assets"
LOGS_DIR: Path = BASE_DIR / "logs"

# ──────────────────────────────────────────────
# Database
# ──────────────────────────────────────────────
DB_PATH: Path = DATABASE_DIR / "presence_ai.db"

# ──────────────────────────────────────────────
# Model Files
# ──────────────────────────────────────────────
CNN_MODEL_PATH: Path = MODELS_DIR / "face_recognition_cnn.h5"
LABEL_ENCODER_PATH: Path = MODELS_DIR / "label_encoder.joblib"
TRAINING_METRICS_PATH: Path = MODELS_DIR / "training_metrics.json"
FACE_DETECTOR_PROTO: Path = MODELS_DIR / "deploy.prototxt"
FACE_DETECTOR_MODEL: Path = MODELS_DIR / "res10_300x300_ssd_iter_140000.caffemodel"
HAAR_CASCADE_PATH: str = "haarcascade_frontalface_default"

# ──────────────────────────────────────────────
# Camera Settings
# ──────────────────────────────────────────────
CAMERA_INDEX: int = 0
CAMERA_WIDTH: int = 640
CAMERA_HEIGHT: int = 480
CAPTURE_DELAY_MS: int = 100  # ms between image captures
DEFAULT_CAPTURE_COUNT: int = 150  # images per student

# ──────────────────────────────────────────────
# Image Preprocessing
# ──────────────────────────────────────────────
FACE_IMG_SIZE: tuple = (160, 160)
FACE_DETECTION_CONFIDENCE: float = 0.5
CLAHE_CLIP_LIMIT: float = 2.0
CLAHE_GRID_SIZE: tuple = (8, 8)
AUGMENTATION_FACTOR: int = 3  # augmented copies per image

# ──────────────────────────────────────────────
# CNN Model Hyperparameters
# ──────────────────────────────────────────────
LEARNING_RATE: float = 0.001
BATCH_SIZE: int = 32
EPOCHS: int = 50
VALIDATION_SPLIT: float = 0.2
EARLY_STOPPING_PATIENCE: int = 8
EMBEDDING_DIM: int = 512
DROPOUT_RATE: float = 0.5
MIN_CONFIDENCE_THRESHOLD: float = 0.70

# ──────────────────────────────────────────────
# Attendance
# ──────────────────────────────────────────────
ATTENDANCE_COOLDOWN_SECONDS: int = 5  # min seconds between same-student marks
DUPLICATE_WINDOW: str = "lecture"  # 'lecture' or 'day'

# ──────────────────────────────────────────────
# UI Theme
# ──────────────────────────────────────────────
THEME: Dict[str, Any] = {
    "bg_primary": "#0E1117",
    "bg_secondary": "#1A1A2E",
    "bg_card": "rgba(26, 26, 46, 0.8)",
    "accent_teal": "#00D4AA",
    "accent_blue": "#4A90D9",
    "accent_purple": "#7C3AED",
    "accent_pink": "#EC4899",
    "accent_orange": "#F59E0B",
    "text_primary": "#FFFFFF",
    "text_secondary": "#94A3B8",
    "border_color": "rgba(255, 255, 255, 0.1)",
    "success": "#10B981",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "info": "#3B82F6",
    "gradient_1": "linear-gradient(135deg, #00D4AA 0%, #4A90D9 100%)",
    "gradient_2": "linear-gradient(135deg, #7C3AED 0%, #EC4899 100%)",
    "gradient_3": "linear-gradient(135deg, #F59E0B 0%, #EF4444 100%)",
}

# ──────────────────────────────────────────────
# App Info
# ──────────────────────────────────────────────
APP_NAME: str = "Presence AI"
APP_VERSION: str = "1.0.0"
APP_DESCRIPTION: str = "AI-Powered Smart Attendance System"

# ──────────────────────────────────────────────
# Auto-create directories
# ──────────────────────────────────────────────
for _dir in [DATABASE_DIR, DATASET_DIR, MODELS_DIR, EXPORTS_DIR, ASSETS_DIR, LOGS_DIR]:
    _dir.mkdir(parents=True, exist_ok=True)
