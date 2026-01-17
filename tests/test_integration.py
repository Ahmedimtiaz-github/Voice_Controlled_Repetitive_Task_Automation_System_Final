"""Integration tests for the complete voice assistant system."""
import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path

from src.core.voice_assistant import dispatch_command, normalize_text
# Import recognize_from_file - will be mocked in tests
import src.speech


class TestIntegration(unittest.TestCase):
    """Integration tests for orchestrator with speech and actions."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_audio_dir = Path(__file__).parent.parent / "assets" / "sample_audio"
    
    def test_dispatch_command_open_notepad(self):
        """Test dispatching 'open notepad' command."""
        # Need to patch both the function and update COMMAND_MAP
        with patch('src.core.voice_assistant.open_notepad') as mock_open:
            mock_open.return_value = "Opening Notepad."
            # Also patch the COMMAND_MAP entry
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open notepad"]
            COMMAND_MAP["open notepad"] = mock_open
            try:
                result = dispatch_command("open notepad")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                # Restore original
                COMMAND_MAP["open notepad"] = original_func

    def test_dispatch_command_open_excel(self):
        """Test dispatching 'open excel' command."""
        with patch('src.core.voice_assistant.open_excel') as mock_open:
            mock_open.return_value = "Opening Microsoft Excel."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open excel"]
            COMMAND_MAP["open excel"] = mock_open
            try:
                result = dispatch_command("open excel")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open excel"] = original_func

    def test_dispatch_command_open_vscode(self):
        """Test dispatching 'open vs code' command."""
        with patch('src.core.voice_assistant.open_vscode') as mock_open:
            mock_open.return_value = "Opening VS Code."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open vs code"]
            COMMAND_MAP["open vs code"] = mock_open
            try:
                result = dispatch_command("open vs code")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open vs code"] = original_func

    def test_dispatch_command_open_browser(self):
        """Test dispatching 'open browser' command."""
        with patch('src.core.voice_assistant.open_browser') as mock_open:
            mock_open.return_value = "Opening Microsoft Edge."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open browser"]
            COMMAND_MAP["open browser"] = mock_open
            try:
                result = dispatch_command("open browser")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open browser"] = original_func

    def test_dispatch_command_open_gmail(self):
        """Test dispatching 'open gmail' command."""
        with patch('src.core.voice_assistant.open_gmail') as mock_open:
            mock_open.return_value = "Opening Gmail."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open gmail"]
            COMMAND_MAP["open gmail"] = mock_open
            try:
                result = dispatch_command("open gmail")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open gmail"] = original_func

    def test_dispatch_command_open_youtube(self):
        """Test dispatching 'open youtube' command."""
        with patch('src.core.voice_assistant.open_youtube') as mock_open:
            mock_open.return_value = "Opening YouTube."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open youtube"]
            COMMAND_MAP["open youtube"] = mock_open
            try:
                result = dispatch_command("open youtube")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open youtube"] = original_func

    def test_dispatch_command_open_dashboard(self):
        """Test dispatching 'open dashboard' command."""
        with patch('src.core.voice_assistant.open_dashboard') as mock_open:
            mock_open.return_value = "Opening dashboard."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open dashboard"]
            COMMAND_MAP["open dashboard"] = mock_open
            try:
                result = dispatch_command("open dashboard")
                self.assertIn("Opening", result)
                mock_open.assert_called_once()
            finally:
                COMMAND_MAP["open dashboard"] = original_func
    
    def test_dispatch_command_get_time(self):
        """Test dispatching time query command."""
        result = dispatch_command("what is the time")
        self.assertIn("time", result.lower())
        self.assertIsInstance(result, str)
    
    def test_dispatch_command_create_folder(self):
        """Test dispatching create folder command."""
        with patch('src.core.voice_assistant.create_folder') as mock_create:
            mock_create.return_value = "Created folder 'test'."
            # Update COMMAND_MAP to use mock
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["create folder"]
            COMMAND_MAP["create folder"] = mock_create
            try:
                result = dispatch_command("create folder test")
                self.assertIn("Created", result)
                mock_create.assert_called_once()
            finally:
                COMMAND_MAP["create folder"] = original_func
    
    def test_dispatch_command_create_folder_with_name(self):
        """Test create folder with extracted folder name."""
        with patch('src.core.voice_assistant.create_folder') as mock_create:
            mock_create.return_value = "Created folder 'test folder'."
            # Update COMMAND_MAP to use mock
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["create folder"]
            COMMAND_MAP["create folder"] = mock_create
            try:
                result = dispatch_command("create folder test folder")
                # Should extract "test folder" as the folder name
                self.assertIn("Created", result)
                mock_create.assert_called()
                # Check that it was called with the folder name
                if mock_create.called:
                    args = mock_create.call_args
                    if args and args[0]:  # If positional args exist
                        self.assertIn("test", args[0][0].lower())
            finally:
                COMMAND_MAP["create folder"] = original_func
    
    def test_dispatch_command_unknown(self):
        """Test handling of unknown commands."""
        result = dispatch_command("please do something else")
        self.assertIn("don't understand", result.lower() or "sorry" in result.lower())
    
    def test_normalize_text(self):
        """Test text normalization."""
        from src.core.voice_assistant import normalize_text
        self.assertEqual(normalize_text("  OPEN NOTEPAD  "), "open notepad")
        self.assertEqual(normalize_text(""), "")
        self.assertEqual(normalize_text("What Is The Time"), "what is the time")

    def test_is_exit_command(self):
        """Test exit/quit command detection."""
        from src.core.voice_assistant import is_exit_command
        self.assertTrue(is_exit_command("exit"))
        self.assertTrue(is_exit_command("quit"))
        self.assertTrue(is_exit_command("please quit now"))
        self.assertFalse(is_exit_command("open notepad"))
    
    @patch('src.speech.recognize_from_file')
    def test_speech_to_command_flow(self, mock_recognize):
        """Test the flow from speech recognition to command dispatch."""
        # Mock speech recognition
        mock_recognize.return_value = "open notepad"
        
        # Mock the action function
        with patch('src.core.voice_assistant.open_notepad') as mock_open:
            mock_open.return_value = "Opening Notepad."
            # Update COMMAND_MAP
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open notepad"]
            COMMAND_MAP["open notepad"] = mock_open
            try:
                # Simulate the flow - use the module's function which will be mocked
                recognized_text = src.speech.recognize_from_file("test.wav")
                result = dispatch_command(recognized_text)
                
                self.assertEqual(recognized_text, "open notepad")
                self.assertIn("Opening", result)
                mock_recognize.assert_called_once_with("test.wav")
            finally:
                COMMAND_MAP["open notepad"] = original_func
    
    def test_command_variations(self):
        """Test that command variations are recognized."""
        variations = [
            "please open notepad",
            "open notepad please",
            "can you open notepad",
        ]
        
        with patch('src.core.voice_assistant.open_notepad') as mock_open:
            mock_open.return_value = "Opening Notepad."
            # Update COMMAND_MAP to use mock
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["open notepad"]
            COMMAND_MAP["open notepad"] = mock_open
            try:
                for variation in variations:
                    result = dispatch_command(variation)
                    # Should recognize the command
                    self.assertIn("Opening", result)
            finally:
                COMMAND_MAP["open notepad"] = original_func
    
    @patch('src.core.voice_assistant.confirm_action')
    def test_clean_downloads_confirmation(self, mock_confirm):
        """Test that clean_downloads requires confirmation."""
        mock_confirm.return_value = True
        with patch('src.core.voice_assistant.clean_downloads') as mock_clean:
            mock_clean.return_value = "Cleaned Downloads."
            # Update COMMAND_MAP to use mock
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["clean downloads"]
            COMMAND_MAP["clean downloads"] = mock_clean
            try:
                result = dispatch_command("clean downloads")
                mock_confirm.assert_called_once()
                mock_clean.assert_called_once()
            finally:
                COMMAND_MAP["clean downloads"] = original_func

    @patch('src.core.voice_assistant.confirm_action')
    def test_clean_download_alias(self, mock_confirm):
        """Test that 'clean download' alias is recognized."""
        mock_confirm.return_value = True
        with patch('src.core.voice_assistant.clean_downloads') as mock_clean:
            mock_clean.return_value = "Cleaned Downloads."
            from src.core.voice_assistant import COMMAND_MAP
            original_func = COMMAND_MAP["clean download"]
            COMMAND_MAP["clean download"] = mock_clean
            try:
                result = dispatch_command("clean download")
                self.assertIn("Cleaned", result)
                mock_confirm.assert_called_once()
                mock_clean.assert_called_once()
            finally:
                COMMAND_MAP["clean download"] = original_func


if __name__ == '__main__':
    unittest.main()
