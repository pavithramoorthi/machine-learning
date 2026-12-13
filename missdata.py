import pandas as pd

# Step 1: Create Dataset with Missing Values

data = {
    'Study_Hours': [2, 4, 5, 1, None, 3, 7, 4],

    'Attendance': [65, 80, None, 55, 95, None, 98, 82],

    'Department': ['IT', 'CSE', 'IT', None, 'CSE', 'ECE', 'IT', 'CSE'],

    'Marks': [55, 72, 88, 45, 92, None, None, 78]
}

df = pd.DataFrame(data)


# Step 2: Display Original Dataset

print("Original Dataset:")
print(df)


# Step 3: Check Missing Values

print("\nMissing Values:")
print(df.isnull().sum())


# Step 4: Calculate Median for Numerical Columns

study_median = df['Study_Hours'].median()

attendance_median = df['Attendance'].median()

marks_median = df['Marks'].median()

print("\nStudy Hours Median:", study_median)

print("Attendance Median:", attendance_median)

print("Marks Median:", marks_median)


# Step 5: Fill Numerical Missing Values

df['Study_Hours'] = df['Study_Hours'].fillna(study_median)

df['Attendance'] = df['Attendance'].fillna(attendance_median)

df['Marks'] = df['Marks'].fillna(marks_median)


# Step 6: Fill Categorical Missing Values

department_mode = df['Department'].mode()[0]

df['Department'] = df['Department'].fillna(department_mode)


# Step 7: Display Cleaned Dataset

print("\nCleaned Dataset:")
print(df)


# Step 8: Check Missing Values Again

print("\nMissing Values After Treatment:")
print(df.isnull().sum())