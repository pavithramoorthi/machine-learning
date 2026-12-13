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


# Step 2: Apply One-Hot Encoding

df_encoded = pd.get_dummies(
    df,
    columns=['Department'],
    dtype=int
)


# Step 3: Display Encoded Dataset

print("\nEncoded Dataset:")
print(df_encoded.head(8))