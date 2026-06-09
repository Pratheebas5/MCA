# MCA21 eConsultation AI Analyzer

An AI-powered e-consultation platform for the **Ministry of Corporate Affairs (Gov of India)**, designed to streamline stakeholder feedback analysis using advanced **NLP (HuggingFace transformers)** and **Sentiment Analysis**.

## Key Features

### Admin Module
-   **Consultation Management**: Create, edit, and publish new consultations with draft documents.
-   **AI Analytics Dashboard**:
    -   **Sentiment Analysis**: integrated with **HuggingFace DistilBERT** for accurate feedback classification.
    -   **Real-time Insights**: View sentiment trends, key metrics, and comment analysis in real-time.
    -   **Word Cloud**: Visualize emerging themes and topics.
-   **Export Reports**: Generate comprehensive reports in **PDF, Excel, and CSV** formats.
-   **Bulk Upload**: Ingest comments from offline sources.

### Stakeholder Module
-   **Public Portal**: Browse and view active consultations.
-   **Structured Feedback**: Submit clause-by-clause feedback.
-   **My Submissions**: Dashboard for tracking past inputs.

## Tech Stack

-   **Frontend**: React 18, Vite, TailwindCSS, Recharts.
-   **Backend**: Python (FastAPI), SQLAlchemy (SQLite).
-   **AI Engine**: HuggingFace Transformers, PyTorch, NLTK.
-   **DevOps**: Docker ready structure.

## Quick Start

### Prerequisites
-   **Python 3.10+**
-   **Node.js 18+**

### Installation

For detailed step-by-step installation instructions, please refer to the **[GUIDE.md](GUIDE.md)** included in this repository.

#### Backend
```bash
cd backend
python -m venv venv
# Activate virtual environment (Windows: venv\Scripts\activate, Unix: source venv/bin/activate)
pip install -r requirements.txt
python seed_data.py  # Initialize database
python -m uvicorn main:app --reload
```
*Server runs at: `http://localhost:8000`*

#### Frontend
```bash
cd frontend
npm install
npm run dev
```
*App runs at: `http://localhost:5173`*

## Default Credentials

| Role | Email | Password |
|------|-------|----------|
| **Admin** | `admin@mca.gov.in` | `Admin@123` |
| **Stakeholder** | `radha@caconsulting.im` | `User@123` |

## Project Structure
-   `/backend`: API, Database models, AI Service logic.
-   `/frontend`: React application, UI Components.
-   `/docs`: Additional documentation.

---
*Developed for MCA Integration Project 2024*
