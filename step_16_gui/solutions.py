# Solutions: Step 16 - GUI Programming with Tkinter

import tkinter as tk
from tkinter import messagebox
import random

print("=" * 50)
print("SOLUTION 1: Temperature Converter")
print("=" * 50)

class TemperatureConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Temperature Converter")
        self.root.geometry("400x200")
        
        tk.Label(root, text="Celsius:").pack(pady=5)
        self.entry_c = tk.Entry(root)
        self.entry_c.pack()
        
        tk.Button(root, text="Convert to F", command=self.convert).pack(pady=5)
        
        self.result = tk.Label(root, text="")
        self.result.pack()
    
    def convert(self):
        try:
            celsius = float(self.entry_c.get())
            fahrenheit = (celsius * 9/5) + 32
            self.result.config(text=f"{celsius}°C = {fahrenheit:.2f}°F")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number")

print("TemperatureConverter class created\n")

print("=" * 50)
print("SOLUTION 2: Simple Calculator")
print("=" * 50)

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x300")
        
        tk.Label(root, text="First Number:").pack()
        self.entry1 = tk.Entry(root)
        self.entry1.pack()
        
        tk.Label(root, text="Second Number:").pack()
        self.entry2 = tk.Entry(root)
        self.entry2.pack()
        
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="+", command=self.add).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="-", command=self.subtract).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="*", command=self.multiply).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="/", command=self.divide).pack(side=tk.LEFT, padx=5)
        
        self.result = tk.Label(root, text="", font=("Arial", 14))
        self.result.pack()
    
    def add(self):
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            self.result.config(text=f"{a} + {b} = {a + b}")
        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")
    
    def subtract(self):
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            self.result.config(text=f"{a} - {b} = {a - b}")
        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")
    
    def multiply(self):
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            self.result.config(text=f"{a} * {b} = {a * b}")
        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")
    
    def divide(self):
        try:
            a = float(self.entry1.get())
            b = float(self.entry2.get())
            if b == 0:
                messagebox.showerror("Error", "Cannot divide by zero")
            else:
                self.result.config(text=f"{a} / {b} = {a / b:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Enter valid numbers")

print("SimpleCalculator class created\n")

print("=" * 50)
print("SOLUTION 3: To-Do List")
print("=" * 50)

class TodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x350")
        self.items = []
        
        tk.Label(root, text="To-Do List").pack(pady=10)
        
        entry_frame = tk.Frame(root)
        entry_frame.pack()
        
        self.entry = tk.Entry(entry_frame, width=30)
        self.entry.pack(side=tk.LEFT)
        
        tk.Button(entry_frame, text="Add", command=self.add_item).pack(side=tk.LEFT)
        
        self.listbox = tk.Listbox(root, height=8, width=40)
        self.listbox.pack(pady=10)
        
        tk.Button(root, text="Remove Selected", command=self.remove_item).pack()
    
    def add_item(self):
        item = self.entry.get()
        if item:
            self.items.append(item)
            self.listbox.insert(tk.END, item)
            self.entry.delete(0, tk.END)
    
    def remove_item(self):
        selection = self.listbox.curselection()
        if selection:
            self.listbox.delete(selection[0])
            del self.items[selection[0]]

print("TodoList class created\n")

print("=" * 50)
print("SOLUTION 4: Survey Form")
print("=" * 50)

class SurveyForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Survey Form")
        self.root.geometry("400x350")
        
        tk.Label(root, text="Name:").pack()
        self.entry_name = tk.Entry(root)
        self.entry_name.pack()
        
        tk.Label(root, text="Age:").pack()
        self.entry_age = tk.Entry(root)
        self.entry_age.pack()
        
        tk.Label(root, text="Gender:").pack()
        self.gender_var = tk.StringVar()
        tk.Radiobutton(root, text="Male", variable=self.gender_var, value="Male").pack()
        tk.Radiobutton(root, text="Female", variable=self.gender_var, value="Female").pack()
        tk.Radiobutton(root, text="Other", variable=self.gender_var, value="Other").pack()
        
        self.agree_var = tk.BooleanVar()
        tk.Checkbutton(root, text="I agree to terms", variable=self.agree_var).pack(pady=10)
        
        tk.Button(root, text="Submit", command=self.submit).pack()
        
        self.result = tk.Label(root, text="", justify=tk.LEFT, wraplength=300)
        self.result.pack()
    
    def submit(self):
        name = self.entry_name.get()
        age = self.entry_age.get()
        gender = self.gender_var.get()
        agree = "Yes" if self.agree_var.get() else "No"
        
        result_text = f"Name: {name}\nAge: {age}\nGender: {gender}\nAgree: {agree}"
        self.result.config(text=result_text)

print("SurveyForm class created\n")

print("=" * 50)
print("SOLUTION 5: Color Picker")
print("=" * 50)

class ColorPicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Color Picker")
        self.root.geometry("400x250")
        
        tk.Label(root, text="Red:").pack()
        self.red_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL)
        self.red_scale.pack(fill=tk.X)
        
        tk.Label(root, text="Green:").pack()
        self.green_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL)
        self.green_scale.pack(fill=tk.X)
        
        tk.Label(root, text="Blue:").pack()
        self.blue_scale = tk.Scale(root, from_=0, to=255, orient=tk.HORIZONTAL)
        self.blue_scale.pack(fill=tk.X)
        
        tk.Button(root, text="Show Color", command=self.show_color).pack(pady=10)
        
        self.result = tk.Label(root, text="RGB: (0, 0, 0)")
        self.result.pack()
    
    def show_color(self):
        r = self.red_scale.get()
        g = self.green_scale.get()
        b = self.blue_scale.get()
        self.result.config(text=f"RGB: ({r}, {g}, {b})")

print("ColorPicker class created\n")

print("=" * 50)
print("SOLUTION 6: Password Validator")
print("=" * 50)

class PasswordValidator:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Validator")
        self.root.geometry("400x200")
        
        tk.Label(root, text="Password:").pack()
        self.entry_pwd = tk.Entry(root, show="*")
        self.entry_pwd.pack()
        
        tk.Button(root, text="Check Strength", command=self.check_strength).pack(pady=10)
        
        self.strength = tk.Label(root, text="", font=("Arial", 12))
        self.strength.pack()
    
    def check_strength(self):
        pwd = self.entry_pwd.get()
        length = len(pwd)
        
        if length < 6:
            strength = "Weak"
            color = "red"
        elif length < 10:
            strength = "Medium"
            color = "orange"
        else:
            strength = "Strong"
            color = "green"
        
        self.strength.config(text=f"Strength: {strength}", fg=color)

print("PasswordValidator class created\n")

print("=" * 50)
print("All Solutions Created Successfully")
print("=" * 50)
print("\nTo run these examples, uncomment the class instantiation code")
print("and call root.mainloop() for each window.")
