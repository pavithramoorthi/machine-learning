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

# Step 5: Train-Test Split
split_index = int(len(df_encoded) * 0.75)

train_data = df_encoded.iloc[:split_index]
test_data = df_encoded.iloc[split_index:]

X_train = train_data.drop(columns=['Marks']).copy()
y_train = train_data['Marks']

X_test = test_data.drop(columns=['Marks']).copy()
y_test = test_data['Marks']

# Step 6: Select Numeric Columns
numeric_cols = ['Study_Hours', 'Attendance']

# Step 7: Calculate Training Mean and Standard Deviation
train_mean = X_train[numeric_cols].mean()
train_std = X_train[numeric_cols].std(ddof=0)

# Step 8: Scale Training Data
X_train[numeric_cols] = (
    X_train[numeric_cols] - train_mean
) / train_std

# Step 9: Scale Testing Data
X_test[numeric_cols] = (
    X_test[numeric_cols] - train_mean
) / train_std

# Step 10: Display Results
print("Scaled Training Data:")
print(X_train)

print("\nScaled Testing Data:")
print(X_test)

print("\nTraining Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)