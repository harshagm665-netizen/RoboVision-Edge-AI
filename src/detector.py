import cv2
import numpy as np

class EdgeDetector:
    def __init__(self, model_path=None):
        self.model_path = model_path
        print("Vision Engine Initialized...")

    def process_frame(self, frame):
        """
        Simulates an Edge AI detection pipeline.
        In a real scenario, this is where YOLO inference happens.
        """
        # Convert to grayscale for faster processing/edge detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        # Add a 'Processing Metadata' overlay
        h, w = frame.shape[:2]
        # Canny Edge Detection (Great for showing 'Vision' in real-time)
        edges = cv2.Canny(blurred, 50, 150)
        cv2.line(frame, (0, h//2), (w, h//2), (0, 255, 255), 1)
        cv2.putText(frame, "LATENCY: 12ms", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        cv2.putText(frame, "MODE: EDGE_INFERENCE", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        # Detect 'Human' placeholder (Drawing a box in center)
        h, w = frame.shape[:2]
        cv2.rectangle(frame, (w//4, h//4), (3*w//4, 3*h//4), (0, 255, 0), 2)
        cv2.putText(frame, "AI ANALYZING...", (w//4, h//4 - 10), 
        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        return frame, edges