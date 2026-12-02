
from faster_whisper import WhisperModel


def transcribe_audio(audio_path, model_size="base"):
    """
    Convert classroom audio into timestamped text.
    Runs locally using CPU.
    """

    model = WhisperModel(
        model_size,
        device="cpu",
        compute_type="int8"
    )

    segments, info = model.transcribe(
        audio_path,
        beam_size=5,
        vad_filter=True
    )

    transcript = []

    for segment in segments:
        transcript.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        })

    return {
        "language": info.language,
        "duration": round(info.duration, 2),
        "segments": transcript
    }
