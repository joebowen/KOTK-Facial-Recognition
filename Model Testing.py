import cv2
import time
import matplotlib.pyplot as plt
from ultralytics import YOLO

# Load the ONNX model
model_path = r"C:\Users\joebo\Downloads\Personal Projecdts\ONNX Models\best.onnx"
trained_model = YOLO(model_path)

# Set IoU threshold and confidence threshold
iou_threshold = 0.1
conf_threshold = 0.7

# Open webcam
cap = cv2.VideoCapture(0)

# Run inference on webcam feed
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Run inference on the frame
    results = trained_model.predict(source=frame, conf=conf_threshold, iou=iou_threshold, verbose=False)

    # Extract the annotated image
    output_image = results[0].plot()

    # Add "Press Q to Quit" text
    cv2.putText(output_image, "Press Q to Quit", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (128, 128, 128), 2)
    
    # Display the image using opencv (keep it in BGR - no conversion needed)
    cv2.imshow("Webcam Inference", output_image)
    
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()