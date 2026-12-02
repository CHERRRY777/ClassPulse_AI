
import os
import subprocess


def split_video(video_path, output_dir, segment_minutes=5):
    """
    Split a classroom recording into smaller video segments.
    """

    os.makedirs(output_dir, exist_ok=True)

    segment_seconds = segment_minutes * 60

    command = [
        "ffmpeg",
        "-i", video_path,
        "-map", "0",
        "-c", "copy",
        "-f", "segment",
        "-segment_time", str(segment_seconds),
        "-reset_timestamps", "1",
        os.path.join(output_dir, "segment_%03d.mp4")
    ]

    subprocess.run(command, check=True)

    segments = sorted(
        os.path.join(output_dir, file)
        for file in os.listdir(output_dir)
        if file.endswith(".mp4")
    )

    print(f"Video split successfully!")
    print(f"Total segments: {len(segments)}")

    return segments
