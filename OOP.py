class Vehicle:
    def __init__(self, brand, fuel):
        self.brand = brand
        self._fuel = fuel   # Encapsulated attribute

    def refuel(self, amount):
        self._fuel += amount
        print(f"{self.brand} refueled. Fuel: {self._fuel} liters.")

    def drive(self):
        return "The vehicle is moving."

# Subclass Car
class Car(Vehicle):
    def drive(self):
        if self._fuel > 0:
            self._fuel -= 1
            return f"{self.brand} car is driving on the road. Fuel left: {self._fuel}"
        else:
            return f"{self.brand} car has no fuel!"

# Subclass Bike
class Bike(Vehicle):
    def drive(self):
        if self._fuel > 0:
            self._fuel -= 0.5
            return f"{self.brand} bike is zooming through traffic! Fuel left: {self._fuel}"
        else:
            return f"{self.brand} bike has no fuel!"


# Example 
if __name__ == "__main__":
    car = Car("Toyota", 5)
    bike = Bike("Yamaha", 3)


    print(car.drive())
    print(bike.drive())


    car.refuel(2)
    print(car.drive())
