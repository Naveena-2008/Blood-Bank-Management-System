
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Blood Bank Management System")
root.geometry("1000x700")
root.configure(bg="#fceeee")

donors = []
blood_stock = {
    "A+": 10, "A-": 5,
    "B+": 8, "B-": 4,
    "AB+": 6, "AB-": 3,
    "O+": 12, "O-": 5
}

# Header
header = tk.Label(
    root,
    text="🩸 BLOOD BANK MANAGEMENT SYSTEM",
    font=("Arial", 21, "bold"),
    bg="#a80000",
    fg="white",
    pady=20
)
header.pack(fill="x")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=15, pady=15)

# Donor Registration
donor_tab = tk.Frame(notebook, bg="#fceeee")
notebook.add(donor_tab, text="Donor Registration")

tk.Label(
    donor_tab, text="Donor Registration",
    font=("Arial", 18, "bold"),
    bg="#fceeee", fg="#a80000"
).pack(pady=15)

tk.Label(donor_tab, text="Donor Name", bg="#fceeee").pack()
name_entry = tk.Entry(donor_tab, width=35)
name_entry.pack(pady=5)

tk.Label(donor_tab, text="Age", bg="#fceeee").pack()
age_entry = tk.Entry(donor_tab, width=35)
age_entry.pack(pady=5)

tk.Label(donor_tab, text="Phone Number", bg="#fceeee").pack()
phone_entry = tk.Entry(donor_tab, width=35)
phone_entry.pack(pady=5)

tk.Label(donor_tab, text="Blood Group", bg="#fceeee").pack()
blood_group = ttk.Combobox(
    donor_tab,
    values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    width=32,
    state="readonly"
)
blood_group.pack(pady=5)

donor_list = tk.Listbox(donor_tab, width=95, height=10)
donor_list.pack(pady=15)

def register_donor():
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    phone = phone_entry.get().strip()
    group = blood_group.get()

    if not name or not age or not phone or not group:
        messagebox.showwarning("Warning", "Please enter all details")
        return

    if not name.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Enter a valid name")
        return

    if not age.isdigit() or not 18 <= int(age) <= 65:
        messagebox.showerror("Error", "Enter a valid age (18-65)")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Enter a valid 10-digit phone number")
        return

    donor = {
        "name": name,
        "age": int(age),
        "phone": phone,
        "group": group
    }

    donors.append(donor)

    donor_list.insert(
        tk.END,
        f"{name} | Age: {age} | Phone: {phone} | Blood Group: {group}"
    )

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    blood_group.set("")

    messagebox.showinfo("Success", "Donor registered successfully!")

tk.Button(
    donor_tab,
    text="Register Donor",
    command=register_donor,
    bg="#a80000",
    fg="white",
    width=22
).pack(pady=5)

# Donor Search
search_tab = tk.Frame(notebook, bg="#fceeee")
notebook.add(search_tab, text="Search Donors")

tk.Label(
    search_tab,
    text="Search Donors by Blood Group",
    font=("Arial", 18, "bold"),
    bg="#fceeee",
    fg="#a80000"
).pack(pady=25)

search_group = ttk.Combobox(
    search_tab,
    values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
    width=30,
    state="readonly"
)
search_group.pack(pady=10)

search_results = tk.Listbox(search_tab, width=90, height=15)
search_results.pack(pady=20)

def search_donor():
    group = search_group.get()

    if not group:
        messagebox.showwarning("Warning", "Select a blood group")
        return

    search_results.delete(0, tk.END)
    found = False

    for donor in donors:
        if donor["group"] == group:
            search_results.insert(
                tk.END,
                f"{donor['name']} | Age: {donor['age']} | Group: {group}"
            )
            found = True

    if not found:
        search_results.insert(tk.END, "No registered donors found.")

tk.Button(
    search_tab,
    text="Search",
    command=search_donor,
    bg="#a80000",
    fg="white",
    width=20
).pack()

# Blood Stock Management
stock_tab = tk.Frame(notebook, bg="#fceeee")
notebook.add(stock_tab, text="Blood Stock")

tk.Label(
    stock_tab,
    text="Blood Stock Management",
    font=("Arial", 18, "bold"),
    bg="#fceeee",
    fg="#a80000"
).pack(pady=20)

stock_list = tk.Listbox(stock_tab, width=65, height=12)
stock_list.pack(pady=15)

def refresh_stock():
    stock_list.delete(0, tk.END)

    for group, units in blood_stock.items():
        stock_list.insert(
            tk.END,
            f"Blood Group: {group} | Available Units: {units}"
        )

def add_stock():
    group = stock_group.get()
    units = stock_units.get().strip()

    if not group or not units:
        messagebox.showwarning("Warning", "Enter all details")
        return

    if not units.isdigit() or int(units) <= 0:
        messagebox.showerror("Error", "Enter valid units")
        return

    blood_stock[group] += int(units)
    refresh_stock()

    stock_units.delete(0, tk.END)
    messagebox.showinfo("Success", "Stock updated successfully!")

tk.Label(stock_tab, text="Select Blood Group", bg="#fceeee").pack()
stock_group = ttk.Combobox(
    stock_tab,
    values=list(blood_stock.keys()),
    width=30,
    state="readonly"
)
stock_group.pack(pady=5)

tk.Label(stock_tab, text="Number of Units", bg="#fceeee").pack()
stock_units = tk.Entry(stock_tab, width=33)
stock_units.pack(pady=5)

tk.Button(
    stock_tab,
    text="Add Blood Stock",
    command=add_stock,
    bg="#a80000",
    fg="white",
    width=20
).pack(pady=10)

# Blood Availability
availability_tab = tk.Frame(notebook, bg="#fceeee")
notebook.add(availability_tab, text="Availability")

tk.Label(
    availability_tab,
    text="Check Blood Availability",
    font=("Arial", 18, "bold"),
    bg="#fceeee",
    fg="#a80000"
).pack(pady=30)

check_group = ttk.Combobox(
    availability_tab,
    values=list(blood_stock.keys()),
    width=30,
    state="readonly"
)
check_group.pack(pady=10)

availability_result = tk.Label(
    availability_tab,
    text="Select a blood group",
    font=("Arial", 15, "bold"),
    bg="#fceeee",
    fg="#a80000"
)
availability_result.pack(pady=25)

def check_availability():
    group = check_group.get()

    if not group:
        messagebox.showwarning("Warning", "Select a blood group")
        return

    units = blood_stock[group]

    availability_result.config(
        text=f"{group} Blood Group: {units} Units Available"
    )

tk.Button(
    availability_tab,
    text="Check Availability",
    command=check_availability,
    bg="#a80000",
    fg="white",
    width=22
).pack(pady=10)

# Donation Records
records_tab = tk.Frame(notebook, bg="#fceeee")
notebook.add(records_tab, text="Donation Records")

tk.Label(
    records_tab,
    text="Registered Donor Records",
    font=("Arial", 18, "bold"),
    bg="#fceeee",
    fg="#a80000"
).pack(pady=20)

records_list = tk.Listbox(records_tab, width=95, height=18)
records_list.pack(pady=15)

def refresh_records():
    records_list.delete(0, tk.END)

    for donor in donors:
        records_list.insert(
            tk.END,
            f"{donor['name']} | {donor['phone']} | {donor['group']}"
        )

tk.Button(
    records_tab,
    text="Refresh Records",
    command=refresh_records,
    bg="#a80000",
    fg="white",
    width=20
).pack(pady=10)

refresh_stock()

root.mainloop()
