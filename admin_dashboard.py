def assign_apartment():

    aid = int(assign_apartment_entry.get())
    tid = int(assign_tenant_entry.get())

    cursor.execute(
        "UPDATE apartments SET tenant_id=? WHERE id=?",
        (tid,aid)
    )
    conn.commit()

    messagebox.showinfo("Done","Apartment Assigned")

tk.Label(win,text="Apartment ID").pack()
assign_apartment_entry = tk.Entry(win)
assign_apartment_entry.pack()

tk.Label(win,text="Tenant ID").pack()
assign_tenant_entry = tk.Entry(win)
assign_tenant_entry.pack()

tk.Button(win,text="Assign Apartment",command=assign_apartment).pack(pady=5)