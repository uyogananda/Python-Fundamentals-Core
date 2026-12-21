class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name :" ,self.name)
        print("Age :",self.age)
class Employee(Person):
    def __init__(self,name,age,salary):
        super().__init__(name,age)
        self.salary = salary
    def display_info(self):
        super().display()
        print("you are salary is",self.salary)

Emp1=Employee("Yogananda",21,12000)
Emp1.display_info()
