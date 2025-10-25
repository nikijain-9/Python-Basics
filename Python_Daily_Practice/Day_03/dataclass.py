from dataclasses import dataclass
'''
| Method                                         | Auto-generated          | Purpose                     |
| :--------------------------------------------- | :--------------------   | :-------------------        |
| `__init__()`                                   | ✅                     | Initializes object          |
| `__repr__()`                                   | ✅                     | Readable string output      |
| `__eq__()`                                     | ✅                     | Compare equality            |
| `__hash__()`                                   | ⚙️ When `frozen=True`  | Make object hashable        |
| `__post_init__()`                              | 🧠 You define it       | Add custom setup logic      |
| `__lt__()`, `__le__()`, `__gt__()`, `__ge__()` | ⚙️ When `order=True`   | Comparison operators        |

'''

@dataclass
class Book:
    title : str
    author : str
    price : int

    def __post_init__(self):
        if self.price > 500:
            self.price -= 0.1 * self.price
            print(f"Discount of ₹{self.price:.2f} applied on '{self.title}'")
            
book1 = Book("Hamlet", "William Shakespeare", 600)
book2 = Book("Python Basics", "John Doe", 300)
print(f"Final price of '{book1.title}': ₹{book1.price}")
print(f"Final price of '{book2.title}': ₹{book2.price}")
print(book1 == book2)
print(book1.price > book2.price)


print('''
----------------
Create a @dataclass for User (id, name, email) and show equality behavior.
----------------
''')

@dataclass
class User:
    id : int
    name : str
    email : str

user1 = User(1, "Nikita", "nikita@example.com")
user2 = User(1, "Nikita", "nikita@example.com")

# Creating a third user with different data
user3 = User(2, "Sandy", "sandy@example.com")

print(f"Is user1 is equal to user2: {user1 == user2}" )
print(f"Is user1 is equal to user2: {user2 == user3}" )
print(f"Is user1 is equal to user2: {user1 == user3}" )


# Checking identity (memory location)
print("\nAre user1 and user2 the same object in memory?", user1 is user2)

            