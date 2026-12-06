from PIL import Image
from pathlib import Path
from data import food_images

# Food images that need a gray background
foods_to_update = ["Milk", "Bagels"]

for food in foods_to_update:

    image_path = Path(__file__).parent / food_images[food]

    image = Image.open(image_path).convert("RGBA")

    # Create a gray background
    background = Image.new(
        "RGBA",
        image.size,
        (128, 128, 128, 255)
    )

    # Place the food image over the gray background
    background = Image.alpha_composite(background, image)

    # Permanently update the image
    background.save(image_path)

    print(f"Updated {food}")