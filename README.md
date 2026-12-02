# ClassPulse AI

**AI-Powered Classroom Quality Evaluation Platform**

ClassPulse AI analyzes classroom recordings using computer vision, speech recognition, audio analysis, and Large Language Models (LLMs) to evaluate teaching quality.

## Features

- Classroom video upload and processing
- Audio extraction and analysis
- Speech transcription using Faster-Whisper
- Video frame extraction using OpenCV
- Visual classroom analysis using Qwen3-VL
- Teaching observations using Llama 3.2
- AI-based classroom quality classification
- Five-dimensional teaching quality scoring
- Overall classroom quality report
- JSON evaluation report download

## Evaluation Dimensions

1. Teaching Clarity
2. Class Structure
3. Audio Communication
4. Teaching Materials
5. Observable Interaction

Each dimension receives a score from 0 to 5. A score of 0 indicates insufficient evidence.

## Technology Stack

- Python
- Streamlit
- OpenCV
- Faster-Whisper
- Ollama
- Llama 3.2 (3B)
- Qwen3-VL (2B)
- FFmpeg

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/CHERRRY777/ClassPulse_AI.git
cd ClassPulse_AI
```

### 2. Create and activate virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg and ensure it is available in your system PATH.

### 5. Set up Ollama

Install Ollama and download the required models:

```bash
ollama pull llama3.2:3b
ollama pull qwen3-vl:2b
```

Start Ollama:

```bash
ollama serve
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the local application at:

`http://localhost:8501`

## Project Structure

```text
ClassPulse_AI/
├── analysis/
├── evaluation/
├── models/
├── processing/
├── uploads/
├── processed/
├── app.py
├── config.py
├── requirements.txt
├── test_scoring.py
├── test_splitter.py
└── README.md
```

## Limitations

- Model inference runs locally through Ollama.
- Processing speed depends on available CPU and hardware resources.
- Visual analysis is based on sampled video frames.
- Evaluation quality depends on the available audio, transcript, and visual evidence.
- A public deployment requires an accessible remote model backend; local Ollama services are not accessible to cloud-hosted applications by default.

## Privacy

Classroom recordings may contain sensitive information. Do not publish sample recordings, transcripts, or private evaluation data in the public repository.

## Author

**Charanteja**