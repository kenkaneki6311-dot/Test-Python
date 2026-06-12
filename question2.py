from abc import ABC,abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass

class Car(Vehicle):
    @abstractmethod
    def start(self):
        print(f"Car started")
    
    @abstractmethod
    def fuel_type(self):
        print(f"Petrol")

class Bike(Vehicle):
    @abstractmethod
    def start(self):
         print(f"Bike started")
    
    @abstractmethod
    def fuel_type(self):
        print(f"Petrol")

class Tesla(Vehicle):
    @abstractmethod
    def start(self):
        print(f"Tesla started")

    @abstractmethod
    def fuel_type(self):
        print(f"Electric")

V = Vehicle()
V.start()
V.fuel_type()