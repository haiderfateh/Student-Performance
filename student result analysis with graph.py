import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("C:/Users/haide/python/student.csv")

print("Student Data:\n", df)

# Create Total Marks column
df["Total"] = df["Maths"] + df["Science"] + df["English"]

# Show updated data
print("\nData with Total:\n", df)

# Basic Analysis
print("\nAverage Marks:", df["Total"].mean())
print("Highest Marks:", df["Total"].max())

# 📊 GRAPH 1: Total Marks of each student
plt.figure()
plt.bar(df["Name"], df["Total"])
plt.title("Total Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")
plt.show()

# 📊 GRAPH 2: Subject-wise average
subjects = ["Maths", "Science", "English"]
averages = [df["Maths"].mean(), df["Science"].mean(), df["English"].mean()]

plt.figure()
plt.bar(subjects, averages)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()
