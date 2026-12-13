import pandas as pd

# Create a sample dataset
data = {

    'Study_Hours': [2, 4, 5, 1, 6, 3, 7, 4],

    'Attendance': [65, 80, 90, 55, 95, 75, 98, 82],

    'Department': ['IT', 'CSE', 'IT', 'ECE', 'CSE', 'ECE', 'IT', 'CSE'],

    'Marks': [55, 72, 88, 45, 92, 68, 96, 78]

}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Display the dataset
print(df)