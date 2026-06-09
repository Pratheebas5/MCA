from database import SessionLocal
from models.comment import Comment
from models.user import User

db = SessionLocal()

# Get Rajesh user
rajesh = db.query(User).filter(User.email == "rajesh@caconsulting.in").first()

if rajesh:
    print(f"Rajesh User ID: {rajesh.id}")
    print(f"Rajesh Email: {rajesh.email}")
    
    # Count all comments by Rajesh
    total_comments = db.query(Comment).filter(Comment.user_id == rajesh.id).count()
    print(f"\nTotal comments in DB for Rajesh: {total_comments}")
    
    # Get all comments
    all_comments = db.query(Comment).filter(Comment.user_id == rajesh.id).all()
    
    print(f"\nFirst 5 comments:")
    for i, comment in enumerate(all_comments[:5], 1):
        print(f"{i}. ID: {comment.id}, Text: {comment.comment_text[:50]}...")
        print(f"   User ID: {comment.user_id}, Consultation ID: {comment.consultation_id}")
else:
    print("Rajesh user not found!")

db.close()
