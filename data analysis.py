import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("students.csv")

# Convert columns
df['math_score'] = pd.to_numeric(df['math_score'], errors='coerce')
df['science_score'] = pd.to_numeric(df['science_score'], errors='coerce')
df['attendance'] = pd.to_numeric(df['attendance'], errors='coerce')

# Replace invalid values
df['science_score'] = df['science_score'].replace(999, np.nan)

# Fill missing values
df['math_score'].fillna(df['math_score'].mean(), inplace=True)
df['science_score'].fillna(df['science_score'].mean(), inplace=True)

# Create average_score
df['average_score'] = (df['math_score'] + df['science_score']) / 2

# Top 5 students
top_students = df.sort_values(by='average_score', ascending=False).head(5)

print("Top 5 Students:")
print(top_students[['name', 'average_score']])

# Correlation
correlation = df['attendance'].corr(df['average_score'])

print("Correlation between attendance and average marks:")
print(correlation)

# Group by gender
gender_avg = df.groupby('gender')[['math_score', 'science_score']].mean()

print("Average Marks by Gender:")
print(gender_avg)