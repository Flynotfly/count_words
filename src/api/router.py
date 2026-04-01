from fastapi import APIRouter, UploadFile, File, HTTPException


router = APIRouter()


@router.post("/public/report/export")
async def export_file(
        file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")

    ...
