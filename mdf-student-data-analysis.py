
# ==========================================
# STUDENT DATA ANALYSIS PROJECT
# ==========================================

# 1. Import required libraries
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# 2. Create student dataset
# None represents a missing mark.

data = {
    "Student": [
        "John", "Mary", "Peter", "Jane",
        "David", "Faith", "James", "Ann",
        "Henry", "Collins", "Natasha", "Edwin"
    ],

    "Maths": [
        78, 85, 65, 90, 55, 88, 72, 95,
        None, None, None, None
    ],

    "English": [
        70, 90, 68, 85, 60, 92, 75, 89,
        None, None, None, None
    ],

    "Kiswahili": [
        72, 90, 80, 76, 50, 80, 84, 65,
        None, None, None, None
    ],

    "Chemistry": [
        80, 65, 64, 72, 55, 74, 73, 56,
        71, None, None, None
    ],

    "Science": [
        80, 88, 70, 95, 58, 90, 78, 93,
        None, None, None, None
    ],

    "Biology": [
        82, 91, 72, 88, 60, 95, 80, 90,
        None, None, None, None
    ],

    "Geo": [
        80, 85, 75, 76, 83, 87, 86, 76,
        None, None, None, None
    ]
}


# 3. Convert dictionary into Pandas DataFrame

df = pd.DataFrame(data)


# 4. Identify subject columns

subjects = [
    "Maths",
    "English",
    "Kiswahili",
    "Chemistry",
    "Science",
    "Biology",
    "Geo"
]


# 5. Check dataset

print("\n========== STUDENT DATA ==========")
print(df)

print("\n========== DATA INFORMATION ==========")
print(df.info())


# 6. Calculate student averages
# Only calculate an average when all 7 marks are available.

df["Average"] = df[subjects].mean(axis=1).where(
    df[subjects].notna().all(axis=1)
)


# 7. Calculate student grades

def calculate_grade(average):

    if pd.isna(average):
        return "Incomplete"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "E"


df["Grade"] = df["Average"].apply(calculate_grade)


# 8. Display student performance

print("\n========== STUDENT PERFORMANCE ==========")

print(
    df[["Student", "Average", "Grade"]].to_string(
        index=False
    )
)


# 9. Rank students according to performance

ranked_students = df.dropna(
    subset=["Average"]
).sort_values(
    by="Average",
    ascending=False
)

ranked_students["Rank"] = range(
    1, len(ranked_students) + 1
)

print("\n========== STUDENT RANKING ==========")

print(
    ranked_students[
        ["Rank", "Student", "Average", "Grade"]
    ].to_string(index=False)
)


# 10. Identify the lowest-performing student

if not ranked_students.empty:

    worst_student = df.loc[df["Average"].idxmin()]

    print("\n========== LOWEST PERFORMING STUDENT ==========")

    print(worst_student[
        ["Student", "Average", "Grade"]
    ])

    best_student = df.loc[df["Average"].idxmax()]

    print("\n========== BEST PERFORMING STUDENT ==========")

    print(best_student[
        ["Student", "Average", "Grade"]
    ])


# 11. Calculate average performance in each subject

subject_averages = df[subjects].mean()

print("\n========== SUBJECT AVERAGES ==========")

print(subject_averages)


# 12. Identify best and weakest subjects

print("\n========== SUBJECT ANALYSIS ==========")

print("Best subject:", subject_averages.idxmax())

print("Lowest subject:", subject_averages.idxmin())


# 13. Calculate overall class average

class_average = df["Average"].mean()

print("\nOverall class average:", round(class_average, 2))


# 14. Visualize subject performance

plt.figure(figsize=(10, 6))

plt.bar(subjects, subject_averages)

plt.title("Average Performance Across Subjects")

plt.xlabel("Subjects")

plt.ylabel("Average Marks")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# 15. Visualize student performance

plt.figure(figsize=(10, 6))

plt.bar(
    ranked_students["Student"],
    ranked_students["Average"]
)

plt.title("Student Average Performance")

plt.xlabel("Students")

plt.ylabel("Average Marks")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# 16. Correlation heatmap

plt.figure(figsize=(10, 7))

sns.heatmap(
    df[subjects].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Subjects")

plt.tight_layout()

plt.show()


# 17. Export results to CSV

df.to_csv(
    "student_analysis_results.csv",
    index=False
)

print("\nAnalysis results saved successfully!")

print("\n========== END OF ANALYSIS ==========")

