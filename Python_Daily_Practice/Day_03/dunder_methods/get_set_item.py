# Without dunder methods
class SimpleBasket:
    def __init__(self, items):
        self.items = items

a = SimpleBasket(["apple", "banana", "mango"])
# Uncomment below line to see the error and comment again to execute the below example.
# print(a[0])  # ❌ TypeError: 'Basket' object is not subscriptable

# With dunder methods

class Basket:
    def __init__(self, items):
        self.items = items
    
    def __getitem__(self, index):
        return self.items[index]
    
    def __setitem__(self, index, value):
        self.items[index] = value

b = Basket(["apple", "banana", "mango"])

print(b[0])

print(b[1])
b[1] = "watermelon"
print(b[1])

# When to implement:
# When your class behaves like a container or collection (list/dict-like)