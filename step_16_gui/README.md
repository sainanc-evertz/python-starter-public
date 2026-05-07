# Step 16: GUI Programming with Tkinter

## 🎯 What You'll Learn
- Creating graphical user interfaces (GUIs)
- Using Tkinter for widgets and windows
- Event handling and callbacks
- Layout management (pack, grid, place)
- Building interactive applications

## 📚 Key Concepts

### What is Tkinter?
Tkinter is Python's standard library for creating graphical user interfaces. It provides:
- Windows and dialogs
- Buttons, labels, text boxes
- Event handling
- Layout management

### Basic Window
```python
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("My Application")
root.geometry("400x300")

# Add content here

# Start the event loop
root.mainloop()
```

### Widgets
```python
import tkinter as tk

root = tk.Tk()

# Label
label = tk.Label(root, text="Hello")
label.pack()

# Button
button = tk.Button(root, text="Click Me", command=on_click)
button.pack()

# Text Entry
entry = tk.Entry(root)
entry.pack()

# Text Area
text = tk.Text(root, height=5, width=20)
text.pack()

root.mainloop()
```

### Event Handling
```python
def on_click():
    print("Button clicked!")

button = tk.Button(root, text="Click", command=on_click)
```

### Layout Management

**Pack Layout:**
```python
widget.pack()               # Side by side
widget.pack(side='left')    # Specific side
widget.pack(fill='x')       # Fill horizontally
```

**Grid Layout:**
```python
widget.grid(row=0, column=0)
widget.grid(row=0, column=1, columnspan=2)
```

**Place Layout:**
```python
widget.place(x=100, y=50, width=200, height=50)
```

### Get Input from User
```python
# From Entry widget
text = entry.get()

# From Text widget
content = text.get("1.0", tk.END)

# From Variable
var = tk.StringVar()
entry = tk.Entry(root, textvariable=var)
value = var.get()
```

### Message Box
```python
from tkinter import messagebox

messagebox.showinfo("Title", "Message")
messagebox.showwarning("Warning", "Warning message")
messagebox.showerror("Error", "Error message")
result = messagebox.askyesno("Question", "Yes or No?")
```

## Common Widgets

### 1. Label
Display static text or images
```python
label = tk.Label(root, text="Hello")
```

### 2. Button
Clickable button with command
```python
button = tk.Button(root, text="Click", command=func)
```

### 3. Entry
Single line text input
```python
entry = tk.Entry(root)
```

### 4. Text
Multi-line text area
```python
text = tk.Text(root, height=10, width=30)
```

### 5. Listbox
List of items
```python
listbox = tk.Listbox(root)
```

### 6. Checkbutton
Toggle option
```python
check = tk.Checkbutton(root, text="Check me")
```

### 7. Radiobutton
Select one from many
```python
radio = tk.Radiobutton(root, text="Option", variable=var, value=1)
```

### 8. Scale
Slider for numeric values
```python
scale = tk.Scale(root, from_=0, to=100)
```

## 🔑 Key Takeaways
1. ✅ Tkinter for Python GUIs
2. ✅ tk.Tk() creates window
3. ✅ Widgets add UI elements
4. ✅ command= parameter for events
5. ✅ .pack(), .grid(), .place() for layout
6. ✅ root.mainloop() starts the app

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
