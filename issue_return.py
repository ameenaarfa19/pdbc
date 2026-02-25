from db_connection import get_connection
from datetime import date

def issue_book():
    conn = get_connection()
    cursor = conn.cursor()

    member_id = int(input("Enter Member ID: "))
    book_id = int(input("Enter Book ID: "))

    cursor.execute("SELECT AvailableCopies FROM Books WHERE BookID = %s", (book_id,))
    available = cursor.fetchone()

    if available and available[0] > 0:
        cursor.execute("""INSERT INTO Issue (MemberID, BookID, IssueDate, DueDate)
                          VALUES (%s, %s, %s, DATE_ADD(%s, INTERVAL 7 DAY))""",
                       (member_id, book_id, date.today(), date.today()))

        cursor.execute("""UPDATE Books
                          SET AvailableCopies = AvailableCopies - 1
                          WHERE BookID = %s""",
                       (book_id,))

        conn.commit()
        print("Book Issued Successfully!")
    else:
        print("Book Not Available!")

    conn.close()


def return_book():
    conn = get_connection()
    cursor = conn.cursor()

    issue_id = int(input("Enter Issue ID: "))

    cursor.execute("SELECT BookID, DueDate FROM Issue WHERE IssueID = %s", (issue_id,))
    result = cursor.fetchone()

    if result:
        book_id, due_date = result
        return_date = date.today()
        fine = 0

        if return_date > due_date:
            days_late = (return_date - due_date).days
            fine = days_late * 10

        cursor.execute("""INSERT INTO ReturnBook (IssueID, ReturnDate, Fine)
                          VALUES (%s, %s, %s)""",
                       (issue_id, return_date, fine))

        cursor.execute("""UPDATE Books
                          SET AvailableCopies = AvailableCopies + 1
                          WHERE BookID = %s""",
                       (book_id,))

        conn.commit()
        print("Book Returned! Fine:", fine)
    else:
        print("Invalid Issue ID!")

    conn.close()