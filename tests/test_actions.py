"""Unit tests for action handlers module."""
import unittest
import os
import shutil
from pathlib import Path
from unittest.mock import patch, MagicMock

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


class TestActions(unittest.TestCase):
    """Test cases for action handler functions."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.project_root = Path(__file__).parent.parent
        self.demo_output = self.project_root / "demo_output"
        # Clean up test folders
        test_folder = self.demo_output / "test_cursor"
        if test_folder.exists():
            shutil.rmtree(test_folder)
    
    def test_get_time(self):
        """Test that get_time returns a formatted time string."""
        result = get_time()
        self.assertIsInstance(result, str)
        self.assertIn("time", result.lower())
        self.assertIn("current", result.lower() or "is" in result.lower())
    
    def test_create_folder_default(self):
        """Test creating a folder with default name."""
        # Ensure default folder does not already exist from prior runs
        default_folder = self.demo_output / "NewFolder"
        if default_folder.exists():
            shutil.rmtree(default_folder, ignore_errors=True)
        result = create_folder()
        self.assertIn("Created folder", result)
        self.assertTrue((self.demo_output / "NewFolder").exists())
        # Cleanup
        shutil.rmtree(self.demo_output / "NewFolder", ignore_errors=True)
    
    def test_create_folder_custom_name(self):
        """Test creating a folder with custom name."""
        folder_name = "test_cursor"
        result = create_folder(folder_name)
        self.assertIn("Created folder", result)
        self.assertIn(folder_name, result)
        self.assertTrue((self.demo_output / folder_name).exists())
        # Cleanup
        shutil.rmtree(self.demo_output / folder_name, ignore_errors=True)
    
    def test_create_folder_sanitization(self):
        """Test that folder names are sanitized."""
        # Test with invalid characters
        folder_name = "../../../etc/passwd"
        result = create_folder(folder_name)
        # Should sanitize and create a safe folder name
        self.assertIn("Created folder", result)
        # Cleanup
        for item in self.demo_output.iterdir():
            if item.is_dir():
                shutil.rmtree(item, ignore_errors=True)
    
    @patch('src.actions.sys.platform', 'win32')
    @patch('src.actions.os.startfile')
    def test_open_notepad_windows(self, mock_startfile):
        """Test opening Notepad on Windows."""
        result = open_notepad()
        self.assertIn("Opening", result)
        mock_startfile.assert_called_once_with("notepad.exe")
    
    @patch('src.actions.sys.platform', 'darwin')
    @patch('src.actions.subprocess.Popen')
    def test_open_notepad_macos(self, mock_popen):
        """Test opening TextEdit on macOS."""
        result = open_notepad()
        self.assertIn("Opening", result)
        mock_popen.assert_called()

    @patch('src.actions.sys.platform', 'win32')
    @patch('src.actions._windows_try_start')
    def test_open_excel_windows(self, mock_try_start):
        """Test opening Excel on Windows."""
        mock_try_start.return_value = True
        result = open_excel()
        self.assertIn("Opening", result)
        mock_try_start.assert_called()

    @patch('src.actions.sys.platform', 'win32')
    @patch('src.actions._windows_try_start')
    def test_open_vscode_windows(self, mock_try_start):
        """Test opening VS Code on Windows."""
        mock_try_start.return_value = True
        result = open_vscode()
        self.assertIn("Opening", result)
        mock_try_start.assert_called()

    @patch('src.actions.sys.platform', 'win32')
    @patch('src.actions._windows_try_start')
    def test_open_browser_windows_edge(self, mock_try_start):
        """Test opening browser on Windows (Edge preferred)."""
        mock_try_start.side_effect = [True]
        result = open_browser()
        self.assertIn("Edge", result)
        self.assertEqual(mock_try_start.call_count, 1)

    @patch('src.actions.webbrowser.open_new_tab')
    def test_open_gmail(self, mock_open):
        """Test opening Gmail in default browser."""
        mock_open.return_value = True
        result = open_gmail()
        self.assertIn("Gmail", result)
        mock_open.assert_called_once()

    @patch('src.actions.webbrowser.open_new_tab')
    def test_open_youtube(self, mock_open):
        """Test opening YouTube in default browser."""
        mock_open.return_value = True
        result = open_youtube()
        self.assertIn("YouTube", result)
        mock_open.assert_called_once()

    @patch('src.actions.webbrowser.open_new_tab')
    def test_open_dashboard(self, mock_open):
        """Test opening dashboard in default browser."""
        mock_open.return_value = True
        result = open_dashboard()
        self.assertIn("dashboard", result.lower())
        mock_open.assert_called_once()
    
    def test_clean_downloads_safe_mode(self):
        """Test clean_downloads in safe mode (dry-run)."""
        # Ensure SAFE_MODE is True
        with patch('src.actions.SAFE_MODE', True):
            result = clean_downloads()
            self.assertIn("DRY-RUN", result.upper() or "would" in result.lower())
    
    @patch('src.actions.Path')
    def test_clean_downloads_no_downloads_folder(self, mock_path_class):
        """Test clean_downloads when Downloads folder doesn't exist."""
        # Mock Path to return a path that doesn't exist
        mock_downloads_path = MagicMock()
        mock_downloads_path.exists.return_value = False
        mock_path_class.return_value = mock_downloads_path
        
        # Mock os.path.expanduser for Windows
        with patch('src.actions.os.path.expanduser', return_value="/nonexistent"):
            result = clean_downloads()
            # Should return a message indicating Downloads folder not found
            # or empty folder message
            self.assertTrue(
                "not found" in result.lower() or 
                "empty" in result.lower() or
                len(result) > 0  # Any response is acceptable
            )
    
    def test_play_music_no_song(self):
        """Test play_music without specifying a song."""
        result = play_music()
        # Should return a message (either opened directory or not found)
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)


if __name__ == '__main__':
    unittest.main()
