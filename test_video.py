from modules.image_selector import get_random_background
from modules.video_builder import create_reel

image = get_random_background("finance")

create_reel(
    image_path=image,
    output_path="output/reel.mp4"
)

print("Reel created successfully!")