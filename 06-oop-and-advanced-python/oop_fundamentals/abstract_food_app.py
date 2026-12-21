from abc import ABC ,abstractmethod

class FoodApp(ABC):

    @abstractmethod
    def orderfood():
        pass
    @abstractmethod
    def payment():
        pass

class Swiggy(FoodApp):
    def orderfood(self):
        print("You ordered Chicken Rice")
        print("pay cash on delivery")
    def payment(self,amount):
        print(f"pay {amount} Rs")

class Zomoto(FoodApp):
    def orderfood(self):
        print("You ordered Gobi Rice")
        print("pay cash on delivery")

    def payment(self,amount):
        print(f"pay {amount} Rs")


s=Swiggy()
s.orderfood()
s.payment(80)
print("--------------------------")
z=Zomoto()
z.orderfood()
z.payment(120)
