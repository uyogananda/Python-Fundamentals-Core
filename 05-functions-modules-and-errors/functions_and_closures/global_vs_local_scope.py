a =10
b=5
c=0
def something():
    a=15
    globals()['a']=20
    print("inside " ,a)

val = globals()['b']
print(val)
something()
print(a)