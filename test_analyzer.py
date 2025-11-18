import pytest
from analyzer import count_words, count_chars, find_most_common_word

def test_count_words():
    assert count_words("Hello world") == 2
    assert count_words("This is a test, a good one.") == 7
    assert count_words("") == 0

def test_count_chars():
    assert count_chars("Hello world") == 10
    assert count_chars("This is a test, a good one.") == 21
    assert count_chars("") == 0

def test_find_most_common_word():
    assert find_most_common_word("Hello world") == ("hello", 1)
    assert find_most_common_word("This is a test, a good one. This test is good.") == ("this", 2)
    assert find_most_common_word("") == ("", 0)