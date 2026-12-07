import csv
from pathlib import Path
employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"},
]
output_path = Path("data/employees.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

fieldnames = ["id", "name", "department", "salary", "city"]
with open(output_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(employees)
    
# 1. Bonus function with *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    total = (salary * rate) + sum(extras)
    if "cap" in options and total > options["cap"]:
        return options["cap"]
    return total

# 2. Custom Exception
class InvalidSalaryError(Exception):
    pass

# 3. Employee & Manager Classes
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"

# Load CSV data for functional & loop demonstrations
employees_data = []
with open("data/employees.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = float(row["salary"])
        employees_data.append(row)

# 4. List comprehension, map/lambda, filter
above_50k = [emp["name"] for emp in employees_data if emp["salary"] > 50000]
raised_salaries = list(map(lambda emp: round(emp["salary"] * 1.10, 2), employees_data))
chennai_employees = [emp["name"] for emp in filter(lambda emp: emp["city"] == "Chennai", employees_data)]

print(f"Above 50000: {above_50k}")
print(f"Chennai: {chennai_employees}")

# 5. Exception Handling
try:
    emp_invalid = Employee("TestUser", -500)
except InvalidSalaryError as e:
    print(f"Error: {e}")
finally:
    print("Transaction finished")

# 6. Loop with continue (skip 0) and break (stop after first > 85000)
sample_salaries = [30000, 0, 45000, 60000, 90000, 52000]
for sal in sample_salaries:
    if sal == 0:
        continue
    if sal > 85000:
        break