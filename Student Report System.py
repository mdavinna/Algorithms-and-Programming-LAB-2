students = [
    ("Winston", 17, 88),
    ("Cecil", 16, 92),
    ("Keanu", 18, 75),
    ("Shakira", 17, 95),
    ("Jeff", 16, 82)
]

print("Initial list od students:")
for student in students:
    print(f"Name: {student[0]}, Age: {student[1]}, Grade: {student[2]}")

    classroom = {
        "students": students
}
    
print("\n" + "="*50)
print("Classroom dictionary created with students list")

print("\n1. Adding a new student (Malika, 17, 89)...")
new_student = ("Malika", 17, 89)
classroom["students"].append(new_student)

print("Updated student list:")
for student in classroom["students"]:
    print(f"Name: {student[0]}, Age: {student[1]}, Grade: {student[2]}")

print("\n2. Removing student 'Keanu'...")
for student in classroom["students"]:
    print(f"Name: {student[0]}, Age: {student[1]}, Grade: {student[2]}")

print("\n3. Finding the grade among students...")
highest_grade = 0
best_student = None

for student in classroom["students"]:
    if student[2] > highest_grade:
        highest_grade = student[2]
        best_student = student

print(f"Highest grade: {highest_grade}")
print(f"Best student: {best_student[0]} with grade {best_student[2]}")

print("\n4. Sorting students by grade in ddescending order...")
classroom["students"].sort(key=lambda student: student[2], reverse=True)

print("Students sorted bt grade (highest to lowest):")
for student in classroom["students"]:
    print(f"Name {student[0]}, Age: {student[1]}, Grade{student[2]}")

print("\n5. Final classroom dictionary:")
print("="*50)
print("CLASSROOM REPORT")
print("="*50)
print(f"Total students: {len(classroom['students'])}")
print("\nStudent details (sorted by grade):")
for i, studen in enumerate(classroom["students"], 1):
    print(f"{i}. {student[0]} - Age: {student[1]}, Grade: {student[2]}")

print(f"nAverage grade: {sum(student[2] for student in classroom['students']) / len(classroom['students']):.1f}")
print("="*50)