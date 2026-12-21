numbers =range(0,29)

even =(list(filter(lambda x : x%2==0, numbers)))
print("E :",even)

nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))
print("Doubled:", doubled)


square = lambda x: x ** 2
numbers = [1, 2, 3, 4, 5]
squares = list(map(square, numbers))
print(squares) # [1, 4, 9, 16, 25]
# Inline lambda
print(list(map(lambda x: x**2, numbers)))

#sumreduce using lamda 

from functools import reduce

n=(1,2,3,4,5)
sum=reduce(lambda acc , x :x+acc,n)
print("T :",sum)