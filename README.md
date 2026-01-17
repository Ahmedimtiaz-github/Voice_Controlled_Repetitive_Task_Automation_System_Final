# Voice Controlled Repetitive Task Automation System

## Project Overview
A  voice-controlled assistant that automates repetitive desktop tasks (open apps, manage folders, play media, report time/date). Everything runs locally using Python libraries such as `speech_recognition` and `pyttsx3`.

## Python Version
- Python **3.10+**

## Folder Structure
```
project-root/
├── src/
│   ├── core/          # orchestrator + main (voice_assistant.py)
│   ├── speech/        # speech capture & recognition 
│   ├── actions/       # action handlers 
│   └── ui/            # optional UI 
├── assets/
│   ├── sample_audio/  # sample audio files for testing
│   └── music/         # music files (optional)
├── scripts/           # helper scripts (run demo, simulate commands)
├── config/
│   └── example.env    # environment variables
├── tests/             # unit and integration tests
├── demo_output/        # safe directory for demo file operations
├── requirements.txt
└── README.md
```

## Installation

### 1. Create & Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** On some systems, you may need to install `pyaudio` separately:
- Windows: Usually works with pip
- Linux: May require `sudo apt-get install portaudio19-dev python3-pyaudio`
- macOS: May require `brew install portaudio`

## How to Run

### Running Demo from Microphone

**Windows (PowerShell):**
```powershell
python src\core\voice_assistant.py
```

**Linux/macOS:**
```bash
python src/core/voice_assistant.py
```

The assistant will:
1. Listen for your voice command
2. Recognize the command
3. Execute the action
4. Provide verbal feedback

### Running Demo from Sample Audio Files

If you don't have a microphone or want to test with pre-recorded audio:

```bash
python scripts/run_demo_from_files.py
```

This script processes each sample audio file in `assets/sample_audio/` and shows the assistant's responses.

### Toggling SAFE_MODE

By default, the system runs in SAFE_MODE to prevent accidental changes.

**To disable SAFE_MODE (Windows PowerShell):**
```powershell
$env:SAFE_MODE="False"
python src\core\voice_assistant.py
```

**To disable SAFE_MODE (Linux/macOS):**
```bash
SAFE_MODE=False python src/core/voice_assistant.py
```

## Available Commands

The assistant recognizes the following voice commands:

1. **"Open Notepad"** - Opens Notepad (Windows) 
2. **"Open Excel"** - Opens Microsoft Excel 
3. **"Open VS Code"** - Opens Visual Studio Code
4. **"Open browser"** - Opens Microsoft Edge (preferred) or Google Chrome
5. **"Open Gmail"** - Opens Gmail in the default browser
6. **"Open YouTube"** - Opens YouTube in the default browser
7. **"Open dashboard"** - Opens the company website in the default browser
8. **"What is the time"** - Speaks the current time and date
9. **"Create folder [name]"** - Creates a folder in `demo_output/` directory
   - Example: "Create folder test folder"
10. **"Clean downloads"** - Organizes Downloads folder 
   - Requires confirmation
   - In SAFE_MODE: Shows what would be moved
   - Moves files to `demo_output/Downloads_sorted/` when confirmed
11. **"Play music [song]"** - Plays music from `assets/music/` directory
12. **"Exit" / "Quit"** - Stops the assistant loop

## Testing

### Run All Tests
```bash
pytest tests/ -v
```

Or using unittest:
```bash
python -m pytest tests/
```

### Test Individual Modules

**Test Speech Recognition:**
```bash
python -m src.speech
```

**Test with Audio File:**
```bash
python -c "from src.speech import recognize_from_file; print(recognize_from_file('assets/sample_audio/open_notepad.wav'))"
```

**Test Actions:**
```bash
python -c "from src.actions import create_folder; print(create_folder('cursor_test'))"
```

**Test Integration:**
```bash
python -m pytest tests/test_integration.py -v
```

## Configuration

Edit `config/example.env` (or create `.env`) to configure:

- `SAFE_MODE`: Set to `False` to allow destructive actions (default: `True`)
- `VOICE_DEVICE_INDEX`: Specify microphone device index (optional)
- `DEMO_OUTPUT_DIR`: Directory for demo file operations (default: `demo_output`)

## Module Documentation

- **Speech Module**: See `src/speech/README.md`
- **Actions Module**: See `src/actions/README.md`

## How to Add New Voice Commands

1. **Create an action** in `src/actions/__init__.py`  
   - Write a function that performs the task and returns a short status string.

2. **Register the command** in `src/core/voice_assistant.py`  
   - Add a new entry to `COMMAND_MAP` with the exact phrase.  
   - (Optional) Add a keyword rule in `FALLBACK_RULES` for fuzzy matching.

3. **Update docs/tests**  
   - Add the command to the “Available Commands” section in `README.md`.  
   - Add or update tests in `tests/test_actions.py` and/or `tests/test_integration.py`.

## Demo Scenarios

See `scripts/demo_scenarios.txt` for the list of demo scenarios.

### Recording Demo Video

1.Run `python scripts/run_demo_from_files.py` to process all scenarios
2. Or run `python src/core/voice_assistant.py` for live microphone demo

## Safety Features

- **SAFE_MODE**: Enabled by default, prevents accidental file operations
- **Demo Output Directory**: All file operations happen in `demo_output/` directory
- **Confirmation Prompts**: Destructive actions require explicit confirmation


## Known Limitations

- **Internet Dependency**: Google Speech Recognition requires internet connection
- **Offline Fallback**: PocketSphinx accuracy is lower than Google
- **Microphone Access**: Requires proper microphone permissions
- **Noise Sensitivity**: Recognition accuracy decreases in noisy environments
- **Language**: Currently optimized for English commands

## Troubleshooting

### Recognition Errors
- Ensure internet connection for Google recognition
- Install PocketSphinx for offline recognition: `pip install pocketsphinx`
- Check audio file format (16-bit PCM WAV recommended)### Import Errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again
- Check Python version: `python --version` (should be 3.10+)
