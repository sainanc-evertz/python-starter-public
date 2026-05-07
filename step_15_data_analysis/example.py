# Example: Data Analysis with NumPy and Pandas

try:
    import numpy as np
    import pandas as pd
    
    print("=== NUMPY OPERATIONS ===\n")
    
    arr = np.array([1, 2, 3, 4, 5])
    print(f"Array: {arr}")
    print(f"Sum: {np.sum(arr)}")
    print(f"Mean: {np.mean(arr)}")
    print(f"Std Dev: {np.std(arr)}")
    print(f"Min: {np.min(arr)}")
    print(f"Max: {np.max(arr)}")
    
    print("\n=== PANDAS DATAFRAME ===\n")
    
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Age": [25, 30, 35, 28],
        "Salary": [50000, 60000, 75000, 65000]
    })
    
    print(df)
    print(f"\nDataFrame info:")
    print(df.describe())
    
    print(f"\nFilter by age > 28:")
    print(df[df['Age'] > 28])
    
    print(f"\nAverage salary: ${df['Salary'].mean():,.0f}")
    
except ImportError:
    print("Install numpy and pandas: pip install numpy pandas")
