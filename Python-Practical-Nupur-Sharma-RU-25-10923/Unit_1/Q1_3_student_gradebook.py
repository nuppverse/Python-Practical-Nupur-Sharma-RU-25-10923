# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 1
# Question Number: 1.3

student_records = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                  for j in range(4))
    student_records.append((roll, name, marks))

def grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"

students = tuple(student_records)  # Nested tuple of student records

results = []
subject_totals = [0.0] * 4
passed_all = 0

print("\n--- STUDENT REPORT ---")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    results.append((name, percentage))
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll} | {name} | Total: {total:.1f}/400 | "
          f"Percentage: {percentage:.2f}% | Grade: {grade(percentage)}")

if students:
    topper = max(results, key=lambda x: x[1])
    lowest = min(results, key=lambda x: x[1])
    print("\nClass topper:", topper)
    print("Lowest scorer:", lowest)
    print("Subject averages:", tuple(round(x / n, 2) for x in subject_totals))
    print("Students passing all subjects:", passed_all)
    print("Ranked names:", tuple(name for name, pct in sorted(results,
                                                             key=lambda x: x[1],
                                                             reverse=True)))
else:
    print("No student records entered.")
