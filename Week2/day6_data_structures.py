
# NVIDIA Week 2 - Day 6
# Lists, Dictionaries and Tuples

# List of student records
students = [
    {"id": 101, "name": "Arun", "department": "IT", "marks": 85},
    {"id": 102, "name": "Priya", "department": "CSE", "marks": 92},
    {"id": 103, "name": "Kavin", "department": "IT", "marks": 76},
    {"id": 104, "name": "Divya", "department": "ECE", "marks": 88},
    {"id": 105, "name": "Rahul", "department": "CSE", "marks": 79}
]

# Access list elements
print("Student Records:")
for student in students:
    print(student)

# Dictionary operations
print("\nStudent Names:")
for student in students:
    print(student["name"])

# Tuple example
departments = ("IT", "CSE", "ECE")
print("\nAvailable Departments:", departments)

# Add a new student
new_student = {
    "id": 106,
    "name": "Meena",
    "department": "IT",
    "marks": 90
}

students.append(new_student)

# Filter students scoring above 80
print("\nStudents scoring above 80:")
for student in students:
    if student["marks"] > 80:
        print(student["name"], student["marks"])

# Calculate total students
print("\nTotal Students:", len(students))
