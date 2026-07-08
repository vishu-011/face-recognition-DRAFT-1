import sqlite3
import threading
from typing import List, Optional, Dict
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import DB_PATH
from utils.logger import get_logger
from utils.helpers import get_timestamp

log = get_logger("database")

# SQL Schema Definitions
SCHEMA = [
    """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        salt TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'teacher',
        full_name TEXT DEFAULT '',
        created_at TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS students (
        student_id TEXT PRIMARY KEY,
        roll_number TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        department TEXT NOT NULL,
        semester INTEGER DEFAULT 1,
        section TEXT DEFAULT 'A',
        email TEXT DEFAULT '',
        phone TEXT DEFAULT '',
        image_count INTEGER DEFAULT 0,
        dataset_path TEXT DEFAULT '',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        student_id TEXT NOT NULL,
        name TEXT NOT NULL,
        subject TEXT DEFAULT 'General',
        teacher TEXT DEFAULT '',
        status TEXT NOT NULL DEFAULT 'Present',
        confidence REAL DEFAULT 0.0,
        created_at TEXT NOT NULL,
        FOREIGN KEY (student_id) REFERENCES students(student_id),
        UNIQUE(date, student_id, subject)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS subjects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        department TEXT NOT NULL,
        UNIQUE(name, department)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS training_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        accuracy REAL DEFAULT 0.0,
        precision_score REAL DEFAULT 0.0,
        recall REAL DEFAULT 0.0,
        f1 REAL DEFAULT 0.0,
        num_students INTEGER DEFAULT 0,
        num_images INTEGER DEFAULT 0,
        epochs_run INTEGER DEFAULT 0,
        model_path TEXT DEFAULT ''
    )
    """
]


class DatabaseManager:
    """Handles all SQLite database operations."""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls) -> "DatabaseManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
            return cls._instance

    def __init__(self):
        if self._initialized:
            return
            
        self._initialized = True
        self._local = threading.local()
        self._init_tables()
        log.info(f"Connected to database at {DB_PATH}")

    def _get_conn(self) -> sqlite3.Connection:
        """Get or create thread-local database connection."""
        if getattr(self._local, "conn", None) is None:
            self._local.conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
            self._local.conn.execute("PRAGMA journal_mode=WAL")
            self._local.conn.execute("PRAGMA foreign_keys=ON")
            self._local.conn.row_factory = sqlite3.Row
        return self._local.conn

    def _init_tables(self):
        """Create tables if they do not exist."""
        try:
            conn = self._get_conn()
            for query in SCHEMA:
                conn.execute(query)
            conn.commit()
        except Exception as e:
            log.error(f"Failed to initialize database tables: {e}")

    # --- Users ---

    def add_user(self, username: str, password_hash: str, salt: str, role: str = "teacher", full_name: str = "") -> bool:
        try:
            self._get_conn().execute(
                "INSERT INTO users (username, password_hash, salt, role, full_name, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (username, password_hash, salt, role, full_name, get_timestamp()),
            )
            self._get_conn().commit()
            return True
        except sqlite3.IntegrityError:
            log.warning(f"User already exists: {username}")
            return False
        except Exception as e:
            log.error(f"Error adding user: {e}")
            return False

    def get_user(self, username: str) -> Optional[Dict]:
        try:
            row = self._get_conn().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
            return dict(row) if row else None
        except Exception as e:
            log.error(f"Error fetching user: {e}")
            return None

    def get_all_users(self) -> List[Dict]:
        rows = self._get_conn().execute("SELECT * FROM users ORDER BY created_at DESC").fetchall()
        return [dict(r) for r in rows]

    # --- Students ---

    def register_student(self, student_id: str, roll_number: str, name: str, department: str,
                         semester: int = 1, section: str = "A", email: str = "", phone: str = "") -> bool:
        """Register a new student in the database."""
        try:
            now = get_timestamp()
            self._get_conn().execute(
                """INSERT INTO students (student_id, roll_number, name, department, semester, section, email, phone, 
                   image_count, dataset_path, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, '', ?, ?)""",
                (student_id, roll_number, name, department, semester, section, email, phone, now, now)
            )
            self._get_conn().commit()
            log.info(f"Registered student: {name} ({student_id})")
            return True
        except sqlite3.IntegrityError:
            log.warning(f"Duplicate student or roll number: {roll_number}")
            return False
        except Exception as e:
            log.error(f"Failed to register student: {e}")
            return False

    def get_student(self, student_id: str) -> Optional[Dict]:
        row = self._get_conn().execute("SELECT * FROM students WHERE student_id = ?", (student_id,)).fetchone()
        return dict(row) if row else None
        
    def get_student_by_roll(self, roll_number: str) -> Optional[Dict]:
        row = self._get_conn().execute("SELECT * FROM students WHERE roll_number = ?", (roll_number,)).fetchone()
        return dict(row) if row else None

    def get_all_students(self) -> List[Dict]:
        rows = self._get_conn().execute("SELECT * FROM students ORDER BY name ASC").fetchall()
        return [dict(r) for r in rows]

    def count_students(self) -> int:
        row = self._get_conn().execute("SELECT COUNT(*) as cnt FROM students").fetchone()
        return row["cnt"] if row else 0

    def update_student_dataset(self, student_id: str, image_count: int, dataset_path: str):
        """Update dataset info for a student after face capture."""
        try:
            self._get_conn().execute(
                "UPDATE students SET image_count = ?, dataset_path = ?, updated_at = ? WHERE student_id = ?",
                (image_count, dataset_path, get_timestamp(), student_id)
            )
            self._get_conn().commit()
        except Exception as e:
            log.error(f"Error updating student dataset: {e}")

    def generate_next_student_id(self, department: str) -> int:
        """Get next sequence number for a department ID."""
        row = self._get_conn().execute("SELECT COUNT(*) as cnt FROM students WHERE department = ?", (department,)).fetchone()
        return (row["cnt"] if row else 0) + 1

    # --- Attendance ---

    def log_attendance(self, date: str, time: str, student_id: str, name: str, 
                       subject: str = "General", teacher: str = "", status: str = "Present", confidence: float = 0.0) -> bool:
        """Record attendance for a student. Ignores duplicates for the same day and subject."""
        try:
            self._get_conn().execute(
                """INSERT INTO attendance (date, time, student_id, name, subject, teacher, status, confidence, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (date, time, student_id, name, subject, teacher, status, confidence, get_timestamp())
            )
            self._get_conn().commit()
            return True
        except sqlite3.IntegrityError:
            # Expected behavior if already marked today for this subject
            return False
        except Exception as e:
            log.error(f"Failed to log attendance: {e}")
            return False

    def get_attendance(self, start_date: Optional[str] = None, end_date: Optional[str] = None) -> List[Dict]:
        """Fetch attendance records, optionally filtered by date range."""
        query = "SELECT * FROM attendance WHERE 1=1"
        params = []
        if start_date:
            query += " AND date >= ?"
            params.append(start_date)
        if end_date:
            query += " AND date <= ?"
            params.append(end_date)
        query += " ORDER BY date DESC, time DESC"
        
        try:
            rows = self._get_conn().execute(query, params).fetchall()
            return [dict(r) for r in rows]
        except Exception as e:
            log.error(f"Failed to get attendance: {e}")
            return []
            
    def get_student_attendance(self, student_id: str) -> List[Dict]:
        try:
            rows = self._get_conn().execute(
                "SELECT * FROM attendance WHERE student_id = ? ORDER BY date DESC, time DESC", 
                (student_id,)
            ).fetchall()
            return [dict(r) for r in rows]
        except Exception:
            return []

    def count_attendance_records(self, date: Optional[str] = None) -> int:
        query = "SELECT COUNT(*) as cnt FROM attendance"
        params = []
        if date:
            query += " WHERE date = ?"
            params.append(date)
            
        try:
            row = self._get_conn().execute(query, params).fetchone()
            return row["cnt"] if row else 0
        except Exception:
            return 0

    def get_unique_attendance_dates(self) -> List[str]:
        try:
            rows = self._get_conn().execute("SELECT DISTINCT date FROM attendance ORDER BY date DESC").fetchall()
            return [r["date"] for r in rows]
        except Exception:
            return []

    # --- Training Logs ---

    def log_training_run(self, accuracy: float, precision: float, recall: float, f1: float, 
                         num_students: int, num_images: int, epochs: int, model_path: str):
        """Record model training metrics."""
        try:
            self._get_conn().execute(
                """INSERT INTO training_logs (timestamp, accuracy, precision_score, recall, f1, 
                   num_students, num_images, epochs_run, model_path) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (get_timestamp(), accuracy, precision, recall, f1, num_students, num_images, epochs, model_path)
            )
            self._get_conn().commit()
        except Exception as e:
            log.error(f"Failed to save training log: {e}")

    def get_latest_training_metrics(self) -> Optional[Dict]:
        try:
            row = self._get_conn().execute("SELECT * FROM training_logs ORDER BY id DESC LIMIT 1").fetchone()
            return dict(row) if row else None
        except Exception:
            return None
