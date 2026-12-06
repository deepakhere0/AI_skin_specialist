# Changelog

All notable changes to this project will be documented here.

---

## [1.0.0] - 2024-10-01

### Added
- Voice input via Groq Whisper (`whisper-large-v3`) for speech-to-text
- Image input via webcam capture or file upload
- AI analysis using Groq Qwen vision model (`qwen/qwen3.8-27b`)
- Voice response via Deepgram Aura 2 TTS (`aura-2-thalia-en`)
- Gradio-based web UI with patient input and doctor response panels
- Render deployment support (build + start commands)
- `.env` based configuration for API keys and optional overrides
- Non-diagnostic guardrails — AI explicitly disclaims diagnostic authority
- Architecture diagram and presentation slides

### Files
- `main.py` — Gradio UI and request orchestration
- `voice_of_the_user.py` — Groq Whisper speech-to-text
- `brain_of_the_doc.py` — Groq vision LLM
- `voice_of_the_doctor.py` — Deepgram text-to-speech

---

## [1.1.0] - 2024-12-06

### Added
- `README.md` — improved with badges, demo screenshot, architecture diagram, and setup instructions
- `.env.example` — template for required and optional environment variables
- `LICENSE` — MIT license under Deepak Jangir
- `CONTRIBUTING.md` — contribution guide with PR workflow and scope guidelines
- `CHANGELOG.md` — this file
- GitHub repository topics — `ai`, `python`, `groq`, `deepgram`, `gradio`, `voice-ai`, `computer-vision`, `llm`, `dermatology`, `skin-care`

---

## Upcoming

- [ ] Support for additional TTS/STT providers
- [ ] Multi-language voice input
- [ ] Session history and consultation summary export
