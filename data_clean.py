import pandas as pd
import numpy as np

#loading the dataset
df = pd.read_csv('indian_employee\employee_data_r.csv')

print(df.head())

# check missing value
print("missing value in each column")
print(df.isnull().sum())

# fill missing salary values with mean
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

# fill missing performance rating with median
df['Rating'] = df['Rating'].fillna(df['Rating'].median())

# replace infinite values with NaN
df.replace([np.inf, -np.inf], np.nan, inplace=True)


# fill any other NaNs with column means
df.fillna(df.mean(numeric_only=True), inplace=True)

# drop duplicates
df.drop_duplicates(inplace=True)

#replace negative record
df['Salary'] = np.where(df['Salary'] < 0, df['Salary'].mean(), df['Salary'])


# outlier removal
salary_mean = df['Salary'].mean()
salary_std = df['Salary'].std()
lower_bound = salary_mean - (3 * salary_std)
uper_bound = salary_mean + (3 * salary_std)

#remove rows where salary is too high or to low

df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= uper_bound)]

df.to_csv("clean_indian_employee_data.csv", index=False)

print('data cleaning completed! saved as "clean_indian_employee_data.csv"')


