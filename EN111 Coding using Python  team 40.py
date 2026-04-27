import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# Storage
locations = []
waste_types = []
amounts = []

# Add data function
def add_data():
    location = entry_location.get()
    waste = entry_waste.get()
    amount = entry_amount.get()

    if location == "" or waste == "" or amount == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Amount must be a number")
        return

    locations.append(location)
    waste_types.append(waste)
    amounts.append(amount)

    messagebox.showinfo("Success", "Data added successfully")

    entry_location.delete(0, tk.END)
    entry_waste.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

# View data
def view_data():
    text = ""
    for i in range(len(locations)):
        text += f"{i+1}. {locations[i]} | {waste_types[i]} | {amounts[i]} kg\n"

    messagebox.showinfo("Pollution Records", text if text else "No data")

# Total pollution
def total_pollution():
    total = sum(amounts)
    if total > 100:
        msg = f"Total: {total} kg ⚠️ HIGH POLLUTION"
    else:
        msg = f"Total: {total} kg ✅ Normal"

    messagebox.showinfo("Total Pollution", msg)

# Graph
def show_graph():
    if not locations:
        messagebox.showerror("Error", "No data to display")
        return

    plt.bar(locations, amounts)
    plt.xlabel("Location")
    plt.ylabel("Pollution (kg)")
    plt.title("Land Pollution Monitoring System")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

# Waste summary
def waste_summary():
    plastic = metal = organic = 0

    for i in range(len(waste_types)):
        if waste_types[i].lower() == "plastic":
            plastic += amounts[i]
        elif waste_types[i].lower() == "metal":
            metal += amounts[i]
        elif waste_types[i].lower() == "organic":
            organic += amounts[i]
        elif waste_types[i].lower() == "mixed waste":
            mixedwaste += amounts[i]
        elif waste_types[i].lower() == "mining waste":
            miningmix += amounts[i]
        elif waste_types[i].lower() == "Tailings":
            Tailings += amounts[i]
        elif waste_types[i].lower() == "market waste":
            marketwaste += amounts[i]
        elif waste_types[i].lower() == "Domestic & industrial":
            Domestcindustrial += amounts[i]

    msg = f"Plastic: {plastic} kg\nMetal: {metal} kg\nOrganic: {organic} kg\nMixed waste: {mixedwaste} kg\nTailings: {Tailings} kg"
    messagebox.showinfo("Waste Summary", msg)

# GUI window
root = tk.Tk()
root.title("KUI's - Land Pollution Monitoring System")
root.geometry("400x400")

# Labels & Inputs
tk.Label(root, text="Location").pack()
entry_location = tk.Entry(root)
entry_location.pack()

tk.Label(root, text="Waste Type").pack()
entry_waste = tk.Entry(root)
entry_waste.pack()

tk.Label(root, text="Amount (kg)").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()

# Buttons
tk.Button(root, text="Add Data", command=add_data).pack(pady=5)
tk.Button(root, text="View Data", command=view_data).pack(pady=5)
tk.Button(root, text="Total Pollution", command=total_pollution).pack(pady=5)
tk.Button(root, text="Show Graph", command=show_graph).pack(pady=5)
tk.Button(root, text="Waste Summary", command=waste_summary).pack(pady=5)

# Run app
root.mainloop()