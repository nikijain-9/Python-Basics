# A static method belongs to the class but doesn’t depend on any instance or class data.

# It’s like a utility function that’s grouped inside the class for logical reasons.

# static methods don’t take self or cls — they’re just regular functions inside a class’s namespace.

class MathUtils:
    @staticmethod
    def add (a, b):
        return a + b

result_add = MathUtils.add(3, 5)
print(result_add)  

result = MathUtils()
try: 
    addition = result.add(2, 2)
    print(f"The addition is : {addition}")
except TypeError as e:
    print(f"error : {e}")

print("*" * 90)

class Car:
    def __init__(self, brand):
        self.brand = brand
        # This is an instance variable. It belongs to a specific car.

    def honk(self):
        # This is an instance method. It uses the car's data (`self`).
        print(f"The {self.brand} car honks!")
        
    @staticmethod
    def check_tire_pressure_standard():
        """A helpful guide from the car manual.
        
        This method doesn't need to know which car you have.
        """
        return "Check tire pressure when tires are cold. Standard pressure is 32 PSI."

# --- Usage ---

# Call the static method without even creating a Car object
pressure_tip = Car.check_tire_pressure_standard()
print(f"pressure_tip : {pressure_tip}")

# You can also call it from a Car object, but it does the same thing
my_car = Car("Toyota")
my_car.honk()
# The below call will return TypeError: Car.check_tire_pressure_standard() takes 0 positional arguments but 1 was given if check_tire_pressure_standard() method is not defined as a @staticmethod
print(my_car.check_tire_pressure_standard()) 

# When to Use
# The method doesn’t touch instance (self) or class (cls) data.
# You just want to group related helper functions logically.


