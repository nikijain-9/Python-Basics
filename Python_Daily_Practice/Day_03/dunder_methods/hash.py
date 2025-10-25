# __hash__ – Make your objects usable in sets or as dict keys

# A hashable object is one whose identity never changes — so Python can assign it a unique “number tag” to quickly find, store, or compare it inside dictionaries and sets.

'''
You should implement __hash__ only when:
- You want to use your class objects as dictionary keys or set elements, and
- The identifying attributes of your object don’t change.
'''
print("*" * 90)

class UnhashedVector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector(x={self.x}, y={self.y})"

# Create two logically identical Vector objects
u1 = UnhashedVector(1, 2)
u2 = UnhashedVector(1, 2)

# They are not considered equal by default because they are different objects in memory
print(f"Are u1 and u2 equal? : {u1 == u2}")
# They also have different hash values
print(f"Hash of u1: {hash(u1)}")
print(f"Hash of u2: {hash(u2)}")

# Problem: They cannot be used as a single key in a dictionary
coordinates = {u1: "start"}
try:
    print(coordinates[u2])
except KeyError as e:
    print(f"\nProblem without __hash__ and __eq__: {e}")

print("*" * 90)

class Vector:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def __repr__(self):
        return f"Vector(x={self._x}, y={self._y})"

    # Making the attributes properties to enforce immutability
    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def __eq__(self, other):
        """Called for the == operator."""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        """Called by hash() and for dictionary keys."""
        # A simple and robust way is to hash a tuple of the immutable attributes
        return hash((self.x, self.y))

# Create two logically identical Vector objects
v1 = Vector(1, 2)
v2 = Vector(1, 2)

# Now they are considered equal because of __eq__
print(f"Are v1 and v2 equal? {v1 == v2}")
# And they have the same hash value
print(f"Hash of v1: {hash(v1)}")
print(f"Hash of v2: {hash(v2)}")

# Solution: Now they can be used as a single key in a dictionary
coordinates = {v1: "start"}
print(f"\nLooking up key v2: {coordinates[v2]}")

print("*" * 90)

'''
A common real-world example of a __hash__ function is password storage on websites: 
- when a user logs in, their entered password is hashed and compared to the stored hash to verify identity without storing the actual password. 
- Another example is checking file integrity, where files are hashed to quickly compare them for identical content instead of reading and comparing the entire files byte-by-byte. 

-- Password Hashing
- The Problem: Storing passwords in plain text is a massive security risk; if a database is compromised, all user passwords are exposed. 
- The Solution: When a user creates an account, their password is run through a one-way hash function (e.g., using __hash__ in Python), and only the resulting hash value is stored. 
- Login Process: During login, the entered password is hashed again, and this new hash is compared to the stored hash. If the hashes match, the user is granted access. 
- Benefit: Even if an attacker obtains the stored hashes, they cannot easily reverse the process to retrieve the original passwords because hash functions are designed to be difficult to reverse. 

-- File Integrity Checking 
- The Problem: You want to verify if two files are identical without comparing their full contents, which can be slow and resource-intensive.
- The Solution: A hash function is applied to each file, generating a unique hash value (a fixed-size string or number) that represents the entire file's content.
- Comparison: Instead of comparing the files, you simply compare the generated hash values.
- Benefit: If the hash values are identical, you can be highly confident that the files are identical without having to read every single byte of both files.

-- Other Examples: 
- Database Indexes: Hash functions are used to create hash tables, which allow for fast data retrieval by indexing large datasets based on key values.
- Data Caching: Hash tables are used to cache frequently accessed data in memory, providing rapid access to information.
'''