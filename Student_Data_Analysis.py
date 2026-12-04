
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create a dataset
data = {
    "Student": ["John", "Mary", "Peter", "Jane", "David",
                "Faith", "James", "Ann"],
    "Maths": [78, 85, 65, 90, 55, 88, 72, 95],
    "English": [70, 90, 68, 85, 60, 92, 75, 89],
    "Science": [80, 88, 70, 95, 58, 90, 78, 93]
}

# 2. Convert into a DataFrame
df = pd.DataFrame(data)

# 3. Calculate average marks
df["Average"] = df[["Maths", "English", "Science"]].mean(axis=1)

# 4. Display the dataset
print("\nSTUDENT PERFORMANCE DATA")
print(df)

# 5. Basic statistical analysis
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 6. Identify the best student
best_student = df.loc[df["Average"].idxmax()]

print("\nBEST PERFORMING STUDENT")
print(best_student)

# 7. Visualize student performance
plt.figure(figsize=(10, 6))

plt.bar(df["Student"], df["Average"])

plt.title("Student Academic Performance")
plt.xlabel("Students")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 8. Correlation analysis
print("\nSUBJECT CORRELATION")
print(df[["Maths", "English", "Science"]].corr())

sns.heatmap(
    df[["Maths", "English", "Science"]].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Between Subjects")
plt.show()
