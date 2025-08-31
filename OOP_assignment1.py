# Assignment 1: Superhero Class with Inheritance and Encapsulation
class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.power = power
        self._level = level  # Encapsulated attribute

    def display_info(self):
        print(f"Name: {self.name}, Power: {self.power}, Level: {self._level}")

    def level_up(self):
        self._level += 1
        print(f"{self.name} leveled up! New level: {self._level}")

    def get_level(self):
        return self._level

# Subclass demonstrating inheritance and polymorphism
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, level, flight_speed):
        super().__init__(name, power, level)
        self.flight_speed = flight_speed

    def display_info(self):
        super().display_info()
        print(f"Flight Speed: {self.flight_speed} km/h")

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")

# Activity 2: Polymorphism Challenge with Vehicles
class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🛥️")

if __name__ == "__main__":
    # Assignment 1 Demo
    hero1 = Superhero("Thunderbolt", "Electric Shock", 5)
    hero2 = FlyingSuperhero("Skywing", "Wind Control", 7, 300)
    hero1.display_info()
    hero1.level_up()
    hero2.display_info()
    hero2.fly()
    print(f"{hero2.name}'s level: {hero2.get_level()}")

    print("\n--- Polymorphism Challenge ---")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()
