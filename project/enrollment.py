class Enrollment:
    def __init__(self, enrollment_id, student_id, course_id, enroll_date):
        self.enrollment_id = enrollment_id
        self.student_id = student_id
        self.course_id = course_id
        self.enroll_date = enroll_date

    def get_enrollment_id(self):
        return self.enrollment_id

    def get_student_id(self):
        return self.student_id

    def get_course_id(self):
        return self.course_id

    def get_enroll_date(self):
        return self.enroll_date