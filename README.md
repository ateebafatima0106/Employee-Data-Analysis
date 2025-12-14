# Employee Data Analysis

## 1. Introduction

This project focuses on analyzing employee attendance and salary data using **Python**, **NumPy**, and **Pandas**. The main purpose of this project is to understand how CSV data can be loaded into a DataFrame and analyzed using basic operations, conditional selection, and saved for future use.

---

## 2. Objectives

The objectives of this project are:

* To read employee data from a CSV file
* To convert CSV data into a Pandas DataFrame
* To perform basic calculations on the data (Total Salary and Bonus)
* To apply conditional selection on DataFrame columns
* To practice NumPy operations using real data
* To save the processed data back into a CSV file

---

## 3. Tools and Technologies Used

* **Python**
* **Pandas** (for DataFrame operations)
* **NumPy** (for numerical calculations)
* **CSV file** (as data source)

---

## 4. Dataset Description

The dataset contains employee attendance and wage information. The following attributes are used:

* **ID**: Unique employee ID
* **Name**: Employee name
* **Days_Worked**: Number of days the employee worked
* **Daily_Wage**: Wage per day

The data is stored in a CSV file named `data.csv`.

---

## 5. Project Workflow with Code Example

### Step 1: Import Libraries and Load CSV

```python
import numpy as np
import pandas as pd

df = pd.read_csv(r'C:\Users\lenovo\Python\Pandas\EmployeeDataAnalysis\data.csv')
print(df.head())
print(df.info())
```

### Step 2: Validate Data

```python
print(df.isnull().sum())  # Check missing values
```

### Step 3: Add Total Salary Column

```python
df['Total_Salary'] = df['Days_Worked'] * df['Daily_Wage']
```

### Step 4: Add Bonus Column

```python
def adding_bonus(days_worked):
    if days_worked >= 28:
        return 2000
    else:
        return 0

df['Bonus'] = df['Days_Worked'].apply(adding_bonus)
```

### Step 5: Conditional Filtering

```python
# Employees with low attendance
print(df[df['Days_Worked'] < 20])

# Employees with total salary in specific range
print(df[(df['Total_Salary'] >= 30000) & (df['Total_Salary'] <= 360000)])
```

### Step 6: Basic Analysis

```python
print('Average Salary:', df['Total_Salary'].mean())
print('Highest Salary:', df['Total_Salary'].max())
print('Lowest Salary:', df['Total_Salary'].min())
```

### Step 7: Save Processed Data to CSV

```python
df.to_csv(r'C:\Users\lenovo\Python\Pandas\EmployeeDataAnalysis\empda.csv', index=False)
```

---

## 6. Results and Analysis

* Employee attendance patterns are analyzed
* Total salaries and bonuses are calculated
* Conditional filtering identifies specific groups of employees
* Average, highest, and lowest salaries provide overall salary statistics

---

## 7. Conclusion

This project demonstrates how CSV data can be analyzed using Pandas and NumPy. It teaches data loading, validation, calculation, conditional filtering, basic analysis, and saving results for further use.

---

## 8. Future Enhancements

* Add graphical analysis using Matplotlib
* Include more employee attributes
* Perform advanced filtering and sorting
* Automate report generation
