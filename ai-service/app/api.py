"""
AI Service Router API.
Exposes endpoints to extract embeddings and calculate similarity bounds.
"""
from fastapi import FastAPI, UploadFile, File
from .pipeline import pipeline_runner

app = FastAPI(
    title="VisionAttend AI Inference Service",
    description="Dedicated microservice exposing ONNX face matching tools.",
    version="1.0.0"
)

@app.post("/extract-embeddings")
async def extract_embeddings(image: UploadFile = File(...)):
    """Generates 512D face vector from raw image byte streams."""
    # TODO: Run embeddings generation pipeline
    return {"status": "success", "embedding": []}

@app.post("/verify-similarity")
async def verify_similarity(vector_a: list, vector_b: list):
    """Calculates cosine distance metric metrics."""
    # TODO: Perform similarity calculations
    return {"distance": 1.0, "match": False}
