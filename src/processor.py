import cv2
import numpy as np

class ImageProcessor:
    def __init__(self, target_size=(640, 640)):
        self.target_size = target_size

    def prepare_for_inference(self, frame):
        """
        Standardizes the image before the AI model looks at it.
        """
        # 1. Resize to the dimensions the AI expects (e.g., 640x640 for YOLO)
        resized = cv2.resize(frame, self.target_size)
        
        # 2. Normalize pixel values (0-255 to 0.0-1.0)
        # This is critical for Edge AI performance
        normalized = resized.astype(np.float32) / 255.0
        
        # 3. Color Space Conversion 
        # Most Edge models expect RGB, but OpenCV uses BGR
        rgb_frame = cv2.cvtColor(normalized, cv2.COLOR_BGR2RGB)
        
        return rgb_frame

    def apply_noise_reduction(self, frame):
        """Removes sensor noise using a Median Blur"""
        return cv2.medianBlur(frame, 5)