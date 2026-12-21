import re 

def clean_text(text):
    return re.sub(r'[^\w\s]', '', text.lower())

def word_count(text):
    return len(text.split())

def char_count(text):
    return len(text)

def average_word_length(text):
    words = text.split()

    if not words:
        return 0

    return sum(len(w) for w in words) / len(words)