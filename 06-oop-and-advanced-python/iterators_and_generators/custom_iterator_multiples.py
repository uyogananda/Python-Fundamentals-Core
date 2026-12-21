n =(1,2,3,4,5)
it =iter(n)

for i in it:
    print(i)


class Multiplyoffive:
    def __init__(self,num):
        self.num=num
        self.current=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.current<=self.num:
            value = self.current
            self.current+=5
            return value
        raise StopIteration

f=Multiplyoffive(20)
for i in f:
    print(i)


n =(1,2,3,4,5)
it =iter(n)
print(next(it))
print(next(it))
print(next(it))