import sqlite3
import csv
conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT,
    marks REAL
)
""")

conn.commit()
print("Database connected successfully!")
students = []


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Student Performance Report")
    print("7. Topper Details")
    print("8. Class Performance")
    print("9. Export Student Details to CSV")
    print("10. Import Students from CSV")
    print("11. Exit")

    choice = input("Enter your choice: ")
    
    # Add Student
    if choice == "1":
        try:
            roll_no = int(input("Enter Roll Number: "))

            if roll_no <= 0:
                print("Invalid Roll Number!")

            else:
                name = input("Enter Student Name: ")

                if name.strip() == "":
                    print("Name cannot be empty!")

                else:
                    marks = float(input("Enter Marks (0-100): "))

                    if marks < 0 or marks > 100:
                        print("Invalid marks! Enter marks between 0 and 100.")

                    else:
                        try:
                            cursor.execute(
                                "INSERT INTO students (roll_no, name, marks) VALUES (?, ?, ?)",
                                (roll_no, name, marks)
                            )
                            conn.commit()
                            print("Student added successfully!")

                        except sqlite3.IntegrityError:
                            print("Roll Number already exists!")

        except ValueError:
            print("Please enter numbers only!")
   
    # View Students

    # View Students
    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        total_students = len(records)
        print("Total Students:", total_students)

        print("----------------------------------------------")
        print("              STUDENT DETAILS")
        print("----------------------------------------------")
        print(f"{'Roll No':<12}{'Name':<15}{'Marks':<10}{'Grade':<10}")
        print("----------------------------------------------")

        if records:
            for student in records:
                marks = student[2]

                if marks >= 90:
                    grade = "A+"
                elif marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 50:
                    grade = "D"
                else:
                    grade = "F"

                print(
                    f"{student[0]:<12}{student[1]:<15}"
                    f"{marks:<10}{grade:<10}"
                )
        else:
            print("No student records found!")

        print("----------------------------------------------")


    # Search Student
        
    # Search Student
    elif choice == "3":
        try:
            roll_no = int(input("Enter Roll Number to search: "))

            if roll_no <= 0:
                print("Invalid Roll Number!")

            else:
                cursor.execute(
                    "SELECT * FROM students WHERE roll_no = ?",
                    (roll_no,)
                )
                student = cursor.fetchone()

                if student:
                    marks = student[2]

                    if marks >= 90:
                        grade = "A+"
                    elif marks >= 80:
                        grade = "A"
                    elif marks >= 70:
                        grade = "B"
                    elif marks >= 60:
                        grade = "C"
                    elif marks >= 50:
                        grade = "D"
                    else:
                        grade = "F"

                    print("STUDENT FOUND")
                    print("Roll Number:", student[0])
                    print("Name:", student[1])
                    print("Marks:", marks)
                    print("Grade:", grade)

                else:
                    print("Student not found!")

        except ValueError:
            print("Please enter numbers only!")

   
    # Update Student

    # Update Student
    elif choice == "4":
        try:
            roll_no = int(input("Enter Roll Number to update: "))

            if roll_no <= 0:
                print("Invalid Roll Number!")

            else:
                cursor.execute(
                    "SELECT * FROM students WHERE roll_no = ?",
                    (roll_no,)
                )
                student = cursor.fetchone()

                if student:
                    print("Existing Student Details:")
                    print("Name:", student[1])
                    print("Marks:", student[2])

                    name = input("Enter New Name: ")

                    if name.strip() == "":
                        print("Name cannot be empty!")

                    else:
                        try:
                            marks = float(input("Enter New Marks (0-100): "))

                            if marks < 0 or marks > 100:
                                print("Invalid marks!")

                            else:
                                cursor.execute(
                                    "UPDATE students SET name = ?, marks = ? WHERE roll_no = ?",
                                    (name, marks, roll_no)
                                )
                                conn.commit()

                                if marks >= 90:
                                    grade = "A+"
                                elif marks >= 80:
                                    grade = "A"
                                elif marks >= 70:
                                    grade = "B"
                                elif marks >= 60:
                                    grade = "C"
                                elif marks >= 50:
                                    grade = "D"
                                else:
                                    grade = "F"

                                print("Student details updated successfully!")
                                print("Updated Grade:", grade)

                        except ValueError:
                            print("Please enter numbers only!")

                else:
                    print("Student not found!")

        except ValueError:
            print("Please enter numbers only!")

    # Delete Student
    elif choice == "5":
        try:
            roll_no = int(input("Enter Roll Number to delete: "))

            if roll_no <= 0:
                print("Invalid Roll Number!")

            else:
                cursor.execute(
                    "SELECT * FROM students WHERE roll_no = ?",
                    (roll_no,)
                )
                student = cursor.fetchone()

                if student:
                    print("Student Details:")
                    print("Roll Number:", student[0])
                    print("Name:", student[1])
                    print("Marks:", student[2])

                    confirm = input(
                        "Are you sure you want to delete? (yes/no): "
                    )

                    if confirm.lower() == "yes":
                        cursor.execute(
                            "DELETE FROM students WHERE roll_no = ?",
                            (roll_no,)
                        )
                        conn.commit()
                        print("Student deleted successfully!")
                    else:
                        print("Student deletion cancelled!")

                else:
                    print("Student not found!")

        except ValueError:
            print("Please enter numbers only!")

                # Student Performance Report
    elif choice == "6":
        cursor.execute("SELECT marks FROM students")
        records = cursor.fetchall()

        if records:
            marks_list = [student[0] for student in records]

            total = len(marks_list)
            highest = max(marks_list)
            lowest = min(marks_list)
            average = sum(marks_list) / total

            print("\n===== STUDENT PERFORMANCE REPORT =====")
            print("Total Students:", total)
            print("Highest Marks:", highest)
            print("Lowest Marks:", lowest)
            print("Average Marks:", round(average, 2))

        else:
            print("No student records found!")

                # Topper Details
    elif choice == "7":
        cursor.execute(
            "SELECT * FROM students ORDER BY marks DESC LIMIT 1"
        )
        topper = cursor.fetchone()

        if topper:
            print("\n===== TOPPER DETAILS =====")
            print("Roll Number:", topper[0])
            print("Name:", topper[1])
            print("Marks:", topper[2])
        else:
            print("No student records found!")

                # Class Performance
    elif choice == "8":
        cursor.execute("SELECT marks FROM students")
        records = cursor.fetchall()

        if records:
            marks_list = [student[0] for student in records]
            average = sum(marks_list) / len(marks_list)

            print("\n===== CLASS PERFORMANCE =====")
            print("Class Average:", round(average, 2))

            if average >= 90:
                print("Class Grade: Excellent")
            elif average >= 80:
                print("Class Grade: Very Good")
            elif average >= 70:
                print("Class Grade: Good")
            else:
                print("Class Grade: Needs Improvement")

        else:
            print("No student records found!")

                # Export Student Details to CSV
    elif choice == "9":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        if records:
            with open("student_details.csv", "w", newline="") as file:
                writer = csv.writer(file)

                writer.writerow(["Roll Number", "Name", "Marks", "Grade"])

                for student in records:
                    marks = student[2]

                    if marks >= 90:
                        grade = "A+"
                    elif marks >= 80:
                        grade = "A"
                    elif marks >= 70:
                        grade = "B"
                    elif marks >= 60:
                        grade = "C"
                    elif marks >= 50:
                        grade = "D"
                    else:
                        grade = "F"

                    writer.writerow([student[0], student[1], marks, grade])

            print("Student details exported successfully!")
            print("File Name: student_details.csv")

        else:
            print("No student records found!")


    # Import Students from CSV
    elif choice == "10":
        try:
            with open("student_details.csv", "r", newline="") as file:
                reader = csv.reader(file)
                next(reader)  # Skip header

                imported = 0

                for row in reader:
                    if len(row) >= 3:
                        roll_no = int(row[0])
                        name = row[1]
                        marks = float(row[2])

                        if roll_no > 0 and name.strip() and 0 <= marks <= 100:
                            try:
                                cursor.execute(
                                    "INSERT INTO students (roll_no, name, marks) VALUES (?, ?, ?)",
                                    (roll_no, name, marks)
                                )
                                imported += 1
                            except sqlite3.IntegrityError:
                                print("Duplicate Roll Number skipped:", roll_no)

                conn.commit()
                print("Students imported successfully!")
                print("Total imported:", imported)

        except FileNotFoundError:
            print("CSV file not found!")
        except ValueError:
            print("Invalid data found in CSV file!")


    # Exit
    elif choice == "11":
        conn.close()
        print("Database closed successfully!")
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please select 1 to 11.")
