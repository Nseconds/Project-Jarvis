import os
import cv2
from PIL import Image, ImageGrab

def capture_screen(output_path: str = "temp_screen.png") -> str:
    """Captures a screenshot of the current monitor display."""
    try:
        screenshot = ImageGrab.grab()
        screenshot.save(output_path)
        return output_path
    except Exception as e:
        return f"Error capturing screen: {str(e)}"

def capture_webcam(output_path: str = "temp_camera.png", camera_index: int = 0) -> str:
    """Captures a single frame from the primary webcam."""
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        return "Error: Could not open camera."
    
    ret, frame = cap.read()
    cap.release()
    
    if not ret or frame is None:
        return "Error: Failed to grab frame from camera."
        
    cv2.imwrite(output_path, frame)
    return output_path