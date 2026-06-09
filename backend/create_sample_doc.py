import os
from sqlalchemy.orm import Session
from database import SessionLocal
from models.consultation import Consultation

# Create uploads directory
os.makedirs("uploads", exist_ok=True)

# Create a simple text file as placeholder
file_path = "uploads/draft_csr_amendment_2024.txt"

content = """
MINISTRY OF CORPORATE AFFAIRS
GOVERNMENT OF INDIA

Draft Companies (Corporate Social Responsibility) Amendment Rules, 2024

Reference Number: MCA/eConsult/2024/001
Consultation Period: January 11, 2026 to February 25, 2026

INTRODUCTION
============

The Ministry of Corporate Affairs invites comments and suggestions from stakeholders 
on the proposed amendments to the Companies (Corporate Social Responsibility Policy) 
Rules, 2014. These amendments aim to streamline CSR compliance requirements and align 
them with contemporary business practices while ensuring effective social impact.

PROPOSED AMENDMENTS
===================

1. Section 135(1) - Applicability Threshold for CSR
   
   Current Provision: Companies with net worth of ₹500 crore or more, or turnover 
   of ₹1000 crore or more, or net profit of ₹5 crore or more.
   
   Proposed Amendment: Increase threshold to net profit of ₹10 crore to reduce 
   burden on smaller companies.
   
   Rationale: To focus CSR efforts on larger corporations with greater capacity 
   for social impact.

2. Section 135(5) - CSR Expenditure Obligation
   
   Current Provision: Minimum 2% of average net profits of preceding three years.
   
   Proposed Amendment: Allow flexibility in spending timeline with carry-forward 
   provisions.
   
   Rationale: To accommodate multi-year projects and improve implementation quality.

3. Rule 4(1) - CSR Implementation
   
   Current Provision: Direct implementation or through implementing agencies.
   
   Proposed Amendment: Expand list of eligible implementing agencies to include 
   registered NGOs with 3+ years track record.
   
   Rationale: To broaden implementation capacity and reach.

4. Rule 4(6) - Impact Assessment
   
   Current Provision: Mandatory for projects exceeding ₹1 crore.
   
   Proposed Amendment: Increase threshold to ₹5 crore and allow self-assessment 
   for smaller projects.
   
   Rationale: To reduce compliance costs while maintaining accountability.

5. Rule 7 - CSR Reporting
   
   Current Provision: Annual reporting in prescribed format.
   
   Proposed Amendment: Introduce digital dashboard for real-time CSR tracking 
   and reporting.
   
   Rationale: To enhance transparency and enable better monitoring.

6. Schedule VII - Activities for CSR Expenditure
   
   Current Provision: List of eligible CSR activities.
   
   Proposed Amendment: Include climate change mitigation and digital literacy 
   as eligible activities.
   
   Rationale: To address contemporary social challenges.

INVITATION FOR COMMENTS
========================

Stakeholders are invited to submit their comments, suggestions, and objections 
on the proposed amendments. Comments may be submitted on the overall draft or 
on specific provisions.

How to Submit:
1. Visit the MCA21 eConsultation portal
2. Register/Login to your account
3. Navigate to this consultation
4. Submit your feedback in the designated section

Deadline: February 25, 2026

All stakeholders including Chartered Accountants, Company Secretaries, Legal 
Practitioners, Industry Bodies, Corporates, NGOs, and Academic Institutions 
are encouraged to participate.

All submissions will be analyzed using AI-powered sentiment analysis to ensure 
comprehensive consideration of stakeholder views.

---
Ministry of Corporate Affairs
Government of India
"""

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Document created: {file_path}")

# Update database
db = SessionLocal()
try:
    consultation = db.query(Consultation).filter(Consultation.id == 1).first()
    if consultation:
        consultation.draft_file_path = "/uploads/draft_csr_amendment_2024.txt"
        consultation.draft_file_name = "Draft CSR Amendment Rules 2024.txt"
        db.commit()
        print("✓ Database updated with file path")
        print(f"✓ File available at: http://localhost:8000/uploads/draft_csr_amendment_2024.txt")
    else:
        print("✗ Consultation #1 not found")
finally:
    db.close()
