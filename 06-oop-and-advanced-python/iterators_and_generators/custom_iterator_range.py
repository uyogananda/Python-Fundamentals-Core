class Iteration:
    def __init__(self):
        self.num=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.num<=13 :
            value=self.num
            self.num+=1
            return value
        else:
            raise StopIteration
        
values = Iteration()
print(next(values))

for i in values:
    print(i,end=" ")
