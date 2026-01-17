"""Main orchestrator with a simple command dispatcher.

- dispatch_command(text) supports exact matches and simple keyword fallback.
- Action functions are implemented in src/actions module.
- Speech recognition is implemented in src/speech module.
"""
import sys
from pathlib import Path
from typing import Callable, Dict, Optional
import os
import pyttsx3

# Add project root to path when running as script (not when imported as module)
if __name__ == "__main__":
    project_root = Path(__file__).parent.parent.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

# Import speech recognition
from src.speech import get_speech_text

# Import action handlers
from src.actions import (
    open_notepad,
    open_excel,
    open_vscode,
    open_browser,
    open_gmail,
    open_youtube,
    open_dashboard,
    get_time,
    create_folder,
    clean_downloads,
    play_music
)

# SAFE_MODE: must be False to allow destructive actions
SAFE_MODE = os.getenv("SAFE_MODE", "True").lower() == "true"

_engine = pyttsx3.init()

def speak_response(text: str):
    """
    Convert text to spoken audio using pyttsx3.
    """
    if not text:
        return
    print(f"[Assistant] {text}")
    _engine.say(text)
    _engine.runAndWait()


def confirm_action(action_description: str) -> bool:
    """
    Ask user for confirmation before executing a potentially destructive action.
    
    Args:
        action_description: Description of the action to confirm
        
    Returns:
        True if user confirms, False otherwise
    """
    if not SAFE_MODE:
        # In unsafe mode, still ask for confirmation
        response = input(f"Confirm action: {action_description}? (yes/no): ").strip().lower()
        return response in ["yes", "y"]
    else:
        # In safe mode, always require confirmation
        response = input(f"[SAFE MODE] Confirm action: {action_description}? (yes/no): ").strip().lower()
        return response in ["yes", "y"]

# ----- Dispatcher mapping -----
# Exact-phrase keys map to functions. Functions may accept args; dispatcher will call accordingly.
COMMAND_MAP: Dict[str, Callable[..., str]] = {
    "open notepad": open_notepad,
    "open excel": open_excel,
    "open vs code": open_vscode,
    "open browser": open_browser,
    "open gmail": open_gmail,
    "open youtube": open_youtube,
    "open dashboard": open_dashboard,
    "what is the time": get_time,
    "create folder": create_folder,
    "clean download": clean_downloads,
    "clean downloads": clean_downloads,
    "play music": play_music,
}

# ----- Simple keyword-fallback rules (order matters) -----
FALLBACK_RULES = [
    (["open", "notepad"], open_notepad),
    (["open", "excel"], open_excel),
    (["open", "vs", "code"], open_vscode),
    (["open", "browser"], open_browser),
    (["open", "gmail"], open_gmail),
    (["open", "youtube"], open_youtube),
    (["open", "dashboard"], open_dashboard),
    (["what", "time"], get_time),
    (["create", "folder"], create_folder),
    (["clean", "download"], clean_downloads),
    (["clean", "downloads"], clean_downloads),
    (["play", "music"], play_music),
]

def normalize_text(text: str) -> str:
    return (text or "").strip().lower()
EXIT_COMMANDS = {"exit", "quit"}

def is_exit_command(text: str) -> bool:
    """
    Determine if the recognized text should exit the assistant.
    """
    text_norm = normalize_text(text)
    if not text_norm:
        return False
    words = text_norm.split()
    return any(word in EXIT_COMMANDS for word in words)

def _extract_folder_name(text: str, command_key: str) -> Optional[str]:
    """
    Extract folder name from text like "create folder test folder".
    
    Args:
        text: Full recognized text
        command_key: The command key (e.g., "create folder")
        
    Returns:
        Extracted folder name or None
    """
    text_lower = text.lower()
    key_lower = command_key.lower()
    
    if key_lower in text_lower:
        # Find position after command
        idx = text_lower.find(key_lower)
        after_command = text[idx + len(key_lower):].strip()
        
        if after_command:
            return after_command
    return None


def dispatch_command(text: str) -> str:
    """
    Dispatch a text command to the appropriate action.
    - First tries exact matches.
    - Then tries substring match with argument extraction.
    - Finally falls back to simple keyword rules.
    Returns a string result for TTS / logging.
    """
    text_norm = normalize_text(text)
    if not text_norm:
        return "No input detected."

    # 1) exact match
    if text_norm in COMMAND_MAP:
        func = COMMAND_MAP[text_norm]
        # Check if this command needs arguments
        if text_norm == "create folder":
            folder_name = _extract_folder_name(text, "create folder")
            if folder_name:
                return func(folder_name)
        elif func == clean_downloads:
            # Require confirmation for destructive action (all aliases)
            if confirm_action("clean downloads folder"):
                return func()
            else:
                return "Action cancelled."
        return func()

    # 2) substring match (e.g., "please open notepad" -> "open notepad")
    for key, func in COMMAND_MAP.items():
        if key in text_norm:
            # Handle commands that may have arguments
            if key == "create folder":
                folder_name = _extract_folder_name(text, key)
                if folder_name:
                    return func(folder_name)
            elif key == "play music":
                # Extract song name if provided
                if "play music" in text_norm:
                    words = text_norm.split()
                    music_idx = words.index("music") if "music" in words else -1
                    if music_idx >= 0 and music_idx + 1 < len(words):
                        song = " ".join(words[music_idx + 1:])
                        return func(song)
            elif func == clean_downloads:
                # Require confirmation for destructive action (all aliases)
                if confirm_action("clean downloads folder"):
                    return func()
                else:
                    return "Action cancelled."
            return func()

    # 3) simple keyword rules
    words = text_norm.split()
    for keywords, func in FALLBACK_RULES:
        if all(k in words for k in keywords):
            # Handle create folder with arguments
            if func == create_folder and "create" in words and "folder" in words:
                folder_idx = words.index("folder") if "folder" in words else -1
                if folder_idx >= 0 and folder_idx + 1 < len(words):
                    folder_name = " ".join(words[folder_idx + 1:])
                    return func(folder_name)
            # Handle clean downloads with confirmation
            elif func == clean_downloads:
                if confirm_action("clean downloads folder"):
                    return func()
                else:
                    return "Action cancelled."
            return func()

    # 4) no match
    return f"Sorry, I don't understand: '{text}'."

def list_commands() -> None:
    print("Available commands:")
    for k in COMMAND_MAP.keys():
        print(" -", k)

def main():
    print("Voice Assistant starting...")
    while True:
        text = get_speech_text()
        if is_exit_command(text):
            speak_response("Goodbye.")
            print("Voice Assistant exiting.")
            break
        result = dispatch_command(text)
        speak_response(result)
    print("Voice Assistant finished.")


if __name__ == '__main__':
    main()
