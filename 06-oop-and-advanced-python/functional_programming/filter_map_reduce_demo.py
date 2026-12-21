

from functools import reduce


n =[2,3,4,5,6,7,8]


even = list(filter(lambda a : a%2==0 ,n))
print(even)
double = list(map(lambda a :a+a,even))
print(double)  

sum =(reduce(lambda a,b:a+b,double))
print(sum)