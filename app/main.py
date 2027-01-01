
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    HTTPException
)

from app.services.vlm_service import vlm_service
from app.utils.image_processor import image_processor
from app.schemas.response import VLMResponse


app = FastAPI(
    title="Intelligent Visual Assistant",
    description="VLM-powered image analysis API",
    version="1.1.0"
)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "message": "VLM API is ready"
    }


@app.post("/analyze", response_model=VLMResponse)
def analyze_image(
    image: UploadFile = File(...),
    prompt: str = Form(...)
):

    if image.content_type not in {
        "image/jpeg",
        "image/png",
        "image/webp"
    }:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format"
        )

    try:
        # 1. Dosyayı oku
        image_data = image.file.read()

        # 2. Görseli işle
        processed_image = image_processor.process(
            image_data
        )

        # 3. VLM'e gönder
        answer = vlm_service.analyze_image(
            image_data=processed_image,
            prompt=prompt
        )

        return VLMResponse(
            success=True,
            prompt=prompt,
            answer=answer,
            model="moondream"
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"VLM analysis failed: {str(e)}"
        )

    finally:
        image.file.close()
