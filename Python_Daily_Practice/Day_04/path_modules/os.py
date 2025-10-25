import os

# Get the current working directory
cwd = os.getcwd()
print(f"The current working directory is: {cwd}")

# Change the current working directory
os.chdir('../open_modes')
cwd = os.getcwd()
print(f"After change the current working directory is: {cwd}")

# Join and split a path
jp = os.path.join('temp', 'python')
print(f"The joined path is: {jp}")

sp = os.path.split(jp)
print(f"After splitting the path: {sp}")

# Test if a path is a directory
dir = os.path.join("C:\\", "temp")
print(dir)

if os.path.exists(dir) or os.path.isdir(dir):
    print(f"The {dir} exists")
else:
    print(f"The {dir} does not exist")

# Create a directory
dir = os.path.join("C:\\", "temp", "python")
if not os.path.exists(dir):
    os.makedirs(dir)
    print(f"The {dir} has been created")
else:
    print(f"The {dir} already exists")

# Rename a directory
oldpath = os.path.join("C:\\", "temp", "python")
newpath = os .path.join("C:\\", "temp", "python3")

if os.path.exists(oldpath) and not os.path.exists(newpath):
    os.rename(oldpath, newpath)
    print(f"{oldpath} has been renamed with {newpath}")
else:
    print(f"Either {oldpath} does not exist or {newpath} already exists")
