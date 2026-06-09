from database import SessionLocal
from models.comment import Comment
from models.user import User
from models.consultation import Consultation
from datetime import datetime, timedelta
import random

db = SessionLocal()

# Get Rajesh user - VERIFY IT EXISTS
rajesh = db.query(User).filter(User.email == "rajesh@caconsulting.in").first()
if not rajesh:
    print("ERROR: Rajesh user not found!")
    db.close()
    exit(1)

print(f"✓ Found Rajesh: ID={rajesh.id}, Email={rajesh.email}")

# Get consultation
consultation = db.query(Consultation).filter(Consultation.id == 1).first()
if not consultation:
    print("ERROR: Consultation not found!")
    db.close()
    exit(1)

print(f"✓ Found Consultation: ID={consultation.id}")

# Check existing comments
existing_count = db.query(Comment).filter(Comment.user_id == rajesh.id).count()
print(f"✓ Existing comments for Rajesh: {existing_count}")

# Comprehensive sample comments
sample_comments = [
    {"text": "The proposed increase in CSR threshold to ₹10 crore is a welcome move. This will significantly reduce compliance burden on mid-sized companies.", "nature": "Support", "type": "overall"},
    {"text": "We strongly object to the proposed timeline for implementation. MSMEs require at least 12 months transition period.", "nature": "Objection", "type": "section_specific"},
    {"text": "Clarification needed: Will the carry-forward provision apply to unspent CSR amounts from previous financial years?", "nature": "Clarification Sought", "type": "overall"},
    {"text": "The expansion of eligible implementing agencies to include 3+ year NGOs is excellent. However, we suggest adding FCRA registration requirement.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "Increasing the impact assessment threshold to ₹5 crore is practical and will reduce unnecessary compliance costs. We fully support this.", "nature": "Support", "type": "overall"},
    {"text": "The digital dashboard for CSR tracking is a game-changer. Real-time tracking will significantly improve transparency.", "nature": "Support", "type": "overall"},
    {"text": "Including climate change mitigation in Schedule VII is timely and necessary. We recommend also adding 'renewable energy promotion'.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "The proposed amendments lack clarity on treatment of ongoing multi-year CSR projects. Please provide specific guidelines.", "nature": "Clarification Sought", "type": "overall"},
    {"text": "We appreciate the Ministry's effort to modernize CSR regulations. The overall direction is positive and aligns with industry needs.", "nature": "Support", "type": "overall"},
    {"text": "Self-assessment for projects under ₹5 crore may lead to inconsistencies. We suggest maintaining third-party assessment.", "nature": "Objection", "type": "section_specific"},
    {"text": "The 3-year track record requirement for NGOs is too restrictive. Suggest reducing to 2 years with additional due diligence.", "nature": "Specific Amendment Suggestion", "type": "overall"},
    {"text": "Excellent move to include climate change mitigation. However, please define what qualifies to avoid greenwashing.", "nature": "General Observation", "type": "section_specific"},
    {"text": "The carry-forward provision is welcome but needs caps. Unlimited carry-forward could lead to companies deferring CSR spending.", "nature": "Objection", "type": "overall"},
    {"text": "We fully endorse the increased threshold. This will free up ₹500+ crore annually for smaller companies to invest in growth.", "nature": "Support", "type": "overall"},
    {"text": "Please clarify the transition mechanism for companies currently below the new ₹10 crore threshold.", "nature": "Clarification Sought", "type": "overall"},
    {"text": "The self-assessment provision is practical. However, recommend random audits of 10% of such projects to maintain accountability.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "Digital literacy should be expanded to include 'digital safety and cyber awareness' given rising online fraud.", "nature": "Specific Amendment Suggestion", "type": "overall"},
    {"text": "We appreciate the Ministry's consultative approach. The amendments reflect genuine understanding of industry challenges.", "nature": "Support", "type": "overall"},
    {"text": "The proposed timeline of 6 months for implementation is unrealistic. Companies need at least 12 months to revise policies.", "nature": "Objection", "type": "overall"},
    {"text": "Suggest adding specific provisions for CSR in Tier 2 and Tier 3 cities where implementation capacity is limited.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
]

print(f"\nAdding {len(sample_comments)} new comments...")

added_count = 0
for i, comment_data in enumerate(sample_comments, 1):
    try:
        days_ago = random.randint(1, 25)
        
        new_comment = Comment(
            consultation_id=consultation.id,
            section_id=None,
            user_id=rajesh.id,  # Explicitly use rajesh.id
            comment_type=comment_data["type"],
            nature=comment_data["nature"],
            comment_text=comment_data["text"],
            is_analyzed=False,
            created_at=datetime.utcnow() - timedelta(days=days_ago)
        )
        
        db.add(new_comment)
        db.flush()  # Flush to catch any errors immediately
        added_count += 1
        print(f"  ✓ {i}. Added: {comment_data['nature']}")
        
    except Exception as e:
        print(f"  ✗ {i}. Failed: {e}")
        db.rollback()

# Commit all at once
try:
    db.commit()
    print(f"\n✅ Successfully committed {added_count} comments!")
except Exception as e:
    print(f"\n❌ Commit failed: {e}")
    db.rollback()

# Verify final count
final_count = db.query(Comment).filter(Comment.user_id == rajesh.id).count()
print(f"📊 Total comments for Rajesh now: {final_count}")

db.close()
