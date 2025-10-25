from datetime import date

class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    @classmethod
    def from_string(cls, date_string):
        """Alternate constructor to create a Date object from a string."""
        day, month, year = map(int, date_string.split('-'))
        # `cls` here refers to the `Date` class itself,
        # so this line is the same as `Date(day, month, year)`.
        return cls(day, month, year)

    def __str__(self):
        return f"{self.day}-{self.month}-{self.year}"

# --- Usage ---

# Normal way of creating a Date object using __init__
date1 = Date(5, 10, 2025)
print(f"Date from standard constructor: {date1}")

# Create a Date object from a string using the class method
date2 = Date.from_string('06-10-2025')
print(f"Date from alternate constructor: {date2}")


class Employee:

    emp_count = 0
    total_salary = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.emp_count += 1
        Employee.total_salary += salary

    def get_info(self):
        return f"{self.name} : {self.salary} LPA"

    @classmethod
    def get_emp_count(cls):
        return f"Total number of Employees: {cls.emp_count}"

    @classmethod
    def get_total_emp_salary(cls):
        return f"Total salary paid by the company to employees is: {cls.total_salary}"

emp1 = Employee('Niki', 9)
emp2 = Employee("Roma", 11)
emp3 = Employee("Sid", 10)
print(Employee.get_emp_count())
print(Employee.get_total_emp_salary())

        




