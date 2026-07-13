import argparse
import os
import sys

import cv2

from hand_detector import HandDetector


def main():
    parser = argparse.ArgumentParser(description="Basic hand landmark detector")
    parser.add_argument("--image", help="Path to a single image to process")
    parser.add_argument("--device", type=int, default=0, help="Camera device index")
    parser.add_argument("--output", help="Path to save the annotated image")
    args = parser.parse_args()

    detector = HandDetector()

    if args.image:
        if not os.path.exists(args.image):
            print(f"Image not found: {args.image}")
            return 1

        image = cv2.imread(args.image)
        if image is None:
            print(f"Could not read image: {args.image}")
            return 1

        results = detector.process_frame(image)
        annotated = detector.draw_landmarks(image.copy(), results)

        if args.output:
            cv2.imwrite(args.output, annotated)
            print(f"Saved annotated image to {args.output}")
        else:
            cv2.imshow("Hand Landmarks", annotated)
            cv2.waitKey(0)
        return 0

    cap = cv2.VideoCapture(args.device)
    if not cap.isOpened():
        print("Could not open camera. Try a different device index or use --image.")
        return 1

    while True:
        success, frame = cap.read()
        if not success:
            break

        results = detector.process_frame(frame)
        annotated = detector.draw_landmarks(frame.copy(), results)
        cv2.putText(
            annotated,
            "Press q to quit",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )
        cv2.imshow("Hand Landmarks", annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    sys.exit(main())
