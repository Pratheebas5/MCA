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

# More diverse sample comments
additional_comments = [
    {
        "text": "The proposed digital dashboard is a game-changer for CSR compliance. Real-time tracking will significantly improve transparency and reduce year-end reporting burden. Strongly support this initiative.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "We object to removing the requirement for Board approval on CSR policy changes. This is a critical governance safeguard that should not be diluted.",
        "nature": "Objection",
        "type": "section_specific"
    },
    {
        "text": "Request clarification on whether CSR funds can be used for employee skill development programs that also benefit the community. Current wording is ambiguous.",
        "nature": "Clarification Sought",
        "type": "overall"
    },
    {
        "text": "Suggest adding 'mental health awareness' as an eligible CSR activity under Schedule VII. This is increasingly important in post-pandemic India.",
        "nature": "Specific Amendment Suggestion",
        "type": "section_specific"
    },
    {
        "text": "The 3-year track record requirement for NGOs is too restrictive. Many excellent grassroots organizations are newer. Suggest reducing to 2 years with additional due diligence requirements.",
        "nature": "Specific Amendment Suggestion",
        "type": "overall"
    },
    {
        "text": "Excellent move to include climate change mitigation. However, please define what qualifies as 'climate change mitigation' to avoid greenwashing.",
        "nature": "General Observation",
        "type": "section_specific"
    },
    {
        "text": "The carry-forward provision is welcome but needs caps. Unlimited carry-forward could lead to companies deferring CSR spending indefinitely.",
        "nature": "Objection",
        "type": "overall"
    },
    {
        "text": "We fully endorse the increased threshold. Our analysis shows this will free up ₹500+ crore annually for smaller companies to invest in growth rather than compliance.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "Please clarify the transition mechanism for companies currently below the new ₹10 crore threshold. Do they need to continue existing CSR commitments?",
        "nature": "Clarification Sought",
        "type": "overall"
    },
    {
        "text": "The self-assessment provision for projects under ₹5 crore is practical. However, recommend random audits of 10% of such projects to maintain accountability.",
        "nature": "Specific Amendment Suggestion",
        "type": "section_specific"
    },
    {
        "text": "Digital literacy should be expanded to include 'digital safety and cyber awareness' given rising online fraud targeting vulnerable populations.",
        "nature": "Specific Amendment Suggestion",
        "type": "overall"
    },
    {
        "text": "We appreciate the Ministry's consultative approach. The amendments reflect genuine understanding of industry challenges while maintaining social impact focus.",
        "nature": "Support",
        "type": "overall"
    },
    {
        "text": "The proposed timeline of 6 months for implementation is unrealistic. Companies need at least 12 months to revise policies, train staff, and update systems.",
        "nature": "Objection",
        "type": "overall"
    },
    {
        "text": "Suggest adding specific provisions for CSR in Tier 2 and Tier 3 cities where implementation capacity is limited but need is high.",
        "nature": "Specific Amendment Suggestion",
        "type": "section_specific"
    },
    {
        "text": "The amendments are well-drafted and address most stakeholder concerns raised in previous consultations. Commendable work by the Ministry.",
        "nature": "Support",
        "type": "overall"
    }
]

print(f"Adding {len(additional_comments)} more sample comments...")

for i, comment_data in enumerate(additional_comments):
    days_ago = random.randint(1, 25)
    
    comment = Comment(
        consultation_id=consultation.id,
        section_id=None,
        user_id=rajesh.id,
        comment_type=comment_data["type"],
        nature=comment_data["nature"],
        comment_text=comment_data["text"],
        is_analyzed=False,
        created_at=datetime.utcnow() - timedelta(days=days_ago)
    )
    db.add(comment)
    print(f"  ✓ Comment {i+1}: {comment_data['nature']}")

db.commit()

total = db.query(Comment).filter(Comment.user_id == rajesh.id).count()
print(f"\n✅ Successfully added {len(additional_comments)} more comments!")
print(f"📊 Total submissions for Rajesh: {total}")

db.close()
