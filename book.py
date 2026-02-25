from db_connection import get_connection

def add_book():
    conn = get_connection()
    cursor = conn.cursor()

    title = input("Enter Title: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")
    copies = int(input("Enter Total Copies: "))

    query = """INSERT INTO Books 
               (Title, AuthorName, Category, TotalCopies, AvailableCopies)
               VALUES (%s, %s, %s, %s, %s)"""

    cursor.execute(query, (title, author, category, copies, copies))
    conn.commit()
    conn.close()

    print("Book Added Successfully!")


def view_books():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Books")
    for row in cursor.fetchall():
        print(row)

    conn.close()