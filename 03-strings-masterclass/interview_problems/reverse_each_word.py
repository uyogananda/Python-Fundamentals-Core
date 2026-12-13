s=input().split()
word=[]

for ch in s:
    word.append(ch[::-1])
print(" ".join(word))

s = "Python is powerful"

words = s.split()

result = " ".join(words[::-1])

print(result)