import pandas as pd

# Load dataset
df = pd.read_csv("students.csv")

# First 5 rows
print(df.head())

# Data types
print(df.dtypes)

# Missing values
print(df.isnull().sum())

# Convert attendance to numeric
df['attendance'] = pd.to_numeric(df['attendance'], errors='coerce')

# Attendance below 70%
low_attendance = df[df['attendance'] < 70]

print("Students with attendance below 70%:")
print(low_attendance)