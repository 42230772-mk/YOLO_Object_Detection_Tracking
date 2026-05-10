import argparse
import cv2
from ultralytics import YOLO


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Real-time Object Detection and Tracking using YOLO and OpenCV"
    )

    parser.add_argument(
        "--source",
        type=str,
        default="0",
        help="Video source. Use 0 for webcam or provide a video file path."
    )

    parser.add_argument(
        "--confidence",
        type=float,
        default=0.35,
        help="Confidence threshold for object detection."
    )

    return parser.parse_args()


def get_video_source(source):
    if source.isdigit():
        return int(source)
    return source


def main():
    args = parse_arguments()

    print("Loading YOLO model...")
    model = YOLO("yolov8n.pt")

    video_source = get_video_source(args.source)
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        print("Error: Could not open video source.")
        print("Use --source 0 for webcam or provide a valid video file path.")
        return

    print("Object detection and tracking started.")
    print("Press Q to quit.")

    while True:
        success, frame = cap.read()

        if not success:
            print("End of video or failed to read frame.")
            break

        results = model.track(
            source=frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=args.confidence,
            verbose=False
        )

        annotated_frame = results[0].plot()

        cv2.imshow("Yolo Object Detection and Tracking", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()