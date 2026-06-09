from database import SessionLocal
from models.comment import Comment
from models.user import User

db = SessionLocal()

# Check all users and their comment counts
print("All users and their comment counts:\n")

users = db.query(User).all()
for user in users:
    comment_count = db.query(Comment).filter(Comment.user_id == user.id).count()
    print(f"ID: {user.id} | Email: {user.email:30} | Comments: {comment_count}")

print("\n" + "="*70)
print("If you see a user with only 2 comments, you might be logged in as that user!")
print("="*70)

db.close()
