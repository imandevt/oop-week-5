class Phone:
    def __init__(self, brand, model, color):  # constructor
        self.brand = brand
        self.model = model
        self.color = color

    def about_device(self):  # method
        print(f"The phone I am currently using is {self.brand} {self.model} {self.color}")


class Laptop:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def about_device(self):  # same method name as in Phone
        print(f"The laptop I am currently using is {self.brand} {self.model} {self.color}")


# Create objects
my_phone = Phone("iPhone", "15 Pro Max", "Navy Blue")
my_laptop = Laptop("Lenovo", "L14", "Black")

# Polymorphism: same method name works on different classes
for device in (my_phone, my_laptop):
    device.about_device()


class Car:
    def move (self):
        print ("the car is moving")

class ship:
    def move (self):
        print ("the ship is moving")
class plane:
    def move (self):
        print ("the ship is moving")

Car.move(self = Car)
ship.move(self = ship)
plane.move(self = plane)
# vehicle = [Car(), ship(), plane()]
# for vehicle in vehicle:
#     print(vehicle.move())

