from database import SessionLocal
from models.comment import Comment
from models.user import User

db = SessionLocal()

users = db.query(User).all()
for user in users:
    comment_count = db.query(Comment).filter(Comment.user_id == user.id).count()
    print(f"{user.id}|{user.email}|{comment_count}")

db.close()
