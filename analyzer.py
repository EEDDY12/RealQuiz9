import re

def count_words(text):
    """Counts the number of words in the given text."""
    words = text.split()
    return len(words)

def count_chars(text):
    """Counts the number of characters in the given text."""
    text = text.replace(" ", "")  # Remove spaces to count only characters
    return len(text)


def find_most_common_word(text):
    """Finds the most common word in the given text."""
    # Extract only words (letters + numbers)
    words = re.findall(r'\w+', text.lower())

    if not words:
        return ("", 0)

    word_count = {}

    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    # Find the word with max count
    most_common = max(word_count.items(), key=lambda x: x[1])
    return most_common



