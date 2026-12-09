import pandas as pd

# Creating a dictionary
data = {
    "Name": ["Aman", "Rahul", "Priya", "Ankit"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 88]
}

# Creating DataFrame
df = pd.DataFrame(data)

print("Student Data:")
print(df)

# Display first rows
print("\nFirst Two Rows:")
print(df.head(2))

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())
