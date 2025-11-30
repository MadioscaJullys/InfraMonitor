import sys
from database import SessionLocal
# Ensure related models are imported so SQLAlchemy mapper relationships are configured
import domain.roles.roles_model  # noqa: F401
from domain.users.users_repository import get_user_by_email

def main(email):
    db = SessionLocal()
    try:
        user = get_user_by_email(db, email)
        if not user:
            print('NOTFOUND')
            return
        print('FOUND')
        print('id:', user.id)
        print('email:', user.email)
        print('senha_hash:', user.senha)
    finally:
        db.close()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python inspect_user.py email')
        sys.exit(2)
    main(sys.argv[1])
