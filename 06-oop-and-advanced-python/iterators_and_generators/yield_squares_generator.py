def num():
    n=1
    while n<=17:
      sq=n*n
      yield sq
      n+=1

value =num()
for i in value:
   print(i,end=" ")