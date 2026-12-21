from abc import ABC , abstractmethod
import math

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return math.pi*self.radius**2
class Rectangle(Shape):
    def __init__(self,width,breadth):
        self.width=width
        self.breadth=breadth
    def area(self):
        return self.width*self.breadth

class Triangle(Shape):
    def __init__(self,height,base):
        self.height=height
        self.base=base
    def area(self):
        return 0.5*self.height*self.base

shapes=[Circle(5),Rectangle(9,5),Triangle(9,4)]

for shape in shapes:
    print(shape.area())

from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def save(self):
        pass


class MySQLDatabase(Database):
    def connect(self):
        print("Connected to MySQL")

    def disconnect(self):
        print("Disconnected from MySQL")

    def save(self):
        print("Data saved in MySQL")


class PostgreSQLDatabase(Database):
    def connect(self):
        print("Connected to PostgreSQL")

    def disconnect(self):
        print("Disconnected from PostgreSQL")

    def save(self):
        print("Data saved in PostgreSQL")


class MongoDatabase(Database):
    def connect(self):
        print("Connected to MongoDB")

    def disconnect(self):
        print("Disconnected from MongoDB")

    def save(self):
        print("Data saved in MongoDB")


databases = [
    MySQLDatabase(),
    PostgreSQLDatabase(),
    MongoDatabase()
]

for database in databases:
    database.connect()
    database.save()
    database.disconnect()
    print()