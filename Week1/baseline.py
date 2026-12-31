# NVIDIA AI / Technology Student Programs
# Week 1 - Python Baseline Assessment

print("NVIDIA - Python Baseline Assessment")

# Q1: Variables and operators
a = 17
b = 5

print("\nQ1: Operators")
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Division:", a / b)

# Q2: Type conversion
x = "10"
y = 5

print("\nQ2: Type Conversion")
print("Sum:", int(x) + y)

# Q3: Conditional statements
print("\nQ3: Number Classification")
num = -8

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Q4: Loops
print("\nQ4: Even Numbers")
for i in range(1, 6):
    if i % 2 == 0:
        print(i)

# Q5: Data Analysis
print("\nQ5: Dataset Analysis")
marks = [85, 90, 65, 90, 70, 85, 100]

print("Total:", sum(marks))
print("Average:", sum(marks) / len(marks))
print("Highest:", max(marks))
print("Students scoring 90 or above:", len([m for m in marks if m >= 90]))
