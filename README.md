import pandas as pd
import numpy as np

# Student dataset
data = {
    "Name": ["Aman", "Rahul", "Priya", "Ankit", "Neha",
             "Rohit", "Simran", "Karan"],
    "Python": [85, 90, 78, 88, 95, 65, 92, 75],
    "Maths": [80, 85, 90, 75, 88, 70, 95, 82],
    "DSA": [88, 92, 85, 80, 90, 68, 94, 78]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Calculating total marks
df["Total"] = df[["Python", "Maths", "DSA"]].sum(axis=1)

# Calculating average marks
df["Average"] = df[["Python", "Maths", "DSA"]].mean(axis=1)

# Assigning grades
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "D"

df["Grade"] = df["Average"].apply(calculate_grade)

# Displaying complete dataset
print("STUDENT PERFORMANCE ANALYSIS")
print(df)

# Finding topper
topper = df.loc[df["Total"].idxmax()]

print("\nTopper:")
print(topper["Name"])
print("Total Marks:", topper["Total"])

# Subject-wise average
print("\nSubject-wise Average:")
print(df[["Python", "Maths", "DSA"]].mean())

# Overall class average
class_average = np.mean(df["Average"])

print("\nOverall Class Average:", round(class_average, 2))

# Students scoring above 85 average
print("\nHigh Performing Students:")
print(df[df["Average"] > 85][["Name", "Average"]])

# Grade distribution
print("\nGrade Distribution:")
print(df["Grade"].value_counts())
