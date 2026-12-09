import pandas as pd

data = {
    "Name": ["Aman", "Rahul", "Priya", "Ankit", "Neha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 88, 95]
}

df = pd.DataFrame(data)

print("Complete Dataset:")
print(df)

# Selecting a column
print("\nStudent Names:")
print(df["Name"])

# Selecting multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])

# Selecting rows using loc
print("\nFirst Row:")
print(df.loc[0])

# Selecting rows using condition
print("\nStudents Scoring More Than 85:")
print(df[df["Marks"] > 85])

# Sorting data
print("\nSorted According to Marks:")
print(df.sort_values(by="Marks", ascending=False))
