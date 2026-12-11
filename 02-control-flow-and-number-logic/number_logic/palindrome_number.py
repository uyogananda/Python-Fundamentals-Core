n = int(input("Enter a number :"))
rev , temp =0 , abs(n)
while temp:
    rev =rev * 10 + temp%10
    temp //= 10
if rev == abs(n) :
    print("Palindrome no .",rev)
else:
    print("not palindrome",n)