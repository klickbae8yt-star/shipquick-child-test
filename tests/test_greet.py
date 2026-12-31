from greet import greet


def test_greet_returns_greeting():
    assert greet("test") == "hello test"
