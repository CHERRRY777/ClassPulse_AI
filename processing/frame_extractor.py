
import cv2
import os


def extract_frames(video_path, output_dir, interval_seconds=300):
    """
    Extract one frame from the video at the specified interval.

    Default:
        1 frame every 60 seconds (1 minute).
    """

    os.makedirs(output_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Could not open video file")

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)

    if fps <= 0 or total_frames <= 0:
        cap.release()
        raise ValueError("Invalid video frame rate or frame count")

    duration = total_frames / fps
    frame_interval = max(1, int(fps * interval_seconds))

    frame_number = 0
    saved_frames = []

    while frame_number < total_frames:

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

        success, frame = cap.read()

        if success:

            timestamp = frame_number / fps

            filename = f"frame_{int(timestamp):06d}.jpg"

            frame_path = os.path.join(
                output_dir,
                filename
            )

            cv2.imwrite(frame_path, frame)

            saved_frames.append(frame_path)

            print(
                f"Extracted frame at "
                f"{int(timestamp // 60)}m {int(timestamp % 60)}s"
            )

        frame_number += frame_interval

    cap.release()

    print("\nFrame extraction completed.")
    print(f"Video duration: {duration / 60:.2f} minutes")
    print(f"Frame interval: {interval_seconds} seconds")
    print(f"Total frames extracted: {len(saved_frames)}")

    return saved_frames
