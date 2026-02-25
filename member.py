from db_connection import get_connection
from datetime import date

def add_member():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")

    cursor.execute("""INSERT INTO Members (Name, Email, Phone, JoinDate)
                      VALUES (%s, %s, %s, %s)""",
                   (name, email, phone, date.today()))

    conn.commit()
    conn.close()

    print("Member Added Successfully!")


def view_members():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Members")
    for row in cursor.fetchall():
        print(row)

    conn.close()