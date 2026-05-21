import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("students.csv")

# Replace incorrect age values
df['age'] = df['age'].replace('twenty', 20)

# Convert columns to numeric
numeric_cols = ['age', 'math_score', 'science_score', 'attendance']

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Replace invalid score 999 with NaN
df['science_score'] = df['science_score'].replace(999, np.nan)

# Fill missing values
df['math_score'].fillna(df['math_score'].mean(), inplace=True)
df['science_score'].fillna(df['science_score'].mean(), inplace=True)
df['attendance'].fillna(df['attendance'].mean(), inplace=True)

# Convert exam_date to datetime
df['exam_date'] = pd.to_datetime(df['exam_date'], errors='coerce')

print(df.info())

# Detect outliers using IQR
def remove_outliers(col):
    Q1 = col.quantile(0.25)
    Q3 = col.quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    return col.where((col >= lower) & (col <= upper))

df['math_score'] = remove_outliers(df['math_score'])
df['science_score'] = remove_outliers(df['science_score'])

# Remove duplicate rows
df = df.drop_duplicates()

print("Cleaned Dataset:")
print(df)