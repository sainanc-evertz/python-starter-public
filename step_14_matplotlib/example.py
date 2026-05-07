# Example: Data Visualization with matplotlib

import matplotlib.pyplot as plt
import random

print("=== LINE PLOT ===\n")

# Simple line plot
x = [1, 2, 3, 4, 5]
y = [1, 4, 2, 3, 5]

plt.figure(figsize=(10, 6))
plt.plot(x, y, marker='o', linestyle='-', color='blue')
plt.title("Simple Line Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.grid(True, alpha=0.3)
plt.show()

print("=== MULTIPLE LINES ===\n")

# Multiple lines on same plot
x = [1, 2, 3, 4, 5]
y1 = [1, 2, 3, 4, 5]
y2 = [1, 4, 9, 16, 25]
y3 = [1, 2, 2, 2, 2]

plt.figure(figsize=(10, 6))
plt.plot(x, y1, marker='o', label='Linear')
plt.plot(x, y2, marker='s', label='Quadratic')
plt.plot(x, y3, marker='^', label='Constant')
plt.title("Multiple Lines")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print("=== BAR PLOT ===\n")

# Bar chart
categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 24, 36, 18, 7]

plt.figure(figsize=(10, 6))
plt.bar(categories, values, color=['red', 'blue', 'green', 'orange', 'purple'])
plt.title("Bar Chart")
plt.ylabel("Values")
plt.show()

print("=== SCATTER PLOT ===\n")

# Scatter plot
random.seed(42)
x_scatter = [random.randint(1, 100) for _ in range(50)]
y_scatter = [random.randint(1, 100) for _ in range(50)]

plt.figure(figsize=(10, 6))
plt.scatter(x_scatter, y_scatter, alpha=0.6, s=100, c='green')
plt.title("Scatter Plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True, alpha=0.3)
plt.show()

print("=== HISTOGRAM ===\n")

# Histogram
data = [random.gauss(100, 15) for _ in range(1000)]

plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='skyblue', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.show()

print("=== PIE CHART ===\n")

# Pie chart
sizes = [30, 25, 20, 15, 10]
labels = ['A', 'B', 'C', 'D', 'E']
colors = ['red', 'blue', 'green', 'orange', 'purple']

plt.figure(figsize=(8, 8))
plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors)
plt.title("Pie Chart")
plt.show()

print("=== SUBPLOTS ===\n")

# Multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Line plot
axes[0, 0].plot([1, 2, 3, 4], [1, 4, 2, 3])
axes[0, 0].set_title("Line Plot")
axes[0, 0].set_xlabel("X")
axes[0, 0].set_ylabel("Y")

# Bar plot
axes[0, 1].bar(['A', 'B', 'C'], [10, 20, 15])
axes[0, 1].set_title("Bar Plot")

# Scatter
axes[1, 0].scatter(range(10), [random.randint(1, 100) for _ in range(10)])
axes[1, 0].set_title("Scatter Plot")

# Histogram
axes[1, 1].hist([random.gauss(0, 1) for _ in range(1000)], bins=30)
axes[1, 1].set_title("Histogram")

plt.tight_layout()
plt.show()

print("=== CUSTOMIZATION ===\n")

# Customized plot
x = range(1, 11)
y = [i**2 for i in x]

plt.figure(figsize=(10, 6))
plt.plot(x, y, 
         color='red',
         linewidth=2,
         linestyle='--',
         marker='o',
         markersize=8,
         alpha=0.7,
         label='y = x²')
plt.title("Customized Plot", fontsize=16, fontweight='bold')
plt.xlabel("X Axis", fontsize=12)
plt.ylabel("Y Axis", fontsize=12)
plt.grid(True, alpha=0.3, linestyle=':')
plt.legend(fontsize=12)
plt.show()

print("=== SAVING FIGURES ===\n")

# Save figure
plt.figure(figsize=(10, 6))
plt.plot([1, 2, 3, 4], [1, 4, 2, 3])
plt.title("Plot to Save")
plt.savefig("my_plot.png", dpi=300, bbox_inches='tight')
print("Plot saved as my_plot.png")
plt.close()

print("\n=== BOX PLOT ===\n")

# Box plot
data = [
    [1, 2, 3, 4, 5],
    [2, 4, 6, 8, 10],
    [1, 1, 2, 5, 10]
]

plt.figure(figsize=(10, 6))
plt.boxplot(data, labels=['Data1', 'Data2', 'Data3'])
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()
