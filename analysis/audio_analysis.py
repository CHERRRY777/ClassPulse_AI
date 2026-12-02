
import numpy as np
import cv2


def analyze_audio(audio_path):
    """
    Analyze basic audio characteristics using OpenCV-independent
    WAV reading through Python's wave module.
    """
    import wave

    with wave.open(audio_path, "rb") as audio:
        sample_rate = audio.getframerate()
        frames = audio.readframes(audio.getnframes())
        channels = audio.getnchannels()

    audio_data = np.frombuffer(frames, dtype=np.int16)

    if channels > 1:
        audio_data = audio_data.reshape(-1, channels).mean(axis=1)

    audio_data = audio_data.astype(np.float32) / 32768.0

    duration = len(audio_data) / sample_rate

    # Calculate volume in short 1-second windows
    window_size = sample_rate
    rms_values = []

    for start in range(0, len(audio_data), window_size):
        chunk = audio_data[start:start + window_size]

        if len(chunk) > 0:
            rms = np.sqrt(np.mean(chunk ** 2))
            rms_values.append(rms)

    rms_values = np.array(rms_values)

    # Basic silence estimate (threshold is configurable)
    silence_threshold = 0.01
    silent_windows = np.sum(rms_values < silence_threshold)

    silence_percentage = (
        silent_windows / len(rms_values) * 100
        if len(rms_values) else 0
    )

    average_volume = float(np.mean(rms_values)) if len(rms_values) else 0

    return {
        "duration_seconds": round(duration, 2),
        "average_volume": round(average_volume, 4),
        "silence_percentage": round(float(silence_percentage), 2),
        "total_windows": len(rms_values)
    }
