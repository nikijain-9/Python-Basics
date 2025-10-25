'''
Day 2 — Functions, scoping, lambdas & builtin functional tools:

- def basics, positional-only / keyword-only args, default args, *args, **kwargs
- Closures, nonlocal, global.
- lambda, map, filter, functools.reduce, functools.partial.
- Lazy vs eager evaluation; generator expressions vs list comprehensions.

'''
class Dog:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"My dog’s name is {self.name}"

    def __repr__(self):
        return f"Dog(name={self.name!r})"

d = Dog("Buddy")
print(str(d))   # My dog’s name is Buddy
print(repr(d))  # Dog(name='Buddy')

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """User-friendly representation."""
        return f"({self.x}, {self.y})"

    def __repr__(self):
        """Developer-focused, unambiguous representation."""
        return f"Point(x={self.x}, y={self.y})"

# Using a custom class
p = Point(3, 4)

print(f"Using print(): {p}")  # Calls __str__
print(f"Using str(): {str(p)}")  # Calls __str__
print(f"Using repr(): {repr(p)}")  # Calls __repr__
print(f"In the console: {p!r}") # Forcefully calls __repr__ in an f-string

class MyList:
    def __init__(self, items):
        self.items = items

    def __len__(self):          # len()
        return len(self.items)

    def __getitem__(self, i):   # obj[i]
        return self.items[i]

    def __setitem__(self, i, val):  # obj[i] = val
        self.items[i] = val

    def __contains__(self, val):    # x in obj
        return val in self.items

    def __iter__(self):        # iter()
        return iter(self.items)

    def __call__(self):        # obj()
        print("Object was called like a function!")

lst = MyList([1, 2, 3])
print(len(lst))      # 3
print(lst[0])        # 1
lst[1] = 99
print(lst.items)     # [1, 99, 3]
print(99 in lst)     # True
for x in lst: print(x)
lst()                # calls __call__
