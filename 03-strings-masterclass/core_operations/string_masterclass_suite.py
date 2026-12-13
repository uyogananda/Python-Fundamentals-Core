text = """Python is powerful.
Python is easy to learn.
I love Python 123!"""


# --------------------------------
# 1. Word count
# --------------------------------

words = text.split()

print("1. Word count:", len(words))


# --------------------------------
# 2. Character count
# --------------------------------

print("2. Character count:", len(text))


# --------------------------------
# 3. Character frequency
# --------------------------------

char_frequency = {}

for ch in text:
    char_frequency[ch] = char_frequency.get(ch, 0) + 1

print("\n3. Character frequency:")

for ch, count in char_frequency.items():
    print(repr(ch), ":", count)


# --------------------------------
# 4. Word frequency
# --------------------------------

word_frequency = {}

for word in words:

    word = word.strip(".,!?;:")

    word = word.lower()

    word_frequency[word] = word_frequency.get(word, 0) + 1

print("\n4. Word frequency:")

for word, count in word_frequency.items():
    print(word, ":", count)


# --------------------------------
# 5. Most frequent word
# --------------------------------

most_frequent_word = max(
    word_frequency,
    key=word_frequency.get
)

print("\n5. Most frequent word:", most_frequent_word)


# --------------------------------
# 6. Most frequent character
# --------------------------------

# Ignore spaces and newlines
filtered_chars = {}

for ch in text.lower():

    if not ch.isspace():

        filtered_chars[ch] = filtered_chars.get(ch, 0) + 1

most_frequent_char = max(
    filtered_chars,
    key=filtered_chars.get
)

print("6. Most frequent character:", repr(most_frequent_char))


# --------------------------------
# 7. Longest word
# --------------------------------

clean_words = []

for word in words:

    word = word.strip(".,!?;:")

    if word:
        clean_words.append(word)

longest_word = max(clean_words, key=len)

print("7. Longest word:", longest_word)


# --------------------------------
# 8. Shortest word
# --------------------------------

shortest_word = min(clean_words, key=len)

print("8. Shortest word:", shortest_word)


# --------------------------------
# 9. Palindrome words
# --------------------------------

palindromes = []

for word in clean_words:

    lower_word = word.lower()

    if len(lower_word) > 1:
        if lower_word == lower_word[::-1]:
            palindromes.append(word)

print("9. Palindrome words:", palindromes)


# --------------------------------
# 10. Duplicate words
# --------------------------------

duplicates = []

for word, count in word_frequency.items():

    if count > 1:
        duplicates.append(word)

print("10. Duplicate words:", duplicates)


# --------------------------------
# 11. Numbers
# --------------------------------

numbers = []
current = ""

for ch in text:

    if ch.isdigit():
        current += ch

    else:

        if current:
            numbers.append(current)
            current = ""

if current:
    numbers.append(current)

print("11. Numbers:", numbers)


# --------------------------------
# 12. Special characters
# --------------------------------

special_characters = []

for ch in text:

    if not ch.isalnum() and not ch.isspace():
        special_characters.append(ch)

print("12. Special characters:", special_characters)


# --------------------------------
# 13. Uppercase count
# --------------------------------

uppercase_count = 0

for ch in text:

    if ch.isupper():
        uppercase_count += 1

print("13. Uppercase count:", uppercase_count)


# --------------------------------
# 14. Lowercase count
# --------------------------------

lowercase_count = 0

for ch in text:

    if ch.islower():
        lowercase_count += 1

print("14. Lowercase count:", lowercase_count)


# --------------------------------
# 15. Unicode values
# --------------------------------

print("\n15. Unicode values:")

for ch in text:

    if not ch.isspace():
        print(repr(ch), "->", ord(ch))


# --------------------------------
# 16. UTF-8 byte size
# --------------------------------

utf8_data = text.encode("utf-8")

print("\n16. UTF-8 byte size:", len(utf8_data), "bytes")


#Cheat Sheets


# Unicode
ord("A")
chr(65)

# Encoding
"Hello".encode("utf-8")

# Decoding
b"Hello".decode("utf-8")

# UTF-8 size
len("😀".encode("utf-8"))

# Character checks
ch.isalpha()
ch.isdigit()
ch.isalnum()
ch.isspace()
ch.isupper()
ch.islower()

# String operations
text.split()
text.strip()
text.lower()
text.upper()
text.replace()
text.find()
text.count()

# Slicing
text[::-1]

# Frequency
frequency={}
frequency[ch] = frequency.get(ch, 0) + 1

# Maximum/minimum
max(words, key=len)
min(words, key=len)