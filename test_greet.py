from greet import greet


def test_greet_alice():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_empty_name():
    assert greet("") == "Hello, World!"


def test_greet_name_with_spaces_and_punctuation():
    assert greet("Bob Chen!") == "Hello, Bob Chen!!"
