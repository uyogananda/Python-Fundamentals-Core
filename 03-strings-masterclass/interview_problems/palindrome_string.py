n = input("Enter a string :").lower().replace(" ","")
if n==n[::-1]:
    print("It is Palindrome string :",n)
else:
    print("Not a palindrome")

n = input("Enter a string :")
print("It is Palindrome" if n==n[::-1] else "not Palindrome")


#without using slice


s = input()

left=0
right=len(s)-1

palindrome =True

while left<right:
    if s[left]!=s[right]:
        palindrome=False
        break

    left+=1
    right-=1

print("Palindrome " if palindrome else "Not palindrome")