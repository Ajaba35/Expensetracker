import tkinter as tk
from tkinter import ttk, messagebox
from expenses.tracker import (
    add_expense,
    list_expenses,
    summary_by_category,
    filter_expenses_by_date,
    save_expenses,
    load_expenses,
)

expenses = load_expenses()


def add_expense_gui():
    try:
        amount = float(amount_entry.get())
        if amount <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Invalid amount (must be positive number)")
        return

    category = category_entry.get().strip()
    if not category:
        messagebox.showerror("Error", "Category cannot be empty")
        return

    description = description_entry.get().strip()
    date = date_entry.get().strip()
    if not date:
        messagebox.showerror("Error", "Date cannot be empty")
        return

    expense = add_expense(expenses, amount, category, description, date)
    save_expenses(expenses)
    messagebox.showinfo("Success", f"Expense added: {expense}")

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)

def show_treeview(title, columns, data):

    window = tk.Toplevel(root)
    window.title(title)
    window.geometry("600x400")

    tree = ttk.Treeview(window, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor=tk.CENTER, width=100)

    for row in data:
        tree.insert("", tk.END, values=row)

    tree.pack(expand=True, fill=tk.BOTH)

    scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

def view_expenses_gui():
    data = []
    for exp in expenses:
        data.append((exp["id"], exp["amount"], exp["category"], exp["description"], exp["date"]))
    show_treeview("All Expenses", ["ID", "Amount", "Category", "Description", "Date"], data)

def summary_gui():
    summary = summary_by_category(expenses)
    data = [(cat, f"{total:.2f}") for cat, total in summary.items()]
    show_treeview("Summary by Category", ["Category", "Total"], data)

def filter_by_date_gui():
    def apply_filter():
        start = start_entry.get().strip()
        end = end_entry.get().strip()
        filtered = filter_expenses_by_date(
            expenses,
            start_date=start if start else None,
            end_date=end if end else None,
        )
        data = [(exp["id"], exp["amount"], exp["category"], exp["description"], exp["date"]) for exp in filtered]
        show_treeview("Filtered Expenses", ["ID", "Amount", "Category", "Description", "Date"], data)

    window = tk.Toplevel(root)
    window.title("Filter by Date")
    window.geometry("300x220")

    ttk.Label(window, text="Start Date (YYYY-MM-DD):").pack(pady=5)
    start_entry = ttk.Entry(window)
    start_entry.pack(pady=5)

    ttk.Label(window, text="End Date (YYYY-MM-DD):").pack(pady=5)
    end_entry = ttk.Entry(window)
    end_entry.pack(pady=5)

    ttk.Button(window, text="Apply Filter", command=apply_filter).pack(pady=10)



root = tk.Tk()
root.title("Expense Tracker")
root.geometry("450x450")
root.resizable(False, False)


style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Helvetica", 11), padding=5)
style.configure("TLabel", font=("Helvetica", 10))
style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"))


input_frame = ttk.Frame(root, padding=10)
input_frame.pack(fill=tk.X)


ttk.Label(input_frame, text="Amount:").pack(anchor=tk.W, pady=2)
amount_entry = ttk.Entry(input_frame)
amount_entry.pack(fill=tk.X, pady=2)

ttk.Label(input_frame, text="Category:").pack(anchor=tk.W, pady=2)
category_entry = ttk.Entry(input_frame)
category_entry.pack(fill=tk.X, pady=2)

ttk.Label(input_frame, text="Description:").pack(anchor=tk.W, pady=2)
description_entry = ttk.Entry(input_frame)
description_entry.pack(fill=tk.X, pady=2)

ttk.Label(input_frame, text="Date (YYYY-MM-DD):").pack(anchor=tk.W, pady=2)
date_entry = ttk.Entry(input_frame)
date_entry.pack(fill=tk.X, pady=2)


button_frame = ttk.Frame(root, padding=10)
button_frame.pack(fill=tk.X)

ttk.Button(button_frame, text="➕ Add Expense", command=add_expense_gui).pack(fill=tk.X, pady=3)
ttk.Button(button_frame, text="📋 View All Expenses", command=view_expenses_gui).pack(fill=tk.X, pady=3)
ttk.Button(button_frame, text="📊 Summary by Category", command=summary_gui).pack(fill=tk.X, pady=3)
ttk.Button(button_frame, text="🗓️ Filter by Date", command=filter_by_date_gui).pack(fill=tk.X, pady=3)
ttk.Button(button_frame, text="❌ Exit", command=root.destroy).pack(fill=tk.X, pady=10)

root.mainloop()