# Show with code that str is immutable but list is mutable.

str1 = "Hello"
print(id(str1))

# Trying to change the value in place 
str1 = "Hello!"

# Given the new value to str1, if it is mutable, the id of the should be similar as to the output from line 4 

print(id(str1)) # id is not similar, this means that the variable has been assigned a new reference which is at a different memory location. 
# This proves that string is immutable

# Or if we try to change the string in this way
#str1[0] = "J"   # This will give a TypeError: 'str' object does not support item assignment

########################################################################################

list1 = [2, 3]
print(id(list1))

# Adding 4 to the list
list1.append(4)

# Since lists are mutable, the memory id will appear same
print(id(list1))


# Immutables : int, float, str, tuple
# Mutable : list, set, dict

# Map
bonuses = [100, 200, 300]
iterator = list(map(lambda bonus: bonus * 2, bonuses))
print(iterator)

names = ['david', 'peter', 'jenifer']
capNames = list(map(lambda name: name.capitalize(), names))
print(capNames)

# Filter
scores = [70, 60, 80, 90, 50]
highScores = list(filter(lambda score: score > 70, scores))
print(highScores)

countries = [
    ['China', 1394015977],
    ['United States', 329877505],
    ['India', 1326093247],
    ['Indonesia', 267026366],
    ['Bangladesh', 162650853],
    ['Pakistan', 233500636],
    ['Nigeria', 214028302],
    ['Brazil', 21171597],
    ['Russia', 141722205],
    ['Mexico', 128649565]
]

populates_countries = list(filter(lambda country: country[1] > 300000000, countries))
print(populates_countries)

# List Comprehension
numbers = [1, 2, 3, 4, 5]
sqr_nums = [num**2 for num in numbers]
print(sqr_nums)

mountains = [
    ['Makalu', 8485],
    ['Lhotse', 8516],
    ['Kanchendzonga', 8586],
    ['K2', 8611],
    ['Everest', 8848]
]

high_mount = [m for m in mountains if m[1] > 8600]
print(high_mount)

# Check if all numbers in [2, 4, 6, 8]are even (use all)
nums = [2, 4, 6, 8]
even_nums = all(num % 2 == 0 for num in nums)
print(even_nums)

new_numbers = [[1,2],[3,4],[5]]
flatten_nums = [x for row in new_numbers for x in row]
print(flatten_nums)

def multiply(*args):
    product = 1
    for num in args:
        product *= num
    return product
    
print(multiply(2, 3, 4))