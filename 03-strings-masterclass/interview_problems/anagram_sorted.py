a = input("Enter string 1 :").lower().replace(" ","")
b = input("Enter string 2 :").lower().replace(" ","")
print("anagram" if sorted(a)==sorted(b) else "Not anagram ")