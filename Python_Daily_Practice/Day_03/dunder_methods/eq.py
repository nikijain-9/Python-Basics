# __eq__ – Define how equality (==) works

# Without Dunder method this will return False because it compares memory address

class Comparison:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
c = Comparison(1, 2)
d = Comparison(1, 2)
print(f"c : {c}")
print(f"d : {d}")
print(c == d)       # this will print False because both c and d are different in memory

# With Dunder method this will return true because it compares the actual assigned value and not memory

class Point:
    def __init__(self, x , y):
        self.x = x
        self.y = y
    
    def __eq__(self, others):
        print(f"self.x : {self.x} , others.x : {others.x}")
        print(f"self.y : {self.y} , others.y : {others.y}")
        if not isinstance(others, Point):
            return NotImplemented
        return self.x == others.x and self.y == others.y

p1 = Point(1, 2)
p2 = Point(1, 2)

print(p1 == p2)

# When to implement:
# When you want logical equality instead of memory equality

