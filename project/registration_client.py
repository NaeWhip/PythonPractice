import sqlite3
import pickle
import datetime

from registration_database import RegistrationDatabase
from data_loader import DataLoader
from enrollment import Enrollment

DATABASE_NAME = 'project/registration.db'
STUDENTS_FILE = 'project/data/students.dat'
COURSES_FILE = 'project/data/courses.dat'


ENROLL_STUDENT = 1
VIEW_ALL_STUDENTS = 2
VIEW_ALL_COURSES = 3
VIEW_ALL_ENROLLMENTS = 4
VIEW_STUDENTS_IN_COURSE = 5
VIEW_COURSES_FOR_STUDENT = 6
EXIT = 7


def main():
    # Create the RegistrationDatabase and DataLoader objects
    # Load courses and students data from files to the tables
    
    registration_db = RegistrationDatabase(DATABASE_NAME)
    data_loader = DataLoader(registration_db)

    try:
        load_students(data_loader, registration_db)
        load_courses(data_loader, registration_db)


        # Create a menu loop to allow the user various kinds of operation until exits.
        choice = 0
        while choice != EXIT:
            display_menu()
            choice = read_int("Enter your choice: ")

            if choice == ENROLL_STUDENT:
                enroll_student(registration_db)

            elif choice == VIEW_ALL_STUDENTS:
                view_all_students(registration_db)

            elif choice == VIEW_ALL_COURSES:
                view_all_courses(registration_db)

            elif choice == VIEW_ALL_ENROLLMENTS:
                view_all_enrollments(registration_db)

            elif choice == VIEW_STUDENTS_IN_COURSE:
                view_students_in_course(registration_db)

            elif choice == VIEW_COURSES_FOR_STUDENT:
                view_courses_for_student(registration_db)

            elif choice == EXIT:
                print("Exiting the program.")
                break

            else:
                print("Invalid choice. Please try again.")
                
    finally:
        registration_db.close()  # Close the database connection before exiting


def display_menu():
    # Print the numbered menu of available actions.
    print("\n--- College Registration Menu ---")
    print("1. Enroll a student in a Course")
    print("2. View all students")
    print("3. View all courses")
    print("4. View all enrollments")
    print("5. View students in a course")
    print("6. View courses for a student")
    print("7. Exit")

def read_int(prompt):
    # A utility function shared by all worker function for interger reading and validation.
    # Prompt the user for input and return it as an int, or None if invalid.
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    


def load_students(loader, db):
    # Load STUDENTS_FILE through loader. Print how many records were added
    # and updated. Use try/except statement to catch various error and roll back transaction in error.
    try:
        added, updated = loader.load_students(STUDENTS_FILE)
        print(f"Students loaded: {added} added, {updated} updated.")
    except Exception as e:
        db.rollback()
        print(f"Error loading students: {e}")
    


def load_courses(loader, db):
    # Similar to load_students(loader, db)
    try:
        added, updated = loader.load_courses(COURSES_FILE)
        print(f"Courses loaded: {added} added, {updated} updated.")
    except Exception as e:
        db.rollback()
        print(f"Error loading courses: {e}")


def enroll_student(db):
    # Show the current students and courses.
    view_all_students(db)
    view_all_courses(db)
    # Read a StudentID and CourseID from the user and verify both exist.
    student_id = read_int("Enter the Student ID: ")
    if student_id is None:
        print("Invalid Student ID. Please enter a valid integer.")
        return
    course_id = read_int("Enter the Course ID: ")
    if course_id is None:
        print("Invalid Course ID. Please enter a valid integer.")
        return
    # Add the enrollment and print status message of transaction.

    if not db.student_exists(student_id):
        print(f"Student ID: {student_id} does not exist.")

    elif not db.course_exists(course_id):
        print(f"Course ID: {course_id} does not exist.")

    elif db.enrollment_exists(student_id, course_id):
        print(f"This student is already enrolled in this course.")
        
    else:
        enrollment_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        enrollment = Enrollment(None, student_id, course_id, enrollment_date)
        try:
            db.add_enrollment(enrollment)
            print(f"Student ID: {student_id} enrolled in Course ID: {course_id}.")
        except Exception as e:
            db.rollback()
            print(f"Error enrolling student: {e}")


def view_all_students(db):
    # Print every student in the database.
    print("\n--- Students ---")
    students = db.get_all_students()
    for student in students:
        print(f"Student ID: {student.student_id}, Name: {student.name}, Major: {student.major}")
    print("-" * 26)


def view_all_courses(db):
    # Print every course in the database.
    print("\n--- Courses ---")
    courses = db.get_all_courses()
    for course in courses:
        print(f"ID: {course.course_id}, Title: {course.title}, Dept: {course.department}, Credits: {course.credits}")
    print("-" * 26)


def view_all_enrollments(db):
    # Print every enrollment as "Student: ...   Course: ...".
    print("\n--- Enrollments ---")
    enrollments = db.get_all_enrollments()
    for student_name, course_title in enrollments:
        print(f"Student: {student_name}\t\t\tCourse: {course_title}")
    print("-" * 26)
    

def view_students_in_course(db):
    # Show the courses
    view_all_courses(db)

    # Read a CourseID from the user
    course_id = read_int("Enter the Course ID: ")
    # Print every student enrolled in that course.
    course_title, students = db.get_students_in_course(course_id)
    if course_title is None:
        print(f"Course ID: {course_id} does not exist.")
    else:
        print(f"--- Students in Course: {course_title} ---")

        if students:
            for student_name in students:
                print(f" - {student_name}")
        else:
            print("No students are enrolled in this course.")
    

def view_courses_for_student(db):
    # Show the students
    view_all_students(db)
    # Read a StudentID from the user
    student_id = read_int("Enter the Student ID: ")
    # Print every course that the student is enrolled in.
    student_name, courses = db.get_courses_for_student(student_id)
    if student_name is None:
        print(f"Student ID: {student_id} does not exist.")
    else:
        print(f"--- Courses for Student: {student_name} ---")

        if courses: 
            for course_title in courses:
                print(f" - {course_title}")
        else:
            print("This student is not enrolled in any courses.")


# Execute the main function.
if __name__ == '__main__':
    main()
