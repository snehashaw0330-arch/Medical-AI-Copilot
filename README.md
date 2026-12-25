# MediSense — Medical AI Copilot

An AI-powered clinical assistance platform designed to support healthcare workflows through prescription analysis, disease prediction, symptom checking, drug interaction detection, clinical reasoning, and intelligent medical reporting.

Built with a FastAPI backend and React frontend, MediSense integrates machine learning, OCR, Retrieval-Augmented Generation (RAG), and multi-agent AI orchestration.

> **Status: Development, not clinical deployment.**
>
> This project is an experimental clinical assistance platform, not a medical device. All AI-generated outputs require appropriate human review. Prescription handwriting recognition remains a known limitation.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Backend Architecture](#backend-architecture)
- [AI and Machine Learning](#ai-and-machine-learning)
- [Prescription OCR](#prescription-ocr)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Docker Deployment](#docker-deployment)
- [Kubernetes Deployment](#kubernetes-deployment)
- [API Documentation](#api-documentation)
- [Testing and Verification](#testing-and-verification)
- [Accuracy and Limitations](#accuracy-and-limitations)
- [Project Structure](#project-structure)
- [Future Enhancements](#future-enhancements)

---

## Overview

MediSense — Medical AI Copilot is a clinician-in-the-loop AI platform that helps organize and analyze medical information.

The application combines multiple AI-powered modules into a unified system.

It can:

- Read and extract information from medical prescriptions.
- Predict possible diseases based on symptoms.
- Analyze potential drug interactions.
- Validate prescription information.
- Provide clinical decision support.
- Retrieve relevant medical knowledge using RAG.
- Generate structured clinical reports.
- Maintain explainability and audit trails.

### Project Highlights

- FastAPI backend with 22 feature modules.
- React 19 frontend with 27 pages.
- 104 API paths.
- Multi-agent architecture with 10 collaborating agents.
- OCR-based prescription processing.
- Machine learning-based disease prediction.
- RAG-powered medical knowledge retrieval.
- Docker containerization.
- Kubernetes deployment using Docker Desktop Kubernetes.
- Persistent storage for Hugging Face model cache.

---

## Key Features

### 1. Prescription OCR

- Extracts information from uploaded prescriptions.
- Identifies medicine names and prescription details.
- Supports OCR processing using EasyOCR, Tesseract, and vision-model integration.
- Includes medicine verification and filtering.

### 2. Disease Prediction

- Predicts possible conditions based on symptoms.
- Uses machine learning-based prediction.
- Provides structured prediction results.

### 3. Symptom Checker

- Analyzes user-provided symptoms.
- Identifies possible medical conditions.
- Supports clinical reasoning workflows.

### 4. Drug Interaction Detection

- Identifies potential interactions between medicines.
- Supports medicine safety analysis.
- Helps flag prescription-related concerns.

### 5. Clinical Decision Support

- Provides structured clinical analysis.
- Connects multiple reasoning modules.
- Supports clinician review.

### 6. RAG-Based Medical Knowledge

- Retrieves relevant medical information.
- Uses embedding-based semantic search.
- Integrates knowledge retrieval into the AI workflow.

### 7. Multi-Agent AI System

- Uses 10 collaborating agents.
- Supports task orchestration.
- Coordinates multiple clinical assistance modules.

### 8. Clinical Report Generation

- Generates structured reports.
- Supports JSON, HTML, and PDF output.
- Maintains audit and explainability information.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React 19, Vite 8 |
| Styling | Tailwind CSS 4 |
| API Communication | Axios |
| Machine Learning | Scikit-learn |
| Deep Learning | PyTorch |
| OCR | EasyOCR, Tesseract |
| AI Integration | Google Gemini |
| RAG | Embeddings, ChromaDB |
| Database | SQLite, SQLAlchemy |
| Data Processing | Pandas, NumPy |
| Containerization | Docker |
| Container Orchestration | Kubernetes |
| Kubernetes Environment | Docker Desktop Kubernetes |
| Container Runtime | containerd |
| Persistent Storage | Kubernetes PVC |
| Version Control | Git, GitHub |

---

## System Architecture

The application follows a modular client-server architecture.

```text
                  USER
                    |
                    |
             React Frontend
                    |
               Axios API
                    |
                    |
              FastAPI Backend
                    |
       +------------+------------+
       |            |            |
       |            |            |
      OCR        ML Models      RAG
       |            |            |
       |            |            |
 Prescription    Disease      Medical
 Processing     Prediction   Knowledge
       |            |            |
       +------------+------------+
                    |
             AI Orchestration
                    |
              Multi-Agent AI
                    |
          Clinical Reasoning
                    |
          Report Generation
                    |
             Audit & Output
```

---

## Backend Architecture

The backend follows a modular architecture.

`backend/app.py` primarily connects and registers API routers.

Each feature module follows a consistent structure:

- `router.py`
- `service.py`
- `schemas.py`
- `models.py`

Individual modules maintain their own SQLite storage through asynchronous SQLAlchemy.

### Backend Modules

| Area | Modules |
|---|---|
| Intake | OCR, document_intelligence, history |
| Reasoning | disease, symptom_checker, clinical_decision, clinical_reasoning, simulation |
| Knowledge | rag, evidence_engine, evidence_verification |
| Medicines | medicine_api, medicine_recommendation, drug_interactions, prescription_validation |
| Orchestration | agents, copilot, patient_context, digital_twin |
| Output | report_generator, ai_governance |

### Important Design Principles

**Best-effort integrations**

External integrations are designed to be non-fatal wherever possible. A failure in one stage should not unnecessarily abort the entire workflow.

**Automatic OCR Pipeline**

`AUTO_ON_OCR` configuration flags connect OCR with subsequent processing stages, including:

- Drug interaction analysis.
- Clinical decision support.
- Prescription validation.
- Medicine recommendation.
- Report generation.
- Governance tracing.

These stages can be individually configured in `backend/config.py`.

### Frontend Architecture

The frontend communicates with the backend through a centralized Axios API layer:

`frontend/src/lib/api.js`

Components use the shared API layer instead of directly calling Axios.

---

## AI and Machine Learning

The project combines traditional machine learning, deep learning, and generative AI.

### Machine Learning

Machine learning supports disease prediction and other structured prediction workflows.

### Deep Learning

PyTorch-based components support deep learning workflows and image-related processing.

### Generative AI

Google Gemini integration supports vision-based prescription recognition and AI-assisted clinical workflows.

### Retrieval-Augmented Generation

The RAG pipeline supports:

- Document embeddings.
- Semantic retrieval.
- Medical knowledge lookup.
- Context-aware AI responses.

### Multi-Agent Orchestration

The agent system coordinates multiple specialized agents to support different stages of the clinical assistance workflow.

---

## Prescription OCR

Prescription OCR is one of the major components of MediSense.

The pipeline combines:

- Image preprocessing.
- OCR engines.
- Vision-model integration.
- Medicine identification.
- Text filtering.
- Whole-word medicine verification.

### OCR Evaluation

The project includes a labelled prescription dataset and benchmarking workflow.

Measured results on the labelled set:

| Metric | Local OCR | Vision Model |
|---|---:|---:|
| Medicine F1 | 0.250 | 0.880 |
| Character Error Rate | 0.376 | 0.000 |

These values represent the measured evaluation reported by the project and should not be interpreted as guaranteed performance on arbitrary prescriptions.

### Important OCR Considerations

- Local OCR engines struggle with cursive handwriting.
- Unconfirmed medicine names are surfaced for manual review.
- Medicine verification gates help reduce fabricated medicine names.
- OCR benchmark results should be checked after modifying recognition or filtering logic.

For detailed evaluation, see:

`docs/PRESCRIPTION_OCR_OVERHAUL.md`

Ground-truth labelling guidelines:

`datasets/prescriptions/labels/README.md`

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Node.js 22 or compatible version
- npm
- Git
- Docker Desktop (for containerized deployment)
- Kubernetes enabled in Docker Desktop (for Kubernetes deployment)

**Important:** Python 3.12 is recommended for the ML dependencies. Some packages, including PyTorch, EasyOCR, ChromaDB, and Sentence Transformers, may not support newer Python versions.

### Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Medical-AI-Copilot
```

### Create Python Virtual Environment

**Windows PowerShell**

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3.12 -m venv venv
source venv/bin/activate
```

### Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

### Install Frontend Dependencies

```bash
npm --prefix frontend install
```

### Configure Environment Variables

Create the backend environment file:

```powershell
Copy-Item backend/.env.example backend/.env
```

Configure the required variables:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

Get a Gemini API key from Google AI Studio:

https://aistudio.google.com/

Never commit `.env` files or API keys to GitHub.

The application can start without an API key, using local OCR and fallback processing where supported. However, Gemini integration is recommended for improved handwriting recognition.

---

## Running the Application

### Start Backend

```powershell
.\venv\Scripts\python.exe -m uvicorn backend.app:app --host 127.0.0.1 --port 8000 --reload
```

Backend:

http://localhost:8000

### Start Frontend

Open another terminal:

```powershell
npm --prefix frontend run dev
```

Frontend:

http://localhost:5173

API Documentation:

http://localhost:8000/docs

---

## Docker Deployment

The project supports containerization using Docker.

### Build Backend Image

From the project root:

```powershell
docker build -t medical-ai-copilot:latest .
```

### Build Frontend Image

```powershell
docker build -t medical-ai-copilot-frontend:latest ./frontend
```

### Docker Deployment Ports

The existing local Docker deployment uses:

| Component | Local URL | Container Port |
|---|---|---|
| Backend | http://localhost:8001 | 8000 |
| Frontend | http://localhost:8080 | 80 |
| API Docs | http://localhost:8001/docs | 8000 |

The backend and frontend communicate through the Docker network.

---

## Kubernetes Deployment

MediSense has been successfully deployed on a local Kubernetes cluster using Docker Desktop Kubernetes.

### Kubernetes Environment

| Component | Configuration |
|---|---|
| Kubernetes Cluster | Docker Desktop |
| Kubernetes Context | docker-desktop |
| Namespace | medical-ai |
| Backend Image | medical-ai-copilot:latest |
| Frontend Image | medical-ai-copilot-frontend:latest |
| Container Runtime | containerd |
| Backend Service | backend-service |
| Frontend Service | frontend-service |
| Persistent Storage | backend-cache-pvc |

### Kubernetes Architecture

```text
                    USER
                      |
                      |
                   Browser
                      |
                      |
              Frontend Service
                      |
                      |
                Frontend Pod
                 React + Nginx
                      |
                      |
                 /api/ Proxy
                      |
                      |
               Backend Service
                      |
                      |
                 Backend Pod
                    FastAPI
                      |
            +---------+---------+
            |                   |
            |                   |
       Gemini Secret       Hugging Face
                             Cache
                               |
                        Persistent Volume
                               |
                              PVC
```

### Step 1: Enable Kubernetes

1. Open Docker Desktop.
2. Navigate to Settings.
3. Open Kubernetes.
4. Enable Kubernetes.
5. Wait until the cluster becomes ready.

Verify the cluster:

```powershell
kubectl cluster-info
kubectl get nodes
```

### Step 2: Create Namespace

```powershell
kubectl create namespace medical-ai
```

### Step 3: Configure Kubernetes Secret

The Gemini API key is stored as a Kubernetes Secret rather than being hardcoded into the Deployment.

Example:

```powershell
kubectl create secret generic gemini-secret --from-literal=GEMINI_API_KEY="YOUR_API_KEY" -n medical-ai
```

Use your own API key. Never commit the key or Secret values to GitHub.

### Step 4: Configure Persistent Storage

The backend uses a PersistentVolumeClaim to store the Hugging Face model cache.

Configuration file:

`k8s/cache-pvc.yaml`

Apply:

```powershell
kubectl apply -f .\k8s\cache-pvc.yaml
```

Verify:

```powershell
kubectl get pvc -n medical-ai
```

The claim uses the `standard` StorageClass and requests 1 GiB of storage.

### Step 5: Deploy Backend

Configuration file:

`k8s/backend.yaml`

Apply:

```powershell
kubectl apply -f .\k8s\backend.yaml
```

The backend Deployment includes:

- FastAPI application.
- Container port 8000.
- Gemini API Secret reference.
- Hugging Face cache volume mount.
- Readiness probe.
- Backend ClusterIP Service.

### Step 6: Deploy Frontend

Configuration file:

`k8s/frontend.yaml`

Apply:

```powershell
kubectl apply -f .\k8s\frontend.yaml
```

The frontend Deployment includes:

- React production build.
- Nginx web server.
- Container port 80.
- Backend service configuration through `BACKEND_HOST`.
- Frontend ClusterIP Service.

The frontend communicates with the backend using the internal Kubernetes service:

`backend-service:8000`

### Step 7: Verify Kubernetes Resources

```powershell
kubectl get pods,svc,pvc -n medical-ai
```

Check deployments:

```powershell
kubectl get deployments -n medical-ai
```

Check backend logs:

```powershell
kubectl logs deployment/backend -n medical-ai --tail=60
```

### Step 8: Access Frontend

Forward the frontend service:

```powershell
kubectl port-forward service/frontend-service 8081:80 -n medical-ai
```

Open:

http://localhost:8081

### Step 9: Access Backend API

In another terminal:

```powershell
kubectl port-forward service/backend-service 8002:8000 -n medical-ai
```

API documentation:

http://localhost:8002/docs

### Step 10: Verify Deployment

The following checks were completed successfully:

- Backend pod running: 1/1.
- Frontend pod running: 1/1.
- Backend and frontend Services created.
- Gemini API key configured through Kubernetes Secret.
- Persistent Volume Claim successfully bound.
- Hugging Face cache transferred into persistent storage.
- Frontend-to-backend communication verified.
- API responding successfully.
- Application tested through browser.

### Persistent Cache

The existing Hugging Face cache was transferred from the Docker backend container into Kubernetes persistent storage.

This avoids unnecessarily downloading the existing model cache again during deployment.

The cache is mounted in the backend container at:

`/root/.cache/huggingface`

The Kubernetes PVC is:

`backend-cache-pvc`

### Cleanup

To remove temporary test pods:

```powershell
kubectl delete pod frontend-check cache-transfer -n medical-ai
```

To remove application Deployments and Services:

```powershell
kubectl delete -f .\k8s\frontend.yaml
kubectl delete deployment backend -n medical-ai
kubectl delete service backend-service -n medical-ai
```

The PVC is intentionally retained by these commands.

---

## API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

http://localhost:8000/docs

For Kubernetes port-forwarding:

http://localhost:8002/docs

### ReDoc

http://localhost:8000/redoc

The API includes endpoints for:

- Prescription OCR.
- Disease prediction.
- Symptom analysis.
- Drug interaction detection.
- Clinical decision support.
- Medical knowledge retrieval.
- Clinical report generation.

---

## Testing and Verification

The project includes testing and benchmarking utilities.

### Run Tests

```bash
make test
```

The existing test target includes:

- 21 benchmark-scoring tests.
- 11 multi-agent tests.

### Frontend Linting

```bash
make lint
```

### OCR Benchmark

```bash
make bench
```

Benchmark results are generated under:

`docs/benchmarks/`

### Performance Consideration

A single OCR request can take approximately 26 seconds and consume significant CPU resources.

Avoid running multiple OCR requests concurrently because the multi-engine PyTorch pipeline can saturate CPU resources.

---

## Accuracy and Limitations

The application is under active development.

Important limitations:

1. Handwritten prescription recognition is not guaranteed to be accurate.
2. Local OCR engines struggle with cursive handwriting.
3. Medicine identification requires verification.
4. AI-generated clinical suggestions require human review.
5. Machine learning predictions are not medical diagnoses.
6. External AI services depend on API availability and quota.
7. The application is not intended for independent clinical decision-making.

### OCR Accuracy

The Dataset Evaluation page reports `medicine_detection_rate`.

This represents coverage, not necessarily correctness.

The `make bench` command should be used to measure actual recognition performance against labelled ground truth.

---

## Project Structure

```text
Medical-AI-Copilot/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   └── feature modules/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── Dockerfile
│
├── chatbot/
│
├── datasets/
│   ├── medicines/
│   └── prescriptions/
│
├── disease-prediction/
│
├── prescription-ocr/
│
├── docs/
│   ├── benchmarks/
│   └── project documentation/
│
├── k8s/
│   ├── backend.yaml
│   ├── frontend.yaml
│   ├── cache-pvc.yaml
│   └── cache-transfer.yaml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── Makefile
└── README.md
```

Local SQLite databases, generated model artefacts, vector indexes, and retained OCR images are gitignored where appropriate and may be regenerated during application execution.

---

## Future Enhancements

- Deploy the application on a cloud Kubernetes cluster.
- Implement Kubernetes Ingress for external access.
- Add CI/CD automation using GitHub Actions.
- Improve handwritten prescription recognition.
- Expand the labelled prescription dataset.
- Improve model evaluation and monitoring.
- Add authentication and role-based access control.
- Improve observability through centralized logging and monitoring.
- Optimize AI inference performance.
- Expand clinical knowledge retrieval.

---

## Disclaimer

MediSense is an academic and experimental AI project.

It is designed to demonstrate the integration of artificial intelligence, machine learning, OCR, RAG, backend development, frontend development, Docker, and Kubernetes.

It is not a substitute for qualified medical professionals, clinical validation, or professional medical advice.

All outputs must be independently reviewed before any real-world medical use.

---

## Author

**Sneha Shaw**

B.Tech — Computer Science and Technology

NIST University

GitHub: Add your GitHub profile URL

LinkedIn: https://linkedin.com/in/sneha-shaw1

---

⭐ If you find this project interesting, consider giving the repository a star!