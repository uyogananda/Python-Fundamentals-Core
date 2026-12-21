try:
    y = int(input("enter a number  :"))
    x = int(input("enter a number :"))
    print(y/x)
except ZeroDivisionError:
    print(" cant divided by zero")

except ValueError:
    print("input is inavali !,change the input")

finally :
    print("Executed succesfullly")