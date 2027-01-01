
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    HTTPException
)

from app.services.vlm_service import vlm_service
from app.schemas.response import VLMResponse


app = FastAPI(
    title="Intelligent Visual Assistant",
    description="VLM-powered image analysis API",
    version="1.0.0"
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

    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp"
    }

    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Unsupported image format"
        )

    try:
        image_data = image.file.read()

        if not image_data:
            raise HTTPException(
                status_code=400,
                detail="Empty image file"
            )

        answer = vlm_service.analyze_image(
            image_data=image_data,
            prompt=prompt
        )

        return VLMResponse(
            success=True,
            prompt=prompt,
            answer=answer,
            model="moondream"
        )

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"VLM analysis failed: {str(e)}"
        )

    finally:
        image.file.close()
