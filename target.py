import pandas as pd

# Step 1: Create Dataset

data = {
    'Study_Hours': [2, 4, 5, 1, None, 3, 7, 4],
    'Attendance': [65, 80, None, 55, 95, 75, 98, 82],
    'Department': ['IT', 'CSE', 'IT', None, 'CSE', 'ECE', 'IT', 'CSE'],
    'Marks': [55, 72, 88, 45, 92, None, 96, 78]
}

df = pd.DataFrame(data)


# Step 2: Handle Missing Values

df['Study_Hours'] = df['Study_Hours'].fillna(df['Study_Hours'].median())

df['Attendance'] = df['Attendance'].fillna(df['Attendance'].median())

df['Marks'] = df['Marks'].fillna(df['Marks'].median())

df['Department'] = df['Department'].fillna(df['Department'].mode()[0])


# Step 3: One-Hot Encoding

df_encoded = pd.get_dummies(
    df,
    columns=['Department'],
    dtype=int
)


# Step 4: Separate Features and Target

X = df_encoded.drop(columns=['Marks'])

y = df_encoded['Marks']


# Step 5: Display Results

print("X Columns (Input Features):")
print(X.columns.tolist())

print("\ny Values (Target):")
print(y.tolist())

print("\nX Dataset:")
print(X)

print("\ny Dataset:")
print(y)