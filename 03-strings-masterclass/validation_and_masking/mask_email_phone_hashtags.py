gmail = input()

username,domain=gmail.split("@")

mask_gmail=username[0] + "*" *(len(username)-2)+username[-1]

print(mask_gmail+"@"+domain)



number = input()

mask_phone="*" *(len(number)-4) + number[6:]
print(mask_phone)


sentence = input().split()

hashtags=[]

for word in sentence:
    if word.startswith("#"):
        hashtags.append(word)

print(hashtags)

sentence = input().split()

mentions=[]

for word in sentence:
    if word.startswith("@"):
        mentions.append(word)

print(mentions)

phone_no=input()
clean_phone =""
for digit in phone_no:
    if digit!="-" and digit!="+" :
        clean_phone+=digit

print(clean_phone)

