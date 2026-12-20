# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 5
# Question: 5.2

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(np.random.randint(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i + 1:02d}" for i in range(n)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv("students.csv", index=False)
avg = df[subjects].mean()
print("Subject averages:\n", avg.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())

# (a) Bar chart
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
counts = df["Grade"].value_counts()
explode = [0.12 if i == 0 else 0 for i in range(len(counts))]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="upper left", bbox_to_anchor=(0.9, 1))
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(alpha=0.5, linestyle="--")
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png, students.csv")
