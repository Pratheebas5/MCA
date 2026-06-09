from database import SessionLocal
from models.consultation import Consultation

db = SessionLocal()
consultation = db.query(Consultation).filter(Consultation.id == 1).first()

if consultation:
    print(f"Consultation ID: {consultation.id}")
    print(f"Title: {consultation.title}")
    print(f"Draft File Path: {consultation.draft_file_path}")
    print(f"Draft File Name: {consultation.draft_file_name}")
else:
    print("Consultation not found")

db.close()
