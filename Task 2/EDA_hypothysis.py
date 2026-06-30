import pandas as pd
from scipy import stats

# ==========================================================
# Load Dataset
# ==========================================================

df = pd.read_csv("employee_data.csv")

print("=" * 60)
print("EMPLOYEE DATA HYPOTHESIS TESTING")
print("=" * 60)
print()

# ==========================================================
# HYPOTHESIS 1
# Do employees with more experience earn higher salaries?
# Method: Pearson Correlation
# ==========================================================

exp_salary = df[['years_experience', 'salary']].dropna()

corr, p_value = stats.pearsonr(
    exp_salary['years_experience'],
    exp_salary['salary']
)

print("HYPOTHESIS 1")
print("Do experienced employees earn higher salaries?")
print("-" * 60)
print(f"Records Used : {len(exp_salary)}")
print(f"Correlation  : {corr:.3f}")
print(f"P-value      : {p_value:.4f}")

if p_value < 0.05:
    print("Conclusion   : Significant relationship exists.")
else:
    print("Conclusion   : No significant relationship.")

if abs(corr) >= 0.7:
    strength = "Strong"
elif abs(corr) >= 0.4:
    strength = "Moderate"
else:
    strength = "Weak"

print(f"Relationship : {strength}")
print()

# ==========================================================
# HYPOTHESIS 2
# Is there a salary difference between male and female employees?
# Method: Independent Samples t-test (Welch)
# ==========================================================

gender_salary = df[['gender', 'salary']].dropna()

male_salary = gender_salary[
    gender_salary['gender'] == 'Male'
]['salary']

female_salary = gender_salary[
    gender_salary['gender'] == 'Female'
]['salary']

t_stat, p_val = stats.ttest_ind(
    male_salary,
    female_salary,
    equal_var=False
)

print("HYPOTHESIS 2")
print("Is there a salary difference based on gender?")
print("-" * 60)
print(f"Male Employees   : {len(male_salary)}")
print(f"Female Employees : {len(female_salary)}")
print(f"Male Avg Salary  : {male_salary.mean():,.2f}")
print(f"Female Avg Salary: {female_salary.mean():,.2f}")
print(f"T-statistic      : {t_stat:.3f}")
print(f"P-value          : {p_val:.4f}")

if p_val < 0.05:
    print("Conclusion       : Significant salary difference exists.")
else:
    print("Conclusion       : No significant salary difference.")

print()

# ==========================================================
# HYPOTHESIS 3
# Does training improve performance?
# Method: Pearson Correlation
# ==========================================================

training_perf = df[['training_hours', 'performance_score']].dropna()

corr2, p2 = stats.pearsonr(
    training_perf['training_hours'],
    training_perf['performance_score']
)

print("HYPOTHESIS 3")
print("Do training hours improve performance?")
print("-" * 60)
print(f"Records Used : {len(training_perf)}")
print(f"Correlation  : {corr2:.3f}")
print(f"P-value      : {p2:.4f}")

if p2 < 0.05:
    print("Conclusion   : Significant relationship exists.")
else:
    print("Conclusion   : No significant relationship.")

if abs(corr2) >= 0.7:
    strength = "Strong"
elif abs(corr2) >= 0.4:
    strength = "Moderate"
else:
    strength = "Weak"

print(f"Relationship : {strength}")
print()

# ==========================================================
# SUMMARY STATISTICS
# ==========================================================

print("=" * 60)
print("AVERAGE SALARY BY DEPARTMENT")
print("=" * 60)

summary = (
    df.groupby("department")["salary"]
      .agg(["mean", "median", "count"])
      .round(2)
)

print(summary)

print()
print("=" * 60)
print("Analysis Completed Successfully!")
print("=" * 60)