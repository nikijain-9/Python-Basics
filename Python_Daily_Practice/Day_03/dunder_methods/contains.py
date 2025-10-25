# __contains__ – Define behavior for the in keyword

# Without Dunder method raises TypeError: argument of type 'OldBatch' is not iterable
class OldBatch:
    def __init__(self, batch_list):
        self.list = batch_list
    
lst = OldBatch(["Sandy", "Shaggy", "Niki"])
try:
    print("Sandy" in lst)
except Exception as e:
    print(f"Error: {e}")

# With Dunder method

class NewBatch:
    def __init__(self, batch_list):
        self.list = batch_list

    def __contains__(self, person):
        return person in self.list

members = NewBatch(["Sandy", "Shaggy", "Niki"])

print("Niki" in members)

# When to implement:
# When you want to use the in keyword on your custom class meaningfully.