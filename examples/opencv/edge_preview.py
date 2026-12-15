"""Write a grayscale edge-preview video from an input video.

Usage:
  python examples/opencv/edge_preview.py input.mp4 output.mp4

Requires:
  pip install opencv-python

The selected MP4 codec may not be available in every OpenCV build.
"""
import argparse
import cv2
import os
import sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="input video path")
    parser.add_argument("output", help="output video path")
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        parser.error(f"input file does not exist: {args.input}")

    capture = cv2.VideoCapture(args.input)
    if not capture.isOpened():
        raise RuntimeError("OpenCV could not open the input; check codec/build support.")

    fps = capture.get(cv2.CAP_PROP_FPS)
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    if fps <= 0 or width <= 0 or height <= 0:
        capture.release()
        raise RuntimeError("Input video reported invalid FPS or dimensions.")

    writer = cv2.VideoWriter(
        args.output, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height), True
    )
    if not writer.isOpened():
        capture.release()
        raise RuntimeError("Could not initialize MP4 writer; try another supported container/codec.")

    frames = 0
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 80, 160)
            preview = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
            writer.write(preview)
            frames += 1
    finally:
        capture.release()
        writer.release()

    if frames == 0:
        raise RuntimeError("No frames were decoded from the input.")
    print(f"Wrote {frames} frames to {args.output}")

if __name__ == "__main__":
    main()
