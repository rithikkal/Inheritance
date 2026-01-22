class vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
class BMW(vehicle):
    pass

bmwx7 = BMW("BMW X7 xDrive40i", 252, 9)
print("Vehicle Name:", bmwx7.name, "Top Speed:", bmwx7.max_speed, "Mileage:", bmwx7.mileage)