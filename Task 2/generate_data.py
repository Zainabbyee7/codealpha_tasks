import pandas as pd
import numpy as np

np.random.seed(42)

n = 2000

departments = ['Sales','HR','IT','Marketing','Finance']
cities = ['Lahore','Karachi','Islamabad','Multan','Faisalabad']
genders = ['Male','Female']

data = {
    'employee_id': range(1001,1001+n),

    'age': np.random.randint(22,60,n),

    'gender': np.random.choice(genders,n),

    'department': np.random.choice(departments,n),

    'city': np.random.choice(cities,n),

    'years_experience': np.random.randint(0,30,n),

    'salary': np.random.randint(30000,200000,n),

    'performance_score': np.round(
        np.random.uniform(1,5,n),1
    ),

    'training_hours': np.random.randint(0,120,n),

    'left_company': np.random.choice(
        [0,1],
        n,
        p=[0.75,0.25]
    )
}

df = pd.DataFrame(data)

# Missing values

df.loc[np.random.choice(df.index,80),'salary'] = np.nan

df.loc[np.random.choice(df.index,50),'performance_score'] = np.nan

df.loc[np.random.choice(df.index,30),'training_hours'] = np.nan

# Outliers

df.loc[5,'salary'] = 5000000

df.loc[10,'age'] = 150

df.loc[15,'training_hours'] = -5

df.to_csv('employee_data.csv',index=False)

print("Dataset Created")
print(df.shape)