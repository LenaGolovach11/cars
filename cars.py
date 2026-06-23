class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def honk(self, times):
        self.times = times
        for _ in range(self.times):
            print("Бип-бип")

    def info(self):
        print(f"Машина марки '{self.brand}'\nЦвет - {self.color}")


car1 = Car("Toyota", "Black")
car1.info()
car1.honk(3)

car2 = Car("Nissan", "White")
car2.info()
car2.honk(0)
