

import os
import time

from processing.audio_extractor import extract_audio
from processing.frame_extractor import extract_frames

from analysis.audio_analysis import analyze_audio

from models.whisper_model import transcribe_audio
from models.vision_model import analyze_frame
from models.llm_model import analyze_teaching

from evaluation.quality_classifier import classify_class
from evaluation.scoring import calculate_score


def process_classroom_video(video_path):

    total_start = time.time()

    # --------------------------------------------------
    # 1. AUDIO EXTRACTION
    # --------------------------------------------------

    print("\n[1/6] Extracting audio...")

    audio_path = os.path.join(
        "processed",
        "audio",
        "classroom.wav"
    )

    extract_audio(video_path, audio_path)

    print("Audio extraction completed.")

    # --------------------------------------------------
    # 2. VIDEO FRAME EXTRACTION
    # --------------------------------------------------

    print("\n[2/6] Extracting video frames...")

    frames = extract_frames(
        video_path,
        os.path.join("processed", "frames"),
        interval_seconds=300
    )

    print(f"Extracted {len(frames)} frames.")

    if not frames:
        raise RuntimeError(
            "No video frames were extracted. "
            "Please check the uploaded video."
        )

    # --------------------------------------------------
    # 3. AUDIO ANALYSIS
    # --------------------------------------------------

    print("\n[3/6] Analyzing audio...")

    audio_start = time.time()

    audio_result = analyze_audio(audio_path)

    print(
        "Audio analysis completed in:",
        round(time.time() - audio_start, 2),
        "seconds"
    )

    # --------------------------------------------------
    # 4. SPEECH TRANSCRIPTION
    # --------------------------------------------------

    print("\n[4/6] Transcribing classroom speech...")

    transcription_start = time.time()

    transcription = transcribe_audio(audio_path)

    print(
        "Transcription completed in:",
        round(time.time() - transcription_start, 2),
        "seconds"
    )

    transcript = "\n".join(
        f"[{segment['start']}s - {segment['end']}s] "
        f"{segment['text']}"
        for segment in transcription["segments"]
    )

    print(
        "Transcript characters:",
        len(transcript)
    )

    # --------------------------------------------------
    # 5. VISUAL ANALYSIS
    # --------------------------------------------------

    print("\n[5/6] Analyzing classroom frames...")

    visual_results = []

    for index, frame_path in enumerate(frames):

        print(
            f"Analyzing frame {index + 1}/{len(frames)}..."
        )

        frame_start = time.time()

        observation = analyze_frame(frame_path)

        print(
            "Frame analysis completed in:",
            round(time.time() - frame_start, 2),
            "seconds"
        )

        visual_results.append({
            "frame": os.path.basename(frame_path),
            "observation": observation
        })

    visual_observations = "\n".join(
        f"{item['frame']}: {item['observation']}"
        for item in visual_results
    )

    print("Visual analysis completed.")

    print(
        "Visual observation characters:",
        len(visual_observations)
    )

    # --------------------------------------------------
    # TEACHING OBSERVATIONS
    # --------------------------------------------------

    print("\nGenerating teaching observations...")

    teaching_start = time.time()

    teaching_analysis = analyze_teaching(
        transcript,
        audio_result,
        visual_observations
    )

    print(
        "Teaching observations completed in:",
        round(time.time() - teaching_start, 2),
        "seconds"
    )

    # --------------------------------------------------
    # 6. CLASSROOM QUALITY CLASSIFICATION
    # --------------------------------------------------

    print("\n[6/6] Starting classroom classification...")

    print(
        "Audio analysis characters:",
        len(str(audio_result))
    )

    classification_start = time.time()

    classification = classify_class(
        transcript,
        audio_result,
        visual_observations
    )

    print(
        "Classification completed in:",
        round(time.time() - classification_start, 2),
        "seconds"
    )

    # --------------------------------------------------
    # EXTRACT DIMENSION SCORES
    # --------------------------------------------------

    scores = {
        key: classification[key]
        for key in [
            "teaching_clarity",
            "class_structure",
            "audio_communication",
            "teaching_materials",
            "observable_interaction"
        ]
    }

    print("\nDimension scores:")

    for dimension, score in scores.items():
        print(f"{dimension}: {score}/5")

    # --------------------------------------------------
    # FINAL QUALITY SCORE
    # --------------------------------------------------

    print("\nCalculating classroom quality score...")

    scoring_start = time.time()

    final_result = calculate_score(scores)

    print(
        "Scoring completed in:",
        round(time.time() - scoring_start, 2),
        "seconds"
    )

    # --------------------------------------------------
    # FINAL RESULT
    # --------------------------------------------------

    total_time = round(
        time.time() - total_start,
        2
    )

    print("\n===================================")
    print("CLASSROOM EVALUATION COMPLETED")
    print("===================================")

    print("Overall score:", final_result["overall_score"])
    print("Classroom category:", final_result["category"])
    print("Total processing time:", total_time, "seconds")

    return {
        "audio_analysis": audio_result,
        "transcription": transcription,
        "visual_observations": visual_results,
        "teaching_analysis": teaching_analysis,
        "dimension_scores": scores,
        "reasons": classification.get("reasons", {}),
        "evaluation": final_result,
        "processing_time_seconds": total_time
    }
