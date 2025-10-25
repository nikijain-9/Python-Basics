# __iter__ and __next__: for 'for loops'

# Without

class WithIterator:
    def __init__(self, limit):
        self.limit = limit

my_iterator = WithIterator(3)
try:
    for i in my_iterator:
        print(i)
except TypeError as e:
    print(f"Problem without __iter__: {e}")


# With

class SimpleIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.limit:
            self.current += 1
            return self.current
        else:
            raise StopIteration

# for i in SimpleIterator(3):
#     print(i)

# Manually calling the iterator
print("\nManually calling next():")
my_iter = iter(SimpleIterator(5))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))

# When to implement:
# When you want your object to work in loops or comprehensions (for, in, etc.).
