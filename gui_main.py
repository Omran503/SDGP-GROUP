import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("pams.db")
cursor = conn.cursor()

def setup():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT,
        role TEXT
    )
    """)

    conn.commit()

setup()

# ---------- LOGIN FUNCTION ----------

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

        if role == "Tenant":
            open_tenant_dashboard(uid)

        elif role == "Admin":
            open_admin_dashboard()

    else:
        messagebox.showerror("Error","Login Failed")


# ---------- TENANT DASHBOARD ----------

def open_tenant_dashboard(uid):

    win = tk.Tk()
    win.title("Tenant Dashboard")

    tk.Label(win,text="Tenant Panel",font=("Arial",20)).pack()

    def make_payment():
        amt = float(amount_entry.get())

        cursor.execute(
            "INSERT INTO payments(tenant_id,amount,late,date) VALUES(?,?,?,date('now'))",
            (uid,amt,0)
        )
        conn.commit()

        messagebox.showinfo("Done","Payment Saved")

    tk.Label(win,text="Amount").pack()
    amount_entry = tk.Entry(win)
    amount_entry.pack()

    tk.Button(win,text="Make Payment",command=make_payment).pack()

    win.mainloop()


# ---------- ADMIN DASHBOARD ----------

def open_admin_dashboard():

    win = tk.Tk()
    win.title("Admin Panel")

    tk.Label(win,text="Admin Panel",font=("Arial",20)).pack()

    def add_tenant():

        name = name_entry.get()
        email = email_entry2.get()

        cursor.execute(
            "INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)",
            (name,email,"123","Tenant")
        )
        conn.commit()

        messagebox.showinfo("Done","Tenant Created")

    tk.Label(win,text="Tenant Name").pack()
    name_entry = tk.Entry(win)
    name_entry.pack()

    tk.Label(win,text="Tenant Email").pack()
    email_entry2 = tk.Entry(win)
    email_entry2.pack()

    tk.Button(win,text="Add Tenant",command=add_tenant).pack()

    win.mainloop()


# ---------- MAIN LOGIN WINDOW ----------

root = tk.Tk()
root.title("PAMS Login")

tk.Label(root,text="Email").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root,text="Password").pack()
pass_entry = tk.Entry(root,show="*")
pass_entry.pack()

tk.Button(root,text="Login",command=login).pack()

root.mainloop()