from fastapi import APIRouter, UploadFile, File
import cloudinary.uploader
import cloudinary_config
from auth import verify_token
from fastapi import Depends

router = APIRouter()


@router.post("/image")
async def upload_image(
    file: UploadFile = File(...),
    user=Depends(verify_token)
):

    result = cloudinary.uploader.upload(
        file.file,
        folder="pd-interiors/images"
    )

    return {
        "url": result["secure_url"]
    }


@router.post("/video")
async def upload_video(
    file: UploadFile = File(...),
    user=Depends(verify_token)
):

    result = cloudinary.uploader.upload(
        file.file,
        resource_type="video",
        folder="pd-interiors/videos"
    )

    return {
        "url": result["secure_url"]
    }