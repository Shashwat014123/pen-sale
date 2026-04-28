import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("TkAgg")

#data
pens = ["Ballpoint", "Ink", "Gel"]

#main window
root = tk.Tk()
root.title("Pen Profit Visualizer")
root.geometry("900x650")
root.configure(bg="#d32f2f")

title = tk.Label(
    root,
    text="Pen Profit Visualizer",
    font=("Helvetica", 18, "bold"),
    bg="#ff0000",
    fg="white"
)
title.place(x=300, y=10)

#input frame
input_frame = tk.LabelFrame(
    root,
    text="Pen Sales Information",
    font=("Arial", 12, "bold"),
    bg="#fc3636",
    fg="white"
)
input_frame.place(x=30, y=60, width=400, height=220)

entries = {}

for i, pen in enumerate(pens):
    tk.Label(input_frame, text=pen, bg="#fc3636", fg="white").place(x=10, y=20 + i*60)

    tk.Label(input_frame, text="Sold", bg="#fc3636", fg="white").place(x=100, y=20 + i*60)
    tk.Label(input_frame, text="Cost", bg="#fc3636", fg="white").place(x=180, y=20 + i*60)
    tk.Label(input_frame, text="Price", bg="#fc3636", fg="white").place(x=260, y=20 + i*60)

    sold = tk.Entry(input_frame, width=6)
    cost = tk.Entry(input_frame, width=6)
    price = tk.Entry(input_frame, width=6)

    sold.place(x=140, y=20 + i*60)
    cost.place(x=220, y=20 + i*60)
    price.place(x=310, y=20 + i*60)

    sold.insert(0, "0")
    cost.insert(0, "0")
    price.insert(0, "0")

    entries[pen] = {"sold": sold, "cost": cost, "price": price}

#treeview
tree_frame = tk.LabelFrame(
    root,
    text="📊 Profit Table",
    font=("Arial", 12, "bold"),
    bg="#fa9879",
    fg="white"
)
tree_frame.place(x=470, y=60, width=380, height=220)

tree = ttk.Treeview(
    tree_frame,
    columns=("Pen", "Sold", "Profit"),
    show="headings",
    height=8
)

tree.heading("Pen", text="Pen Type")
tree.heading("Sold", text="Sold")
tree.heading("Profit", text="Profit / Loss ($)")

tree.column("Pen", width=120)
tree.column("Sold", width=80)
tree.column("Profit", width=150)

tree.place(x=0, y=0, width=360, height=180)

#summary
result_frame = tk.LabelFrame(
    root,
    text="📈 Summary",
    font=("Arial", 12, "bold"),
    bg="#f45d49",
    fg="white"
)
result_frame.place(x=30, y=320, width=820, height=200)

result_text = tk.Text(result_frame, font=("Arial", 11))
result_text.place(x=10, y=10, width=800, height=150)

#calculate function
def calculate():
    tree.delete(*tree.get_children())
    result_text.delete("1.0", tk.END)

    profits = {}
    total_profit = 0

    try:
        for pen in pens:
            sold = int(entries[pen]["sold"].get())
            cost = float(entries[pen]["cost"].get())
            price = float(entries[pen]["price"].get())

            profit = round((price - cost) * sold, 2)
            profits[pen] = profit
            total_profit += profit

            tree.insert("", "end", values=(pen, sold, f"${profit}"))

        result_text.insert(tk.END, f"Total Profit / Loss: ${total_profit}\n")

        #bar chart
        labels = list(profits.keys())
        values = list(profits.values())
        colors = ["blue", "green", "orange"]

        plt.figure(figsize=(8,5))
        plt.bar(labels, values, color=colors)
        plt.title("Profit / Loss Pen Sale")
        plt.xlabel("Pen Types")
        plt.ylabel("Profit / Loss ($)")
        plt.grid(axis='y')
        plt.tight_layout()
        plt.show()

    except ValueError:
        messagebox.showerror("Enter valid numbers.")

#button
btn = tk.Button(
    root,
    text="🔍 Calculate Profit",
    command=calculate,
    bg="#f05634",
    fg="white",
    font=("Arial", 12, "bold")
)
btn.place(x=500, y=300)

#run mainloop
root.mainloop()