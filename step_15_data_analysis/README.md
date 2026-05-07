# Step 12: Data Analysis Basics

## 🎯 What You'll Learn
- Introduction to numpy for numerical computing
- Using pandas for data manipulation
- Loading and exploring data
- Basic data analysis operations
- Simple visualization with matplotlib

## 📚 Key Concepts

### NumPy Basics
NumPy provides efficient numerical computations:

```python
import numpy as np

# Create arrays
arr = np.array([1, 2, 3, 4, 5])
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# Basic operations
print(arr * 2)          # Element-wise multiplication
print(arr + 10)         # Element-wise addition
print(np.sqrt(arr))     # Square root

# Statistical functions
print(np.mean(arr))     # Average
print(np.median(arr))   # Median
print(np.std(arr))      # Standard deviation
print(np.min(arr))      # Minimum
print(np.max(arr))      # Maximum

# Create special arrays
zeros = np.zeros(5)     # [0. 0. 0. 0. 0.]
ones = np.ones((2, 3))  # [[1. 1. 1.] [1. 1. 1.]]
range_arr = np.arange(0, 10, 2)  # [0 2 4 6 8]
```

### Pandas Basics
Pandas is perfect for working with tabular data:

```python
import pandas as pd

# Create a DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [25, 30, 35, 28],
    "Salary": [50000, 60000, 75000, 65000]
}
df = pd.DataFrame(data)

# Display data
print(df)
print(df.head(2))       # First 2 rows
print(df.tail(1))       # Last 1 row
print(df.info())        # Column info

# Access columns
print(df["Name"])
print(df[["Name", "Age"]])  # Multiple columns

# Access rows
print(df.loc[0])        # Row by label
print(df.iloc[0])       # Row by index

# Filter data
high_earners = df[df["Salary"] > 60000]
young_people = df[df["Age"] < 30]

# Summary statistics
print(df.describe())    # Mean, std, min, max, etc.
print(df["Salary"].mean())
```

### Loading Data from Files
```python
import pandas as pd

# From CSV
df = pd.read_csv("data.csv")

# From Excel
df = pd.read_excel("data.xlsx")

# From JSON
df = pd.read_json("data.json")

# Save to file
df.to_csv("output.csv", index=False)
```

### Data Manipulation
```python
import pandas as pd

# Add a new column
df["Bonus"] = df["Salary"] * 0.1

# Remove a column
df = df.drop("Bonus", axis=1)

# Sort data
df_sorted = df.sort_values("Age", ascending=False)

# Group by and aggregate
salary_by_age = df.groupby("Age")["Salary"].mean()

# Rename columns
df = df.rename(columns={"Name": "Employee"})

# Handle missing values
df = df.dropna()  # Remove rows with missing values
df = df.fillna(0)  # Fill missing values with 0
```

### Basic Visualization
```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Sales": [100, 150, 120, 200]
})

# Line plot
df.plot(x="Month", y="Sales", kind="line")
plt.show()

# Bar chart
df.plot(x="Month", y="Sales", kind="bar")
plt.show()

# Histogram
df["Sales"].plot(kind="hist", bins=5)
plt.show()
```

## 🔑 Key Takeaways
1. ✅ NumPy is for numerical operations on arrays
2. ✅ Pandas is for tabular data analysis
3. ✅ DataFrames have rows and columns like spreadsheets
4. ✅ Use `.loc[]` and `.iloc[]` to access data
5. ✅ `describe()` gives quick statistical overview

## 💾 Common Mistakes to Avoid
- ❌ Forgetting that pandas series are 0-indexed
- ❌ Confusing `.loc[]` (label-based) with `.iloc[]` (index-based)
- ❌ Not checking for missing values with `.isnull()`
- ❌ Modifying dataframe without checking the result
- ❌ Trying to mix numpy arrays and pandas series directly

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
