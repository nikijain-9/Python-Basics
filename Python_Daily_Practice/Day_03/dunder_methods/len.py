# Problem: Class without __len__
class ShoppingList:
    def __init__(self, items):
        self.items = items

my_list = ShoppingList(["Apples", "Bananas"])
# Calling len() on an object without __len__ raises an AttributeError
try:
    print(len(my_list))
except TypeError as e:
    print(f"Problem without __len__: {e}")

# Solution: Class with __len__
class ShoppingListWithLen:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

my_list_with_len = ShoppingListWithLen(["Apples", "Bananas"])
print(f"Solution with __len__: The list has {len(my_list_with_len)} items.")

# When to implement: When your object represents a collection or sequence of items and you want the len() function to return the count of those items.