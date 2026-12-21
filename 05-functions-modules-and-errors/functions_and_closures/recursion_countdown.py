import time
def countdown(n):
    if n==0:
        print("done")
    else:
       print(n)
       time.sleep(1)
       countdown(n-1)
n=int(input("enter a value :- "))
countdown(n)