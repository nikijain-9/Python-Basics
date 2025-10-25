'''
Day 3 — OOP + dunder methods + dataclasses

- Classes, __init__, attributes, instance vs class variables.
- __str__ vs __repr__.
- Important dunders: __len__, __iter__, __next__, __getitem__, __setitem__, __contains__, __call__, __eq__, __lt__, __hash__.
- @property, @staticmethod, @classmethod.
- Inheritance, method overriding, polymorphism, MRO basics.
- dataclasses, namedtuple, __slots__ (memory optimization).

'''
print("*" * 90)
# Classes, __init__, attributes, instance vs class variables

# Create a class Car with attributes brand and year. Add a class variable wheels = 4

class Car():
    wheels = 4

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


car1 = Car("Tata", "Nexon") 
print(f"Car {car1.brand} {car1.model} has {car1.wheels} wheels")
car2 = Car("Mahindra", "Thar")
print(f"Car {car2.brand} {car2.model} has {car2.wheels} wheels\n")

print("*" * 90)

# Make two car objects and show that wheels is common, but brand is unique

Car.wheels = 5
print(f"After changing `Car.wheels` to 5:")
print(f"Car 1 now has {car1.wheels} wheels.")
print(f"Car 2 now has {car2.wheels} wheels.\n")
