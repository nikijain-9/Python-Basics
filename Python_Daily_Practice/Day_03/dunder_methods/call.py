# __call__ – Make your object callable like a function

# Without Dunder method returns TypeError: 'Greet' object is not callable

class Greet:
    def __init__(self, name):
        self.name = name
    
g = Greet("Nikita")
# Uncomment to see the error 
# g()

class Greeter:
    def __init__(self, name):
        self.name = name
    
    def __call__(self):
        return self.name

gr = Greeter("Niki")
print(f"Hello {gr()}!")

# When to implement:
# When you want your class instances to behave like functions