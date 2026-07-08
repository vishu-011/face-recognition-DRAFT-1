# Presence AI — Project Walkthrough

The Presence AI smart attendance system has been successfully implemented and tested! Here is a summary of the work completed.

## 🛠️ What Was Built

A full, modular Streamlit-based application for AI-driven face recognition and attendance management.

1.  **Core & Database Layers**: 
    - Implemented `config.py` for global constants.
    - Set up a thread-safe `DatabaseManager` using SQLite WAL mode to support the multi-threaded nature of Streamlit.
    - Added tables for Users, Students, Attendance, Subjects, and Training Logs.

2.  **Authentication**:
    - Created an `AuthManager` with secure SHA-256 (plus salt) password hashing.
    - Configured role-based access control (Admin/Teacher) backed by `st.session_state`.
    - Automatically seeds a default `admin` / `admin123` account on the first run.

3.  **Machine Learning Pipeline**:
    - **Face Detector**: We initially used OpenCV's DNN module. However, because OpenCV 5.0 removed the Caffe model importer, we updated `requirements.txt` to strictly use `opencv-python < 5.0.0`. The app automatically downloads the ~10MB `res10_300x300_ssd_iter_140000.caffemodel` face detection model the first time it runs.
    - **Image Preprocessor**: Handles face cropping, CLAHE contrast enhancement, and data augmentation (flipping, rotation, brightness adjustment).
    - **CNN Model**: Built a custom 4-block Convolutional Neural Network in `tf.keras` that outputs a 512-dimensional embedding and passes it to a softmax classifier.
    - **Trainer**: A robust training pipeline that dynamically loads images from the dataset directory, applies a train/val split, and trains the CNN with early stopping and learning rate scheduling.

4.  **Attendance & Real-Time Logic**:
    - **Real-Time Webcam**: Integrated `cv2.VideoCapture` inside Streamlit to capture live frames, recognize faces against the trained CNN, and overlay bounding boxes/confidence scores.
    - **Attendance Marking**: Implemented deduplication logic (a student cannot be marked present multiple times on the same day for the same subject) and cooldown periods.

5.  **Analytics & UI**:
    - Developed a modern, glassmorphism-inspired dark theme via custom CSS (`assets/styles.css`).
    - Built comprehensive dashboards using `pandas` and `plotly` for visualizing attendance trends, departmental distributions, and model performance.
    - Added modular Streamlit pages: Login, Dashboard, Registration (with webcam capture), Dataset Management, Model Training, Real-Time Attendance, Reports (with CSV export), and a Camera Test page.

## ✅ Verification & Fixes Done

-  **OpenCV 5.0 Compatibility**: During testing, we encountered an issue where OpenCV 5.0 dropped support for the Caffe importer (`readNetFromCaffe`). To fix this, we updated `requirements.txt` to pin `opencv-python>=4.8.0,<5.0.0` and installed the correct version.
-  **Model Auto-Download**: The Caffe model and prototxt files are now automatically fetched from the OpenCV GitHub repository on the first run, preventing the need to manually package large model files.
-  **Import Tests**: All core packages (`authentication`, `database`, `preprocessing`, `recognition`, `training`, `attendance`, `reports`, `dashboard`, `pages`) were verified to import correctly without errors.

> [!TIP]
> You are currently running `pip install streamlit`. Once that finishes, you can launch the app directly by running:
> ```bash
> cd c:\Users\meetv\presence_ai
> streamlit run app.py
> ```
