# 🏠 AI-DDR (AI-Powered Damage Diagnostic Report Generator)

AI-DDR is an AI-powered web application that analyzes Inspection Reports and Thermal Reports in PDF format and automatically generates a professional Damage Diagnostic Report (DDR).

The system extracts text from uploaded reports, processes the information using AI, identifies potential property issues, and generates a structured PDF report for clients and inspectors.

---

## 🚀 Features

### 📄 PDF Upload

* Upload Inspection Report PDF
* Upload Thermal Report PDF

### 🤖 AI Analysis

* Property Issue Summary
* Area-wise Observations
* Probable Root Cause Analysis
* Severity Assessment
* Recommended Actions
* Additional Notes
* Missing Information Detection

### 📊 Report Generation

* Structured DDR Report
* Professional PDF Export
* Download Generated Report

### 🎨 Modern Frontend

* React-based UI
* Dark Mode Support
* Responsive Layout
* Clean Professional Design

---

## 🛠️ Tech Stack

### Frontend

* React
* Axios
* CSS

### Backend

* FastAPI
* Python

### AI

* OpenRouter API
* Large Language Models (LLMs)

### PDF Processing

* PyMuPDF (fitz)
* ReportLab

---

## 📂 Project Structure

```text
AI-DDR/
│
├── backend/
│   ├── main.py
│   ├── ai_analysis.py
│   ├── extract_text.py
│   ├── image_extractor.py
│   ├── pdf_generator.py
│   └── uploads/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/dassomen/AI-DDR.git
cd AI-DDR
```

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=YOUR_API_KEY
```

Run Backend:

```bash
uvicorn main:app --reload --port 5050
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```text
http://localhost:5173
```

Backend:

```text
http://localhost:5050
```

---

## 📸 Workflow

1. Upload Inspection Report PDF
2. Upload Thermal Report PDF
3. Click "Generate DDR"
4. AI analyzes both reports
5. DDR Report is generated
6. Download the generated PDF

---

## 🎯 Future Enhancements

* Image-based defect detection
* Thermal image analysis
* Report history
* User authentication
* Cloud deployment
* Dashboard analytics

---

## 👨‍💻 Author

Somen Das

BCA Student | Full-Stack Developer | AI Enthusiast

GitHub:
https://github.com/dassomen

```
```
