class Course:
    def __init__(self, course_id, title, department, credits):
        self.course_id = course_id
        self.title = title
        self.department = department
        self.credits = credits

    def get_course_id(self):
        return self.course_id

    def get_title(self):
        return self.title

    def get_department(self):
        return self.department

    def get_credits(self):
        return self.credits

    def __str__(self):
        return (f"ID: {self.course_id}, "
                f"Title: {self.title}, "
                f"Department: {self.department}, "
                f"Credits: {self.credits}")