from sqlalchemy.orm import Session
from database import SessionLocal
from models.user import User
from models.comment import Comment

def debug_db():
    db = SessionLocal()
    email = "rajesh@caconsulting.in"
    user = db.query(User).filter(User.email == email).first()
    
    if user:
        print(f"User Found: ID={user.id}")
        print(f"Name: '{user.full_name}'")
        print(f"Org: '{user.organization_name}'")
        print(f"Role: '{user.role}'")
        
        comments = db.query(Comment).filter(Comment.user_id == user.id).all()
        print(f"Total Comments: {len(comments)}")
        for c in comments:
            print(f" - [{c.id}] {c.nature}: {c.comment_text[:50]}...")
    else:
        print(f"User {email} not found!")
        
    # Check if there are ANY comments
    total_comments = db.query(Comment).count()
    print(f"Total comments in DB: {total_comments}")
    
    db.close()

if __name__ == "__main__":
    debug_db()
