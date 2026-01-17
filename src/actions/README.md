# Actions Module

This module implements concrete action handlers for voice commands.

## Functions

### `open_notepad() -> str`
Opens a text editor application:
- **Windows**: Opens Notepad
- **macOS**: Opens TextEdit
- **Linux**: Opens gedit (or nano as fallback)

### `get_time() -> str`
Returns current system time and date in a human-readable format.

### `create_folder(folder_name: Optional[str] = None) -> str`
Creates a folder in the `demo_output/` directory (safe location).
- Sanitizes folder names to prevent path traversal
- Default name: "NewFolder"
- Returns the created folder path

### `clean_downloads() -> str`
Cleans/organizes the Downloads folder:
- **SAFE_MODE=True (default)**: Dry-run mode, returns a report of what would be moved
- **SAFE_MODE=False + confirmation**: Actually moves files to `demo_output/Downloads_sorted/` organized by extension
- Only processes first 10 files for demo purposes
- Never deletes files, only moves them to organized subdirectories

### `play_music(song: Optional[str] = None) -> str`
Plays music files:
- If `song` is provided, looks for it in `assets/music/`
- If no song specified, opens the music directory
- Supports common formats: .mp3, .wav, .m4a

## Safety Features

### Demo Output Directory
All file operations (create folders, move files) happen in `demo_output/` directory at the project root. This prevents accidental changes to user's system.

### SAFE_MODE
- Default: `True`
- Set via environment variable: `SAFE_MODE=False`
- Destructive operations require explicit confirmation when SAFE_MODE is False

### Path Sanitization
Folder names are sanitized to prevent path traversal attacks.

## Cross-Platform Support

### Windows
- Uses `os.startfile()` for opening applications
- Downloads path: `%USERPROFILE%\Downloads`

### macOS
- Uses `subprocess.Popen(["open", ...])` for opening applications
- Downloads path: `~/Downloads`

### Linux
- Uses `subprocess.Popen()` with platform-specific commands
- Downloads path: `~/Downloads`
- Falls back gracefully if applications are not installed

## Testing

### Test individual actions:
```python
from src.actions import create_folder, get_time

# Test folder creation
result = create_folder("test_cursor")
print(result)

# Test time
print(get_time())
```

### Test with SAFE_MODE:
```bash
# Safe mode (default)
python -c "from src.actions import clean_downloads; print(clean_downloads())"

# Unsafe mode (requires confirmation)
SAFE_MODE=False python -c "from src.actions import clean_downloads; print(clean_downloads())"
```

## Known Limitations

- **Downloads cleaning**: Only processes first 10 files in demo mode
- **Music playback**: Requires system default media player
- **Cross-platform**: Some features may behave differently on different OS
- **Permissions**: May require appropriate file system permissions
