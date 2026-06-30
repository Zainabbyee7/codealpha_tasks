import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load your dataset
df = pd.read_csv('employee_data.csv')

# ── STEP 1: Basic Structure ──────────────────────────────
print("=" * 50)
print("SHAPE (rows, columns):", df.shape)
print()

print("COLUMN NAMES & DATA TYPES:")
print(df.dtypes)
print()

print("FIRST 5 ROWS:")
print(df.head())
print()

# ── STEP 2: Summary Statistics ──────────────────────────
print("SUMMARY STATISTICS (numbers only):")
print(df.describe())
print()

print("SUMMARY FOR TEXT COLUMNS:")
print(df.describe(include='object'))
print()

# ── STEP 3: Missing Values ───────────────────────────────
print("MISSING VALUES PER COLUMN:")
missing = df.isnull().sum()
missing_pct = (df.isnull().sum() / len(df) * 100).round(2)
missing_df = pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct})
print(missing_df[missing_df['Missing Count'] > 0])
print()

# ── STEP 4: Unique Values in Category Columns ───────────
print("UNIQUE VALUES:")
for col in ['department', 'city', 'gender', 'left_company']:
    print(f"  {col}: {df[col].value_counts().to_dict()}")