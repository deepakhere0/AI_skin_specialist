# AI Skin Specialist

> An AI-powered skin consultation assistant that listens to your concern, analyzes your skin, and responds like a doctor — all in real time.

[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)](https://python.org)
[![Gradio](https://img.shields.io/badge/Gradio-6.25-orange?style=flat-square)](https://gradio.app)
[![Groq](https://img.shields.io/badge/Groq-Whisper%20%2B%20Qwen-green?style=flat-square)](https://groq.com)
[![License](https://img.shields.io/badge/License-MIT-purple?style=flat-square)](LICENSE)
[![Render](https://img.shields.io/badge/Deployed%20on-Render-46E3B7?style=flat-square&logo=render)](https://ai-skin-specialist-scxz.onrender.com)

**Live Demo:** https://ai-skin-specialist-scxz.onrender.com

---

## Demo

![AI Skin Specialist UI](assets/demo_screenshot.png)

---

## What it does

You speak your skin concern, upload a photo, and the AI responds with a voice explanation — just like talking to a dermatologist.

| Step | What happens |
|------|-------------|
| 1. **Speak** | Record or upload a voice clip describing your concern |
| 2. **Show** | Upload or webcam-capture a photo of the affected area |
| 3. **Analyze** | Groq Whisper transcribes your voice; Qwen vision model reads image + question |
| 4. **Respond** | Deepgram converts the AI doctor's reply into spoken audio |

> This app provides general skincare information only. It is **not** a medical diagnosis tool.

---

## Architecture

![Architecture Diagram](assets/architecture_diagram.jpg)

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| UI | Gradio 6.25 |
| Speech-to-Text | Groq Whisper (`whisper-large-v3`) |
| Vision LLM | Groq (`qwen/qwen3.8-27b`) |
| Text-to-Speech | Deepgram Aura 2 (`aura-2-thalia-en`) |
| Runtime | Python 3.11, uv |
| Hosting | Render (free tier) |

---

## Project Structure

```
AI_skin_specialist/
├── app.py                 # Main Gradio app (entry point)
├── voice_of_the_user.py   # Groq Whisper speech-to-text
├── brain_of_the_doc.py    # Groq vision LLM
├── voice_of_the_doctor.py # Deepgram text-to-speech
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
└── main.py                # FastAPI + Gradio (local/advanced use)
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager
- `GROQ_API_KEY` from [console.groq.com](https://console.groq.com)
- `DEEPGRAM_API_KEY` from [console.deepgram.com](https://console.deepgram.com)

### Run Locally

```bash
git clone https://github.com/deepakhere0/AI_skin_specialist.git
cd AI_skin_specialist
```

Create a `.env` file in the root:

```env
GROQ_API_KEY=your_groq_key_here
DEEPGRAM_API_KEY=your_deepgram_key_here
```

Install dependencies and run:

```bash
uv sync --frozen
uv run --no-sync python main.py
```

App starts at **http://localhost:7860**

### Optional Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `GROQ_MODEL` | `qwen/qwen3.8-27b` | Vision model to use |
| `WHISPER_MODEL` | `whisper-large-v3` | Speech-to-text model |
| `PORT` | `7860` | Server port |

---

## Deploy on Render

This app is live at: **https://ai-skin-specialist-scxz.onrender.com**

To deploy your own instance:

1. Fork this repo
2. Go to [Render](https://render.com) → **New Web Service** → connect your fork
3. Set the following under **Environment**:

| Variable | Value |
|----------|-------|
| `GROQ_API_KEY` | your Groq key |
| `DEEPGRAM_API_KEY` | your Deepgram key |
| `PYTHONUNBUFFERED` | `1` |
| `PORT` | `7860` |

**Build command:**
```bash
pip install -r requirements.txt
```

**Start command:**
```bash
python app.py
```

**Settings:**
- Runtime: `Python 3.11`
- Region: Singapore (or closest to your users)
- Plan: Free

---

## Author

Made by **Deepak Jangir** — [GitHub](https://github.com/deepakhere0)

---

## Disclaimer

This tool is for **educational purposes only**. It does not provide medical diagnoses. Always consult a licensed dermatologist for professional advice.
