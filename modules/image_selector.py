import os
import random

def get_random_background(category):
    folder = f"assets/{category}"

    if not os.path.exists(folder):
        raise Exception(f"{folder} does not exist.")

    images = [
        file for file in os.listdir(folder)
        if file.endswith((".jpg", ".jpeg", ".png"))
    ]

    if len(images) == 0:
        raise Exception(f"No images found in {folder}")

    return os.path.join(folder, random.choice(images))