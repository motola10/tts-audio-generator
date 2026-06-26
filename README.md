# TTS Audio Generator

Single-file Python script (uv) that pre-generates Indonesian TTS audio files using the Google Cloud Text-to-Speech API. Used to produce notification sounds for Claude Code hooks (task complete, agent needs input, subagent done).

**Stack:** Python 3.9+, uv, Google Cloud Text-to-Speech, Wavenet voices

## What it generates

| File | Spoken text |
|---|---|
| `selesai_1-5.wav` | Completion sounds ("Tugas selesai!", "Kerja bagus!", etc.) |
| `perlu_input.wav` | "Agen kamu membutuhkan inputmu" |
| `subagen_selesai.wav` | "Subagen selesai" |

Output goes to `.claude/hooks/audio/` at the project root.

## Usage

```bash
# Set credentials via env var (service account JSON)
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json

# Run with uv (no install needed)
uv run tts-audio-generation.py
```

Alternatively, place a `google-credentials.json` in this folder — the script auto-detects it (but **do not commit that file**; add it to `.gitignore`).

## Customise

Edit the `AUDIO_FILES` list in `tts-audio-generation.py` to change text, filenames, or output directory.
