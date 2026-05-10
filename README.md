# YOLO_Object_Detection_Tracking

## Project Title
Object Detection and Tracking using YOLO and OpenCV

## Project Description
This project performs real-time object detection and tracking using a webcam or video file.

It uses a pre-trained YOLO model from Ultralytics to detect objects in each frame and uses ByteTrack to assign tracking IDs across frames. The output displays bounding boxes, class labels, confidence scores, and tracking IDs in real time.

## Features
- Real-time webcam input
- Video file input support
- Object detection using YOLO
- Object tracking using ByteTrack
- Bounding boxes around detected objects
- Class labels and confidence scores
- Tracking IDs for detected objects
- OpenCV real-time display window

## Technologies Used
- Python
- OpenCV
- Ultralytics YOLO
- ByteTrack

## How It Works
1. The application opens a webcam or video file using OpenCV.
2. Each frame is passed to the YOLO model.
3. YOLO detects objects inside the frame.
4. ByteTrack assigns tracking IDs to detected objects across frames.
5. The application draws bounding boxes, labels, confidence scores, and tracking IDs.
6. The processed video is displayed in real time.

## Installation

```bash
pip install -r requirements.txt

Run with Webcam
python object_tracking.py --source 0
Run with Video File
python object_tracking.py --source sample_video.mp4
Controls

Press Q to quit the application.

Notes

The project uses the YOLOv8 nano model. On the first run, Ultralytics may automatically download the model file. Some small objects may be misclassified if they are not part of the model's training classes.

Author

Mohamad Khalife