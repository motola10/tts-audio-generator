#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "google-cloud-texttospeech",
#     "setuptools",
# ]
# ///

"""
Generates Indonesian audio files used by Claude Code hooks.

Usage:
  uv run "TTS generator/test_google_tts.py"

Credentials are auto-detected from google-credentials.json in this folder,
or from the GOOGLE_APPLICATION_CREDENTIALS environment variable.

Output: .claude/hooks/audio/*.wav
"""

import os
import sys
from pathlib import Path

# Auto-detect credentials next to this script if env var not set
_SCRIPT_DIR = Path(__file__).parent
_DEFAULT_CREDS = _SCRIPT_DIR / "google-credentials.json"
if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS") and _DEFAULT_CREDS.exists():
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = str(_DEFAULT_CREDS)

try:
    from google.cloud import texttospeech
except ImportError:
    print("ERROR: google-cloud-texttospeech not installed.")
    print("Run: pip install google-cloud-texttospeech setuptools")
    sys.exit(1)

# --- modify this part to export audio to different folders and files ---

PROJECT_ROOT = _SCRIPT_DIR.parent
AUDIO_DIR = PROJECT_ROOT / ".claude" / "hooks" / "audio"

AUDIO_FILES = [
    # Completion sounds — stop hook picks one at random
    ("selesai_1.wav", "Tugas selesai!"),
    ("selesai_2.wav", "Pekerjaan selesai!"),
    ("selesai_3.wav", "Semua beres!"),
    ("selesai_4.wav", "Siap untuk tugas berikutnya!"),
    ("selesai_5.wav", "Kerja bagus!"),
    # Notification sound — agent needs input
    ("perlu_input.wav", "Agen kamu membutuhkan inputmu"),
    # Subagent completion sound
    ("subagen_selesai.wav", "Subagen selesai"),
]

# ---------------------------------------------------------------------

def generate(client, text: str, output_path: Path) -> None:
    response = client.synthesize_speech(
        input=texttospeech.SynthesisInput(text=text),
        voice=texttospeech.VoiceSelectionParams(
            language_code="id-ID",
            name="id-ID-Chirp3-HD-Leda",
        ),
        audio_config=texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.LINEAR16,
            sample_rate_hertz=48000,
            speaking_rate=1.0,
            pitch=0.0,
        ),
    )
    output_path.write_bytes(response.audio_content)
    print(f"  OK  {output_path.name}  ({len(response.audio_content)} bytes)  \"{text}\"")


def main() -> None:
    if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
        print("ERROR: No credentials found.")
        print(f"Place google-credentials.json in: {_SCRIPT_DIR}")
        print("Or set GOOGLE_APPLICATION_CREDENTIALS env var.")
        sys.exit(1)

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    client = texttospeech.TextToSpeechClient()

    print(f"Generating {len(AUDIO_FILES)} audio files → {AUDIO_DIR}\n")
    errors = 0
    for filename, text in AUDIO_FILES:
        try:
            generate(client, text, AUDIO_DIR / filename)
        except Exception as e:
            print(f"  FAIL {filename}: {e}")
            errors += 1

    print(f"\nDone. {len(AUDIO_FILES) - errors}/{len(AUDIO_FILES)} files generated.")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
