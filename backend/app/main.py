from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .api.investigate import router as investigate_router

app = FastAPI(
    title="Investigator Dashboard API",
    description="OSINT Dashboard API for investigating email addresses and phone numbers",
    version="0.1.0"
)

# Add CORS middleware with comprehensive configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173", 
        "http://localhost:5174",
        "http://localhost:5175",
        "http://localhost:5176",
        "http://localhost:5177",
        "http://localhost:5178",
        "http://localhost:5179",
        "http://localhost:5180"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"]
)

# Include routers
app.include_router(investigate_router, prefix="/api", tags=["investigation"])

@app.get("/")
async def root():
    return {
        "message": "Investigator Dashboard API",
        "version": "0.1.0",
        "endpoints": {
            "investigate": "/api/investigate"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"} 