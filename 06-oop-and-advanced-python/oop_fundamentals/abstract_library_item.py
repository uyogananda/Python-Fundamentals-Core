from abc import ABC , abstractmethod
from datetime import datetime

class LibraryItem(ABC):
    title = "Evolving Library"
    def __init__(self,owner,books,borrow,returnback,history):
        self.owner=owner
        self.books=books
        self.borrow=borrow
        self.returnback=returnback
        self.history=[]

        print(f"Owner : {self.owner} \n Total Books : {self.books} \n" )
    def bookname(self,*book):
        self.book=book

   
    def borrow_item(self,borrowbook):
        
        if borrowbook>0:
            
            self.books-=borrowbook
        time = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
        print(f"You Borrowed {borrowbook} book at {time}")
        print(f"After Borrow Remaining books are {self.books}")
        self.history.append(f"You borrow book count is {borrowbook} at {time}")
    
    def return_item(self,returnbook):
        if returnbook>0:
             self.books+=returnbook
        time = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
        print(f"You Borrowed {returnbook} book at {time}")
        print(f"After Borrow Remaining books are {self.books}")
        self.history.append(f"You return book count is {returnbook} at {time}")
  


    @abstractmethod
    def calculate_fine(self,days):
        pass
class Book(LibraryItem):
    def calculate_fine(self,days):
        fine=days*10
        print(f"You have Taken Book since {days} Days , fine is {fine}")
class Magazine(LibraryItem):
     def calculate_fine(self,days):
        fine=days*15
        print(f"You have Taken Book since {days} Days , fine is {fine}")
class NewsPaper(LibraryItem) :
    def calculate_fine(self,days):
        fine=days*2
        print(f"You have Taken Book since {days} Days , fine is {fine}")  



b=Book("Python",10,2,3,4)
b.bookname(["Python","AIML","MATH"])  
b.borrow_item(3)
b.return_item(1)
b.calculate_fine(20)
m=Magazine("AIML",20,9,8,7)
m.bookname(["Python","AIML","MATH"])  
m.borrow_item(3)
m.return_item(1)
m.calculate_fine(20)
n=NewsPaper("Math",19,8,7,6)
n.bookname(["Python","AIML","MATH"])  
n.borrow_item(3)
n.return_item(1)
n.calculate_fine(2)

