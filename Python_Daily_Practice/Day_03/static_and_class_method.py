class Car:
    STANDARD_TIRE_PRESSURE = 32

    def __init__(self, brand, mileage):
        self.brand = brand
        self.mileage = mileage

    def drive(self, distance):
        self.mileage += distance
        print(f"The {self.brand} has driven {distance} miles. Total mileage is {self.mileage}")

    @classmethod
    def get_standard_tire_pressure(cls):
        print(f"The standard tire pressure is {cls.STANDARD_TIRE_PRESSURE} PSI")

    @staticmethod
    def miles_to_kms(miles):
        return miles * 1.60934
    
my_car = Car("Toyota", 5000)
my_car.drive(100)

Car.get_standard_tire_pressure()

kilometers = Car.miles_to_kms(100)
print(f"100 miles is equal to {kilometers:.2f} kilometers")