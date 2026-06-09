from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from datetime import date
import os

# Create uploads directory if it doesn't exist
os.makedirs("uploads", exist_ok=True)

# Create PDF
pdf_path = "uploads/draft_csr_amendment_2024.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter)

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=16,
    textColor='#1a237e',
    spaceAfter=30,
    alignment=TA_CENTER
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor='#1a237e',
    spaceAfter=12,
    spaceBefore=12
)

# Build content
story = []

# Title
story.append(Paragraph("MINISTRY OF CORPORATE AFFAIRS", title_style))
story.append(Paragraph("GOVERNMENT OF INDIA", styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Document Title
story.append(Paragraph("Draft Companies (Corporate Social Responsibility) Amendment Rules, 2024", title_style))
story.append(Spacer(1, 0.2*inch))

# Reference
story.append(Paragraph(f"<b>Reference Number:</b> MCA/eConsult/2024/001", styles['Normal']))
story.append(Paragraph(f"<b>Consultation Period:</b> {date.today().strftime('%B %d, %Y')} to February 25, 2026", styles['Normal']))
story.append(Spacer(1, 0.3*inch))

# Introduction
story.append(Paragraph("INTRODUCTION", heading_style))
intro_text = """
The Ministry of Corporate Affairs invites comments and suggestions from stakeholders on the proposed amendments 
to the Companies (Corporate Social Responsibility Policy) Rules, 2014. These amendments aim to streamline CSR 
compliance requirements and align them with contemporary business practices while ensuring effective social impact.
"""
story.append(Paragraph(intro_text, styles['BodyText']))
story.append(Spacer(1, 0.2*inch))

# Proposed Amendments
story.append(Paragraph("PROPOSED AMENDMENTS", heading_style))

amendments = [
    {
        "section": "Section 135(1) - Applicability Threshold for CSR",
        "current": "Companies with net worth of ₹500 crore or more, or turnover of ₹1000 crore or more, or net profit of ₹5 crore or more.",
        "proposed": "Increase threshold to net profit of ₹10 crore to reduce burden on smaller companies.",
        "rationale": "To focus CSR efforts on larger corporations with greater capacity for social impact."
    },
    {
        "section": "Section 135(5) - CSR Expenditure Obligation",
        "current": "Minimum 2% of average net profits of preceding three years.",
        "proposed": "Allow flexibility in spending timeline with carry-forward provisions.",
        "rationale": "To accommodate multi-year projects and improve implementation quality."
    },
    {
        "section": "Rule 4(1) - CSR Implementation",
        "current": "Direct implementation or through implementing agencies.",
        "proposed": "Expand list of eligible implementing agencies to include registered NGOs with 3+ years track record.",
        "rationale": "To broaden implementation capacity and reach."
    },
    {
        "section": "Rule 4(6) - Impact Assessment",
        "current": "Mandatory for projects exceeding ₹1 crore.",
        "proposed": "Increase threshold to ₹5 crore and allow self-assessment for smaller projects.",
        "rationale": "To reduce compliance costs while maintaining accountability."
    }
]

for i, amendment in enumerate(amendments, 1):
    story.append(Paragraph(f"<b>{i}. {amendment['section']}</b>", styles['Heading3']))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph(f"<b>Current Provision:</b> {amendment['current']}", styles['Normal']))
    story.append(Spacer(1, 0.05*inch))
    
    story.append(Paragraph(f"<b>Proposed Amendment:</b> {amendment['proposed']}", styles['Normal']))
    story.append(Spacer(1, 0.05*inch))
    
    story.append(Paragraph(f"<b>Rationale:</b> {amendment['rationale']}", styles['Normal']))
    story.append(Spacer(1, 0.2*inch))

# Invitation for Comments
story.append(PageBreak())
story.append(Paragraph("INVITATION FOR COMMENTS", heading_style))

invitation_text = """
Stakeholders are invited to submit their comments, suggestions, and objections on the proposed amendments. 
Comments may be submitted on the overall draft or on specific provisions. All submissions will be analyzed 
using AI-powered sentiment analysis to ensure comprehensive consideration.
<br/><br/>
<b>How to Submit:</b>
<br/>
1. Visit the MCA21 eConsultation portal
<br/>
2. Register/Login to your account
<br/>
3. Navigate to this consultation
<br/>
4. Submit your feedback in the designated section
<br/><br/>
<b>Deadline:</b> February 25, 2026
<br/><br/>
All stakeholders including Chartered Accountants, Company Secretaries, Legal Practitioners, Industry Bodies, 
Corporates, NGOs, and Academic Institutions are encouraged to participate.
"""
story.append(Paragraph(invitation_text, styles['BodyText']))

# Build PDF
doc.build(story)

print(f"PDF created successfully: {pdf_path}")

# Update database to link this file
from sqlalchemy.orm import Session
from database import SessionLocal
from models.consultation import Consultation

db = SessionLocal()
consultation = db.query(Consultation).filter(Consultation.id == 1).first()
if consultation:
    consultation.draft_file_path = "/uploads/draft_csr_amendment_2024.pdf"
    consultation.draft_file_name = "Draft CSR Amendment Rules 2024.pdf"
    db.commit()
    print("Database updated with file path")
else:
    print("Consultation not found")

db.close()
