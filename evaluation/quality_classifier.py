
import json
import requests
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def classify_class(transcript, audio_analysis, visual_observations):

    start_time = time.time()

    print("\nPreparing classroom classification...")

    # Limit input size to avoid excessively large prompts.
    # Preserve evidence from the beginning, middle and end.
    def compress_text(text, max_chars):
        text = str(text)

        if len(text) <= max_chars:
            return text

        part = max_chars // 3

        return (
            text[:part]
            + "\n\n[Middle content omitted]\n\n"
            + text[len(text) // 2 - part // 2:
                   len(text) // 2 + part // 2]
            + "\n\n[End content]\n\n"
            + text[-part:]
        )

    transcript = compress_text(transcript, 12000)
    audio_analysis = compress_text(audio_analysis, 3000)
    visual_observations = compress_text(visual_observations, 6000)

    print("Transcript characters:", len(transcript))
    print("Audio analysis characters:", len(audio_analysis))
    print("Visual observation characters:", len(visual_observations))

    prompt = f"""
You are an objective classroom quality evaluator.

Evaluate the teacher using ONLY the evidence provided.

TRANSCRIPT:
{transcript}

AUDIO ANALYSIS:
{audio_analysis}

VISUAL OBSERVATIONS:
{visual_observations}

Evaluate these five dimensions:

1. teaching_clarity
2. class_structure
3. audio_communication
4. teaching_materials
5. observable_interaction

SCORING RULES:

- Score each dimension from 1 to 5.
- Use 0 when there is insufficient evidence.
- 1 = Very poor evidence.
- 2 = Below average.
- 3 = Satisfactory.
- 4 = Good.
- 5 = Excellent.
- Do not assume student understanding.
- Do not invent classroom activities.
- Do not reward activities that are not supported by evidence.
- Use visual evidence only for observable activities.
- Use audio evidence only for audio-related observations.

Return ONLY valid JSON in this format:

{{
    "teaching_clarity": 0,
    "class_structure": 0,
    "audio_communication": 0,
    "teaching_materials": 0,
    "observable_interaction": 0,
    "reasons": {{
        "teaching_clarity": "Reason based on evidence",
        "class_structure": "Reason based on evidence",
        "audio_communication": "Reason based on evidence",
        "teaching_materials": "Reason based on evidence",
        "observable_interaction": "Reason based on evidence"
    }}
}}
"""

    print("\nSending classification request to Ollama...")

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "format": "json",
                "options": {
                    "temperature": 0,
                    "num_predict": 500
                }
            },
            timeout=(10, 600)
        )

        response.raise_for_status()

        result = json.loads(response.json()["response"])

        required_dimensions = [
            "teaching_clarity",
            "class_structure",
            "audio_communication",
            "teaching_materials",
            "observable_interaction"
        ]

        for dimension in required_dimensions:

            if dimension not in result:
                raise ValueError(
                    f"Missing classification dimension: {dimension}"
                )

            score = result[dimension]

            if (
                isinstance(score, bool)
                or not isinstance(score, (int, float))
                or not 0 <= score <= 5
            ):
                raise ValueError(
                    f"Invalid score for {dimension}: {score}"
                )

        if not isinstance(result.get("reasons"), dict):
            raise ValueError("Missing or invalid reasons object")

        for dimension in required_dimensions:
            result["reasons"].setdefault(
                dimension,
                "No reason provided."
            )

        print(
            "\nClassification completed in:",
            round(time.time() - start_time, 2),
            "seconds"
        )

        return result

    except requests.exceptions.Timeout:
        raise RuntimeError(
            "Ollama classification timed out. "
            "Try reducing the prompt size or checking Ollama."
        )

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"Ollama request failed: {error}"
        )

    except (json.JSONDecodeError, KeyError) as error:
        raise RuntimeError(
            f"Invalid response from Ollama: {error}"
        )

