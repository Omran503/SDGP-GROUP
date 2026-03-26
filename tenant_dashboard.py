from models import Tenant

def tenant_menu(tenant_id):

    tenant = Tenant(tenant_id)

    while True:

        print("\n1 Make Payment")
        print("2 View Payments")
        print("3 Request Maintenance")
        print("4 Exit")

        ch = input("Choice: ")

        if ch == "1":
            amt = float(input("Amount: "))
            late = int(input("Late? 1/0: "))
            tenant.make_payment(amt, late)

        elif ch == "2":
            tenant.view_payments()

        elif ch == "3":
            issue = input("Issue: ")
            tenant.request_maintenance(issue)

        elif ch == "4":
            break

def show_payments():

    table = tk.Toplevel()
    table.title("Payment History")

    tree = ttk.Treeview(table, columns=("Amount","Date"), show="headings")

    tree.heading("Amount", text="Amount (£)")
    tree.heading("Date", text="Date")

    cursor.execute(
        "SELECT amount,date FROM payments WHERE tenant_id=?",
        (uid,)
    )

    data = cursor.fetchall()

    values = []

    for d in data:
        tree.insert("", tk.END, values=d)
        values.append(d[0])

    tree.pack()

    if values:
        import matplotlib.pyplot as plt
        plt.bar(range(len(values)), values)
        plt.title("Payment Graph")
        plt.show()


def view_requests():

    cursor.execute(
        "SELECT issue,status FROM maintenance WHERE tenant_id=?",
        (uid,)
    )

    data = cursor.fetchall()

    msg = ""
    for d in data:
        msg += f"{d[0]} - {d[1]}\n"

    messagebox.showinfo("Requests", msg)

tk.Button(win,text="View Repairs",command=view_requests).pack(pady=5)       