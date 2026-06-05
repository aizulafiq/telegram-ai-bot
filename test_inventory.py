import pytest
import os
import json
from tools.inventory import get_server


def test_get_server_existing():
    """Test getting an existing server by name"""
    # Test case-insensitive lookup
    result = get_server("DESKTOP-IK0FFLL")
    assert result is not None
    assert result["name"] == "DESKTOP-IK0FFLL"
    assert result["ip"] == "192.168.50.14"
    assert result["role"] == "House PC"


def test_get_server_case_insensitive():
    """Test that server lookup is case insensitive"""
    result = get_server("desktop-ik0ffll")
    assert result is not None
    assert result["name"] == "DESKTOP-IK0FFLL"


def test_get_server_not_found():
    """Test getting a non-existent server"""
    result = get_server("nonexistent-server")
    assert result is None


def test_get_server_aqara():
    """Test getting the Aqara server"""
    result = get_server("Aqara")
    assert result is not None
    assert result["name"] == "Aqara"
    assert result["ip"] == "192.168.50.200"
    assert result["role"] == "Home Hub"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])