import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Prothoma@777",
    database="student_db"
)

cursor = conn.cursor()

print("✅ Connected to database!")

# Add Student Function
def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    sql = "INSERT INTO students VALUES (%s,%s,%s,%s)"
    val = (id, name, age, course)

    cursor.execute(sql, val)
    conn.commit()

    print("✅ Student Added!")

# View Students Function
from prettytable import PrettyTable

def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No records found")
        return

    table = PrettyTable()

    # Change column names according to your table
    table.field_names = ["ID", "Name", "Age" , "Course"]

    for row in records:
        table.add_row(row)

    print(table)
   
# Update Student Function
def update_student():
    id = int(input("Enter ID of student to update: "))

    name = input("Enter new Name: ")
    age = int(input("Enter new Age: "))
    course = input("Enter new Course: ")

    sql = "UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s"

    val = (name, age, course, id)

    cursor.execute(sql, val)
    conn.commit()

    print("✏️ Student Updated Successfully!")

# Delete Student Function
def delete_student():
    id = int(input("Enter ID of student to delete: "))

    sql = "DELETE FROM students WHERE id=%s"

    val = (id,)

    cursor.execute(sql, val)
    conn.commit()

    print("❌ Student Deleted Successfully!")

# Search Student Function
def search_student():
    id = int(input("Enter ID to search: "))

    sql = "SELECT * FROM students WHERE id=%s"
    val = (id,)

    cursor.execute(sql, val)

    result = cursor.fetchone()

    if result:
        print("\n🔍 Student Found:")
        print(result)
    else:
        print("❌ Student not found!")

#Exporting to CSV
import csv

def export_to_csv():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Change column names if your table is different
        writer.writerow(["ID", "Name", "Age" , "Course"])

        for row in records:
            writer.writerow(row)

    print("Data exported successfully to students.csv!")

#Count total students
def count_students():
    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()

    print("\nTotal number of students:", total[0])

#Sort students by name
from prettytable import PrettyTable

def sort_by_name():
    cursor.execute("SELECT * FROM students ORDER BY name")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No records found")
        return

    table = PrettyTable()

    
    table.field_names = ["ID", "Name", "Age" , "Course"]

    for row in records:
        table.add_row(row)

    print("\nStudents Sorted by Name:\n")
    print(table)

#Back-up database
def backup_database():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    file = open("student_backup.txt", "w")

    for row in records:
        file.write(str(row) + "\n")

    file.close()

    print("Backup created successfully in student_backup.txt!")

#Login system for security
def login():
    print("\n===== LOGIN SYSTEM =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == "admin" and password == "1234":
        print("Login Successful!\n")
        return True
    else:
        print("Invalid Username or Password!")
        return False


def menu():
    
    # Title / Logo
    print("\n")
print("====================================")
print("      STUDENT DATABASE SYSTEM")
print("====================================")
print("      Developed by: Prothoma Sen    ")
print("====================================")

# Now call menu
if login():
    menu()
else:
    print("Access Denied!")

# Menu Loop
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Export to CSV")
    print("7. Count Total Students")
    print("8. Sort Students by Name")
    print("9. Backup Database")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        search_student()

    elif choice == "6":
        export_to_csv()

    elif choice == "7":
        count_students()

    elif choice == "8":
        sort_by_name()

    elif choice == "9":
        backup_database()

    elif choice == "10":
        confirm = input("Are you sure you want to exit? (y/n): ")

        if confirm.lower() == "y":
            print("Thank you for using Student Database System!")
            break
        else:
            print("Returning to menu...")

    else:
        print("❌ Invalid Choice!")


# Now call menu
menu()

# Close connection
conn.close() 
