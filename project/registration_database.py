import sqlite3

from student import Student
from course import Course


class RegistrationDatabase:
    """Handles all SQLite operations for the College Registration System."""

    def __init__(self, db_name='registration.db'):
        self.__conn = sqlite3.connect(db_name)
        self.__conn.execute('PRAGMA foreign_keys = ON')
        self.__cur = self.__conn.cursor()
        self.__create_tables()

    def __create_tables(self):
        # Create the Students, Courses, and Enrollments tables if not already exist. 
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Students (
                StudentID INTEGER PRIMARY KEY,
                Name TEXT NOT NULL,
                Major TEXT NOT NULL
            )
        ''')
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Courses (
                CourseID INTEGER PRIMARY KEY,
                Title TEXT NOT NULL,
                Department TEXT NOT NULL,
                Credits INTEGER NOT NULL
            )
        ''')
        self.__cur.execute('''
            CREATE TABLE IF NOT EXISTS Enrollments (
                EnrollmentID INTEGER PRIMARY KEY AUTOINCREMENT,
                StudentID INTEGER NOT NULL,
                CourseID INTEGER NOT NULL,
                EnrollDate TEXT NOT NULL,
                FOREIGN KEY (StudentID) REFERENCES Students (StudentID),
                FOREIGN KEY (CourseID) REFERENCES Courses (CourseID)
            )
        ''')
        

    # ---------------- Students ----------------

    def add_student(self, student):
        # Insert a new row into the Students table using the given Student object.
        self.__cur.execute('''
            INSERT INTO Students (StudentID, Name, Major)
            VALUES (?, ?, ?)
        ''', (student.get_student_id(), student.get_name(), student.get_major()))
        self.__conn.commit()

    def update_student(self, student):
        # Update the Name and Major columns of the row whose StudentID matches
        # the given Student object.
        self.__cur.execute('''
            UPDATE Students
            SET Name = ?, Major = ?
            WHERE StudentID = ?
        ''', (student.get_name(), student.get_major(), student.get_student_id()))
        

    def student_exists(self, student_id):
        # Return True if a row with this StudentID exists in Students, False otherwise.
        self.__cur.execute('''
            SELECT EXISTS(
                SELECT 1 FROM Students
                WHERE StudentID = ?
            )
        ''', (student_id,))
        return self.__cur.fetchone()[0] == 1    

    def get_all_students(self):
        # Returns a list of Student objects, one per row in Students, ordered by StudentID.
        self.__cur.execute('''
            SELECT StudentID, Name, Major FROM Students
            ORDER BY StudentID
        ''')
        
        return [Student(*row) for row in self.__cur.fetchall()]

    # ---------------- Courses ----------------

    def add_course(self, course):
        # Insert a new row into the Courses table using the given Course object.
        self.__cur.execute('''
            INSERT INTO Courses (CourseID, Title, Department, Credits)
            VALUES (?, ?, ?, ?)
        ''', (course.get_course_id(), course.get_title(), course.get_department(), course.get_credits()))

    def update_course(self, course):
        # Update the Title, Department, and Credits columns of the row whose
        # CourseID matches the given Course object.
        self.__cur.execute('''
            UPDATE Courses
            SET Title = ?, Department = ?, Credits = ?
            WHERE CourseID = ?
        ''', (course.get_title(), course.get_department(), course.get_credits(), course.get_course_id()))

    def course_exists(self, course_id):
        # Return True if a row with this CourseID exists in Courses, False otherwise.
        self.__cur.execute('''
            SELECT EXISTS(
                SELECT 1 FROM Courses
                WHERE CourseID = ?
            )
        ''', (course_id,))
        return self.__cur.fetchone()[0] == 1

    def get_all_courses(self):
        # Return a list of Course objects, one per row in Courses, ordered by CourseID.
        self.__cur.execute('''
            SELECT CourseID, Title, Department, Credits FROM Courses
            ORDER BY CourseID
        ''')
        return [Course(*row) for row in self.__cur.fetchall()]

    # ---------------- Enrollments ----------------

    def add_enrollment(self, enrollment):
        # Insert a new row into the Enrollments table using the given Enrollment
        # object, then commit immediately.
        self.__cur.execute('''
            INSERT INTO Enrollments (StudentID, CourseID, EnrollDate)
            VALUES (?, ?, ?)
        ''', (enrollment.get_student_id(), enrollment.get_course_id(), enrollment.get_enroll_date()))
        self.__conn.commit()

    def enrollment_exists(self, student_id, course_id):
        # Return True if a row with this StudentID and CourseID exists in
        # Enrollments, False otherwise.
        self.__cur.execute('''
            SELECT EXISTS(
                SELECT 1 FROM Enrollments
                WHERE StudentID = ? AND CourseID = ?
            )
        ''', (student_id, course_id))
        return self.__cur.fetchone()[0] == 1 

    def get_all_enrollments(self):
        # Return a list of (student name, course title) tuples, one per row in
        # Enrollments, joined with Students and Courses.
        self.__cur.execute('''
            SELECT s.Name, c.Title
            FROM Enrollments e
            JOIN Students s ON e.StudentID = s.StudentID
            JOIN Courses c ON e.CourseID = c.CourseID
        ''')
        return self.__cur.fetchall()

    def get_students_in_course(self, course_id):
        # Return a (course title, list of student names) tuple for the given
        # CourseID. The title should be None if the course does not exist.
        self.__cur.execute('''
            SELECT Title
            FROM Courses
            WHERE CourseID = ?
        ''', (course_id,))
        result = self.__cur.fetchone()

        if result is None:
            return None, []
        course_title = result[0]
        self.__cur.execute('''
            SELECT Name
            FROM Students
            JOIN Enrollments 
            ON Students.StudentID = Enrollments.StudentID
            WHERE Enrollments.CourseID = ?
        ''', (course_id,))
        students = [row[0] for row in self.__cur.fetchall()]
        return course_title, students

    def get_courses_for_student(self, student_id):
        # Return a (student name, list of course titles) tuple for the given
        # StudentID. The name should be None if the student does not exist.
        self.__cur.execute('''
            SELECT Name
            FROM Students
            WHERE StudentID = ?
        ''', (student_id,))
        result = self.__cur.fetchone()

        if result is None:
            return None, []

        student_name = result[0]
        self.__cur.execute('''
            SELECT c.Title
            FROM Enrollments e
            JOIN Courses c ON e.CourseID = c.CourseID
            WHERE e.StudentID = ?
        ''', (student_id,))
        courses = [row[0] for row in self.__cur.fetchall()]
        return student_name, courses

    # ---------------- Transaction control ----------------

    def commit(self):
        # Commit any pending changes to the database.
        self.__conn.commit()
        

    def rollback(self):
        # Roll back any pending, uncommitted changes to the database.
        self.__conn.rollback()
        

    def close(self):
        # Close the database connection.
        self.__conn.close()
        
