
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
LLM_MODEL = "llama3.2:3b"


def generate_analysis(prompt):
    """
    Generate classroom analysis using a local Ollama LLM.
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()


def analyze_teaching(transcript, audio_analysis, visual_observations):
    """
    Analyze teaching evidence from audio, transcript and video.
    """

    prompt = f"""
You are an objective classroom quality evaluator.

Analyze the following evidence:

TRANSCRIPT:
{transcript}

AUDIO ANALYSIS:
{audio_analysis}

VISUAL OBSERVATIONS:
{visual_observations}

Evaluate these dimensions:
1. Teaching clarity
2. Explanation and topic development
3. Audio communication
4. Use of teaching materials
5. Observable interaction

Rules:
- Use only the supplied evidence.
- Do not assume students understood or paid attention.
- Do not invent classroom activities.
- Mention missing evidence where appropriate.
- Give specific reasons for every observation.

Return:
1. Strengths
2. Areas for improvement
3. Evidence supporting your observations
4. Overall teaching-quality observations
"""

    return generate_analysis(prompt)
