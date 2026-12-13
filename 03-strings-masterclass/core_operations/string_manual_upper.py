def my_upper(text):

    result = ""

    for ch in text:
        if "a" <= ch <= "z":
            result += chr(ord(ch) - 32)
        else:
            result += ch

    return result


print(my_upper("Hello World"))

def my_lower(text):

    result = ""

    for ch in text:
        if "A" <= ch <= "Z":
            result += chr(ord(ch) + 32)
        else:
            result += ch

    return result


print(my_lower("Hello WORLD"))

def my_count(text, target):

    count = 0

    for ch in text:
        if ch == target:
            count += 1

    return count


print(my_count("banana", "a"))

def my_find(text, target):

    for i in range(len(text) - len(target) + 1):

        if text[i:i + len(target)] == target:
            return i

    return -1


print(my_find("Hello World", "World"))
print(my_find("Hello", "Python"))

def my_replace(text, old, new):

    result = ""
    i = 0

    while i < len(text):

        if text[i:i + len(old)] == old:
            result += new
            i += len(old)
        else:
            result += text[i]
            i += 1

    return result


print(my_replace("I like Java", "Java", "Python"))



def split(text,seperator=" "):
    result=[]
    current=""

    for ch in text:
        if ch==seperator:
            result.append(current)
            current=""

        else:
            current+=ch

    if current:
        result.append(current)

    return result

print(split("I Love Python"))


def split(text,seperator=" "):
    
    current=""

    for i,word in enumerate(text):
         current+=word
         if i!=len(text)-1:
            current+=seperator

    return current

print(split(text=["I", "Love", "Python"]))


def stringstrip(strip):

    start=0
    end=len(strip)-1

    while start<=len(strip) and strip[start].isspace():
        start+=1

    while end>=len(strip) and strip[end].isspace():
            end+=1
    return strip[start:end+1]

print(stringstrip("      Yoga nanda     "))