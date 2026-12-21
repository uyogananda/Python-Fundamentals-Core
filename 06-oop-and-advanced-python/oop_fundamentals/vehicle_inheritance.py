class Vehicle :
    def start(self):
        print("vehicle has started")

class Car(Vehicle): 
    def ultraEngine(self):
        print("Lets began ")

c = Car()
c.start()

c.ultraEngine()