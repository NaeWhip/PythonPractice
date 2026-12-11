import pickle

from student import Student
from course import Course


class DataLoader:
    """Reads student and course data from pickled .dat files and loads data into
    the database. Existing rows should be updated and new rows inserted.
    Each file load is committed as a single transaction.
    """

    def __init__(self, db):
        self.__db = db

    def load_students(self, file_path):
        # Unpickle the list of (StudentID, Name, Major) tuples from file_path.
        with open(file_path, 'rb') as file:
            student_data = pickle.load(file)
        # Commit once when file is successfully loaded.

        inserted_count = 0
        updated_count = 0

        for student_tuple in student_data:
            student = Student(*student_tuple)
            if self.__db.student_exists(student.get_student_id()):
                self.__db.update_student(student)
                updated_count += 1
            else:
                self.__db.add_student(student)
                inserted_count += 1

        self.__db.commit()
        # Return (inserted_count, updated_count).
        return inserted_count, updated_count
        

    def load_courses(self, file_path):
        # Unpickle the list of (CourseID, Title, Department, Credits) tuples
        with open(file_path, 'rb') as file:
            course_data = pickle.load(file)
        # from file_path. Commit once after the entire file has been processed. 
        # Return(inserted_count, updated_count).

        inserted_count = 0
        updated_count = 0

        for course_tuple in course_data:
            course = Course(*course_tuple)
            if self.__db.course_exists(course.get_course_id()):
                self.__db.update_course(course)
                updated_count += 1
            else:
                self.__db.add_course(course)
                inserted_count += 1

        self.__db.commit()

        return inserted_count, updated_count