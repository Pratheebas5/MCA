from database import SessionLocal
from models.comment import Comment
from models.user import User
from models.consultation import Consultation
from datetime import datetime, timedelta
import random

db = SessionLocal()

# Get the user@example.com user
user = db.query(User).filter(User.email == "user@example.com").first()
if not user:
    print("ERROR: user@example.com not found!")
    db.close()
    exit(1)

print(f"✓ Found User: ID={user.id}, Email={user.email}")

# Get consultation
consultation = db.query(Consultation).filter(Consultation.id == 1).first()
if not consultation:
    print("ERROR: Consultation not found!")
    db.close()
    exit(1)

# Check existing
existing = db.query(Comment).filter(Comment.user_id == user.id).count()
print(f"✓ Existing comments: {existing}")

# Sample comments
comments = [
    {"text": "The proposed CSR threshold increase is a positive step that will reduce compliance burden on mid-sized companies.", "nature": "Support", "type": "overall"},
    {"text": "We object to the 6-month implementation timeline. Companies need at least 12 months to adapt their CSR policies.", "nature": "Objection", "type": "overall"},
    {"text": "Please clarify if the carry-forward provision applies to unspent amounts from previous years.", "nature": "Clarification Sought", "type": "overall"},
    {"text": "Suggest adding FCRA registration requirement for eligible NGOs to ensure transparency.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "The ₹5 crore impact assessment threshold is practical and will reduce compliance costs significantly.", "nature": "Support", "type": "overall"},
    {"text": "Digital dashboard for CSR tracking is excellent. Will greatly improve transparency and real-time monitoring.", "nature": "Support", "type": "overall"},
    {"text": "Including climate change mitigation in Schedule VII is timely. Also recommend adding renewable energy promotion.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "Need clarity on how ongoing multi-year CSR projects will be handled during transition period.", "nature": "Clarification Sought", "type": "overall"},
    {"text": "We appreciate the Ministry's consultative approach. The amendments address key industry concerns effectively.", "nature": "Support", "type": "overall"},
    {"text": "Self-assessment for smaller projects may lead to inconsistencies. Suggest simplified third-party assessment instead.", "nature": "Objection", "type": "section_specific"},
    {"text": "3-year NGO track record is too restrictive. Suggest 2 years with enhanced due diligence requirements.", "nature": "Specific Amendment Suggestion", "type": "overall"},
    {"text": "Climate change mitigation definition needed to prevent greenwashing. Please provide clear guidelines.", "nature": "General Observation", "type": "section_specific"},
    {"text": "Carry-forward provision needs caps to prevent indefinite deferral of CSR spending by companies.", "nature": "Objection", "type": "overall"},
    {"text": "Fully support the increased threshold. Will free up resources for smaller companies to focus on growth.", "nature": "Support", "type": "overall"},
    {"text": "Transition mechanism unclear for companies below new ₹10 crore threshold. Need specific guidelines.", "nature": "Clarification Sought", "type": "overall"},
    {"text": "Self-assessment is practical but recommend random audits of 10% projects to maintain accountability.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
    {"text": "Expand digital literacy to include cyber safety awareness given rising online fraud targeting vulnerable groups.", "nature": "Specific Amendment Suggestion", "type": "overall"},
    {"text": "The amendments reflect genuine understanding of industry challenges while maintaining social impact focus.", "nature": "Support", "type": "overall"},
    {"text": "6-month timeline unrealistic. Need 12 months minimum for policy revision, staff training, and system updates.", "nature": "Objection", "type": "overall"},
    {"text": "Add provisions for CSR in Tier 2/3 cities where implementation capacity is limited but need is highest.", "nature": "Specific Amendment Suggestion", "type": "section_specific"},
]

print(f"\nAdding {len(comments)} comments...")

for i, c in enumerate(comments, 1):
    comment = Comment(
        consultation_id=consultation.id,
        section_id=None,
        user_id=user.id,
        comment_type=c["type"],
        nature=c["nature"],
        comment_text=c["text"],
        is_analyzed=False,
        created_at=datetime.utcnow() - timedelta(days=random.randint(1, 25))
    )
    db.add(comment)
    print(f"  ✓ {i}. {c['nature']}")

db.commit()

final = db.query(Comment).filter(Comment.user_id == user.id).count()
print(f"\n✅ Total comments for {user.email}: {final}")

db.close()
