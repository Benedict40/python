import sqlite3

try :
    # connect to the database
    connection = sqlite3.connect('Benedict_db.db')
    cursor = connection.cursor()
    #select and print data
    cursor.execute("SELECT * from student ")
    print("students in the database:")
    for row in cursor.fetchall():
        print (row)
except sqlite3.Error as e:
    print(f"SQLite error : {e}")
finally :
    if connection :
        connection.close()

