from database import create_tables, insert_dummy_data
from auth import login
from tenant_dashboard import tenant_menu

create_tables()
insert_dummy_data()

print("=== PAMS SYSTEM ===")

email = input("Email: ")
password = input("Password: ")

user = login(email, password)

if user:

    user_id, role = user

    if role == "Tenant":
        tenant_menu(user_id)

    else:
        print("Admin / Staff panel coming soon")