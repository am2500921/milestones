# Student Grade Management System
import os
import unittest


# Milestones 1 and 3: base class
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = [] 

    def add_grades(self, grade):
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades()

    def calculate_average(self):
        if not self.__grades:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if not self.__grades:
            return "No grades"
        average = self.calculate_average()
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("\nStudent Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", round(self.calculate_average(), 2))
        print("Final Grade:", self.calculate_grade())


# Milestone 4: inheritance and overriding
class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        super().display_info()
        print("Program Title:", self.program_title)


# Milestone 5: create objects, add grades and display them
undergraduate = UndergraduateStudent("Salma", "12345", "Computer Engineering")
graduate = GraduateStudent("Omar", "67890", "MSc Robotics")

for grade in [85, 92, 78]:
    undergraduate.add_grades(grade)
for grade in [70, 65, 80]:
    graduate.add_grades(grade)

students = [undergraduate, graduate]
for student in students:
    student.display_info()


# Milestone 6: sort by average, lowest first
def grades_sort(students):
    return sorted(students, key=lambda student: student.calculate_average())


print("\nSorted by average (ascending):")
for student in grades_sort(students):
    print(student.name, round(student.calculate_average(), 2))


# Milestone 7: file handling
def save_students(students, filename="students.txt"):
    # "with" opens the file and closes it automatically
    with open(filename, "w") as file:
        for student in students:
            if isinstance(student, UndergraduateStudent):
                student_type = "Undergraduate"
                extra = student.major
            elif isinstance(student, GraduateStudent):
                student_type = "Graduate"
                extra = student.program_title
            else:
                student_type = "Student"
                extra = ""
            grades = ",".join(str(g) for g in student.get_grades())
            file.write(f"{student_type}|{student.name}|{student.student_id}|{extra}|{grades}\n")


def read_students(filename="students.txt"):
    students = []
    try:
        with open(filename, "r") as file:
            for line in file:
                student_type, name, student_id, extra, grades = line.strip().split("|")
                if student_type == "Undergraduate":
                    student = UndergraduateStudent(name, student_id, extra)
                elif student_type == "Graduate":
                    student = GraduateStudent(name, student_id, extra)
                else:
                    student = Student(name, student_id)
                if grades:
                    for g in grades.split(","):
                        student.add_grades(float(g))
                students.append(student)
    except FileNotFoundError:
        print("File not found:", filename)
    return students


save_students(students)
print("\nStudents read from file:")
for student in read_students():
    student.display_info()


# Milestone 8: test cases
class TestStudentSystem(unittest.TestCase):
    def test_correct_average(self):
        student = Student("Ali", "1")
        for grade in [80, 90, 100]:
            student.add_grades(grade)
        self.assertEqual(student.calculate_average(), 90)

    def test_invalid_grades_rejected(self):
        student = Student("Ali", "1")
        with self.assertRaises(ValueError):
            student.add_grades(-1)
        with self.assertRaises(ValueError):
            student.add_grades(101)
        self.assertEqual(student.get_grades(), [])

    def test_no_grades(self):
        student = Student("Ali", "1")
        self.assertEqual(student.calculate_average(), 0)
        self.assertEqual(student.calculate_grade(), "No grades")

    def test_file_read_correctly(self):
        student = UndergraduateStudent("Mona", "2", "Mechanical")
        student.add_grades(75)
        save_students([student], "test_students.txt")
        loaded = read_students("test_students.txt")
        os.remove("test_students.txt")
        self.assertEqual(loaded[0].name, "Mona")
        self.assertEqual(loaded[0].student_id, "2")
        self.assertEqual(loaded[0].major, "Mechanical")
        self.assertEqual(loaded[0].get_grades(), [75])

    def test_missing_file(self):
        self.assertEqual(read_students("no_such_file.txt"), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)