import pandas as pd

df = pd.read_csv('employee_data.csv')

print("DATA QUALITY REPORT")
print("=" * 50)

# 1. Missing values
print("\n1. MISSING VALUES:")
for col in df.columns:
    missing = df[col].isnull().sum()
    if missing > 0:
        print(f"   {col}: {missing} missing ({missing/len(df)*100:.1f}%)")
        print(f"   → Fix: fill with median/mode or drop rows")

# 2. Duplicates
dupes = df.duplicated().sum()
print(f"\n2. DUPLICATE ROWS: {dupes}")
if dupes > 0:
    print("   → Fix: df.drop_duplicates()")

# 3. Wrong/impossible values
print("\n3. IMPOSSIBLE VALUES:")
print(f"   Ages below 18 or above 80: {len(df[(df['age'] < 18) | (df['age'] > 80)])}")
print(f"   Negative training hours: {len(df[df['training_hours'] < 0])}")
print(f"   Salary above 1,000,000: {len(df[df['salary'] > 1000000])}")
print("   → Fix: replace with NaN or remove those rows")

# 4. Wrong data types
print("\n4. DATA TYPE CHECK:")
print(df.dtypes)
print("   → employee_id should be int, not float if it shows as float")

# 5. Inconsistent categories
print("\n5. CATEGORY VALUES:")
print("   Gender unique:", df['gender'].unique())
print("   Department unique:", df['department'].unique())
print("   → Check for typos like 'male' vs 'Male'"),
