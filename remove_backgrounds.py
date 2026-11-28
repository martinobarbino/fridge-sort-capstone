from PIL import Image
from pathlib import Path
from data import food_images
from collections import deque

image_folder = Path(__file__).parent / "images"

#loop through each image in the image folder and delete the background of each food image perminently
def removeBackground(image, threshold=240):
    image = image.convert("RGBA")

    pixels = image.getdata()
    new_pixels = []

    for r, g, b, a in pixels:

        # Check if the pixel is white or nearly white
        if r >= threshold and g >= threshold and b >= threshold:
            new_pixels.append((r, g, b, 0))
        else:
            new_pixels.append((r, g, b, a))

    image.putdata(new_pixels)

    return image

# Process all food images
for food, image_path in food_images.items():

    food_path = image_folder / Path(image_path).name

    if not food_path.is_file():
        print(f"Image not found: {food}")
        continue

    # Open the original image
    image = Image.open(food_path).convert("RGBA")

    # Remove the white background
    image = removeBackground(image)

    # Create a new transparent PNG file
    new_path = image_folder / f"{food_path.stem}_transparent.png"

    # Save the new image
    image.save(new_path)

    print(f"Completed: {food} -> {new_path.name}")


print("All food images have been processed!")