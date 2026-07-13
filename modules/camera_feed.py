import streamlit as st
import cv2
import time
import numpy as np
from pathlib import Path
from recognition import get_face_recognizer
from database import DatabaseManager
from utils.helpers import get_dataset_path, get_time_str, get_date_str
from components.ui import ui_section_header, ui_card_header



import streamlit as st
import cv2
import time
from pathlib import Path
from recognition import get_face_recognizer
from database import DatabaseManager
from utils.helpers import get_dataset_path, get_time_str, get_date_str
from components.ui import ui_section_header, ui_card_header

try:
    from streamlit_webrtc import webrtc_streamer, WebRtcMode, RTCConfiguration
    import av
    WEBRTC_AVAILABLE = True
except ImportError:
    WEBRTC_AVAILABLE = False

RTC_CONFIGURATION = RTCConfiguration(
    {"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]}
)

if WEBRTC_AVAILABLE:
    class RegistrationProcessor:
        def __init__(self):
            self.recognizer = get_face_recognizer()
            self.captured = 0
            self.num_images = 50
            self.dataset_path = None
            self.student_id = None
            self.done = False

        def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
            img = frame.to_ndarray(format="bgr24")
            
            if self.done:
                cv2.putText(img, f"Capture Complete ({self.captured})", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (34, 197, 94), 2)
                return av.VideoFrame.from_ndarray(img, format="bgr24")
                
            faces = self.recognizer.detect_faces(img)
            display = img.copy()
            
            for (x, y, w, h, conf) in faces:
                cv2.rectangle(display, (x, y), (x+w, y+h), (235, 99, 37), 2) # BGR for Primary blue (hex 2563eb)
                
            if len(faces) == 1 and self.dataset_path:
                x, y, w, h, conf = faces[0]
                face_crop = img[max(0, y):y+h, max(0, x):x+w]
                if face_crop.size > 0:
                    img_path = self.dataset_path / f"{self.captured:04d}.jpg"
                    cv2.imwrite(str(img_path), face_crop)
                    self.captured += 1
                    if self.captured >= self.num_images:
                        self.done = True

            # Overlay progress
            cv2.putText(display, f"Captured: {self.captured}/{self.num_images}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            
            return av.VideoFrame.from_ndarray(display, format="bgr24")

    class RecognitionProcessor:
        def __init__(self):
            self.recognizer = get_face_recognizer()
            self.db = DatabaseManager()
            self.mode = "test"
            self.fps = 0.0
            self.faces_detected = 0
            self.prev_time = time.time()

        def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
            img = frame.to_ndarray(format="bgr24")
            
            curr_time = time.time()
            self.fps = 1 / (curr_time - self.prev_time + 0.001)
            self.prev_time = curr_time
            
            results = self.recognizer.recognize_student(img)
            self.faces_detected = len(results)
            display = img.copy()
            
            for res in results:
                x, y, w, h = res["box"]
                sid = res["student_id"]
                conf = res["recognition_conf"]
                
                color = (94, 197, 34) if sid != "Unknown" else (68, 68, 239) # BGR colors
                cv2.rectangle(display, (x, y), (x+w, y+h), color, 2)
                cv2.putText(display, f"{sid} {conf:.2f}", (x, max(0, y-10)), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                            
                if self.mode == "attendance" and sid != "Unknown" and conf > 0.7:
                    # Log attendance (DatabaseManager uses thread-local connections)
                    date_str = get_date_str()
                    time_str = get_time_str()
                    student = self.db.get_student(sid)
                    
                    if student:
                        self.db.log_attendance(date_str, time_str, sid, student["name"], confidence=conf)
            
            if self.mode == "test":
                cv2.putText(display, f"FPS: {self.fps:.1f}", (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
                cv2.putText(display, f"Faces: {self.faces_detected}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            
            return av.VideoFrame.from_ndarray(display, format="bgr24")


def render_registration_capture(db: DatabaseManager, student_id: str, dept: str, name: str, num_images: int = 50):
    """Capture training data for a new student using WebRTC."""
    if not WEBRTC_AVAILABLE:
        st.error("streamlit-webrtc is not installed. Please install it.")
        return

    dataset_path = get_dataset_path(dept, student_id)
    
    st.info("Ensure your camera is enabled. Move your head slightly while capturing.", icon=":material/info:")
    
    ctx = webrtc_streamer(
        key="registration",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=RTC_CONFIGURATION,
        video_processor_factory=RegistrationProcessor,
        async_processing=True,
    )

    if ctx.video_processor:
        ctx.video_processor.dataset_path = dataset_path
        ctx.video_processor.student_id = student_id
        ctx.video_processor.num_images = num_images
        
        if ctx.video_processor.done:
            st.success("Capture complete! Saving to database...", icon=":material/check_circle:")
            db.update_student_dataset(student_id, ctx.video_processor.captured, str(dataset_path))


def run_camera_feed(frame_window=None, fps_ui=None, faces_ui=None, status_ui=None, mode="test", db=None, log_ui=None, gauge_ui=None):
    """Generic camera loop handling YOLO detection using WebRTC."""
    if not WEBRTC_AVAILABLE:
        st.error("streamlit-webrtc is not installed. Please install it.")
        return

    ctx = webrtc_streamer(
        key=f"recognition_{mode}",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=RTC_CONFIGURATION,
        video_processor_factory=RecognitionProcessor,
        async_processing=True,
    )
    
    if ctx.video_processor:
        ctx.video_processor.mode = mode
