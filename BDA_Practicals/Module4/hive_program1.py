import csv

# Create employee records
employees = [
    ["Emp_ID", "Name", "Department", "Salary"],
    [101, "Rahul", "IT", 60000],
    [102, "Priya", "HR", 45000],
    [103, "Anil", "Finance", 75000],
    [104, "Sneha", "IT", 55000],
    [105, "Kiran", "Sales", 40000]
]

# Store employee data in CSV file
with open("Employee.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(employees)

print("Employee data stored successfully.")

# Read employee data and filter salary > 50000
print("\nEmployees with salary greater than 50000:")
print("------------------------------------------")

with open("Employee.csv", "r") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        if int(employee["Salary"]) > 50000:
            print(
                employee["Emp_ID"],
                employee["Name"],
                employee["Department"],
                employee["Salary"]
            )
