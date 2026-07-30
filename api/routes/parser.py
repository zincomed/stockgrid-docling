import os
import tempfile

from fastapi import APIRouter, Depends, File, UploadFile

from services.docling_service import DoclingService
from dependencies.services import get_docling_service

router = APIRouter()

@router.post("/parse")
async def parse(
    file: UploadFile = File(...),
    service: DoclingService = Depends(get_docling_service)
):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name
    try:
        return await service.parse(tmp_path)
    finally:
        os.unlink(tmp_path)
