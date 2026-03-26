from datetime import datetime
from database import cursor, conn

class Tenant:

    def __init__(self, tenant_id):
        self.id = tenant_id

    def make_payment(self, amount, late):
        cursor.execute(
            "INSERT INTO payments(tenant_id,amount,late,date) VALUES(?,?,?,?)",
            (self.id, amount, late, datetime.now())
        )
        conn.commit()
        print("Payment Recorded")

    def view_payments(self):
        cursor.execute(
            "SELECT amount,late,date FROM payments WHERE tenant_id=?",
            (self.id,)
        )
        rows = cursor.fetchall()

        for r in rows:
            print(r)

    def request_maintenance(self, issue):
        cursor.execute(
            "INSERT INTO maintenance(tenant_id,issue,status,cost) VALUES(?,?,?,?)",
            (self.id, issue, "Pending", 0)
        )
        conn.commit()
        print("Request Submitted")