import pandas as pd

# Step 1: Create Dataset
data = {
    'Study_Hours': [2, 4, 5, 1, 4, 3, 7, 4],
    'Attendance': [65, 80, 81, 55, 95, 81, 98, 82],
    'Department': ['IT', 'CSE', 'IT', 'CSE', 'CSE', 'ECE', 'IT', 'CSE'],
    'Marks': [55, 72, 88, 45, 92, 75, 75, 78]
}

df = pd.DataFrame(data)

# Step 2: Encoding
df_encoded = pd.get_dummies(
    df, columns=['Department'], dtype=int
)

# Step 3: Separate X and y
X = df_encoded.drop(columns=['Marks'])
y = df_encoded['Marks']

# Step 4: Shuffle Dataset
df_encoded = df_encoded.sample(frac=1, random_state=42)

# Step 5: Split Dataset
split_index = int(len(df_encoded) * 0.75)

train_data = df_encoded.iloc[:split_index]
test_data = df_encoded.iloc[split_index:]

# Step 6: Separate Training and Testing Data
X_train = train_data.drop(columns=['Marks'])
y_train = train_data['Marks']

X_test = test_data.drop(columns=['Marks'])
y_test = test_data['Marks']

# Step 7: Display Results
print("Training Data:")
print("X_train:", X_train.shape)
print("y_train:", y_train.shape)

print("\nTesting Data:")
print("X_test:", X_test.shape)
print("y_test:", y_test.shape)