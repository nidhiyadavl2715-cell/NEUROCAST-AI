from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="NEUROCAST AI",
    description="AI-powered Predictive Analytics and Decision Intelligence Platform",
    version="1.0.0"
)

# Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NEUROCAST AI",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NEUROCAST AI",
        "backend": "FastAPI"
    }


@app.get("/api/v1/system")
def system_info():
    return {
        "application": "NEUROCAST AI",
        "modules": [
            "Dataset Management",
            "Data Processing",
            "Exploratory Data Analysis",
            "Machine Learning",
            "Predictions",
            "Decision Intelligence"
        ]
    }