# Guidance: TTS Audio Generation Script (`tts-audio-generation.py`)

Generate high-quality Indonesian speech audio files for Claude Code hooks using Google Cloud Text-to-Speech API.

---

## Prerequisites

* **Google Cloud Project**: Project with **Cloud Text-to-Speech API** enabled.
* **Service Account Credentials**: JSON key file (`google-credentials.json`) with Text-to-Speech role.
* **uv**: Python script runner with inline dependency management (no venv setup needed).

---

## Quick Start

Place `google-credentials.json` in the same folder as the script, then run:

```bash
uv run "TTS generator/tts-audio-generation.py"
```

That's it. The script auto-detects credentials and generates all 7 audio files.

---

## How It Works

### 1. Automatic Credential Detection

The script looks for `google-credentials.json` in its own directory:

```bash
TTS generator/
├── tts-audio-generation.py
└── google-credentials.json  ← Script finds this automatically
```

If credentials aren't found locally, set the environment variable:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/google-credentials.json"
uv run "TTS generator/tts-audio-generation.py"
```

### 2. Audio File Generation

The script generates **7 Indonesian audio files** to `.claude/hooks/audio/`:

| Filename | Text | Hook | Use |
| :--- | :--- | :--- | :--- |
| `selesai_1.wav` | "Tugas selesai!" | Stop | Session completion (picked randomly) |
| `selesai_2.wav` | "Pekerjaan selesai!" | Stop | Session completion (picked randomly) |
| `selesai_3.wav` | "Semua beres!" | Stop | Session completion (picked randomly) |
| `selesai_4.wav` | "Siap untuk tugas berikutnya!" | Stop | Session completion (picked randomly) |
| `selesai_5.wav` | "Kerja bagus!" | Stop | Session completion (picked randomly) |
| `perlu_input.wav` | "Agen kamu membutuhkan inputmu" | Notification | User input needed alert |
| `subagen_selesai.wav` | "Subagen selesai" | SubagentStop | Subagent completion notification |

**Total size**: ~1.0 MB

---

## Script Configuration

The script uses these settings for all audio generation:

| Parameter | Value | Description |
| :--- | :--- | :--- |
| `language_code` | `id-ID` | Indonesian language |
| `voice_name` | `id-ID-Chirp3-HD-Leda` | Female voice (Leda) |
| `audio_encoding` | `LINEAR16` | Uncompressed 16-bit WAV |
| `sample_rate_hertz` | `48000` | 48kHz sample rate |
| `speaking_rate` | `1.0` | Normal speed |
| `pitch` | `0.0` | Default pitch |

> **Note:** To change the voice or language, edit the script and re-run it.

---

## Output Location

All generated files are saved to:

```
.claude/hooks/audio/
├── selesai_1.wav
├── selesai_2.wav
├── selesai_3.wav
├── selesai_4.wav
├── selesai_5.wav
├── perlu_input.wav
└── subagen_selesai.wav
```

These files are used by 3 hooks:
- **Stop Hook** - Plays random selesai_*.wav on session end
- **Notification Hook** - Plays perlu_input.wav when user input needed
- **SubagentStop Hook** - Plays subagen_selesai.wav on subagent completion

---

## Troubleshooting

* **Credentials not found**: Verify `google-credentials.json` exists in `TTS generator/` folder, or set `GOOGLE_APPLICATION_CREDENTIALS` env var.
* **Google Cloud API error**: Ensure the service account has **Text-to-Speech API** permissions in Google Cloud Console.
* **Audio files not created**: Check `.claude/hooks/audio/` directory exists and is writable. Run the script again.
* **Connection timeout**: Verify Google Cloud API is accessible from your network.

---

## Regenerating Audio

To regenerate the audio files (e.g., after changing text or voice):

```bash
uv run "TTS generator/tts-audio-generation.py"
```

All 7 files will be overwritten with new audio.
