class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id

    def display_info(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)

class GraduateStudent(Student):
    def __init__(self,name ,student_id , program_title):
        super().__init__(name,student_id)
        self.program_title= program_title
    
    def display_info(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)
        print("program_title:", self.program_title)


class UndergraduateStudent(Student):
    def __init__(self,name, student_id, major):
        super().__init__(name, student_id,)
        self.major= major
        



        
    
