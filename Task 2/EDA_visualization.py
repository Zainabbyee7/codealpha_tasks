import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('employee_data.csv')

# Set a nice style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ── CHART 1: Age Distribution ────────────────────────────
plt.figure()
df['age'].hist(bins=20, color='steelblue', edgecolor='white')
plt.title('Age distribution of employees')
plt.xlabel('Age')
plt.ylabel('Number of employees')
plt.savefig('chart_age_distribution.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 2: Salary by Department (Box Plot) ─────────────
plt.figure()
sns.boxplot(data=df, x='department', y='salary', palette='Set2')
plt.title('Salary distribution by department')
plt.xlabel('Department')
plt.ylabel('Salary')
plt.savefig('chart_salary_by_dept.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 3: Experience vs Salary (Scatter Plot) ─────────
plt.figure()
sns.scatterplot(data=df, x='years_experience', y='salary',
                hue='department', alpha=0.6)
plt.title('Experience vs salary')
plt.xlabel('Years of experience')
plt.ylabel('Salary')
plt.savefig('chart_experience_salary.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 4: Turnover by Department (Bar Chart) ──────────
plt.figure()
turnover = df.groupby('department')['left_company'].mean() * 100
turnover.sort_values().plot(kind='barh', color='coral', edgecolor='white')
plt.title('Employee turnover rate by department (%)')
plt.xlabel('Turnover rate (%)')
plt.savefig('chart_turnover.png', dpi=150, bbox_inches='tight')
plt.show()

# ── CHART 5: Correlation Heatmap ─────────────────────────
plt.figure(figsize=(8, 6))
numeric_cols = df.select_dtypes(include='number')
corr = numeric_cols.corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation between all numeric variables')
plt.savefig('chart_correlation.png', dpi=150, bbox_inches='tight')
plt.show()

# ── DETECT OUTLIERS using IQR method ─────────────────────
print("\nOUTLIER DETECTION:")
for col in ['salary', 'age', 'training_hours']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"  {col}: {len(outliers)} outliers found (below {lower:.0f} or above {upper:.0f})")