"""Speech recognition module for voice-controlled assistant.

Provides functions to recognize speech from microphone or audio files.
Uses speech_recognition library with fallback to offline recognition.
"""
import speech_recognition as sr
import os
from typing import Optional

# Initialize recognizer once
_recognizer = sr.Recognizer()


def recognize_from_mic(timeout: Optional[float] = None) -> str:
    """
    Listen to the default microphone and return recognized text.
    
    Args:
        timeout: Maximum seconds to wait for speech (None = no timeout)
        
    Returns:
        Recognized text string, or "" on silence/error, or error message string
    """
    try:
        with sr.Microphone() as source:
            # Adjust for ambient noise
            print("[Speech] Adjusting for ambient noise...")
            _recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            print("[Speech] Listening... (speak now)")
            # Listen with timeout and phrase time limit
            phrase_time_limit = timeout if timeout else 5.0
            audio = _recognizer.listen(
                source, 
                timeout=timeout if timeout else 10.0,
                phrase_time_limit=phrase_time_limit
            )
            
        # Try Google recognition first (requires internet)
        try:
            print("[Speech] Recognizing with Google...")
            text = _recognizer.recognize_google(audio)
            print(f"[Speech] Recognized: {text}")
            return text.lower()
        except sr.RequestError:
            # No internet or API error, try offline
            print("[Speech] Google recognition failed, trying offline...")
            try:
                text = _recognizer.recognize_sphinx(audio)
                print(f"[Speech] Recognized (offline): {text}")
                return text.lower()
            except sr.UnknownValueError:
                return ""
            except Exception as e:
                print(f"[Speech] Offline recognition error: {e}")
                return "[ERROR: offline ASR not available]"
        except sr.UnknownValueError:
            # Could not understand audio
            print("[Speech] Could not understand audio")
            return ""
        except sr.WaitTimeoutError:
            print("[Speech] Timeout waiting for speech")
            return ""
            
    except Exception as e:
        print(f"[Speech] Error accessing microphone: {e}")
        return "[ERROR: microphone not available]"


def recognize_from_file(path: str) -> str:
    """
    Recognize speech from a WAV audio file.
    
    Args:
        path: Path to WAV audio file (16-bit PCM recommended)
        
    Returns:
        Recognized text string, or "" on error, or error message string
    """
    if not os.path.exists(path):
        print(f"[Speech] File not found: {path}")
        return f"[ERROR: file not found: {path}]"
    
    try:
        with sr.AudioFile(path) as source:
            print(f"[Speech] Reading audio from {path}...")
            audio = _recognizer.record(source)
            
        # Try Google recognition first
        try:
            print("[Speech] Recognizing with Google...")
            text = _recognizer.recognize_google(audio)
            print(f"[Speech] Recognized: {text}")
            return text.lower()
        except sr.RequestError:
            # No internet, try offline
            print("[Speech] Google recognition failed, trying offline...")
            try:
                text = _recognizer.recognize_sphinx(audio)
                print(f"[Speech] Recognized (offline): {text}")
                return text.lower()
            except sr.UnknownValueError:
                print("[Speech] Could not understand audio in file")
                return ""
            except Exception as e:
                print(f"[Speech] Offline recognition error: {e}")
                return "[ERROR: offline ASR not available]"
        except sr.UnknownValueError:
            print("[Speech] Could not understand audio in file")
            return ""
            
    except Exception as e:
        print(f"[Speech] Error reading audio file: {e}")
        return f"[ERROR: {e}]"


def get_speech_text() -> str:
    """
    Main entry point for speech recognition from microphone.
    Called by the orchestrator (src/core/voice_assistant.py).
    
    Returns:
        Recognized text string, or "" on silence/error
    """
    result = recognize_from_mic(timeout=10.0)
    
    # Return empty string for errors (orchestrator will handle "No input detected")
    if result.startswith("[ERROR"):
        print(f"[Speech] Recognition error: {result}")
        return ""
    
    return result


def list_audio_devices() -> list[str]:
    """
    List available audio input devices.
    Useful for setting VOICE_DEVICE_INDEX in config.
    
    Returns:
        List of device names/indices
    """
    devices = []
    try:
        import pyaudio
        p = pyaudio.PyAudio()
        device_count = p.get_device_count()
        
        for i in range(device_count):
            info = p.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                devices.append(f"Index {i}: {info['name']}")
        
        p.terminate()
    except Exception as e:
        print(f"[Speech] Error listing devices: {e}")
        devices.append("[ERROR: Could not list audio devices]")
    
    return devices


if __name__ == "__main__":
    # CLI runner for testing
    import sys
    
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
