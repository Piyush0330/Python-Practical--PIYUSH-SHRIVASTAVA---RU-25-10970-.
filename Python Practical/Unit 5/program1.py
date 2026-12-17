
# Unit 5 - Question 5.2
# Student Performance using Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [
        "A","B","C","D","E","F","G","H","I","J",
        "K","L","M","N","O","P","Q","R","S","T"
    ],
    "Math": [80,70,60,90,85,75,65,88,92,78,81,72,68,95,84,77,69,86,91,73],
    "Python": [85,75,65,95,80,70,72,90,88,82,84,76,71,92,86,79,74,89,93,78],
    "Java": [78,68,72,85,90,80,70,82,95,75,83,77,69,91,87,74,73,88,92,79],
    "Science": [90,80,75,88,85,78,72,92,89,81,86,79,74,95,90,82,76,87,93,80],
    "English": [75,85,70,80,90,88,78,85,92,76,82,80,73,94,89,77,72,86,91,83]
}

df = pd.DataFrame(data)

subjects = ["Math", "Python", "Java", "Science", "English"]

averages = df[subjects].mean()
print("Subject Averages:\n", averages)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nStudent Report:\n", df)

grade_count = df["Grade"].value_counts()

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

averages.plot(kind="bar", ax=axes[0])
axes[0].set_title("Subject Average Marks")
axes[0].set_ylabel("Average Marks")
axes[0].grid(axis="y")

for i, value in enumerate(averages):
    axes[0].text(i, value, round(value, 1), ha="center")

explode = [0.1 if x == grade_count.max() else 0
           for x in grade_count]

axes[1].pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode
)
axes[1].set_title("Grade Distribution")

axes[2].hist(df["Percentage"], bins=5, edgecolor="black")
axes[2].set_title("Percentage Distribution")
axes[2].set_xlabel("Percentage")
axes[2].set_ylabel("Number of Students")
axes[2].grid(axis="y")

plt.tight_layout()
plt.savefig("student_report.png", dpi=300)
plt.show()

print("\nChart saved successfully!")
