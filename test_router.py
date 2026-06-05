import pytest
from agent.router import route


def test_route_check_server():
    """Test that 'check server' routes to inventory"""
    assert route("check server") == "inventory"
    assert route("Check Server") == "inventory"
    assert route("CHECK SERVER") == "inventory"
    assert route("  check server  ") == "inventory"


def test_route_default_to_gpt():
    """Test that other messages route to gpt"""
    assert route("hello") == "gpt"
    assert route("what is the weather?") == "gpt"
    assert route("tell me a joke") == "gpt"


def test_route_case_insensitive():
    """Test that routing is case insensitive"""
    assert route("Check server status") == "inventory"
    assert route("I want to check server") == "inventory"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])