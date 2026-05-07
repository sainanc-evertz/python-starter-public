# Solutions: Step 12 - Data Analysis

try:
    import numpy as np
    import pandas as pd
    import csv
    
    print("=" * 50)
    print("SOLUTION 1: NumPy")
    print("=" * 50)
    
    arr = np.array([10, 20, 30, 40, 50])
    print(f"Array: {arr}")
    print(f"Mean: {np.mean(arr)}")
    print(f"Median: {np.median(arr)}")
    print(f"Std Dev: {np.std(arr)}")
    
    print("\n" + "=" * 50)
    print("SOLUTION 2: Create DataFrame")
    print("=" * 50)
    
    df = pd.DataFrame({
        "Product": ["A", "B", "C", "D", "E"],
        "Sales": [100, 150, 120, 200, 180],
        "Profit": [20, 30, 25, 40, 35]
    })
    print(df)
    
    print("\n" + "=" * 50)
    print("SOLUTION 3: Filter and Sort")
    print("=" * 50)
    
    products = pd.DataFrame({
        "Name": ["Apple", "Banana", "Cherry", "Date"],
        "Price": [1.50, 0.75, 2.00, 3.50],
        "Stock": [100, 150, 50, 30]
    })
    
    expensive = products[products["Price"] > 1.50]
    print("Products over $1.50:")
    print(expensive)
    
    sorted_df = products.sort_values("Price")
    print("\nSorted by price:")
    print(sorted_df)
    
    print("\n" + "=" * 50)
    print("SOLUTION 4: Totals and Aggregations")
    print("=" * 50)
    
    sales_df = pd.DataFrame({
        "Region": ["North", "South", "East", "West"],
        "Q1": [100, 150, 120, 200],
        "Q2": [120, 160, 130, 210]
    })
    
    sales_df["Total"] = sales_df["Q1"] + sales_df["Q2"]
    print(sales_df)
    print(f"\nTotal across all: {sales_df['Total'].sum()}")
    
    print("\n" + "=" * 50)
    print("SOLUTION 5: Read CSV")
    print("=" * 50)
    
    with open("sales.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Month", "Revenue", "Expenses"])
        writer.writerow(["Jan", 10000, 6000])
        writer.writerow(["Feb", 12000, 7000])
        writer.writerow(["Mar", 15000, 8000])
    
    df = pd.read_csv("sales.csv")
    print(df)
    print(f"\nRevenue summary:")
    print(df["Revenue"].describe())
    
except ImportError:
    print("Install required libraries: pip install numpy pandas")
