import os
import tempfile
import uuid
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask

from src.api.dependencies import report_semaphore
from src.application.use_cases import build_frequency_report
from src.infrastructure.file_reader import iter_lines
from src.infrastructure.lemmatizer import PymorphyLemmatizer
from src.infrastructure.excel_writer import write_report_to_xlsx

router = APIRouter()

_lemmatizer = PymorphyLemmatizer()


@router.post("/public/report/export")
async def export_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")

    async with report_semaphore:
        report = await build_frequency_report(
            lines=iter_lines(file),
            lemmatizer=_lemmatizer,
        )

    tmp_dir = tempfile.mkdtemp()
    out_path = os.path.join(tmp_dir, f"report_{uuid.uuid4()}.xlsx")
    write_report_to_xlsx(report, out_path)

    return FileResponse(
        path=out_path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="frequency_report.xlsx",
        background=BackgroundTask(shutil.rmtree, tmp_dir),
    )
