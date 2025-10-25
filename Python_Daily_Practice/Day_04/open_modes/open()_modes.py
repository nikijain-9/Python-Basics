print('''
Exercise 1 — File Reading
----------------------------
Create a text file poem.txt with 3 lines.
Write a program to:
Read all lines
Print each line with its line number (use enumerate())
----------------------------
''')

with open('poem.txt', 'r') as file:
    for line_number, line in enumerate(file, 1):
        print(f'{line_number} : {line.strip()}')

print('*' * 90)

print('''
Exercise 2 — File Writing and Appending
---------------------------------------
Write a program that:
Creates a file journal.txt in write mode and writes “Day 1: Started learning file handling.”
Opens it again in append mode to add “Day 2: Feeling confident!”
Reads and prints the entire file.
---------------------------------------
''')

with open('journal.txt', 'w') as f:
    f.write('Day 1: Started learning file handling.\n')

with open('journal.txt', 'a') as f:
    f.write('Day 2: Feeling confident!\n')

with open('journal.txt', 'r') as f:
    file_data = f.read()
    print(file_data)

print('*' * 90)


print('''
Exercise 3 — Binary File Copy
-----------------------------
Write a program to copy an image or PDF file using rb and wb.
-----------------------------
''')

with open('Python_logo.png', 'rb') as image:
    data = image.read()

with open('python_logo_copy.png', 'wb') as image:
    image.write(data)

print('*' * 90)

print(
'''
Exercise 4 — Encoding
---------------------
Create a text file with some Hindi characters like "नमस्ते".
Try reading it with and without encoding='utf-8'.
Observe what happens.
---------------------
''')

with open('hindi.txt', 'r', encoding='utf-8') as f:
    hindi_data = f.read()
    print(hindi_data)

print('*' * 90)
