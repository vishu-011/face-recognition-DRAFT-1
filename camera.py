import streamlit as st
import cv2
import time
import numpy as np
from pathlib import Path
from recognition import FaceRecognizer
from database import DatabaseManager
from utils.helpers import get_dataset_path, get_time_str, get_date_str

def render_camera_test():
    """Simple UI to test YOLOv8 face detection."""
    st.markdown("## 📷 Live Camera Test")
    st.markdown("Test the YOLOv8 face detection and recognition pipeline.")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        frame_window = st.image([])
    
    with col2:
        st.markdown("#### Metrics")
        fps_metric = st.empty()
        faces_metric = st.empty()
        status_metric = st.empty()
        
    start_btn = st.button("Start Camera Feed", type="primary")
    
    if start_btn:
        run_camera_feed(frame_window, fps_metric, faces_metric, status_metric, mode="test")

def render_registration_capture(db: DatabaseManager, student_id: str, dept: str, name: str, num_images: int = 50):
    """Capture training data for a new student."""
    st.markdown(f"### Capture Dataset for {name}")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        frame_window = st.image([])
        progress_bar = st.progress(0)
    
    with col2:
        st.info("Please look at the camera. Turn your head slightly to capture different angles.")
        status_text = st.empty()
        
    if st.button("📸 Start Capture", type="primary", use_container_width=True):
        dataset_path = get_dataset_path(dept, student_id)
        
        recognizer = FaceRecognizer()
        cap = cv2.VideoCapture(0)
        
        captured = 0
        while captured < num_images:
            ret, frame = cap.read()
            if not ret:
                st.error("Camera failed.")
                break
                
            faces = recognizer.detect_faces(frame)
            display = frame.copy()
            
            # Draw boxes
            for (x, y, w, h, conf) in faces:
                cv2.rectangle(display, (x, y), (x+w, y+h), (0, 255, 0), 2)
                
            if len(faces) == 1:
                # Good frame, save the face
                x, y, w, h, conf = faces[0]
                face_crop = frame[max(0, y):y+h, max(0, x):x+w]
                if face_crop.size > 0:
                    img_path = dataset_path / f"{captured:04d}.jpg"
                    cv2.imwrite(str(img_path), face_crop)
                    captured += 1
                    
            # Display
            frame_window.image(cv2.cvtColor(display, cv2.COLOR_BGR2RGB))
            progress_bar.progress(captured / num_images)
            status_text.markdown(f"**Captured:** {captured}/{num_images}")
            
            time.sleep(0.1)
            
        cap.release()
        db.update_student_dataset(student_id, captured, str(dataset_path))
        st.success(f"Successfully captured {captured} images!")

def render_attendance_feed(db: DatabaseManager):
    """Live attendance marking feed."""
    st.markdown("## ✅ Live Attendance")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        frame_window = st.image([])
        
    with col2:
        st.markdown("#### Recent Logs")
        log_placeholder = st.container()
        
    if st.button("Start Attendance", type="primary"):
        run_camera_feed(frame_window, None, None, None, mode="attendance", db=db, log_ui=log_placeholder)

def run_camera_feed(frame_window, fps_ui, faces_ui, status_ui, mode="test", db=None, log_ui=None):
    """Generic camera loop handling YOLO detection and recognition."""
    recognizer = FaceRecognizer()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        st.error("Cannot open camera.")
        return
        
    prev_time = time.time()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time + 0.001)
        prev_time = curr_time
        
        results = recognizer.recognize_student(frame)
        display = frame.copy()
        
        for res in results:
            x, y, w, h = res["box"]
            sid = res["student_id"]
            conf = res["recognition_conf"]
            
            color = (0, 255, 0) if sid != "Unknown" else (0, 0, 255)
            cv2.rectangle(display, (x, y), (x+w, y+h), color, 2)
            cv2.putText(display, f"{sid} {conf:.2f}", (x, max(0, y-10)), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                        
            if mode == "attendance" and sid != "Unknown" and conf > 0.7:
                # Log attendance
                date_str = get_date_str()
                time_str = get_time_str()
                student = db.get_student(sid)
                
                if student:
                    marked = db.log_attendance(date_str, time_str, sid, student["name"], confidence=conf)
                    if marked and log_ui:
                        with log_ui:
                            st.success(f"{student['name']} marked present!")
        
        # UI Updates
        frame_window.image(cv2.cvtColor(display, cv2.COLOR_BGR2RGB))
        
        if mode == "test":
            fps_ui.metric("FPS", f"{fps:.1f}")
            faces_ui.metric("Faces Detected", len(results))
            status_ui.metric("Status", "Running")
            
        time.sleep(0.05)
