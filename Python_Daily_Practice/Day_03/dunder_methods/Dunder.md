# Understanding Dunder Methods in Python

## 🧩 What Are Dunder Methods?

**Dunder methods** (short for “double underscore methods”, like `__len__`, `__add__`, etc.) are special hooks that define how your custom classes interact with Python’s **built-in functions** and **operators**.

---

## 🧠 When Do You Need Them?

If you’re writing a simple program using **only functions and built-in data types** (like `list`, `dict`, `str`, etc.), you **don’t need** to define any dunder methods.

However, if you create your **own custom class**, you’ll often need to define the appropriate dunder methods so that **Python’s built-in operations** (like `len()`, `+`, `==`, `print()`, etc.) know **how to work** with your objects.

Implementing dunders allows your custom classes to behave like built-in types, making them more intuitive and readable. 

---

## 💡 Why That’s True

- **Built-in types** (like `list`, `tuple`, `dict`, `int`, etc.) already have their dunder methods implemented internally.

### Example:
```python
len([1, 2, 3])  # list has __len__ built-in
3 + 4            # int has __add__ built-in
```


### Detailed Example: 
```
# No need for dunder methods: 
def area(length, width):
    return length * width 
print(area(4, 5))     # ✅ Works fine, no dunder methods needed

# Need for dunder methods: 
class Rectangle: 
    def __init__(self, length, width): 
        self.length = length 
        self.width = width 
        
    def __len__(self): 
        return self.length * self.width 
        
rect = Rectangle(4, 5) 
print(len(rect)) # ✅ Works because of __len__ 
# Without __len__, you’d get a TypeError.