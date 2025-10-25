print("Basic try/except practice")
print("***************************")
try:
    num = float(input("Enter a number: "))
    print(10/num)
except ZeroDivisionError:
    print("Cannot be divided by zero")
except ValueError:
    print("Value needs to be valid number")
print("==========================")
print('''
Exercise:
*******************************************************
Write a program to open a file and print its contents.
Handle both FileNotFoundError and PermissionError.
*******************************************************
''')

try:
    with open("example.txt", 'r') as f:
        data = f.read()
        print(f"Data: {data}")
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Not permitted to open file")

print("==========================")

print('''
*************************************
The else and finally Blocks
*************************************
''')

# else runs only if no exception happens.
# finally always runs — even if there’s an error.
try:
    f = open('example.txt', 'r')
    data = f.read()
    print("Example file found")
except FileNotFoundError:
    print("File not found")
else:
    print("File read successfully")
    print(data)
finally:
    f.close()
    print("File closed successfully")

print("==========================")

print('''
*************************************
Raising Exceptions Manually (using raise)
*************************************
''')
result = 0
def withdraw(amount):
    balance = 15000
    if amount < 0:
        raise ValueError("Withdrawl amount cannot be negative")
    if amount > balance:
        raise ValueError("Insufficient balance")
    result = balance - amount
    print(f"The remaining balance is: {result}")
try: 
    num = float(input("Enter the amount to be withdrawn: "))
    withdraw(num)
except Exception as e:
    print(f"Error: {e}")

print("==========================")

print('''
*************************************
Custom Exceptions
*************************************
''')

class NegativeAmountError(Exception):
    pass

def deposit(amount):
    if amount < 0:
        raise NegativeAmountError("Deposit amount cannot be negative")
    print(f"Amount {amount} deposited")

try:
    num = float(input("Enter the amount to be deposited: "))
    deposit(num)
except NegativeAmountError as e:
    print(f"Error: {e}")

print("==========================")

print('''
*************************************
Exercise:
Define a PasswordTooShortError.
In a function create_account(password), raise it if password length < 8.
*************************************
''')
class PasswordTooShortError(Exception):
    pass

def create_account(password):
    if len(password) < 8:
        raise PasswordTooShortError("Password strength should be grater than 8")
    print("Password created successfully")

try:
    pswd = input("Enter the password to be created: ")
    create_account(pswd)
except PasswordTooShortError as e:
    print(f"Error: {e}")

print("==========================")

print('''
*************************************
Combining Multiple Exceptions.
*************************************
''')

try:
    x = float(input("Enter the number to be divided by 10: "))
    print(10 / x)
except (ValueError, ZeroDivisionError) as e:
    print(f"Error: {e}")