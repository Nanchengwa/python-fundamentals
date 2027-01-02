class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def accelerate(self):
        self.speed += 20
        print(f"The {self.brand} is now moving at {self.speed} km/hr")
    
    def brake(self):
        self.speed -= 20
        if self.speed < 0:
            print(f"Speed can not go below 0 km/hr")
        else:
            print(f"The {self.brand} is now moving at {self.speed} kn/hr")

class SportsCar(Car):
    def turbo(self):
        self.speed += 50
        print(f"""The {self.brand} activated TURBO!
speed is now {self.speed} km/h!
""")

car1 = Car("Volvo", 80)
car1.accelerate()

car2 = Car("Mazada", 110)
car2.brake()

car3 = SportsCar("Bugatti", 180)
car3.accelerate()
car3.turbo()
