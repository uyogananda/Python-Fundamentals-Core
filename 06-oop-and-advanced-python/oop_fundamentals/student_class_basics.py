class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
            print("name: ",self.name)
            print("marks",self.marks)

s1=Student("yoga",67)
s2=Student("nanda",99)
s1.display()
s2.display()