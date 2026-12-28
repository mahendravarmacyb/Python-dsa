students = [
    "Aarav Sharma",
    "Priya Patel",
    "Rohan Kumar",
    "Ananya Rao",
    "Vikram Singh"
]

with open("student_names.txt", "w") as file:
    for name in students:
        file.write(name + "\n")

print("File created successfully!")