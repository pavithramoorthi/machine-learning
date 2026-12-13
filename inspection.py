import pandas as pd

# Step 1: Create Dataset

data = {
    'Study_Hours': [2, 4, 5, 1, 6, 3, 7, 4],
    'Attendance': [65, 80, 90, 55, 95, 75, 98, 82],
    'Department': ['IT', 'CSE', 'IT', 'ECE', 'CSE', 'ECE', 'IT', 'CSE'],
    'Marks': [55, 72, 88, 45, 92, 68, 96, 78]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)


# Step 2: Dataset Inspection

# 1. Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())


# 2. Check dataset information
print("\nDataset Information:")
df.info()


# 3. Statistical summary
print("\nStatistical Summary:")
print(df.describe())


# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# 5. Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())