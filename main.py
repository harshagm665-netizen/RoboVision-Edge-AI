import cv2
from src.detector import EdgeDetector

def main():
    # 1. Initialize Camera and AI Engine
    cap = cv2.VideoCapture(0)
    vision_engine = EdgeDetector()

    print("--- Press 'q' to exit the RoboVision System ---")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 2. Run the Vision Pipeline
        processed_frame, edge_view = vision_engine.process_frame(frame)

        # 3. Show the "Robot View"
        cv2.imshow("Robot Eye - Color Perception", processed_frame)
        cv2.imshow("Robot Eye - Edge AI Analysis", edge_view)

        # 4. Logic Trigger: if 'q' is pressed, close
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()