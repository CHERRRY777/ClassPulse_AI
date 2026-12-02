
import base64
import io
import requests

from PIL import Image


OLLAMA_URL = "http://localhost:11434/api/generate"
VISION_MODEL = "qwen3-vl:2b"


def analyze_frame(image_path):
    """
    Analyze a classroom frame using Ollama Vision AI.

    Optimizations:
    - Resize large images to 640x640.
    - Compress images to reduce processing overhead.
    - Allow up to 10 minutes for CPU inference.
    """

    try:
        # Open and resize image
        image = Image.open(image_path).convert("RGB")
        image.thumbnail((640, 640))

        # Convert image to compressed JPEG
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=70)

        # Encode image
        image_base64 = base64.b64encode(
            buffer.getvalue()
        ).decode("utf-8")

        prompt = """
        Analyze this classroom recording frame.

        Describe only what is visibly observable:

        1. Teaching materials or slides visible.
        2. Whether a teacher or presenter is visible.
        3. Observable classroom activities.
        4. Screen or video quality issues, if any.

        Do not guess student understanding, attention,
        emotions, or learning outcomes.

        Give a short, factual response under 60 words.
        """

        print(f"Analyzing frame: {image_path}")

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": VISION_MODEL,
                "prompt": prompt,
                "images": [image_base64],
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()["response"].strip()

        print("Frame analysis completed.")

        return result

    except requests.exceptions.Timeout:
        print("Vision model timed out.")
        return "Analysis unavailable: Vision model timed out."

    except requests.exceptions.ConnectionError:
        print("Could not connect to Ollama.")
        return "Analysis unavailable: Ollama connection failed."

    except Exception as error:
        print(f"Vision analysis error: {error}")
        return f"Analysis unavailable: {str(error)}"

