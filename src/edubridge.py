"""EduBridge prototype: role-based login and grades (standard library only)."""
import hashlib, hmac, os, sqlite3

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('student','teacher','parent')),
  salt BLOB NOT NULL, password_hash BLOB NOT NULL);
CREATE TABLE courses(id INTEGER PRIMARY KEY, name TEXT NOT NULL,
  teacher_id INTEGER NOT NULL REFERENCES users(id));
CREATE TABLE enrollments(student_id INTEGER REFERENCES users(id),
  course_id INTEGER REFERENCES courses(id), PRIMARY KEY(student_id, course_id));
CREATE TABLE grades(student_id INTEGER, course_id INTEGER, title TEXT,
  score REAL NOT NULL CHECK(score BETWEEN 0 AND 100),
  PRIMARY KEY(student_id, course_id, title),
  FOREIGN KEY(student_id, course_id) REFERENCES enrollments);
CREATE TABLE guardianships(parent_id INTEGER REFERENCES users(id),
  student_id INTEGER REFERENCES users(id), PRIMARY KEY(parent_id, student_id));
"""

def _hash(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)

class EduBridge:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.executescript(SCHEMA)

    def _run(self, sql, *args):
        with self.db:
            return self.db.execute(sql, args)

    # Setup helpers (admin tasks in the full design)
    def add_user(self, username, password, role):
        salt = os.urandom(16)
        return self._run("INSERT INTO users VALUES(NULL,?,?,?,?)",
                         username, role, salt, _hash(password, salt)).lastrowid

    def add_course(self, name, teacher_id):
        return self._run("INSERT INTO courses VALUES(NULL,?,?)", name, teacher_id).lastrowid

    def enroll(self, student_id, course_id):
        self._run("INSERT INTO enrollments VALUES(?,?)", student_id, course_id)

    def link_parent(self, parent_id, student_id):
        self._run("INSERT INTO guardianships VALUES(?,?)", parent_id, student_id)

    # Use cases
    def login(self, username, password):
        """Return (user_id, role), or None if the credentials are wrong."""
        row = self._run("SELECT id, role, salt, password_hash FROM users WHERE username=?",
                        username).fetchone()
        if row and hmac.compare_digest(row[3], _hash(password, row[2])):
            return row[0], row[1]
        return None

    def input_grade(self, user, student_id, course_id, title, score):
        owns = self._run("SELECT 1 FROM courses WHERE id=? AND teacher_id=?",
                         course_id, user[0]).fetchone()
        if user[1] != "teacher" or not owns:
            raise PermissionError("Only the course teacher can enter grades")
        self._run("INSERT OR REPLACE INTO grades VALUES(?,?,?,?)",
                  student_id, course_id, title, score)

    def view_grades(self, user, student_id):
        uid, role = user
        own = role == "student" and uid == student_id
        child = role == "parent" and self._run(
            "SELECT 1 FROM guardianships WHERE parent_id=? AND student_id=?",
            uid, student_id).fetchone()
        if not (own or child):
            raise PermissionError("Not allowed to view these grades")
        return self._run("""SELECT c.name, g.title, g.score FROM grades g
            JOIN courses c ON c.id = g.course_id WHERE g.student_id=?
            ORDER BY c.name, g.title""", student_id).fetchall()

def demo():
    app = EduBridge()
    t = app.add_user("teacher", "demo-pass", "teacher")
    s = app.add_user("student", "demo-pass", "student")
    c = app.add_course("Software Engineering", t)
    app.enroll(s, c)
    app.input_grade(app.login("teacher", "demo-pass"), s, c, "Midterm", 92)
    print(app.view_grades(app.login("student", "demo-pass"), s))

if __name__ == "__main__":
    demo()
