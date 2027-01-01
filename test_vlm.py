import ollama
from pathlib import Path

image_path = Path("images/neon_crop.jpg")

prompt = """
Read the text visible in this image.

Return only the exact text.
Do not translate.
Do not explain.
Do not describe the image.
"""

response = ollama.chat(
    model="moondream",
    messages=[
        {
            "role": "user",
            "content": prompt,
            "images": [str(image_path)]
        }
    ]
)

print("OCR RESULT:")
print(response["message"]["content"])