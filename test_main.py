"""
Tests for main.py module.
This file contains unit tests for all functions in the main application.
"""

import sys
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest

from main import get_system_info, greet, main


class TestGreetFunction:
    """Test cases for the greet function."""

    def test_greet_default(self):
        """Test greet function with default parameter."""
        result = greet()
        assert result == "Hello, World!"

    def test_greet_custom_name(self):
        """Test greet function with custom name."""
        result = greet("Alice")
        assert result == "Hello, Alice!"

    def test_greet_empty_string(self):
        """Test greet function with empty string."""
        result = greet("")
        assert result == "Hello, !"

    def test_greet_special_characters(self):
        """Test greet function with special characters."""
        result = greet("Dr. O'Connor")
        assert result == "Hello, Dr. O'Connor!"


class TestGetSystemInfoFunction:
    """Test cases for the get_system_info function."""

    def test_get_system_info_returns_dict(self):
        """Test that get_system_info returns a dictionary."""
        result = get_system_info()
        assert isinstance(result, dict)

    def test_get_system_info_has_required_keys(self):
        """Test that get_system_info returns expected keys."""
        result = get_system_info()
        expected_keys = {"python_version", "current_time", "platform"}
        assert set(result.keys()) == expected_keys

    def test_get_system_info_python_version(self):
        """Test that python_version matches sys.version."""
        result = get_system_info()
        assert result["python_version"] == sys.version

    def test_get_system_info_platform(self):
        """Test that platform matches sys.platform."""
        result = get_system_info()
        assert result["platform"] == sys.platform

    def test_get_system_info_current_time_format(self):
        """Test that current_time is in ISO format."""
        result = get_system_info()
        time_str = result["current_time"]

        # This should not raise an exception if it's valid ISO format
        parsed_time = datetime.fromisoformat(time_str)
        assert isinstance(parsed_time, datetime)

    @patch("main.datetime")
    def test_get_system_info_mocked_datetime(self, mock_datetime):
        """Test get_system_info with mocked datetime."""
        mock_now = MagicMock()
        mock_now.isoformat.return_value = "2023-01-01T12:00:00"
        mock_datetime.now.return_value = mock_now

        result = get_system_info()
        assert result["current_time"] == "2023-01-01T12:00:00"


class TestMainFunction:
    """Test cases for the main function."""

    @patch("builtins.print")
    @patch("main.get_system_info")
    @patch("main.greet")
    def test_main_function_calls(self, mock_greet, mock_get_system_info, mock_print):
        """Test that main function calls expected functions."""
        mock_greet.return_value = "Hello, Developer!"
        mock_get_system_info.return_value = {
            "python_version": "3.11.0",
            "platform": "win32",
            "current_time": "2023-01-01T12:00:00",
        }

        main()

        # Verify functions were called
        mock_greet.assert_called_once_with("Developer")
        mock_get_system_info.assert_called_once()

        # Verify print was called (check some key outputs)
        print_calls = [call[0][0] for call in mock_print.call_args_list]
        assert any("🐍 Python Application Started" in call for call in print_calls)
        assert any("Hello, Developer!" in call for call in print_calls)
        assert any(
            "✅ Application completed successfully!" in call for call in print_calls
        )

    @patch("builtins.print")
    def test_main_function_output_structure(self, mock_print):
        """Test that main function produces expected output structure."""
        main()

        # Get all print calls
        print_calls = [call[0][0] for call in mock_print.call_args_list]

        # Check that key elements are printed
        assert any("🐍 Python Application Started" in call for call in print_calls)
        assert any("=" * 40 in call for call in print_calls)
        assert any("Hello, Developer!" in call for call in print_calls)
        assert any("Python Version:" in call for call in print_calls)
        assert any("Platform:" in call for call in print_calls)
        assert any("Current Time:" in call for call in print_calls)
        assert any(
            "✅ Application completed successfully!" in call for call in print_calls
        )


class TestIntegration:
    """Integration tests for the entire application."""

    def test_full_application_run(self):
        """Test that the full application runs without errors."""
        # This is an integration test - it actually runs main()
        try:
            main()
        except Exception as e:
            pytest.fail(f"main() raised an exception: {e}")

    def test_greet_and_system_info_integration(self):
        """Test that greet and get_system_info work together."""
        greeting = greet("Test User")
        system_info = get_system_info()

        assert "Hello, Test User!" == greeting
        assert isinstance(system_info, dict)
        assert len(system_info) == 3


# Fixtures for common test data
@pytest.fixture
def sample_system_info():
    """Fixture providing sample system info for testing."""
    return {
        "python_version": (
            "3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]"
        ),
        "platform": "win32",
        "current_time": "2023-01-01T12:00:00.000000",
    }


@pytest.fixture
def sample_names():
    """Fixture providing sample names for testing."""
    return ["Alice", "Bob", "Charlie", "Dr. Smith", "O'Connor", "José"]


class TestWithFixtures:
    """Tests using pytest fixtures."""

    def test_greet_with_sample_names(self, sample_names):
        """Test greet function with multiple sample names."""
        for name in sample_names:
            result = greet(name)
            assert result == f"Hello, {name}!"

    def test_system_info_structure_matches_sample(self, sample_system_info):
        """Test that actual system info has same structure as sample."""
        actual_info = get_system_info()

        # Should have same keys
        assert set(actual_info.keys()) == set(sample_system_info.keys())

        # Values should be strings
        for key, value in actual_info.items():
            assert isinstance(value, str), f"Value for {key} should be string"


if __name__ == "__main__":
    # Run tests if this file is executed directly
    pytest.main([__file__])
