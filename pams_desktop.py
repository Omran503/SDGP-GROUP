import tkinter as tk
from tkinter import messagebox
import sqlite3
import matplotlib.pyplot as plt
from tkinter import ttk

conn = sqlite3.connect("pams.db")
cursor = conn.cursor()

# ---------- DATABASE SETUP ----------

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT UNIQUE,
password TEXT,
role TEXT)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS apartments(
id INTEGER PRIMARY KEY AUTOINCREMENT,
city TEXT,
rooms INTEGER,
rent REAL,
tenant_id INTEGER)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS payments(
id INTEGER PRIMARY KEY AUTOINCREMENT,
tenant_id INTEGER,
amount REAL,
late INTEGER,
date TEXT)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS maintenance(
id INTEGER PRIMARY KEY AUTOINCREMENT,
tenant_id INTEGER,
issue TEXT,
status TEXT)
""")

conn.commit()

# ---------- LOGIN ----------

def login():

    email = email_entry.get()
    password = pass_entry.get()

    cursor.execute(
        "SELECT id,role FROM users WHERE email=? AND password=?",
        (email,password)
    )

    user = cursor.fetchone()

    if user:

        uid, role = user
        root.destroy()

        if role == "Admin":
            admin_dashboard()

        elif role == "Tenant":
            tenant_dashboard(uid)

    else:
        messagebox.showerror("Error","Login Failed")

# ---------- ADMIN DASHBOARD ----------

def admin_dashboard():

    win = tk.Tk()
    win.title("Admin Panel")
    win.geometry("400x400")

    tk.Label(win,text="Admin Dashboard",font=("Arial",20)).pack()

    def add_tenant():
        name = name_entry.get()
        email = email_entry2.get()

        cursor.execute(
            "INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)",
            (name,email,"123","Tenant")
        )
        conn.commit()

        messagebox.showinfo("Done","Tenant Added")

    def add_apartment():
        city = city_entry.get()
        rooms = int(room_entry.get())
        rent = float(rent_entry.get())

        cursor.execute(
            "INSERT INTO apartments(city,rooms,rent) VALUES(?,?,?)",
            (city,rooms,rent)
        )
        conn.commit()

        messagebox.showinfo("Done","Apartment Added")

    tk.Label(win,text="Tenant Name").pack()
    name_entry = tk.Entry(win)
    name_entry.pack()

    tk.Label(win,text="Tenant Email").pack()
    email_entry2 = tk.Entry(win)
    email_entry2.pack()

    tk.Button(win,text="Add Tenant",command=add_tenant).pack(pady=5)

    tk.Label(win,text="City").pack()
    city_entry = tk.Entry(win)
    city_entry.pack()

    tk.Label(win,text="Rooms").pack()
    room_entry = tk.Entry(win)
    room_entry.pack()

    tk.Label(win,text="Rent").pack()
    rent_entry = tk.Entry(win)
    rent_entry.pack()

    tk.Button(win,text="Add Apartment",command=add_apartment).pack(pady=5)

    win.mainloop()

# ---------- TENANT DASHBOARD ----------

def tenant_dashboard(uid):

    win = tk.Tk()
    win.title("Tenant Panel")
    win.geometry("400x400")

    tk.Label(win,text="Tenant Dashboard",font=("Arial",20)).pack()

    def make_payment():

        amt = float(amount_entry.get())

        cursor.execute(
            "INSERT INTO payments(tenant_id,amount,late,date) VALUES(?,?,?,date('now'))",
            (uid,amt,0)
        )
        conn.commit()

        messagebox.showinfo("Done","Payment Recorded")

    def request_maintenance():

        issue = issue_entry.get()

        cursor.execute(
            "INSERT INTO maintenance(tenant_id,issue,status) VALUES(?,?,?)",
            (uid,issue,"Pending")
        )
        conn.commit()

        messagebox.showinfo("Done","Request Sent")

    def show_payments():

        cursor.execute(
            "SELECT amount,date FROM payments WHERE tenant_id=?",
            (uid,)
        )

        data = cursor.fetchall()

        text = ""
        values = []

        for d in data:
            text += f"{d[0]} £ on {d[1]}\n"
            values.append(d[0])

        messagebox.showinfo("Payments",text)

        if values:
            plt.plot(values)
            plt.title("Payment History")
            plt.show()

    tk.Label(win,text="Amount").pack()
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    tk.Button(win,text="Make Payment",command=make_payment).pack(pady=5)

    tk.Label(win,text="Maintenance Issue").pack()
    issue_entry = tk.Entry(win)
    issue_entry.pack()

    tk.Button(win,text="Request Repair",command=request_maintenance).pack(pady=5)

    tk.Button(win,text="View Payments + Graph",command=show_payments).pack(pady=10)

    win.mainloop()

# ---------- LOGIN WINDOW ----------

root = tk.Tk()
root.title("PAMS Login")
root.geometry("300x200")

tk.Label(root,text="Email").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root,text="Password").pack()
pass_entry = tk.Entry(root,show="*")
pass_entry.pack()

tk.Button(root,text="Login",command=login).pack(pady=10)

root.mainloop()