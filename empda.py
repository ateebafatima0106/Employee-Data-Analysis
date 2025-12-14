import numpy as np
import pandas as pd

df = pd.read_csv(r"C:\Users\lenovo\Python\Pandas\EmployeeDataAnalysis\data.csv")
print(df.head())
print(df.info())
print(df)

# validating data:

print(df.isnull())
print(df.isnull().sum())

# adding total salary column for each employee:
df["Total_Salary"] = df["Days_Worked"]*df["Daily_Wage"]

# adding bonus for employees whose attendance >= 28 days 
def adding_bonus(days_worked):
    if days_worked >= 28:
        return 2000
    else:
        return 0
    
df["Bonus"] = df["Days_Worked"].apply(adding_bonus)


print(df)

#Filter employees based on: 1- Days worked , 2- Salary range

print(df[df["Days_Worked"] < 20])
print(df[(df["Total_Salary"] >= 30000) & (df["Total_Salary"] <= 360000)])

# BASIC ANALYSIS:
# average salary:
print("Average Salary: ",df["Total_Salary"].mean())
#highest salary:
print("Highest Salary: ",df["Total_Salary"].max())
#lowest salary:
print("Lowest Salary: ",df["Total_Salary"].min())

df.to_csv(r"C:\Users\lenovo\Python\Pandas\EmployeeDataAnalysis\empda.csv",index=False)