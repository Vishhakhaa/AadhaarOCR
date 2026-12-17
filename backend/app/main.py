from fastapi import FastAPI

app = FastAPI(
    title="Aadhaar OCR API",
    description="Aadhaar document text extraction and data processing system",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Aadhaar OCR API is running successfully!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }