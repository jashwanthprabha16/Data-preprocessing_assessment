import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("students.csv")

# Convert math_score to numeric
df['math_score'] = pd.to_numeric(df['math_score'], errors='coerce')

# Remove missing values
math_clean = df['math_score'].dropna()

# Create NumPy array
math_array = np.array(math_clean)

print("Math Score Array:")
print(math_array)

# Statistics
print("Mean:", np.mean(math_array))
print("Median:", np.median(math_array))
print("Maximum:", np.max(math_array))
print("Minimum:", np.min(math_array))

# Normalize scores
normalized_scores = (math_array - np.min(math_array)) / (np.max(math_array) - np.min(math_array))

print("Normalized Scores:")
print(normalized_scores)