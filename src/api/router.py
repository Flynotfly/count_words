import asyncio
import os
import tempfile
import uuid
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask

from src.api.dependencies import report_semaphore, process_pool
from src.application.use_cases import build_frequency_report
from src.infrastructure.save_upload_file import save_upload_to_temp
from src.infrastructure.excel_writer import write_report_to_xlsx

router = APIRouter()


@router.get("/public/health")
async def health():
    return {"status": "ok"}


@router.post("/public/report/export")
async def export_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")
    temp_path = await save_upload_to_temp(file)
    try:
        async with report_semaphore:
            loop = asyncio.get_event_loop()
            report = await loop.run_in_executor(
                process_pool,
                build_frequency_report,
                temp_path,
            )
    finally:
        os.unlink(temp_path)

    fd, out_path = tempfile.mkstemp(suffix=".xlsx")
    os.close(fd)
    write_report_to_xlsx(report, out_path)

    return FileResponse(
        path=out_path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="frequency_report.xlsx",
        background=BackgroundTask(os.unlink, out_path),
    )
