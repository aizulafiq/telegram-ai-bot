import pytest
from unittest.mock import patch, MagicMock
import main


def test_check_server_online_success():
    """Test check_server_online returns True for successful ping"""
    with patch("main.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=0)
        assert main.check_server_online("192.168.50.14") is True


def test_check_server_online_failure():
    """Test check_server_online returns False for failed ping"""
    with patch("main.subprocess.run") as mock_run:
        mock_run.return_value = MagicMock(returncode=1)
        assert main.check_server_online("192.168.50.14") is False


def test_check_server_online_exception():
    """Test check_server_online returns False on exception"""
    with patch("main.subprocess.run") as mock_run:
        mock_run.side_effect = Exception("Ping failed")
        assert main.check_server_online("192.168.50.14") is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])