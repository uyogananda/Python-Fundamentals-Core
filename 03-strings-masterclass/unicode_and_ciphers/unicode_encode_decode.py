
data = b"Hello"

result = data.decode("utf-8")

print(result)
# Hello

text = "Hello"

result = text.encode("utf-8")

print(result)
# b'Hello'


characters = ["A", "€", "😀"]

for char in characters:
    data = char.encode("utf-8")

    print(char)
    print(data)
    print("Bytes:", len(data))
    print()

characters = ["A", "B", "€", "₹", "😀", "𐍈"]

for char in characters:
    print(char, "->", len(char.encode("utf-8")), "bytes")

def encoding(text):
    try:
        return text.encode("utf-8")
    except UnicodeDecodeError:
        return None

text ="Hello 😊"
r=encoding(text)

if  r is not None:
    print("Encode succesfull")
else:
    print("Encodinf failed")


    