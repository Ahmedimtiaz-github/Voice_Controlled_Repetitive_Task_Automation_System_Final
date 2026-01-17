"""Action handlers for voice-controlled assistant.

Implements concrete actions for commands like opening apps, creating folders,
cleaning downloads, playing music, and providing system information.
All actions are designed to be safe and work in demo_output/ directory.
"""
import os
import subprocess
import shutil
import datetime
import sys
import webbrowser
from pathlib import Path
from typing import Optional

# Import SAFE_MODE from orchestrator (will be passed or checked)
# For now, we'll accept it as a parameter or check environment
SAFE_MODE = os.getenv("SAFE_MODE", "True").lower() == "true"

# Demo output directory - all file operations happen here
PROJECT_ROOT = Path(__file__).parent.parent.parent
DEMO_OUTPUT_DIR = PROJECT_ROOT / "demo_output"


def _ensure_demo_output():
    """Ensure demo_output directory exists."""
    DEMO_OUTPUT_DIR.mkdir(exist_ok=True)
    return DEMO_OUTPUT_DIR

def _windows_try_start(exe_paths: list[Path], exe_names: list[str]) -> bool:
    """Try launching a Windows app using absolute paths first, then exe names."""
    for path in exe_paths:
        if path and Path(path).exists():
            os.startfile(str(path))
            return True
    for name in exe_names:
        try:
            os.startfile(name)
            return True
        except OSError:
            continue
    return False


def open_notepad() -> str:
    """
    Open Notepad application.
    
    Windows: Uses os.startfile or subprocess
    Linux: Opens gedit or nano
    macOS: Opens TextEdit
    
    Returns:
        Success message string
    """
    try:
        if sys.platform == "win32":
            # Windows
            os.startfile("notepad.exe")
            return "Opening Notepad."
        elif sys.platform == "darwin":
            # macOS
            subprocess.Popen(["open", "-a", "TextEdit"])
            return "Opening TextEdit."
        else:
            # Linux - try gedit, then nano
            try:
                subprocess.Popen(["gedit"])
                return "Opening gedit."
            except FileNotFoundError:
                try:
                    subprocess.Popen(["nano"])
                    return "Opening nano."
                except FileNotFoundError:
                    return "Text editor not found. Please install gedit or nano."
    except Exception as e:
        return f"Error opening text editor: {e}"
def open_excel() -> str:
    """
    Open Microsoft Excel (or spreadsheet app on non-Windows systems).
    
    Returns:
        Success or error message string
    """
    try:
        if sys.platform == "win32":
            program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
            program_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
            excel_paths = [
                Path(program_files) / "Microsoft Office" / "root" / "Office16" / "EXCEL.EXE",
                Path(program_files_x86) / "Microsoft Office" / "root" / "Office16" / "EXCEL.EXE",
                Path(program_files) / "Microsoft Office" / "Office16" / "EXCEL.EXE",
                Path(program_files_x86) / "Microsoft Office" / "Office16" / "EXCEL.EXE",
                Path(program_files) / "Microsoft Office" / "Office15" / "EXCEL.EXE",
                Path(program_files_x86) / "Microsoft Office" / "Office15" / "EXCEL.EXE",
            ]
            if _windows_try_start(excel_paths, ["excel.exe", "EXCEL.EXE"]):
                return "Opening Microsoft Excel."
            return "Microsoft Excel not found. Please install it or add it to PATH."
        elif sys.platform == "darwin":
            subprocess.Popen(["open", "-a", "Microsoft Excel"])
            return "Opening Microsoft Excel."
        else:
            # Linux - try LibreOffice Calc as a compatible alternative
            subprocess.Popen(["libreoffice", "--calc"])
            return "Opening LibreOffice Calc."
    except FileNotFoundError:
        return "Spreadsheet app not found. Please install Microsoft Excel or LibreOffice."
    except Exception as e:
        return f"Error opening Excel: {e}"

def open_vscode() -> str:
    """
    Open Visual Studio Code.
    
    Returns:
        Success or error message string
    """
    try:
        if sys.platform == "win32":
            program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
            program_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
            local_appdata = os.environ.get("LocalAppData", "")
            vscode_paths = [
                Path(local_appdata) / "Programs" / "Microsoft VS Code" / "Code.exe",
                Path(program_files) / "Microsoft VS Code" / "Code.exe",
                Path(program_files_x86) / "Microsoft VS Code" / "Code.exe",
            ]
            if _windows_try_start(vscode_paths, ["Code.exe", "code.exe", "code"]):
                return "Opening VS Code."
            return "VS Code not found. Please install it or add it to PATH."
        elif sys.platform == "darwin":
            subprocess.Popen(["open", "-a", "Visual Studio Code"])
            return "Opening VS Code."
        else:
            try:
                subprocess.Popen(["code"])
                return "Opening VS Code."
            except FileNotFoundError:
                subprocess.Popen(["codium"])
                return "Opening VS Code."
    except FileNotFoundError:
        return "VS Code not found. Please install it or add it to PATH."
    except Exception as e:
        return f"Error opening VS Code: {e}"

def open_browser() -> str:
    """
    Open a browser (tries Edge first, then Chrome).
    
    Returns:
        Success or error message string
    """
    try:
        if sys.platform == "win32":
            program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
            program_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
            local_appdata = os.environ.get("LocalAppData", "")
            edge_paths = [
                Path(program_files) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
                Path(program_files_x86) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
                Path(local_appdata) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
            ]
            chrome_paths = [
                Path(program_files) / "Google" / "Chrome" / "Application" / "chrome.exe",
                Path(program_files_x86) / "Google" / "Chrome" / "Application" / "chrome.exe",
                Path(local_appdata) / "Google" / "Chrome" / "Application" / "chrome.exe",
            ]
            if _windows_try_start(edge_paths, ["msedge.exe"]):
                return "Opening Microsoft Edge."
            if _windows_try_start(chrome_paths, ["chrome.exe"]):
                return "Opening Google Chrome."
            return "No supported browser found (Edge or Chrome)."
        elif sys.platform == "darwin":
            try:
                subprocess.Popen(["open", "-a", "Microsoft Edge"])
                return "Opening Microsoft Edge."
            except Exception:
                subprocess.Popen(["open", "-a", "Google Chrome"])
                return "Opening Google Chrome."
        else:
            try:
                subprocess.Popen(["microsoft-edge"])
                return "Opening Microsoft Edge."
            except FileNotFoundError:
                subprocess.Popen(["google-chrome"])
                return "Opening Google Chrome."
    except FileNotFoundError:
        return "No supported browser found (Edge or Chrome)."
    except Exception as e:
        return f"Error opening browser: {e}"

def _open_url(url: str, label: str) -> str:
    """Open a URL in the default browser."""
    try:
        webbrowser.open_new_tab(url)
        return f"Opening {label}."
    except Exception as e:
        return f"Error opening {label}: {e}"

def open_gmail() -> str:
    """Open Gmail in the default browser."""
    return _open_url("https://mail.google.com/", "Gmail")

def open_youtube() -> str:
    """Open YouTube in the default browser."""
    return _open_url("https://www.youtube.com/", "YouTube")

def open_dashboard() -> str:
    """Open company dashboard website in the default browser."""
    return _open_url("https://www.codecelix.com/", "dashboard")


def get_time() -> str:
    """
    Get current system time and date.
    
    Returns:
        Formatted time string
    """
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M:%S")
    date_str = now.strftime("%B %d, %Y")
    return f"The current time is {time_str} on {date_str}."


def create_folder(folder_name: Optional[str] = None) -> str:
    """
    Create a folder in the demo_output directory.
    
    Args:
        folder_name: Name of folder to create (default: "NewFolder")
        
    Returns:
        Success message with created path
    """
    if not folder_name:
        folder_name = "NewFolder"
    
    # Sanitize folder name (remove invalid characters)
    folder_name = "".join(c for c in folder_name if c.isalnum() or c in (' ', '-', '_')).strip()
    if not folder_name:
        folder_name = "NewFolder"
    
    try:
        demo_dir = _ensure_demo_output()
        folder_path = demo_dir / folder_name
        
        if folder_path.exists():
            return f"Folder '{folder_name}' already exists at {folder_path}."
        
        folder_path.mkdir(parents=True, exist_ok=True)
        return f"Created folder '{folder_name}' at {folder_path}."
    except Exception as e:
        return f"Error creating folder: {e}"


def clean_downloads() -> str:
    """
    Clean Downloads folder (dry-run by default in SAFE_MODE).
    
    In SAFE_MODE: Returns a report of what would be moved.
    When SAFE_MODE is False and confirmed: Moves files to demo_output/Downloads_sorted/
    
    Returns:
        Report string describing actions taken or would be taken
    """
    try:
        # Get Downloads folder path
        if sys.platform == "win32":
            downloads_path = Path(os.path.expanduser("~")) / "Downloads"
        elif sys.platform == "darwin":
            downloads_path = Path.home() / "Downloads"
        else:
            downloads_path = Path.home() / "Downloads"
        
        if not downloads_path.exists():
            return f"Downloads folder not found at {downloads_path}."
        
        # List files in Downloads (limit to first 10 for demo)
        files = list(downloads_path.iterdir())
        files = [f for f in files if f.is_file()][:10]  # Limit to 10 files
        
        if not files:
            return "Downloads folder is empty or contains only directories."
        
        if SAFE_MODE:
            # Dry-run mode: just report what would be done
            file_list = "\n  - ".join([f.name for f in files[:5]])
            return f"DRY-RUN: Would move {len(files)} files from Downloads to demo_output/Downloads_sorted/.\n" \
                   f"Sample files:\n  - {file_list}\n" \
                   f"(Set SAFE_MODE=False and confirm to actually move files)"
        else:
            # Actually move files (only if confirmed by orchestrator)
            demo_dir = _ensure_demo_output()
            sorted_dir = demo_dir / "Downloads_sorted"
            sorted_dir.mkdir(exist_ok=True)
            
            # Create subdirectories by extension
            moved_count = 0
            for file_path in files:
                ext = file_path.suffix.lower() or "no_extension"
                ext_dir = sorted_dir / ext.lstrip(".")
                ext_dir.mkdir(exist_ok=True)
                
                dest = ext_dir / file_path.name
                if not dest.exists():
                    shutil.move(str(file_path), str(dest))
                    moved_count += 1
            
            return f"Moved {moved_count} files from Downloads to {sorted_dir}."
            
    except Exception as e:
        return f"Error cleaning Downloads: {e}"


def play_music(song: Optional[str] = None) -> str:
    """
    Play music file or open music player.
    
    Args:
        song: Optional song name or path
        
    Returns:
        Status message
    """
    try:
        # Check if song file exists in assets/music/
        music_dir = PROJECT_ROOT / "assets" / "music"
        
        if song:
            # Try to find the song file
            song_path = music_dir / song
            if not song_path.exists():
                # Try with common extensions
                for ext in [".mp3", ".wav", ".m4a"]:
                    song_path = music_dir / f"{song}{ext}"
                    if song_path.exists():
                        break
                else:
                    return f"Song '{song}' not found in {music_dir}."
            
            # Play the file
            if sys.platform == "win32":
                os.startfile(str(song_path))
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(song_path)])
            else:
                subprocess.Popen(["xdg-open", str(song_path)])
            
            return f"Playing {song_path.name}."
        else:
            # Open music directory or default player
            if music_dir.exists() and list(music_dir.iterdir()):
                if sys.platform == "win32":
                    os.startfile(str(music_dir))
                elif sys.platform == "darwin":
                    subprocess.Popen(["open", str(music_dir)])
                else:
                    subprocess.Popen(["xdg-open", str(music_dir)])
                return f"Opened music directory: {music_dir}."
            else:
                return "No music files found. Place music files in assets/music/ directory."
                
    except Exception as e:
        return f"Error playing music: {e}"
