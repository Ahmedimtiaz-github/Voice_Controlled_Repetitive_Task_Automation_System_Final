# Speech Recognition Module

This module provides speech recognition functionality for the voice-controlled assistant.

## Functions

### `get_speech_text() -> str`
Main entry point called by the orchestrator. Listens to the default microphone and returns recognized text.

### `recognize_from_mic(timeout: Optional[float] = None) -> str`
Listens to the default microphone with optional timeout. Returns recognized text or empty string on error.

### `recognize_from_file(path: str) -> str`
Recognizes speech from a WAV audio file. Supports 16-bit PCM WAV files.

### `list_audio_devices() -> list[str]`
Lists available audio input devices. Useful for configuring `VOICE_DEVICE_INDEX` in config.

## Recognition Backend

The module uses a fallback strategy:
1. **Google Speech Recognition** (requires internet) - Primary method
2. **PocketSphinx** (offline) - Fallback if Google is unavailable

### Installing PocketSphinx (Optional, for offline use)

```bash
pip install pocketsphinx
```

Note: PocketSphinx may require additional system dependencies on Linux.

## Testing

### Test with microphone:
```bash
python -m src.speech
```

### Test with audio file:
```bash
python -m src.speech assets/sample_audio/open_notepad.wav
```

### List audio devices:
```python
from src.speech import list_audio_devices
print(list_audio_devices())
```

## Sample Audio Files

Place WAV files (16-bit PCM) in `assets/sample_audio/`:
- `open_notepad.wav` - "open notepad"
- `time_query.wav` - "what is the time"
- `create_folder.wav` - "create folder test folder"
- `clean_downloads.wav` - "clean downloads"
- `unknown_command.wav` - "please do something else"

### Converting Audio Files

If you have audio in other formats, use ffmpeg:
```bash
ffmpeg -i input.mp3 -ar 16000 -ac 1 -sample_fmt s16 output.wav
```

## Known Limitations

- **Internet dependency**: Google recognition requires internet connection
- **Offline fallback**: PocketSphinx accuracy is lower than Google
- **Microphone access**: Requires proper microphone permissions on Windows
- **Noise sensitivity**: Recognition accuracy decreases in noisy environments
- **Language**: Currently optimized for English commands

## Error Handling

- Returns empty string `""` on silence or unrecognized audio
- Returns error message string starting with `[ERROR:` for critical failures
- Orchestrator handles empty strings by responding "No input detected"
