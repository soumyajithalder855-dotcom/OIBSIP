import tkinter as tk
from tkinter import messagebox

from bmi import calculate_bmi, bmi_category
from database import create_database, insert_record
from graph import show_graph

create_database()

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("420x420")

tk.Label(root, text="Name").pack()

name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Weight (kg)").pack()

weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (m)").pack()

height_entry = tk.Entry(root)
height_entry.pack()

result = tk.Label(root, text="", font=("Arial", 15))
result.pack(pady=20)


def calculate():

    try:

        name = name_entry.get()

        weight = float(weight_entry.get())

        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = calculate_bmi(weight, height)

        category, color = bmi_category(bmi)

        result.config(
            text=f"BMI : {bmi}\n{category}",
            fg=color
        )

        insert_record(
            name,
            weight,
            height,
            bmi,
            category
        )

    except:

        messagebox.showerror(
            "Error",
            "Enter Valid Inputs"
        )


tk.Button(
    root,
    text="Calculate BMI",
    command=calculate
).pack(pady=10)

tk.Button(
    root,
    text="Show Graph",
    command=lambda: show_graph(name_entry.get())
).pack()

root.mainloop()