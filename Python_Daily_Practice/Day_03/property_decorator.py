# Calculate area of Rectangle

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        if value <=0:
            raise ValueError("Width must be greater than 0")
        self._width = value

    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be greater than 0")
        self._height = value
        
    @property
    def area(self):
        return self._width * self._height

rect = Rectangle(4, 5)
print(rect.area)   # 👈 Must call like a function

rect.width = 5
print(rect.area)

try:
    rect = Rectangle(2, -5)
except ValueError as e:
    print(f"Error creating Rectangle: {e}")


try:
    rect.width = -2
except ValueError as e:
    print(f"Error creating Rectangle: {e}")

print(f"The width and height of the Rectangle remains to be : {rect.width} and {rect.height}")
print(f"Thus the area of the rectangle is: {rect.area}")


print("*" * 90)

# Temperature converter

class Temperature:
    def __init__(self, celsius):
        # We store the temperature internally as Celsius to avoid
        # floating-point inaccuracies from multiple conversions.
        self._celsius = celsius

    @property
    def celsius(self):
        """The temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value <= 0:
            raise ValueError("celsius value needs to be greater than 0")
        print("Celsius setter is called")
        self._celsius = value

    @property
    def fahrenheit(self):
        """The temperature in Fahrenheit."""
        return (self._celsius * 9 / 5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        # When Fahrenheit is set, we convert it back to Celsius
        # and update our single source of truth.
        if value <= 0:
            raise ValueError("fahrenheit value needs to be greater than 0")
        self._celsius = (value - 32) * 5 / 9

# --- Example Usage ---

# 1. Initialize the class with a temperature in Celsius.
temp = Temperature(celsius=25)
print(f"Initial temperature in Celsius: {temp.celsius}")
print(f"Initial temperature in Fahrenheit: {temp.fahrenheit}")

# 2. Update the temperature by setting the Celsius property.
temp.celsius = 40
print(f"\nUpdated Celsius to 40.")
print(f"New temperature in Celsius: {temp.celsius}")
print(f"New temperature in Fahrenheit: {temp.fahrenheit}") # Fahrenheit is automatically updated

# 3. Update the temperature by setting the Fahrenheit property.
temp.fahrenheit = 32
print(f"\nUpdated Fahrenheit to 32.")
print(f"New temperature in Fahrenheit: {temp.fahrenheit}")
print(f"New temperature in Celsius: {temp.celsius}") # Celsius is automatically updated

class Square:
    def __init__(self, side):
        self._side = side

    @property
    def side(self):
        return self._side
    
    @side.setter
    def side(self, value):
        if value <= 0:
            raise ValueError("Side of a square cannot be -ve ")
        self._side = value
    
    @property
    def area(self):
        return self._side * self._side

sq = Square(5)
print(sq.area)
sq.side = -5
print(sq.side)