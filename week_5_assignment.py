# Week 4 Assignment – Object-Oriented Programming (OOP)
# Student: Hadassa Wangari Kimani

# ---------------------------
# Assignment 1: Design Your Own Class
# ---------------------------

# Base class
class Device:
    def __init__(self, brand):
        self.brand = brand

    def power_on(self):
        return f"{self.brand} device is now ON."


# Derived class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, battery):
        super().__init__(brand)  # call Device constructor
        self.model = model
        self.battery = battery

    def make_call(self):
        return f"{self.brand} {self.model} is making a call..."

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        return f"{self.brand} {self.model} charged to {self.battery}%"


# ---------------------------
# Activity 2: Polymorphism Challenge
# ---------------------------

class Car:
    def move(self):
        return "Driving 🚗"


class Plane:
    def move(self):
        return "Flying ✈️"


class Boat:
    def move(self):
        return "Sailing 🚤"


# ---------------------------
# Test the classes (main block)
# ---------------------------

if __name__ == "__main__":
    # Assignment 1: Smartphone
    phone = Smartphone("Samsung", "Galaxy", 50)
    print(f"{phone.brand} {phone.model} battery at {phone.battery}%")
    print(phone.make_call())
    print(phone.charge(30))

    print("\n--- Polymorphism Demo ---")
    # Activity 2: Vehicles polymorphism
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        print(v.move())
