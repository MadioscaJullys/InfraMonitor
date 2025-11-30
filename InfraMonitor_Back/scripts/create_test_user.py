from database import SessionLocal
from domain.users.users_repository import get_user_by_email, create_user
from core.security import create_access_token

def main():
    email = "admin@example.com"
    senha = "Admin123!"
    db = SessionLocal()
    try:
        user = get_user_by_email(db, email)
        if not user:
            user = create_user(db, "Admin", email, senha, None)
            print(f"Created user: id={user.id} email={user.email}")
        else:
            print(f"User already exists: id={user.id} email={user.email}")

        token = create_access_token({"sub": str(user.id), "email": user.email})
        print("Use these credentials to login via the frontend:")
        print(f"  email: {email}")
        print(f"  password: {senha}")
        print("")
        print("Or use this JWT directly as Authorization header:")
        print(f"  Bearer {token}")
    finally:
        db.close()

if __name__ == '__main__':
    main()
