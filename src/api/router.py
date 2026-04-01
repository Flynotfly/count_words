from fastapi import APIRouter, UploadFile, File, HTTPException

from src.api.dependencies import report_semaphore
from src.application.use_cases import build_frequency_report
from src.infrastructure.lemmatizer import PymorphyLemmatizer
from src.infrastructure.file_reader import iter_lines


router = APIRouter()

_lemmatizer = PymorphyLemmatizer()


@router.post("/public/report/export")
async def export_file(
        file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")

    async with report_semaphore:
        report = await build_frequency_report(
            lines=iter_lines(file),
            lemmatizer=_lemmatizer,
        )
    ...

