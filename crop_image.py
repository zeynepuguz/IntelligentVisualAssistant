from PIL import Image

image = Image.open("images/test_image.jpg")

width, height = image.size

# Neon yazının bulunduğu alanı kesiyoruz
left = int(width * 0.08)
top = int(height * 0.20)
right = int(width * 0.92)
bottom = int(height * 0.48)

cropped = image.crop(
    (left, top, right, bottom)
)

# Görseli büyütüyoruz
cropped = cropped.resize(
    (cropped.width * 2, cropped.height * 2)
)

cropped.save("images/neon_crop.jpg")

print("Cropped image saved!")