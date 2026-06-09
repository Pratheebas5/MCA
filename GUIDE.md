# MCA21 eConsultation AI Analyzer - Project Guide

This guide provides an overview of the project structure and detailed instructions on how to set up and run the MCA21 eConsultation AI Analyzer.

## Project Overview

The **MCA21 eConsultation AI Analyzer** is a next-generation platform designed for the Ministry of Corporate Affairs (Gov of India) to streamline the process of public consultation on new policies and regulations. It leverages advanced Artificial Intelligence and Natural Language Processing (NLP) to analyze stakeholder feedback efficiently.

### Key Capabilities

1.  **AI-Powered Sentiment Analysis**:
    *   Uses **HuggingFace DistilBERT** model to classify feedback as Positive, Negative, or Neutral with high accuracy.
    *   Provides a confidence score for each analysis.
    *   **Real-time & Batch Processing**: Analyze individual comments or process thousands at once.

2.  **Advanced Analytics Dashboard**:
    *   **Interactive Visualizations**: Pie charts for sentiment distribution, Line charts for trends over time.
    *   **Word Cloud**: Visualizes frequently used keywords to identify common themes.
    *   **Executive Summaries**: AI-generated summaries of feedback.
    *   **Exportable Reports**: Generate comprehensive reports in PDF, Excel, and CSV formats.

3.  **Consultation Management**:
    *   Create and manage consultations with support for draft documents (PDF/DOCX).
    *   Track consultation lifecycle (Upcoming, Active, Closed).

4.  **Stakeholder Engagement**:
    *   Public portal for citizens and stakeholders to view drafts and submit structured feedback.
    *   "My Submissions" dashboard for tracking personal contributions.

## Technology Stack

*   **Frontend**: React.js, Vite, Tailwind CSS, Recharts (for visualization), Lucide React (icons).
*   **Backend**: Python, FastAPI, SQLAlchemy, Pydantic.
*   **AI/ML**: HuggingFace Transformers (`distilbert-base-uncased-finetuned-sst-2-english`), PyTorch, Scikit-learn.
*   **Database**: SQLite (for simplicity and portability).
*   **Background Tasks**: FastAPI BackgroundTasks for asynchronous processing.

---

## Setup & Running Guide

### Prerequisites

Ensure you have the following installed on your system:
*   **Python 3.10+**
*   **Node.js 18+** & **npm**

### 1. Backend Setup (API & AI Engine)

The backend handles the API requests, database interactions, and runs the AI models.

1.  **Navigate to the backend directory**:
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment** (Optional but recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    # Also install the AI libraries manually if needed
    pip install transformers torch sentencepiece scipy
    ```

4.  **Seed the Database**:
    populate the database with initial data (admin user, sample consultations).
    ```bash
    python seed_data.py
    ```
    *Note: The database file `mca_consultation.db` will be created in the `backend` directory.*

5.  **Run the Server**:
    Start the FastAPI server with hot-reload enabled.
    ```bash
    python -m uvicorn main:app --reload
    ```
    *   **Server URL**: `http://localhost:8000`
    *   **API Docs**: `http://localhost:8000/docs`

### 2. Frontend Setup (User Interface)

The frontend provides the interactive web interface for Admins and Stakeholders.

1.  **Open a new terminal and navigate to the frontend directory**:
    ```bash
    cd frontend
    ```

2.  **Install Node dependencies**:
    ```bash
    npm install
    ```

3.  **Run the Development Server**:
    ```bash
    npm run dev
    ```
    *   **App URL**: `http://localhost:5173` (or the port shown in your terminal)

---

## Usage Instructions

### logging In

Access the application at `http://localhost:5173`. You can log in with the following default credentials:

*   **Admin Access** (for Analytics & Management):
    *   **Email**: `admin@mca.gov.in`
    *   **Password**: `Admin@123`

*   **Stakeholder Access** (for Submitting Feedback):
    *   **Email**: `radha@caconsulting.im` (Sample User)
    *   **Password**: `User@123`

### Running AI Analysis

1.  Log in as **Admin**.
2.  Navigate to **Consultations** and select a consultation (e.g., "Draft Companies Amendment Rules").
3.  Click on the **Analytics** tab or detailed view.
4.  If no analysis exists, you will see a "No Analysis Available" card.
5.  Click **"Run AI Analysis"**.
    *   The system will process all comments in the background.
    *   Status will update to "Analysis in Progress".
6.  Once complete, the dashboard will populate with sentiment charts, keyword clouds, and summaries.

### Troubleshooting

*   **Backend Import Errors**: If you see errors about missing modules (e.g., `ModuleNotFoundError: No module named 'transformers'`), verify you are in the correct virtual environment and run `pip install transformers torch`.
*   **Database Locked**: Ensure you aren't opening the SQLite file with another program while the server is writing to it.
*   **Frontend Connectivity**: If the frontend says "Network Error", ensure the backend server is running on port 8000.
