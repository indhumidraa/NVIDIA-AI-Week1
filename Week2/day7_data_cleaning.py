
# NVIDIA Week 2 - Day 7
# Functions to clean and transform student records

students = [
    {"id": 101, "name": "  ARUN ", "department": "it", "marks": 85},
    {"id": 102, "name": "priya", "department": "CSE", "marks": 92},
    {"id": 103, "name": " KAVIN", "department": "it", "marks": 76},
    {"id": 104, "name": "divya ", "department": "ece", "marks": 88}
]

# Clean student names
def clean_name(name):
    return name.strip().title()

# Standardize department names
def clean_department(department):
    return department.strip().upper()

# Transform student records
def clean_records(records):
    cleaned = []

    for student in records:
        record = {
            "id": student["id"],
            "name": clean_name(student["name"]),
            "department": clean_department(student["department"]),
            "marks": student["marks"]
        }
        cleaned.append(record)

    return cleaned

cleaned_students = clean_records(students)

print("Original Records:")
for student in students:
    print(student)

print("\nCleaned Records:")
for student in cleaned_students:
    print(student)
