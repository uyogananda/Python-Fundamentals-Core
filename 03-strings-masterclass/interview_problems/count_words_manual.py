sentence = input("Enter sentence :")

inside_word=False
count =0

for ch in sentence:
    if ch!=" " and not inside_word:
        count+=1
        inside_word=True
    elif ch==" ":
        inside_word=False


print(count)
