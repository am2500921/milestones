import unittest
from all_milestones import *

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
    unittest.main()