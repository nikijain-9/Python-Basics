#  __lt__ – Define how “less than” (<) works

# without Dunder method this raises TypeError: '<' not supported
class LessThan:
    def __init__(self, x):
        self.x = x
        # self.y = y

obj1 = LessThan(4)
obj2 = LessThan(5)
# Uncomment to see the other : Comment again to run the working code below (Box class)
try:
    print(obj1 < obj2)
except Exception as e:
    print(f"Error : {e}")

# With Dunder method

class Box:
    def __init__(self, weight):
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight
    
b1 = Box(10)
b2 = Box(20)

print(b1 < b2)

# When to implement:
# When your class needs comparison (sorting, ranking, etc.)