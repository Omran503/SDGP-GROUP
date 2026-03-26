import matplotlib.pyplot as plt
from database import cursor

def payment_graph(tenant_id):

    cursor.execute(
        "SELECT amount FROM payments WHERE tenant_id=?",
        (tenant_id,)
    )

    data = cursor.fetchall()

    amounts = [d[0] for d in data]

    plt.plot(amounts)
    plt.title("Payment History")
    plt.show()