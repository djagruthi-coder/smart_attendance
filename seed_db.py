import sqlite3
from flask_bcrypt import Bcrypt
from app import app, DB_PATH, init_db

bcrypt = Bcrypt(app)

def seed():
    # Ensure tables are created
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        db = conn.cursor()
        
        # 1. Admin
        admin_pass = bcrypt.generate_password_hash("admin123").decode('utf-8')
        db.execute("INSERT OR IGNORE INTO users (login_id, password, role) VALUES (?, ?, ?)", 
                   ('admin', admin_pass, 'admin'))
        
        # 2. Teacher
        teacher_pass = bcrypt.generate_password_hash("teacher123").decode('utf-8')
        db.execute("INSERT OR IGNORE INTO users (login_id, password, role) VALUES (?, ?, ?)", 
                   ('teacher@college.com', teacher_pass, 'teacher'))
        db.execute("INSERT OR IGNORE INTO teachers (user_id, name, email) VALUES (last_insert_rowid(), ?, ?)", 
                   ('Dr. Smith', 'teacher@college.com'))
        
        # 3. Student
        student_pass = bcrypt.generate_password_hash("student123").decode('utf-8')
        db.execute("INSERT OR IGNORE INTO users (login_id, password, role) VALUES (?, ?, ?)", 
                   ('CS101', student_pass, 'student'))
        db.execute("INSERT OR IGNORE INTO students (user_id, roll_no, name, class_name) VALUES (last_insert_rowid(), ?, ?, ?)", 
                   ('CS101', 'John Doe', 'CS-3A'))
        
        # 4. Subjects
        db.execute("INSERT OR IGNORE INTO subjects (subject_name) VALUES (?)", ('DBMS',))
        db.execute("INSERT OR IGNORE INTO subjects (subject_name) VALUES (?)", ('Computer Networks',))
        
        # 5. Timetable (Teacher Dr. Smith, Subject DBMS, Class CS-3A, Day Today)
        import datetime
        today = datetime.datetime.now().strftime('%A')
        db.execute("""
            INSERT OR IGNORE INTO timetable (day, time_slot, subject_id, teacher_id, class_name) 
            VALUES (?, ?, (SELECT id FROM subjects WHERE subject_name='DBMS'), (SELECT id FROM teachers WHERE name='Dr. Smith'), 'CS-3A')
        """, (today, '10:00-11:00'))

        # 6. Some default students for the class
        other_students = [('Jane White', 'CS102'), ('Bob Brown', 'CS103'), ('Alice Green', 'CS104')]
        for name, roll in other_students:
            db.execute("INSERT OR IGNORE INTO users (login_id, password, role) VALUES (?, ?, ?)", 
                       (roll, student_pass, 'student'))
            db.execute("INSERT OR IGNORE INTO students (user_id, roll_no, name, class_name) VALUES (last_insert_rowid(), ?, ?, ?)", 
                       (roll, name, 'CS-3A'))
        
        conn.commit()

if __name__ == '__main__':
    seed()
    print("Database seeded successfully!")
