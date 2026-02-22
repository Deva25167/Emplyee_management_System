import sqlite3

# Connect to database (creates file if not exists)
conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)
""")
conn.commit()

while True:
    print("\n1. Add Employee")
    print("2. View Employees")
    print("3. Update Salary")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Employee
    if choice == "1":
        name = input("Enter name: ")
        dept = input("Enter department: ")
        salary = float(input("Enter salary: "))

        cursor.execute("INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)",
                       (name, dept, salary))
        conn.commit()
        print("Employee added successfully!")

    # View Employees
    elif choice == "2":
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()

        print("\nEmployee List:")
        for row in rows:
            print(row)

    # Update Salary
    elif choice == "3":
        emp_id = int(input("Enter Employee ID: "))
        new_salary = float(input("Enter new salary: "))

        cursor.execute("UPDATE employees SET salary=? WHERE id=?",
                       (new_salary, emp_id))
        conn.commit()
        print("Salary updated successfully!")

    # Delete Employee
    elif choice == "4":
        emp_id = int(input("Enter Employee ID: "))

        cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
        conn.commit()
        print("Employee deleted successfully!")

    # Exit
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")

conn.close()