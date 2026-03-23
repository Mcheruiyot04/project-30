class BMW:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "250 km/h"

    def description(self):
        return "BMW is a luxury car brand"


class Ferrari:
    def fuel_type(self):
        return "Petrol"

    def max_speed(self):
        return "340 km/h"

    def description(self):
        return "Ferrari is a sports car brand"



cars = [BMW(), Ferrari()]

for car in cars:
    print(car.description())
    print("Fuel Type:", car.fuel_type())
    print("Max Speed:", car.max_speed())
    print("---------------------")