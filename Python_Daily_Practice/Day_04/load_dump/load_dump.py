print('''
Exercise 1 — Read JSON from a File
----------------------------------
Create a file employee.json:
{
    "name": "John",
    "age": 30,
    "department": "HR"
}

Write a program to:
Load it with json.load()
Print the employee name and department
----------------------------------
''')

import json

with open('employee.json', 'r') as f:
    data = json.load(f)

print("Data: ", data)  
print(f'Employee name : {data['name']}')
print(f'Department : {data['department']}')

print('''
Exercise 2 — Write JSON to File
-------------------------------
Create a dictionary:
person = {"name": "Sara", "age": 25, "skills": ["Python", "Flask"]}
Write it to a file person.json with indentation and sorted keys.
-------------------------------
''')

person = {"name": "Sara", "age": 25, "skills": ["Python", "Flask"]}

with open('person.json', 'w') as f:
    json.dump(person, f, indent=4, sort_keys=True)

print('''
Exercise 3 — Convert String JSON to Python
------------------------------------------
Use json.loads() on this string:
json_str = '{"product": "Laptop", "price": 75000, "available": true}'
Then print the product name and price.
------------------------------------------
''')

json_str = '{"product": "Laptop", "price": 75000, "available": true}'

real_json = json.loads(json_str)
print(real_json)
print(type(real_json))

print('''
Exercise 4 — Convert Python Object to JSON String (API Payload)
------------------------------------
Convert:
payload = {"email": "nikita@example.com", "password": "12345"} into JSON string using json.dumps() and print it.  
------------------------------------
''')

payload = {"password": "12345", "email": "nikita@example.com"}

json_str = json.dumps(payload, indent=4, default=str, sort_keys=True)
print(json_str)
print(type(json_str))

print('''
Exercise 5 — Combine It All
---------------------------
Write a Python program that:
• Creates a dictionary of user info (name, age, hobbies).
• Saves it to user.json using json.dump().
• Reads it back using json.load().
• Prints the hobbies list.
---------------------------
''')

user_info = {'name': 'Niki', 'age' : 28, 'hobbies' : ['Reading', 'Travelling', 'Tech reading']}

with open('user.json', 'w') as f:
    json.dump(user_info, f, indent=4)

with open('user.json', 'r') as f:
    user_data = json.load(f)
print(f'Hobbies of the user are : {user_data['hobbies']}')