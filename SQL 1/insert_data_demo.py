import sqlite3

try:
    connection = sqlite3.connect("benedict_db.db")
    cursor = connection.cursor()
    insert_data_query = """
     INSERT INTO  students(name,email,course,cgpa)VALUES (?,?,?,?)
     """
    student_data = ("benedict","benedict20@gmaill.com","B.tech","8.9")
    cursor.execute(insert_data_query,student_data)
    connection.commit()
    print("student data inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()