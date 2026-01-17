"""CLI entry point for speech module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from src.speech import recognize_from_file, recognize_from_mic, get_speech_text

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Test file recognition
        file_path = sys.argv[1]
        result = recognize_from_file(file_path)
        print(f"Result: {result}")
    else:
        # Test microphone recognition
        print("Testing microphone recognition...")
        print("Speak something...")
        result = get_speech_text()
        print(f"Recognized: {result}")
