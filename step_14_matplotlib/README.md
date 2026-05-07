# Step 13: Data Visualization with matplotlib

## 🎯 What You'll Learn
- Creating various types of plots (line, bar, scatter, histogram)
- Customizing plots (colors, labels, legends)
- Subplots and figure management
- Saving and displaying plots
- Advanced visualization techniques

## 📚 Key Concepts

### What is matplotlib?
matplotlib is a Python library for creating static, animated, and interactive visualizations. It's perfect for:
- Scientific visualizations
- Business presentations
- Data exploration
- Publication-quality figures

### Basic Plot Structure
```python
import matplotlib.pyplot as plt

# Create figure and plot
plt.figure(figsize=(10, 6))
plt.plot([1, 2, 3, 4], [1, 4, 2, 3])
plt.title("My Plot")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.show()
```

### Line Plot
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y, label="Linear")
plt.plot(x, [y**0.5 for y in x], label="Square Root")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()
```

### Bar Plot
```python
categories = ["A", "B", "C", "D"]
values = [10, 24, 36, 18]

plt.bar(categories, values, color="blue")
plt.title("Bar Chart")
plt.ylabel("Values")
plt.show()
```

### Scatter Plot
```python
import random
import matplotlib.pyplot as plt

x = [random.random() for _ in range(100)]
y = [random.random() for _ in range(100)]

plt.scatter(x, y, alpha=0.5)
plt.title("Scatter Plot")
plt.show()
```

### Histogram
```python
import random
import matplotlib.pyplot as plt

data = [random.gauss(0, 1) for _ in range(1000)]

plt.hist(data, bins=30)
plt.title("Distribution")
plt.show()
```

### Subplots
```python
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot([1, 2, 3], [1, 4, 9])
ax1.set_title("Line")

ax2.bar(["A", "B", "C"], [10, 20, 15])
ax2.set_title("Bar")

plt.show()
```

### Customization
```python
plt.plot(x, y, 
    color='red',           # Color
    linewidth=2,           # Line thickness
    linestyle='--',        # Line style (-, --, -., :)
    marker='o',            # Marker style
    markersize=8,          # Marker size
    alpha=0.7)             # Transparency
```

### Saving Figures
```python
plt.savefig("plot.png")      # PNG format
plt.savefig("plot.pdf")      # PDF format
plt.savefig("plot.svg")      # SVG format
```

## Common Plot Types

### 1. Line Plot - Show trends over time
```python
plt.plot(x, y)
```

### 2. Bar Plot - Compare categories
```python
plt.bar(categories, values)
```

### 3. Scatter Plot - Show correlations
```python
plt.scatter(x, y)
```

### 4. Histogram - Show distributions
```python
plt.hist(data, bins=30)
```

### 5. Pie Chart - Show proportions
```python
plt.pie(sizes, labels=labels)
```

### 6. Box Plot - Show statistics
```python
plt.boxplot(data)
```

## 🔑 Key Takeaways
1. ✅ matplotlib creates various plot types
2. ✅ plt.plot(), plt.bar(), plt.scatter() for basic plots
3. ✅ Customize with colors, labels, legends
4. ✅ Use subplots for multiple plots
5. ✅ Save with plt.savefig()
6. ✅ plt.show() displays the plot

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
