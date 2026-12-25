# MediSense — Medical AI Copilot

An AI-powered clinical assistance platform designed to support healthcare workflows through prescription analysis, disease prediction, symptom checking, drug interaction detection, clinical reasoning, and intelligent medical reporting.

Built with a FastAPI backend and React frontend, MediSense integrates Machine Learning, OCR, Retrieval-Augmented Generation (RAG), and multi-agent AI orchestration.

## 🚀 Live Deployment

| Component | Link |
|---|---|
| Frontend | https://medical-ai-copilot-ge4u3r69i-snehashaw0330-2032s-projects.vercel.app/ |
| Backend API | https://medical-ai-copilot-vchh.onrender.com |
| API Documentation | https://medical-ai-copilot-vchh.onrender.com/docs |

**Deployment Stack:**
- Frontend: Vercel
- Backend: Render
- Backend Framework: FastAPI
- Frontend Framework: React + Vite

> Note: The application is deployed on free-tier hosting. The Render backend may take some time to wake up after inactivity. Some AI-powered features still require integration testing.

## ✨ Key Features

- **Prescription Analysis:** Extracts medical information from uploaded prescriptions using OCR.
- **Disease Prediction:** Predicts possible diseases based on patient symptoms.
- **Symptom Checker:** Provides AI-assisted symptom analysis.
- **Drug Interaction Detection:** Identifies potential interactions between medicines.
- **Clinical Reasoning:** Supports structured clinical decision-making.
- **Medical Report Generation:** Generates structured medical summaries.
- **RAG-Based Medical Assistance:** Retrieves relevant information for context-aware responses.
- **Multi-Agent AI System:** Uses specialized agents for different clinical workflows.
- **AI Governance:** Includes clinical safety and verification-oriented modules.

## 🧠 Technology Stack

### Frontend
- React
- Vite
- JavaScript
- Axios
- CSS

### Backend
- Python
- FastAPI
- Uvicorn
- REST APIs

### AI / Machine Learning
- Scikit-learn
- Pandas
- NumPy
- OpenCV
- EasyOCR
- Sentence Transformers
- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)

### Deployment & Tools
- Git and GitHub
- Docker
- Kubernetes
- Vercel
- Render

## 🏗️ Project Architecture

```text
Medical-AI-Copilot/
│
├── backend/
│   ├── agents/
│   ├── ai_governance/
│   ├── clinical_decision/
│   ├── clinical_reasoning/
│   ├── copilot/
│   ├── disease/
│   ├── document_intelligence/
│   ├── drug_interactions/
│   ├── evidence_engine/
│   ├── llm/
│   ├── ocr/
│   ├── rag/
│   ├── report_generator/
│   ├── symptom_checker/
│   ├── app.py
│   ├── config.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

## ⚙️ Run Locally

### 1. Clone Repository

```bash
git clone https://github.com/snehashaw0330-arch/Medical-AI-Copilot.git
cd Medical-AI-Copilot
```

### 2. Backend Setup

```bash
python -m venv venv
```

Activate virtual environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r backend/requirements.txt
```

Start backend:

```bash
python -m uvicorn backend.app:app --host 0.0.0.0 --port 8000
```

Backend URL:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend folder:

```env
VITE_API_URL=http://localhost:8000
```

Start frontend:

```bash
npm run dev
```

## 🐳 Docker

Build and run using Docker Compose:

```bash
docker compose up --build
```

## ☁️ Cloud Deployment

### Frontend — Vercel

- Root Directory: `frontend`
- Framework: Vite
- Environment Variable:

```env
VITE_API_URL=https://medical-ai-copilot-vchh.onrender.com
```

### Backend — Render

- Root Directory: Repository root
- Build Command:

```bash
pip install -r backend/requirements.txt
```

- Start Command:

```bash
python -m uvicorn backend.app:app --host 0.0.0.0 --port $PORT
```

## 🔐 Environment Variables

Configure API keys through environment variables. Never commit `.env` files or expose secret keys publicly.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

Some AI-powered features require an appropriate API key.

## ⚠️ Disclaimer

MediSense is an educational and research-oriented clinical assistance project. It is not a replacement for professional medical advice, diagnosis, or treatment. All medical decisions must be verified by qualified healthcare professionals.

The public deployment is intended for demonstration and testing. Do not upload real patient records or sensitive medical information.

## 👩‍💻 Author

**Sneha Shaw**

B.Tech — Computer Science and Technology  
NIST University, Berhampur

- GitHub: https://github.com/snehashaw0330-arch
- LinkedIn: https://www.linkedin.com/in/sneha-shaw1/

---

⭐ If you find this project interesting, consider giving it a star!