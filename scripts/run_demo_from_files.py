"""Demo script that processes sample audio files and shows assistant responses.

This script is useful when microphone is not available.
It processes each sample audio file and prints the assistant's response.
"""
import sys
from pathlib import Path

# Add project root to path BEFORE importing src modules
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Now import after path is set
from src.speech import recognize_from_file
from src.core.voice_assistant import dispatch_command, speak_response, confirm_action
from unittest.mock import patch


def run_demo_from_files():
    """Process each sample audio file and show assistant responses."""
    sample_audio_dir = project_root / "assets" / "sample_audio"

    # Map of audio files to expected commands
    demo_files = [
        ("open_notepad.wav", "open notepad"),
        ("time_query.wav", "what is the time"),
        ("create_folder.wav", "create folder test folder"),
        ("clean_downloads.wav", "clean downloads"),
        ("unknown_command.wav", "please do something else"),
    ]

    print("=" * 60)
    print("Voice Assistant Demo - Processing Sample Audio Files")
    print("=" * 60)
    print()

    for audio_file, expected_command in demo_files:
        audio_path = sample_audio_dir / audio_file

        print(f"[Demo] Processing: {audio_file}")
        print(f"[Demo] Expected command: '{expected_command}'")
        print("-" * 60)

        if not audio_path.exists():
            print(f"[WARNING] Audio file not found: {audio_path}")
            print(f"[Demo] Simulating recognition: '{expected_command}'")
            recognized_text = expected_command
        else:
            # Recognize speech from file
            recognized_text = recognize_from_file(str(audio_path))

            if not recognized_text or recognized_text.startswith("[ERROR"):
                print(f"[WARNING] Recognition failed or file is placeholder")
                print(f"[Demo] Using expected command: '{expected_command}'")
                recognized_text = expected_command
            else:
                print(f"[Speech] Recognized: '{recognized_text}'")

        # Dispatch command (auto-confirm for demo)
        print(f"[Assistant] Processing command...")
        # Auto-confirm clean downloads for demo
        with patch('src.core.voice_assistant.confirm_action', return_value=True):
            result = dispatch_command(recognized_text)

        # Show response (without TTS for scripted demo)
        print(f"[Assistant] {result}")
        print()

        # Optionally speak the response (comment out for silent demo)
        # speak_response(result)

        print("=" * 60)
        print()

    print("[Demo] All scenarios processed!")
    print()


if __name__ == "__main__":
    try:
        run_demo_from_files()
    except KeyboardInterrupt:
        print("\n[Demo] Interrupted by user.")
    except Exception as e:
        print(f"\n[ERROR] Demo failed: {e}")
        import traceback
        traceback.print_exc()
