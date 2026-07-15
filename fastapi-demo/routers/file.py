from fastapi import APIRouter, UploadFile, File
import shutil
from fastapi.responses import FileResponse

router = APIRouter(
  prefix="/files",
  tags=["files"]
)

# normal file upload
@router.post("/file/")
async def post_file(file: bytes = File(...)):
    content = file.decode("utf-8")
    lines = content.splitlines()
    return {"lines": lines}

# upload file with UploadFile
@router.post("/uploadfile/")
async def create_upload_file(file: UploadFile = File(...)):
    path = f"uploads/{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": path, "content_type": file.content_type}

# download file
@router.get("/downloadfile/{filename}", response_class=FileResponse)
async def download_file(filename: str):
    path = f"uploads/{filename}"
    # link to download file
    # return FileResponse(path, filename=filename)
    return path
