# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent
subjects = ["Python", "Maths", "English", "Science", "Computer"]
names = [f"Student_{i:02d}" for i in range(1, 26)]
records = []
for i, name in enumerate(names):
    marks = [
        (i * 7 + 65) % 101,
        (i * 9 + 58) % 101,
        (i * 5 + 70) % 101,
        (i * 11 + 52) % 101,
        (i * 13 + 60) % 101
    ]
    records.append([name] + marks)

df = pd.DataFrame(records, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- STUDENT PERFORMANCE DATA ---")
print(df.to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# 1. Bar chart: average marks per subject.
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, color=plt.cm.Set3(np.linspace(0, 1, len(subjects))), label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: grade distribution, with the largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0
           for count in grade_counts]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentage distribution.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv(folder / "student_performance.csv", index=False)
print("\nSaved three high-resolution PNG charts and student_performance.csv.")
