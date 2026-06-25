"""
Optional FastAPI Production Microservice Layer.
Exposes async chunked streaming multi-part file endpoints to serve analytical JSON schemas over HTTP.
"""
import shutil
import time
from pathlib import Path
from typing import Dict, Any
from fastapi import FastAPI, UploadFile, File, HTTPException, status
from fastapi.responses import JSONEncoder, JSONResponse
from image_metadata_tool import ImageMetadataOrchestrator
from image_metadata_tool.exporter import DataExporter

app = FastAPI(
    title="Image Metadata Analytics Engine API",
    version="1.0.0",
    description="High-Throughput Microservice providing Embedded Tag Extraction & Computer Vision Metrics Matrix Engine"
)

# Initialize single global orchestration layer
orchestrator = ImageMetadataOrchestrator()

@app.post("/api/v1/analyze", status_code=status.HTTP_200_OK, response_class=JSONResponse)
async def analyze_image_endpoint(file: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Receives an image binary file stream via multi-part upload, dumps it temporarily to protected space,
    executes concurrent pipeline extractions, and serializes the results as structured JSON.
    """
    # Guard against completely invalid format structures prior to chunking disk writes
    allowed_extensions = {".jpg", ".jpeg", ".png", ".webp", ".tiff", ".bmp"}
    target_suffix = Path(file.filename).suffix.lower()
    if target_suffix not in allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"Unsupported format. Allowed: {allowed_extensions}"
        )

    # Isolated operational worker cache context
    temp_dir = Path("/tmp/img_metadata_service")
    temp_dir.mkdir(parents=True, exist_ok=True)
    temp_file_path = temp_dir / f"{time.time_ns()}_{file.filename}"

    try:
        # Stream chunks safely to avoid memory exhaustion from large assets
        with temp_file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Run pipeline operations on background thread worker pool context
        metadata_payload = orchestrator.process_image(temp_file_path)
        
        # Format the schema output directly into a standard dictionary
        serialized_data = DataExporter.to_dict(metadata_payload)
        return serialized_data

    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal ingestion pipeline exception occurred: {str(err)}"
        )
    finally:
        # Guarantee volatile storage cleanup to comply with system capacity profiles
        if temp_file_path.exists():
            temp_file_path.unlink()