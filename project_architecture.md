# Presence AI — Project Architecture & Workflow Documentation

Welcome to the detailed system documentation for **Presence AI**, a state-of-the-art smart attendance application using deep learning to recognize student faces and automate attendance logging.

---

## 1. Project Directory Structure

Below is an overview of the key directories and files comprising the codebase:

*   [app.py](file:///c:/Users/meetv/presence_ai/app.py) — **Entry Point**: The main routing shell of the application. Handles authentication gating, session state initialization, and navigation layout.
*   [config.py](file:///c:/Users/meetv/presence_ai/config.py) — **Global Configuration**: Contains all paths, camera dimensions, image dimensions (160×160), database file locations, hyperparameters for the PyTorch CNN, and classification thresholds.
*   [database.py](file:///c:/Users/meetv/presence_ai/database.py) — **Database Interface**: Thread-safe database wrapper implementing SQLite WAL journal mode and foreign key constraints.
*   [recognition.py](file:///c:/Users/meetv/presence_ai/recognition.py) — **AI Core**: Holds the PyTorch model definition (`FaceCNN`) and image preprocessing/inference pipeline (`FaceRecognizer`).
*   [frontend/](file:///c:/Users/meetv/presence_ai/frontend) — **UI Components**:
    *   [theme/](file:///c:/Users/meetv/presence_ai/frontend/theme) — Style dictionaries, colors, custom CSS generators, layout spacers, and icons.
    *   [components/](file:///c:/Users/meetv/presence_ai/frontend/components) — Reusable UI modules (navigation bar, custom statistics cards, layout blocks).
    *   [pages/](file:///c:/Users/meetv/presence_ai/frontend/pages) — Individual Streamlit page views.
        *   [login.py](file:///c:/Users/meetv/presence_ai/frontend/pages/login.py) — Form input, user session validation, and layout.
        *   [dashboard.py](file:///c:/Users/meetv/presence_ai/frontend/pages/dashboard.py) — Highlights stats overview and today's attendance summary.
        *   [students.py](file:///c:/Users/meetv/presence_ai/frontend/pages/students.py) — Interface for student registration, details editing, and deletion.
        *   [dataset.py](file:///c:/Users/meetv/presence_ai/frontend/pages/dataset.py) — Controls face collection / photo-shooting interface.
        *   [camera.py](file:///c:/Users/meetv/presence_ai/frontend/pages/camera.py) — Opens OpenCV camera feed for real-time detection and attendance tracking.
        *   [training.py](file:///c:/Users/meetv/presence_ai/frontend/pages/training.py) — Panel to set CNN parameters, train the model, and monitor progress in real-time.
        *   [attendance.py](file:///c:/Users/meetv/presence_ai/frontend/pages/attendance.py) — Historical logs display.
        *   [reports.py](file:///c:/Users/meetv/presence_ai/frontend/pages/reports.py) — Export records to Excel, CSV, or PDFs.
        *   [analytics.py](file:///c:/Users/meetv/presence_ai/frontend/pages/analytics.py) — Charts detailing student attendance patterns and class averages.
        *   [monitor.py](file:///c:/Users/meetv/presence_ai/frontend/pages/monitor.py) — Details system logs and active hardware status metrics.
        *   [settings.py](file:///c:/Users/meetv/presence_ai/frontend/pages/settings.py) — Configure custom subject lists, hardware parameters, and system limits.
*   [modules/](file:///c:/Users/meetv/presence_ai/modules) — **Logic Layer**: Contains core business logic helpers corresponding to front-end activities (e.g. [training.py](file:///c:/Users/meetv/presence_ai/modules/training.py) dataset preprocessors).
*   [utils/](file:///c:/Users/meetv/presence_ai/utils) — **Utility Helpers**:
    *   [auth.py](file:///c:/Users/meetv/presence_ai/utils/auth.py) — Secure SHA-256 password hashing with random salt keys.
    *   [logger.py](file:///c:/Users/meetv/presence_ai/utils/logger.py) — System-wide standard logging format to write debug files.

---

## 2. Databases & Table Schemas

The application uses an SQLite database named `presence_ai.db` located under `database/`. The schemas are defined as:

### 1. `users` Table
Stores credentials for admins/teachers who log in to the dashboard.
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'teacher',
    full_name TEXT DEFAULT '',
    created_at TEXT NOT NULL
);
```

### 2. `students` Table
Holds registration info for each student.
```sql
CREATE TABLE students (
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
);
```

### 3. `attendance` Table
Tracks real-time attendance marks. A student can have only **one** attendance status per subject on any given date.
```sql
CREATE TABLE attendance (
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
);
```

### 4. `subjects` Table
Stores curriculum subjects.
```sql
CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    UNIQUE(name, department)
);
```

### 5. `training_logs` Table
Maintains logs of all ML model training runs.
```sql
CREATE TABLE training_logs (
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
);
```

---

## 3. Libraries & Third-Party APIs Used

Rather than invoking online REST endpoints, Presence AI utilizes local packages to run deep learning networks directly on your CPU:

1.  **Ultralytics YOLOv8**: Used for **Face Detection**. Localizes and crops facial regions from raw camera images. The lightweight `yolov8n.pt` weights are automatically downloaded from Ultralytics on first run.
2.  **PyTorch (`torch` & `torchvision`)**: Runs **Face Classification**. The custom CNN architecture reads cropped, enhanced faces and outputs a probability vector identifying the matching student.
3.  **OpenCV (`cv2`)**: Handles image transformations (CLAHE contrast normalization, resizing, color space conversion) and interfaces with USB/web cameras.
4.  **scikit-learn (`sklearn`)**: Splitting dataset into training/validation sets, generating numerical target labels (`LabelEncoder`), and computing test metrics (Accuracy, F1-Score, Recall, Precision).
5.  **Streamlit (`streamlit`)**: Web rendering engine. Converts Python scripts to interactive, modern web frontends using precompiled React layouts.

---

## 4. End-to-End Workflow

The diagram below maps out how the system behaves:

```mermaid
graph TD
    A[Start: Teacher Logs In] --> B[Register Student Details]
    B --> C[Face Capture: Shoot 150 Bounding-Box Crops]
    C --> D[Run Image Augmentation & Split Train/Val]
    D --> E[Train Custom PyTorch FaceCNN]
    E --> F[Deploy: Start Real-time Camera Feed]
    F --> G{Face Detected?}
    G -- No --> F
    G -- Yes --> H[Preprocess & Predict via PyTorch CNN]
    H --> I{Confidence > Threshold?}
    I -- No --> J[Label as Unknown / Ignore]
    I -- Yes --> K[Log 'Present' in SQLite Database]
    K --> L[View & Export Attendance Reports]
    J --> F
    K --> F
```

### Workflow Steps Explained:

#### Step 1: Authentication & Navigation
The application starts in `app.py`. It checks whether a valid user session is stored in Streamlit's `st.session_state`. If not, the application forces the render of `frontend/pages/login.py`. Upon entering correct password credentials (validated using a salt + hash match in the `users` table), the user is directed to the main sidebar workspace.

#### Step 2: Student Enrollment
The administrator navigates to the **Students** tab and registers student information (Roll Number, Name, Department, Section). A unique folder is automatically generated for them in `dataset/<student_id>`.

#### Step 3: Dataset Generation
From the **Dataset** tab, the system runs the camera feed. For each frame:
1.  **YOLOv8** identifies person bounding boxes.
2.  The face region is cropped from the upper section of the box.
3.  The face is converted to grayscale LAB channels and equalized with CLAHE to handle ambient lighting conditions.
4.  Images are saved to the student's sub-folder. 

#### Step 4: Model Training
The user runs the **Training** page. The system loads all directories from `dataset/`, maps them to class IDs using `LabelEncoder`, and splits them 80/20.
During the epoch loop:
*   Input pictures are augmented (rotated, brightened, flipped) to prevent overfitting.
*   The system feeds batches through `FaceCNN`.
*   Weights are optimized with the Adam algorithm against Cross-Entropy Loss.
*   Streamlit updates a live Plotly curve showing accuracy changes at the end of each epoch.
*   Once completed, the state dictionary is saved to `models/face_recognition_cnn.pth` and label mappings to `models/label_encoder.joblib`.

#### Step 5: Inference & Live Attendance Tracking
The user opens the **Camera** page:
1.  The webcam frame is captured.
2.  YOLOv8 localizes a face.
3.  The cropped face is resized to `(160, 160)` and converted to a tensor of shape `[1, 3, 160, 160]`.
4.  The PyTorch model evaluates the tensor and outputs logits.
5.  `torch.softmax` generates class probabilities.
6.  If the top confidence score exceeds the global threshold (configured in `config.py`, e.g., 70%), the student's ID is retrieved from `LabelEncoder`.
7.  The system logs an attendance record in the database if it doesn't already exist for that subject on the current date.

#### Step 6: Reports & System Monitoring
From the **Reports** and **Analytics** dashboards, users can query the `attendance` table using SQL filters (date ranges, departments, sections), generate visual attendance maps, and export data directly to CSV or Excel documents.
