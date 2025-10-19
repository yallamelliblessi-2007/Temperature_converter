import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        if var.get() == 1:  # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            label_result.config(text=f"{result:.2f} °F")
        else:  # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            label_result.config(text=f"{result:.2f} °C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Window setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x220")
root.config(bg="#f2f2f2")

# Title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f2f2f2").pack(pady=10)

# Input
tk.Label(root, text="Enter Temperature:", bg="#f2f2f2").pack()
entry_temp = tk.Entry(root, width=15, justify="center", font=("Arial", 12))
entry_temp.pack(pady=5)

# Conversion choice
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="°C → °F", variable=var, value=1, bg="#f2f2f2").pack()
tk.Radiobutton(root, text="°F → °C", variable=var, value=2, bg="#f2f2f2").pack()

# Convert button
tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Result
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f2f2f2", fg="blue")
label_result.pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        if var.get() == 1:  # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            label_result.config(text=f"{result:.2f} °F")
        else:  # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            label_result.config(text=f"{result:.2f} °C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Window setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x220")
root.config(bg="#f2f2f2")

# Title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f2f2f2").pack(pady=10)

# Input
tk.Label(root, text="Enter Temperature:", bg="#f2f2f2").pack()
entry_temp = tk.Entry(root, width=15, justify="center", font=("Arial", 12))
entry_temp.pack(pady=5)

# Conversion choice
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="°C → °F", variable=var, value=1, bg="#f2f2f2").pack()
tk.Radiobutton(root, text="°F → °C", variable=var, value=2, bg="#f2f2f2").pack()

# Convert button
tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Result
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f2f2f2", fg="blue")
label_result.pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        if var.get() == 1:  # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            label_result.config(text=f"{result:.2f} °F")
        else:  # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            label_result.config(text=f"{result:.2f} °C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Window setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x220")
root.config(bg="#f2f2f2")

# Title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f2f2f2").pack(pady=10)

# Input
tk.Label(root, text="Enter Temperature:", bg="#f2f2f2").pack()
entry_temp = tk.Entry(root, width=15, justify="center", font=("Arial", 12))
entry_temp.pack(pady=5)

# Conversion choice
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="°C → °F", variable=var, value=1, bg="#f2f2f2").pack()
tk.Radiobutton(root, text="°F → °C", variable=var, value=2, bg="#f2f2f2").pack()

# Convert button
tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Result
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f2f2f2", fg="blue")
label_result.pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        if var.get() == 1:  # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            label_result.config(text=f"{result:.2f} °F")
        else:  # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            label_result.config(text=f"{result:.2f} °C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Window setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x220")
root.config(bg="#f2f2f2")

# Title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f2f2f2").pack(pady=10)

# Input
tk.Label(root, text="Enter Temperature:", bg="#f2f2f2").pack()
entry_temp = tk.Entry(root, width=15, justify="center", font=("Arial", 12))
entry_temp.pack(pady=5)

# Conversion choice
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="°C → °F", variable=var, value=1, bg="#f2f2f2").pack()
tk.Radiobutton(root, text="°F → °C", variable=var, value=2, bg="#f2f2f2").pack()

# Convert button
tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Result
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f2f2f2", fg="blue")
label_result.pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        temp = float(entry_temp.get())
        if var.get() == 1:  # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            label_result.config(text=f"{result:.2f} °F")
        else:  # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            label_result.config(text=f"{result:.2f} °C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number!")

# Window setup
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("300x220")
root.config(bg="#f2f2f2")

# Title
tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"), bg="#f2f2f2").pack(pady=10)

# Input
tk.Label(root, text="Enter Temperature:", bg="#f2f2f2").pack()
entry_temp = tk.Entry(root, width=15, justify="center", font=("Arial", 12))
entry_temp.pack(pady=5)

# Conversion choice
var = tk.IntVar(value=1)
tk.Radiobutton(root, text="°C → °F", variable=var, value=1, bg="#f2f2f2").pack()
tk.Radiobutton(root, text="°F → °C", variable=var, value=2, bg="#f2f2f2").pack()

# Convert button
tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

# Result
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f2f2f2", fg="blue")
label_result.pack()

root.mainloop()
