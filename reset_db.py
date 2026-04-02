from app import app, db, User, bcrypt

def reset():
    with app.app_context():
        db.drop_all()
        db.create_all()
        # Admin
        admin_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
        admin = User(login_id='admin', password=admin_pw, role='admin')
        db.session.add(admin)
        db.session.commit()
        print("Database reset and Admin created!")

if __name__ == '__main__':
    reset()
