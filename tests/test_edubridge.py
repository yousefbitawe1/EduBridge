import os, sqlite3, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from edubridge import EduBridge

class EduBridgeTest(unittest.TestCase):
    def setUp(self):
        a = self.app = EduBridge()
        t = a.add_user("t", "pw", "teacher"); a.add_user("t2", "pw", "teacher")
        self.s = a.add_user("s", "pw", "student"); a.add_user("s2", "pw", "student")
        p = a.add_user("p", "pw", "parent")
        self.c = a.add_course("Math", t)
        a.enroll(self.s, self.c); a.link_parent(p, self.s)

    def user(self, name):
        return self.app.login(name, "pw")

    def grade(self, who="t", score=90):
        self.app.input_grade(self.user(who), self.s, self.c, "Quiz", score)

    def test_wrong_password_or_user(self):
        self.assertIsNone(self.app.login("s", "bad"))
        self.assertIsNone(self.app.login("nobody", "pw"))

    def test_student_and_parent_see_grade(self):
        self.grade()
        for name in ("s", "p"):
            self.assertEqual(self.app.view_grades(self.user(name), self.s), [("Math", "Quiz", 90.0)])

    def test_others_cannot_view(self):
        for name in ("s2", "t2"):
            with self.assertRaises(PermissionError):
                self.app.view_grades(self.user(name), self.s)

    def test_only_course_teacher_grades(self):
        for name in ("t2", "s"):
            with self.assertRaises(PermissionError):
                self.grade(name)

    def test_invalid_score_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.grade(score=101)

if __name__ == "__main__":
    unittest.main()
