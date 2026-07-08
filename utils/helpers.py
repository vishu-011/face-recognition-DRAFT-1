import uuid
import hashlib
from datetime import datetime
from pathlib import Path

def generate_uuid() -> str:
    """Generate a short unique ID."""
    return str(uuid.uuid4())[:8].upper()

def generate_student_id(department: str, counter: int) -> str:
    """Format a student ID."""
    prefix = department[:3].upper() if department else "STU"
    return f"{prefix}-{counter:03d}"

def get_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_date_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")

def get_time_str() -> str:
    return datetime.now().strftime("%H:%M:%S")

def hash_password(password: str, salt: str = None) -> tuple:
    if salt is None:
        salt = uuid.uuid4().hex[:16]
    salted = f"{salt}{password}".encode("utf-8")
    return hashlib.sha256(salted).hexdigest(), salt

def verify_password(password: str, stored_hash: str, salt: str) -> bool:
    computed, _ = hash_password(password, salt)
    return computed == stored_hash

def sanitize_filename(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name)

def count_images(directory: Path) -> int:
    """Count valid image files in a directory."""
    if not directory.exists():
        return 0
    return sum(1 for f in directory.iterdir() if f.suffix.lower() in {".jpg", ".jpeg", ".png"})


def get_dataset_path(department: str, student_id: str) -> Path:
    from config import DATASET_DIR
    dept_clean = sanitize_filename(department)
    sid_clean = sanitize_filename(student_id)
    path = DATASET_DIR / dept_clean / sid_clean
    path.mkdir(parents=True, exist_ok=True)
    return path
