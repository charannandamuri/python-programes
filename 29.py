# 29. Class Inheritance
# `Car` "inherits" properties from the `Vehicle` parent class
# and adds its own specific ones.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def drive(self):
        print(f"The {self.brand} is moving.")

class Car(Vehicle): # Car inherits from Vehicle
    def __init__(self, brand, model):
        # Call the parent's constructor
        super().__init__(brand)
        self.model = model
    
    # Override the parent's method
    def drive(self):
        print(f"The {self.brand} {self.model} is driving on the road.")

my_car = Car("Toyota", "Camry")
my_car.drive()