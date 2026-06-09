from database import SessionLocal
from models.comment import Comment
from models.user import User
from models.consultation import Consultation
from datetime import datetime, timedelta
import random

db = SessionLocal()

# Get Rajesh user
rajesh = db.query(User).filter(User.email == "rajesh@caconsulting.in").first()
if not rajesh:
    print("Rajesh user not found!")
    db.close()
    exit()

# Get consultation
consultation = db.query(Consultation).filter(Consultation.id == 1).first()
if not consultation:
    print("Consultation not found!")
    db.close()
    exit()

# Sample comments for demo
sample_comments = [
    {
        "text": "The proposed increase in CSR threshold to ₹10 crore is a welcome move. This will significantly reduce compliance burden on mid-sized companies while allowing them to focus resources on actual CSR activities rather than administrative overhead.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "We strongly object to the proposed timeline for implementation. MSMEs require at least 12 months transition period to align their CSR policies with the new requirements. The current 6-month window is insufficient.",
        "nature": "Objection",
        "type": "section_specific"
    },
    {
        "text": "Clarification needed: Will the carry-forward provision apply to unspent CSR amounts from previous financial years, or only from the date of notification of these amendments?",
        "nature": "Clarification Sought",
        "type": "overall"
    },
    {
        "text": "The expansion of eligible implementing agencies to include 3+ year NGOs is excellent. However, we suggest adding a requirement for FCRA registration to ensure transparency and accountability.",
        "nature": "Specific Amendment Suggestion",
        "type": "section_specific"
    },
    {
        "text": "Increasing the impact assessment threshold to ₹5 crore is practical and will reduce unnecessary compliance costs. We fully support this amendment.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "The digital dashboard for CSR tracking is a progressive step. However, please ensure it integrates with existing ERP systems to avoid duplicate data entry.",
        "nature": "General Observation",
        "type": "overall"
    },
    {
        "text": "Including climate change mitigation in Schedule VII is timely and necessary. We recommend also adding 'renewable energy promotion' as a separate eligible activity.",
        "nature": "Specific Amendment Suggestion",
        "type": "section_specific"
    },
    {
        "text": "The proposed amendments lack clarity on treatment of ongoing multi-year CSR projects. Please provide specific guidelines on how these will be handled during the transition.",
        "nature": "Clarification Sought",
        "type": "overall"
    },
    {
        "text": "We appreciate the Ministry's effort to modernize CSR regulations. The overall direction is positive and aligns with industry needs.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "Self-assessment for projects under ₹5 crore may lead to inconsistencies. We suggest maintaining third-party assessment but with simplified reporting formats.",
        "nature": "Objection",
        "type": "section_specific"
    }
]

print(f"Adding {len(sample_comments)} sample comments for Rajesh...")

for i, comment_data in enumerate(sample_comments):
    # Create comment with dates spread over last 20 days
    days_ago = random.randint(1, 20)
    
    comment = Comment(
        consultation_id=consultation.id,
        section_id=None,  # All overall for simplicity
        user_id=rajesh.id,
        comment_type=comment_data["type"],
        nature=comment_data["nature"],
        comment_text=comment_data["text"],
        is_analyzed=False,
        created_at=datetime.utcnow() - timedelta(days=days_ago)
    )
    db.add(comment)
    print(f"  ✓ Added comment {i+1}: {comment_data['nature']}")

db.commit()
print(f"\n✅ Successfully added {len(sample_comments)} comments!")
print(f"Total comments for Rajesh: {db.query(Comment).filter(Comment.user_id == rajesh.id).count()}")

db.close()
