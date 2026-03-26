import sqlite3

conn = sqlite3.connect("pams.db")
cursor = conn.cursor()

def create_tables():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tenants(
        id INTEGER PRIMARY KEY,
        ni TEXT,
        occupation TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS apartments(
        id INTEGER PRIMARY KEY,
        city TEXT,
        rooms INTEGER,
        rent REAL,
        occupied INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS payments(
        id INTEGER PRIMARY KEY,
        tenant_id INTEGER,
        amount REAL,
        late INTEGER,
        date TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS maintenance(
        id INTEGER PRIMARY KEY,
        tenant_id INTEGER,
        issue TEXT,
        status TEXT,
        cost REAL
    )
    """)
    


def insert_dummy_data():

    cursor.execute(
        "INSERT OR IGNORE INTO users(id,name,email,password,role) VALUES(1,'Omran','tenant@mail.com','123','Tenant')"
    )

    cursor.execute(
        "INSERT OR IGNORE INTO users(id,name,email,password,role) VALUES(2,'Admin','admin@mail.com','123','Admin')"
    )

    cursor.execute(
        "INSERT OR IGNORE INTO tenants(id,ni,occupation) VALUES(1,'NI123','Student')"
    )

   
    conn.commit()