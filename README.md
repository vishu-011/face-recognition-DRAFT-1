# Presence AI

An internship-grade Smart Attendance System built with Python, Streamlit, YOLOv8, and TensorFlow.

## Overview
Presence AI provides a seamless, modern interface for tracking student attendance using state-of-the-art facial recognition. It replaces manual roll calls with an automated pipeline that detects faces using YOLOv8, extracts embeddings with a custom CNN, and logs data in real time.

## Architecture
- **Frontend**: Streamlit with custom CSS for a modern, SaaS-like dashboard.
- **Backend Core**: Python 3
- **Face Detection**: YOLOv8 (Community Edition, `yolov8n.pt`)
- **Face Recognition**: TensorFlow/Keras CNN classifier
- **Database**: SQLite with WAL mode for fast, thread-safe concurrent access.

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python -m streamlit run app.py
   ```

3. **Usage Flow**
   - **Login**: Use the default teacher credentials (or register a new user in the DB).
   - **Dashboard**: View real-time attendance metrics.
   - **Students**: Register students and capture their training datasets via webcam.
   - **Train Model**: Train the custom CNN on the captured datasets.
   - **Attendance**: Start the live camera feed to mark attendance automatically.

## Project Structure
- `app.py`: Main Streamlit entry point and routing.
- `camera.py`: Webcam handling, UI, and frame extraction.
- `recognition.py`: YOLOv8 detection and CNN prediction logic.
- `train_model.py`: Dataset loading, augmentation, and Keras training loop.
- `database.py`: SQLite schema and manager class.
- `dashboard.py` / `reports.py`: UI components for analytics.
- `config.py`: Global configuration.

## Development Notes
This project was refactored to focus on clean, human-readable code. It employs practical structural decisions, separating UI layers from deep learning layers while maintaining a flat, intuitive file structure.
