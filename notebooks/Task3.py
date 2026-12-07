#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. NUMPY ---
marks = np.array([
    [78, 85, 90],
    [65, 70, 72],
    [88, 92, 95],
    [55, 60, 58]
])

print("Shape:", marks.shape)
print("Student averages:", np.round(marks.mean(axis=1), 2))
print("Subject averages:", np.round(marks.mean(axis=0), 2))

# Broadcasting +5 grace marks (capped at 100)
grace_marks = np.clip(marks + 5, 0, 100)

# Weighted scores using np.dot (weights: 30%, 30%, 40%)
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(grace_marks, weights)
print("Weighted scores:", weighted_scores)

# Timeit requirement check (run in a Jupyter cell)
# %timeit np.dot(grace_marks, weights)

# --- 2. PANDAS INSPECTION & CLEANING ---
df = pd.read_csv("../data/employees.csv")
print(df.info())
print(df.describe())
print("loc row 0:\n", df.loc[0])
print("iloc rows 0-2:\n", df.iloc[0:2])
print("IT Employees:\n", df[df["department"] == "IT"])
print("IT Employees : ",len(df[df['department']=="IT"]))

# Simulate dirty dataset: 2 missing salaries + 1 duplicate row
dirty_df = df.copy()
dirty_df.loc[1, "salary"] = np.nan
dirty_df.loc[5, "salary"] = np.nan
dirty_df = pd.concat([dirty_df, dirty_df.iloc[[0]]], ignore_index=True)

# Clean: drop duplicates, median fill, enforce types
clean_df = dirty_df.drop_duplicates().copy()
clean_df["salary"] = clean_df["salary"].fillna(clean_df["salary"].median()).astype(float)
clean_df["id"] = clean_df["id"].astype(int)

# Groupby aggregation on original clean dataset
dept_stats = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
).reset_index()
print("\nDepartment Stats:\n", dept_stats)

# Merge with departments.csv
depts = pd.read_csv("../data/departments.csv")
inner_merged = pd.merge(df, depts, on="department", how="inner")
print("\n Inner Join : \n",inner_merged)
left_merged = pd.merge(df, depts, on="department", how="left")
print("\n Left Join : \n ",left_merged)
outer_merged = pd.merge(df, depts, on="department", how="outer")
print("\n Outer Join : \n ",outer_merged)

empty_depts = outer_merged[outer_merged["id"].isna()]["department"].tolist()
print("Outer join - department with no employees:", empty_depts)

# --- 3. MATPLOTLIB (4 CHARTS) ---
# Chart 1: Bar Chart (Average Salary by Department)
plt.figure(figsize=(7, 4))
plt.bar(dept_stats["department"], dept_stats["avg_salary"], color="steelblue", label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/1_bar_avg_salary.png")
plt.show()
plt.close()
# Insight: Finance has the highest average salary (90,000), while Sales has the lowest (41,000).

# Chart 2: Histogram (Salary Distribution)
plt.figure(figsize=(7, 4))
plt.hist(df["salary"], bins=5, color="teal", edgecolor="black", label="Employees")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/2_hist_salary_dist.png")
plt.show()
plt.close()
# Insight: Most employees earn between 45,000 and 75,000, with only one outlier reaching 90,000.

# Chart 3: Scatter Plot (Employee ID vs Salary)
plt.figure(figsize=(7, 4))
plt.scatter(df["id"], df["salary"], color="darkorange", s=80, label="Employee Salary")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/3_scatter_id_salary.png")
plt.show()
plt.close()
# Insight: Salary does not follow a strict linear trend with employee ID, peaking mid-sequence at ID 5.

# Chart 4: Line Chart (Department Budget vs Max Salary)
merged_stats = pd.merge(dept_stats, depts, on="department")
plt.figure(figsize=(7, 4))
plt.plot(merged_stats["department"], merged_stats["max_salary"], marker="o", color="purple", label="Max Salary")
plt.title("Maximum Salary Across Active Departments")
plt.xlabel("Department")
plt.ylabel("Max Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/4_line_max_salary.png")
plt.close()
# Insight: Finance and IT lead in maximum compensation, aligning with their higher departmental budgets.

