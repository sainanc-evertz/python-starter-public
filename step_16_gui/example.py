# Example: GUI Programming with Tkinter

import tkinter as tk
from tkinter import messagebox, simpledialog

print("=== EXAMPLE 1: BASIC WINDOW ===\n")

# Create window
root1 = tk.Tk()
root1.title("Basic Window")
root1.geometry("400x200")

label = tk.Label(root1, text="Hello, GUI!")
label.pack()

root1.after(2000, root1.destroy)  # Close after 2 seconds
root1.mainloop()

print("=== EXAMPLE 2: BUTTON AND LABEL ===\n")

def on_click():
    label2.config(text="Button clicked!")

root2 = tk.Tk()
root2.title("Button Example")
root2.geometry("400x200")

label2 = tk.Label(root2, text="Click the button")
label2.pack(pady=10)

button = tk.Button(root2, text="Click Me", command=on_click)
button.pack()

root2.after(2000, root2.destroy)
root2.mainloop()

print("=== EXAMPLE 3: TEXT INPUT ===\n")

def get_text():
    text = entry.get()
    label3.config(text=f"You entered: {text}")

root3 = tk.Tk()
root3.title("Text Input")
root3.geometry("400x200")

entry = tk.Entry(root3, width=30)
entry.pack(pady=10)

button3 = tk.Button(root3, text="Submit", command=get_text)
button3.pack()

label3 = tk.Label(root3, text="")
label3.pack()

root3.after(2000, root3.destroy)
root3.mainloop()

print("=== EXAMPLE 4: MULTIPLE WIDGETS ===\n")

root4 = tk.Tk()
root4.title("Multiple Widgets")
root4.geometry("400x300")

# Label
tk.Label(root4, text="Simple Calculator").pack(pady=10)

# Entry fields
tk.Label(root4, text="First Number:").pack()
entry4_1 = tk.Entry(root4)
entry4_1.pack()

tk.Label(root4, text="Second Number:").pack()
entry4_2 = tk.Entry(root4)
entry4_2.pack()

# Result label
result_label = tk.Label(root4, text="")
result_label.pack(pady=10)

# Buttons
def add():
    a = float(entry4_1.get())
    b = float(entry4_2.get())
    result_label.config(text=f"Sum: {a + b}")

def multiply():
    a = float(entry4_1.get())
    b = float(entry4_2.get())
    result_label.config(text=f"Product: {a * b}")

button_add = tk.Button(root4, text="Add", command=add)
button_add.pack()

button_mul = tk.Button(root4, text="Multiply", command=multiply)
button_mul.pack()

root4.after(2000, root4.destroy)
root4.mainloop()

print("=== EXAMPLE 5: CHECKBUTTON AND RADIOBUTTON ===\n")

root5 = tk.Tk()
root5.title("Options")
root5.geometry("400x250")

# Checkbutton
var_check = tk.BooleanVar()
check = tk.Checkbutton(root5, text="I agree", variable=var_check)
check.pack(pady=10)

# Radiobutton
var_radio = tk.IntVar()
radio1 = tk.Radiobutton(root5, text="Option A", variable=var_radio, value=1)
radio1.pack()

radio2 = tk.Radiobutton(root5, text="Option B", variable=var_radio, value=2)
radio2.pack()

radio3 = tk.Radiobutton(root5, text="Option C", variable=var_radio, value=3)
radio3.pack()

# Display selected
result5 = tk.Label(root5, text="")
result5.pack(pady=10)

def show_selection():
    agreed = "Yes" if var_check.get() else "No"
    option = var_radio.get()
    result5.config(text=f"Agreed: {agreed}, Option: {option}")

button5 = tk.Button(root5, text="Show Selection", command=show_selection)
button5.pack()

root5.after(2000, root5.destroy)
root5.mainloop()

print("=== EXAMPLE 6: LISTBOX ===\n")

root6 = tk.Tk()
root6.title("Listbox")
root6.geometry("400x300")

tk.Label(root6, text="Select an item:").pack()

listbox = tk.Listbox(root6, height=5, width=30)
listbox.pack()

items = ["Python", "Java", "JavaScript", "C++", "Ruby"]
for item in items:
    listbox.insert(tk.END, item)

def show_selected():
    selection = listbox.curselection()
    if selection:
        result6.config(text=f"Selected: {listbox.get(selection[0])}")

button6 = tk.Button(root6, text="Get Selected", command=show_selected)
button6.pack()

result6 = tk.Label(root6, text="")
result6.pack()

root6.after(2000, root6.destroy)
root6.mainloop()

print("=== EXAMPLE 7: SCALE (SLIDER) ===\n")

root7 = tk.Tk()
root7.title("Scale")
root7.geometry("400x250")

tk.Label(root7, text="Volume:").pack()

scale = tk.Scale(root7, from_=0, to=100, orient=tk.HORIZONTAL, length=300)
scale.pack()

result7 = tk.Label(root7, text="")
result7.pack()

def update_value():
    result7.config(text=f"Volume: {scale.get()}%")

button7 = tk.Button(root7, text="Show Value", command=update_value)
button7.pack()

root7.after(2000, root7.destroy)
root7.mainloop()

print("=== EXAMPLE 8: GRID LAYOUT ===\n")

root8 = tk.Tk()
root8.title("Grid Layout")
root8.geometry("400x250")

# Create a grid layout
tk.Label(root8, text="Name:").grid(row=0, column=0)
entry_name = tk.Entry(root8)
entry_name.grid(row=0, column=1)

tk.Label(root8, text="Email:").grid(row=1, column=0)
entry_email = tk.Entry(root8)
entry_email.grid(row=1, column=1)

tk.Label(root8, text="Age:").grid(row=2, column=0)
entry_age = tk.Entry(root8)
entry_age.grid(row=2, column=1)

def submit_form():
    result8.config(text=f"Name: {entry_name.get()}\nEmail: {entry_email.get()}\nAge: {entry_age.get()}")

button8 = tk.Button(root8, text="Submit", command=submit_form)
button8.grid(row=3, column=0, columnspan=2, pady=10)

result8 = tk.Label(root8, text="", justify=tk.LEFT)
result8.grid(row=4, column=0, columnspan=2)

root8.after(2000, root8.destroy)
root8.mainloop()

print("\n=== All examples completed ===")
