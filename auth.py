from database import cursor

def login(email, password):

    cursor.execute(
        "SELECT id,role FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    if user:
        print("Login Success")
        return user
    else:
        print("Login Failed")
        return None