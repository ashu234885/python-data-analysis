import pandas as pd

data = {
    "Name": ["Aman", "Rahul", "Priya", "Ankit", "Neha"],
    "Age": [20, 21, None, 22, 20],
    "Marks": [85, None, 78, 88, 95]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Checking missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Filling missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset After Cleaning:")
print(df)

# Removing duplicate rows
df = df.drop_duplicates()

print("\nFinal Dataset:")
print(df)
