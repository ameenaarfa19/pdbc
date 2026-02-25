import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ameena@19",   # change this
        database="libraryDB"
    )
    return connection