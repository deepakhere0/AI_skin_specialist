# Contributing to AI Skin Specialist

Thanks for your interest in contributing! Here's how to get started.

---

## Getting Started

1. **Fork** the repository
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/your-username/AI_skin_specialist.git
   cd AI_skin_specialist
   ```
3. **Set up** the environment:
   ```bash
   cp .env.example .env   # fill in your API keys
   uv sync --frozen
   ```
4. **Create a branch** for your change:
   ```bash
   git checkout -b feature/your-feature-name
   ```

---

## Making Changes

- Keep changes focused — one feature or fix per PR
- Test your changes locally before submitting (`uv run --no-sync python main.py`)
- Follow the existing code style — no unnecessary abstractions or comments

---

## Submitting a Pull Request

1. Push your branch to your fork
2. Open a PR against the `main` branch
3. Briefly describe **what** you changed and **why**
4. Wait for review — feedback will come within a few days

---

## What to Contribute

- Bug fixes
- New skin condition handling or prompt improvements
- UI/UX improvements in Gradio
- Support for additional TTS/STT providers
- Performance improvements

---

## What to Avoid

- Breaking changes to the core voice/image pipeline without discussion
- Adding large binary files (models, audio samples, videos)
- Commits that mix unrelated changes

---

## Questions?

Open an [issue](https://github.com/deepakhere0/AI_skin_specialist/issues) and tag it as `question`.
