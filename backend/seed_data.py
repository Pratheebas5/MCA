from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models.user import User
from models.consultation import Consultation
from models.section import Section
from models.comment import Comment
from services.auth_service import get_password_hash
from datetime import datetime, timedelta, date
import random

def seed_data():
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # 1. Users
    print("Seeding Users...")
    users = [
        {"name": "MCA Administrator", "email": "admin@mca.gov.in", "role": "admin", "org": "Ministry of Corporate Affairs", "type": "Government"},
        {"name": "Radha Kumar Sharma", "email": "radha@caconsulting.im", "role": "stakeholder", "org": "RK & Associates", "type": "CA Firm"},
        {"name": "Priya Mehta", "email": "priya@corporatelaw.in", "role": "stakeholder", "org": "Mehta Legal", "type": "Law Firm"},
        {"name": "Amit Patel", "email": "amit@industrygroup.org", "role": "stakeholder", "org": "Federation of Industries", "type": "Industry Body"},
        {"name": "Sunita Reddy", "email": "sunita@techcorp.in", "role": "stakeholder", "org": "TechCorp India Ltd", "type": "Corporate"},
        {"name": "Dr. Vikram Singh", "email": "vikram@university.edu.in", "role": "stakeholder", "org": "National Law University", "type": "Academic Institution"}
    ]
    
    db_users = []
    for u in users:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if not existing:
            user = User(
                full_name=u["name"],
                email=u["email"],
                password_hash=get_password_hash("Admin@123" if u["role"] == "admin" else "User@123"),
                role=u["role"],
                organization_name=u["org"],
                organization_type=u["type"]
            )
            db.add(user)
            db_users.append(user)
        else:
            db_users.append(existing)
    db.commit()
    
    admin_user = db.query(User).filter(User.role == "admin").first()
    
    # 2. Consultations
    print("Seeding Consultations...")
    consultations_data = [
        {
            "title": "Draft Companies (Corporate Social Responsibility) Amendment Rules, 2024",
            "type": "Draft Rules",
            "act": "Companies Act 2013",
            "ref": "MCA/eConsult/2024/001",
            "start": date.today() - timedelta(days=30),
            "end": date.today() + timedelta(days=15),
            "sections": [
                {"no": "Section 135(1)", "title": "Applicability Threshold for CSR"},
                {"no": "Section 135(5)", "title": "CSR Expenditure Obligation"},
                {"no": "Rule 4(1)", "title": "CSR Implementation"},
                {"no": "Rule 4(6)", "title": "Impact Assessment"},
                {"no": "Rule 7", "title": "CSR Reporting"},
                {"no": "Schedule VII", "title": "Activities for CSR Expenditure"}
            ]
        },
        {
            "title": "Draft Companies (Accounts) Amendment Rules, 2024",
            "type": "Amendment",
            "act": "Companies Act 2013",
            "ref": "MCA/eConsult/2024/002",
            "start": date.today() - timedelta(days=60),
            "end": date.today() - timedelta(days=10),
            "sections": [
                {"no": "Section 128", "title": "Books of Account"},
                {"no": "Section 129", "title": "Financial Statement"},
                {"no": "Section 133", "title": "Accounting Standards"}
            ]
        }
    ]
    
    db_consultations = []
    for c_data in consultations_data:
        existing = db.query(Consultation).filter(Consultation.reference_number == c_data["ref"]).first()
        if not existing:
            cons = Consultation(
                title=c_data["title"],
                reference_number=c_data["ref"],
                consultation_type=c_data["type"],
                related_act=c_data["act"],
                description=f"Public consultation for {c_data['title']}",
                start_date=c_data["start"],
                end_date=c_data["end"],
                created_by=admin_user.id
            )
            db.add(cons)
            db.commit()
            db.refresh(cons)
            db_consultations.append(cons)
            
            # Sections
            for s in c_data["sections"]:
                sec = Section(
                    consultation_id=cons.id,
                    section_number=s["no"],
                    section_title=s["title"],
                    display_order=0
                )
                db.add(sec)
            db.commit()
        else:
            db_consultations.append(existing)

    # 3. Comments
    print("Seeding Comments...")
    # Generate random comments for Active Consultation (0)
    target_cons = db_consultations[0]
    stakeholders = [u for u in db_users if u.role == "stakeholder"]
    sections = db.query(Section).filter(Section.consultation_id == target_cons.id).all()
    
    comments_pool = [
        ("POSITIVE", "The proposed relaxation in compliance thresholds is a welcome step that will reduce regulatory burden."),
        ("POSITIVE", "We appreciate the ministry's initiative to clarity the ambiguity around this rule. Very helpful."),
        ("NEGATIVE", "This provision imposes unreasonable timelines that are practically impossible to comply with for MSMEs."),
        ("NEGATIVE", "The penalty proposed is draconian and disproportionate to the procedural lapse. Please reconsider."),
        ("NEUTRAL", "Clarification is sought on whether this amendment applies to existing companies or only new incorporations."),
        ("NEUTRAL", "It is suggested to align this definition with international accounting standards for consistency."),
        ("POSITIVE", "Excellent move to digitize this process."),
        ("NEGATIVE", "This will increase compliance cost significantly."),
        ("NEUTRAL", "We request an extension of the consultation period by 15 days.")
    ]
    
    natures = ["General Observation", "Specific Amendment Suggestion", "Objection", "Support", "Clarification Sought"]
    
    for _ in range(50):
        user = random.choice(stakeholders)
        is_overall = random.choice([True, False])
        section = None if is_overall else random.choice(sections)
        
        # Pick realistic text
        sentiment_hint, text = random.choice(comments_pool)
        
        # Vary text slightly to mock realism
        final_text = text + f" ({random.randint(100,999)})"
        
        # Determine nature based on hint
        if sentiment_hint == "POSITIVE": nature = "Support"
        elif sentiment_hint == "NEGATIVE": nature = "Objection"
        else: nature = random.choice(["General Observation", "Clarification Sought"])
        
        comment = Comment(
            consultation_id=target_cons.id,
            section_id=section.id if section else None,
            user_id=user.id,
            comment_type="overall" if is_overall else "section_specific",
            nature=nature,
            comment_text=final_text,
            created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
        )
        db.add(comment)
        
    db.commit()
    print("Seeding Complete!")
    db.close()

if __name__ == "__main__":
    seed_data()
