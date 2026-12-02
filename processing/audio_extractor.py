
import os
import subprocess


def extract_audio(video_path, output_path):
    """
    Extract audio from a classroom video.
    Saves audio as 16 kHz mono WAV.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    command = [
        "ffmpeg",
        "-i", video_path,
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-c:a", "pcm_s16le",
        "-y",
        output_path
    ]

    subprocess.run(command, check=True)

    print(f"Audio extracted successfully: {output_path}")

    return output_path
