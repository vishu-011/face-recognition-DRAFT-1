import streamlit as st
import cv2
import time
import numpy as np
from pathlib import Path
from recognition import get_face_recognizer
from database import DatabaseManager
from utils.helpers import get_dataset_path, get_time_str, get_date_str
from components.ui import ui_section_header, ui_card_header



def render_registration_capture(db: DatabaseManager, student_id: str, dept: str, name: str, num_images: int = 50):
    """Capture training data for a new student (called from students.py)."""
    frame_window = st.image([])
    progress_bar = st.progress(0)
    status_text = st.empty()
        
    if st.button("Start Capture", type="primary", use_container_width=True, icon=":material/photo_camera:"):
        dataset_path = get_dataset_path(dept, student_id)
        
        recognizer = get_face_recognizer()
        cap = cv2.VideoCapture(0)
        
        captured = 0
        while captured < num_images:
            ret, frame = cap.read()
            if not ret:
                st.error("Camera failed.", icon=":material/error:")
                break
                
            faces = recognizer.detect_faces(frame)
            display = frame.copy()
            
            # Draw boxes
            for (x, y, w, h, conf) in faces:
                cv2.rectangle(display, (x, y), (x+w, y+h), (37, 99, 235), 2) # Primary blue
                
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
        st.success(f"Successfully captured {captured} images!", icon=":material/check_circle:")

def run_camera_feed(frame_window, fps_ui, faces_ui, status_ui, mode="test", db=None, log_ui=None, gauge_ui=None):
    """Generic camera loop handling YOLO detection and recognition."""
    recognizer = get_face_recognizer()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        st.error("Cannot open camera.", icon=":material/error:")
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
            
            color = (34, 197, 94) if sid != "Unknown" else (239, 68, 68) # Tailwind green/red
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
                            st.success(f"{student['name']} marked present!", icon=":material/check_circle:")
                            
            if gauge_ui and conf > 0:
                from frontend.ui.charts import ui_confidence_gauge
                with gauge_ui:
                    ui_confidence_gauge(conf * 100)
        
        # UI Updates
        frame_window.image(cv2.cvtColor(display, cv2.COLOR_BGR2RGB))
        
        if mode == "test":
            fps_ui.metric(":material/speed: FPS", f"{fps:.1f}")
            faces_ui.metric(":material/face: Faces Detected", len(results))
            status_ui.metric(":material/dns: YOLO Status", "Running")
            
        time.sleep(0.05)
