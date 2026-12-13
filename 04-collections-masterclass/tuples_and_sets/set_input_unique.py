numbers =[]

for i in range(5):
    
    num= int,(input("enter 5 numbers by spaces :- "))
    numbers.append(num)
    unique_numbers=set(numbers)

print(" unique no's",unique_numbers)