print('''
Exercise 1: Simple Inheritance
-----------
Create a class Vehicle with methods start() and stop().
Then create a class Car that inherits from Vehicle and adds a drive() method.
Make a Car object and call all three methods.
-----------
''')
class Vehicle:

    def __init__(self, name):
        self.name = name

    def start(self):
        print(f"{self.name} is starting")
    
    def stop(self):
        print(f"{self.name} stopped")

class Car(Vehicle):
    def drive(self):
        print(f"{self.name} is being driven")


car = Car("Nexon")
car.start()
car.drive()
car.stop()

print("*" * 90)

print('''
Exercise 2: Method Overriding
-----------------------------
Create a class Shape with a method area() that just prints "Area not defined".
Then create Circle and Rectangle classes that override the area() method to calculate actual area.
-----------------------------
''')
import math

class Shape:
    def area(self):
        print("Area not defined for generic shape")
    
class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius cannot be less than 1")
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)
    
class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Width or Height cannot be less than 1")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

no_shape = Shape()
no_shape.area()

circle1 = Circle(5)
print(f"The area of the circle is : {circle1.area():.2f}")

rect1 = Rectangle(4, 5)
print(f"The area of the rectangle is: {rect1.area()}")

print("*" * 90)

print('''
Exercise 3: Calling the Parent Method (super())
------------
Create a class Employee with __init__ that stores name and salary.
Then create a subclass Manager that calls the parent’s __init__ using super() and adds department.
Print all attributes.
------------
''')

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Name : {self.name}, Salary : {self.salary}"
    
class Manager(Employee):
    def __init__(self, name, salary, department): 
        super().__init__(name, salary)

        self.department = department

    def __str__(self):
        return f"Name : {self.name}, Salary : {self.salary}, Department : {self.department}"
    
emp1 = Employee("Alice", 60000)
print(f"Employee details: \n{emp1}")

emp2 = Manager("Jack", 120000, "Sales")
print(f"Manager details: \n{emp2}")

print("*" * 90)

print('''
Exercise 4: Polymorphism
-------------------------
Create two classes — CreditCard and PayPal.
Both should have a method pay(amount) but print different payment messages.
Then loop through both and call pay() polymorphically.
-------------------------
''') 

class CreditCard:
    def pay(self):
        print("Payment is done through CreditCard")

class PayPal:
    def pay(self):
        print("Payment is done through PayPal")

for payment in [CreditCard(), PayPal()]:
    payment.pay()

print("*" * 90)

print('''
Exercise 5: MRO
---------------
Create classes:
- A → prints “A”
- B(A) → prints “B”
- C(A) → prints “C”
- D(B, C) → prints “D”
- Call D().show() and print D.mro() to observe the lookup order.
---------------
''')

class A:
    def show(self):
        print("A")

class B(A):
    # def show(self):
    #     print("B")
    pass

class C(A):
    def show(self):
        print("C")
        super().show()

class D(B,C):
    pass

obj = D()
obj.show()
print(D.mro())

print("*" * 90)

print('''
Final Exercise : 
----------------
- Vehicle has move().
- Car overrides move() and adds fuel_type.
- ElectricCar overrides move() and uses super() to call Car.move().
- Show polymorphism by calling move() for each type.
- Print ElectricCar.mro()
----------------
''')

class Vehicle:
    def move(self):
        print("The vehicle is moving")
    
class Car(Vehicle):
    def __init__(self, fuel_type):
        self.fuel_type = fuel_type
    
    def move(self):
        print(f"The car runs on fuel type {self.fuel_type} and is moving as well")

class ElectricCar(Car):
    def __init__(self, battery_capacity):
        super().__init__(fuel_type="Electric")
        self.battery_capacity = battery_capacity

    def move(self):
        super().move()
        print(f"It uses a {self.battery_capacity} KWh battery for power")

v = Vehicle()
c = Car("Petrol")
e = ElectricCar(75)

for vehicle in [v, c, e]:
    vehicle.move()