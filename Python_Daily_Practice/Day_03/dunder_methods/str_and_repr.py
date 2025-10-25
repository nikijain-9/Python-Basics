# Example with __str__ and without __repr__
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # __str__ is useful to get the output in the desired format but can be callable for a single object only
    def __str__(self):      
        return f"'{self.title}' by {self.author}"   


# Create some books
b1 = Book("1984", "George Orwell")
b2 = Book("Animal Farm", "George Orwell")
b3 = Book("To Kill a Mockingbird", "Harper Lee")

print(f"By calling the object directly: {b1}")
print(f"By calling the str() method : {str(b1)}")
print(f"By calling the `!s` notation: {b1!s}")

# Store in a list
library = [b1, b2, b3]

print("Library contents:")
print(library)  # returns [<__main__.Book object at 0xebf788>, <__main__.Book object at 0xfe8e10>, <__main__.Book object at 0xfe15b0>] which is no useful information for the developer

print("*" * 90)
# With __repr__ Dunder method

class Books:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"'{self.title}' by {self.author}"

    # __repr__ is useful when we want to get the object values when object is passed as a list
    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}')"


# Create some books
book1 = Books("1984", "George Orwell")
book2 = Books("Animal Farm", "George Orwell")
book3 = Books("To Kill a Mockingbird", "Harper Lee")

# Store in a list
books_collection = [book1, book2, book3]

print("Library contents:")
print(f"By calling the object list directly : {books_collection}")
print(f"By calling the object list using repr() method : {repr(books_collection)}")
print(f"By calling the object list using !r notation : {books_collection!r}")



