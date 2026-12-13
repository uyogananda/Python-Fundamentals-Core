text = """Hello Python!
Python is easy.
I love Python 123."""

# Characters
characters = len(text)

# Words
words = text.split()
word_count = len(words)

# Lines
lines = text.splitlines()
line_count = len(lines)

# Vowels and consonants
vowels = 0
consonants = 0

# Digits
digits = 0

# Spaces
spaces = 0

# Special characters
special = 0

# Character frequency
frequency = {}

for ch in text:

    if ch.isalpha():

        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

    frequency[ch] = frequency.get(ch, 0) + 1


# Most frequent character
most_frequent_character = max(
    frequency,
    key=frequency.get
)

# Longest word
longest_word = max(words, key=len)

# Shortest word
shortest_word = min(words, key=len)


print("Characters:", characters)
print("Words:", word_count)
print("Lines:", line_count)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)
print("Most frequent character:", repr(most_frequent_character))
print("Longest word:", longest_word)
print("Shortest word:", shortest_word)