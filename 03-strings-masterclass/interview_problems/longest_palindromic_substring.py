def longest_palindrome(text):

    palindrome=""
    for i in range(len(text)):
        for j in range(i,len(text)):
            subtext=text[i:j+1]
            if subtext == subtext[::-1]:
                if len(subtext)>len(palindrome):
                    palindrome=subtext

    return palindrome

text ="babad"
result=longest_palindrome(text)

print(result)

