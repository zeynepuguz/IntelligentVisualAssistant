
import ollama


class VLMService:

    def __init__(self, model_name: str = "moondream"):
        self.model_name = model_name

        self.client = ollama.Client(
            host="http://localhost:11434"
        )

    def analyze_image(
        self,
        image_data: bytes,
        prompt: str
    ) -> str:

        if not image_data:
            raise ValueError("Image data is empty")

        response = self.client.chat(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [image_data]
                }
            ]
        )

        return response["message"]["content"]


vlm_service = VLMService()
