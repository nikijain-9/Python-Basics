from pathlib import Path

base_path = Path("/home/user")
data_dir = Path("data")

# Combining multiple paths
file_path = base_path / data_dir / "prices.csv"  
print(file_path)

cwd = Path.cwd()
print(cwd)

home = Path.home()
print(home)

image_file = home / "downloads" / "midjourney.png"
print(image_file.root)
print(image_file.parent)
print(image_file.name)
print(image_file.suffix)
print(image_file.stem)
print(image_file.parts)
print(list(image_file.parents))

for entry in cwd.iterdir():
    print(f"Entries: {entry}")

    if entry.is_dir():
        print(f"Directory name: {entry.name}")

    if entry.is_file():
        print(f"File name: {entry.suffix}")

# create a path object
new_path = Path("C:/Upskilling/Python-Basics/example.txt")

print(new_path.name)       # example.txt
print(new_path.stem)       # example
print(new_path.suffix)     # .txt
print(new_path.parent)     # C:/Upskilling/Python-Basics

print(new_path.exists())     # True or False
print(new_path.is_file())    # True if file
print(new_path.is_dir())     # True if directory

file = Path("example.txt")

folder = Path("C:/Upskilling/Python-Basics/new_folder")
if not folder.exists():
    folder.mkdir(parents=True)   # no error if already exists
    print(folder.exists())
else:
    print("Already exists")

# Write
file.write_text("Hello Nikita! This is your Pathlib lesson.")
# Read
print(file.read_text())

print('''
------------------------
Exercise 1 — pathlib
------------------------
Create a folder called practice_dir.

Inside it, create a file notes.txt and write "Pathlib is fun!".

Print the absolute path of that file.

Check if notes.txt exists before writing again.
=================================================================
''')

prac_folder = Path("practice_dir")
prac_folder.mkdir(exist_ok=True)
prac_file = prac_folder / "notes.txt"

if not prac_file.exists():
    prac_file.write_text("Pathlib is fun!")
else:
    print("notes.txt already exists")

print(f"The absolute path of the notes.txt is: {prac_file.resolve()}")