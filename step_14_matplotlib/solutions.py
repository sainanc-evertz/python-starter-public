# Solutions: Step 13 - Data Visualization with matplotlib

import matplotlib.pyplot as plt
import random
import math

print("=" * 50)
print("SOLUTION 1: Basic Line Plot")
print("=" * 50)

x = list(range(0, 11))
y = [2*xi + 1 for xi in x]

plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o', color='blue', linewidth=2)
plt.title("Linear Function: y = 2x + 1")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True, alpha=0.3)
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 2: Multiple Line Plots")
print("=" * 50)

x = list(range(1, 11))
y1 = x
y2 = [xi**2 for xi in x]
y3 = [math.sqrt(xi) for xi in x]

plt.figure(figsize=(10, 6))
plt.plot(x, y1, marker='o', label='y = x', linewidth=2)
plt.plot(x, y2, marker='s', label='y = x²', linewidth=2)
plt.plot(x, y3, marker='^', label='y = √x', linewidth=2)
plt.title("Multiple Functions")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 3: Bar Chart")
print("=" * 50)

quarters = ['Q1', 'Q2', 'Q3', 'Q4']
sales = [50000, 65000, 72000, 88000]
colors = ['red', 'blue', 'green', 'orange']

plt.figure(figsize=(10, 6))
bars = plt.bar(quarters, sales, color=colors)
plt.title("Sales by Quarter")
plt.ylabel("Sales ($)")

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
            f'${int(height):,}',
            ha='center', va='bottom')

plt.show()

print("\n" + "=" * 50)
print("SOLUTION 4: Scatter Plot")
print("=" * 50)

random.seed(42)
x_group1 = [random.gauss(50, 10) for _ in range(50)]
y_group1 = [random.gauss(50, 10) for _ in range(50)]

x_group2 = [random.gauss(30, 10) for _ in range(50)]
y_group2 = [random.gauss(70, 10) for _ in range(50)]

plt.figure(figsize=(10, 6))
plt.scatter(x_group1, y_group1, alpha=0.6, s=100, c='red', label='Group 1')
plt.scatter(x_group2, y_group2, alpha=0.6, s=100, c='blue', label='Group 2')
plt.title("Scatter Plot - Two Groups")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 5: Histogram")
print("=" * 50)

data = [random.gauss(100, 15) for _ in range(1000)]

plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='skyblue', edgecolor='black')
plt.title("Distribution of Test Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.axvline(100, color='red', linestyle='--', label='Mean')
plt.legend()
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 6: Pie Chart")
print("=" * 50)

companies = ['Apple', 'Microsoft', 'Google', 'Amazon', 'Meta']
market_share = [25, 20, 18, 22, 15]
colors = ['red', 'blue', 'yellow', 'orange', 'purple']

plt.figure(figsize=(10, 8))
plt.pie(market_share, labels=companies, autopct='%1.1f%%',
        colors=colors, startangle=90)
plt.title("Market Share by Company")
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 7: Subplots")
print("=" * 50)

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Line plot
x = list(range(1, 6))
y = [1, 4, 2, 5, 3]
axes[0, 0].plot(x, y, marker='o', color='blue')
axes[0, 0].set_title("Line Plot")
axes[0, 0].set_xlabel("X")
axes[0, 0].set_ylabel("Y")

# Bar chart
axes[0, 1].bar(['A', 'B', 'C', 'D'], [10, 24, 36, 18], color='green')
axes[0, 1].set_title("Bar Chart")
axes[0, 1].set_ylabel("Values")

# Scatter
random.seed(42)
xs = [random.randint(1, 100) for _ in range(20)]
ys = [random.randint(1, 100) for _ in range(20)]
axes[1, 0].scatter(xs, ys, color='red', alpha=0.6)
axes[1, 0].set_title("Scatter Plot")
axes[1, 0].set_xlabel("X")
axes[1, 0].set_ylabel("Y")

# Histogram
hist_data = [random.gauss(0, 1) for _ in range(1000)]
axes[1, 1].hist(hist_data, bins=30, color='orange', edgecolor='black')
axes[1, 1].set_title("Histogram")
axes[1, 1].set_xlabel("Value")
axes[1, 1].set_ylabel("Frequency")

plt.tight_layout()
plt.show()

print("\n" + "=" * 50)
print("SOLUTION 8: Save Figure")
print("=" * 50)

x = list(range(0, 11))
y = [xi**2 for xi in x]

plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o', color='purple', linewidth=2)
plt.title("Quadratic Function: y = x²")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True, alpha=0.3)

# Save with high DPI
plt.savefig("quadratic_plot.png", dpi=300, bbox_inches='tight')
print("Figure saved as quadratic_plot.png with DPI=300")

plt.show()
