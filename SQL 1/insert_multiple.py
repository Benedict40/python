import sqlite3

try:
    connection = sqlite3.connect("benedict_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO students (name,email,course,cgpa) VALUES (?,?,?,?)
         """
    student_records = [
        ("kiran"," kiran78@gmail.com","mech",7.8),
        ("chitra","chitra@78gmail.com","AIML",6.9),
        ("prakash","prakash@gmail.com","aids",7.9),
        ("kavin","kavin@gmail.com","aiml",9.8),
        ]
    cursor.executemany(insert_data_query,student_records)
    connection.commit()
    print("All student Records Inserted successfully")
except sqlite3.Error as error :
    print(error)
finally:
    cursor.close()
    connection.close()