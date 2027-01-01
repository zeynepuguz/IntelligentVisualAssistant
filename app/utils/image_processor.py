
from io import BytesIO

from PIL import (
    Image,
    ImageOps,
    UnidentifiedImageError
)


class ImageProcessor:

    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
    MAX_IMAGE_DIMENSION = 1280
    ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}

    def process(self, image_data: bytes) -> bytes:

        # 1. Dosya boyutu kontrolü
        if not image_data:
            raise ValueError("Image is empty")

        if len(image_data) > self.MAX_FILE_SIZE:
            raise ValueError("Image exceeds 10 MB limit")

        try:
            # 2. Görselin gerçekten açılabildiğini kontrol et
            with Image.open(BytesIO(image_data)) as image:

                if image.format not in self.ALLOWED_FORMATS:
                    raise ValueError("Unsupported image format")

                image.verify()

            # verify() sonrasında görseli tekrar açıyoruz
            with Image.open(BytesIO(image_data)) as image:

                # EXIF orientation düzeltmesi
                image = ImageOps.exif_transpose(image)

                width, height = image.size

                if width < 1 or height < 1:
                    raise ValueError("Invalid image dimensions")

                # 3. Büyük görselleri küçült
                image.thumbnail(
                    (
                        self.MAX_IMAGE_DIMENSION,
                        self.MAX_IMAGE_DIMENSION
                    )
                )

                # 4. RGB formatına dönüştür
                if image.mode in ("RGBA", "LA") or "transparency" in image.info:
                    rgba = image.convert("RGBA")
                    background = Image.new(
                        "RGB",
                        rgba.size,
                        (255, 255, 255)
                    )
                    background.paste(
                        rgba,
                        mask=rgba.getchannel("A")
                    )
                    image = background
                else:
                    image = image.convert("RGB")

                # 5. İşlenmiş görseli bellekte JPEG olarak sakla
                output = BytesIO()

                image.save(
                    output,
                    format="JPEG",
                    quality=90,
                    optimize=True
                )

                return output.getvalue()

        except UnidentifiedImageError:
            raise ValueError("Invalid image file")

        except OSError as e:
            raise ValueError(f"Image processing failed: {e}")


image_processor = ImageProcessor()
