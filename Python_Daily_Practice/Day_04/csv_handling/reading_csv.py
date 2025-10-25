import csv, json

with open('employee.csv', 'r') as f:
    reader = csv.DictReader(f)
    data = list(reader)

with open('user.json', 'w') as f:
    json.dump(data, f, indent=4)
    