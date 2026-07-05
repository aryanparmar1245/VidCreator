import os

from modules.ai_writer import generate_reel
from modules.image_selector import get_random_background
from modules.text_overlay import create_reel_image
from modules.video_builder import create_reel


def extract_section(text, section):

    lines = text.split("\n")

    for line in lines:

        clean = line.replace("**", "").strip()

        if clean.lower().startswith(section.lower()):

            return clean.split(":", 1)[1].strip()

    return ""


def build_reel():

    print("=" * 40)
    print("AI CONTENT STUDIO")
    print("=" * 40)

    # Generate AI Script
    script = generate_reel("wealth_mindset.txt")

    print("\n========== AI SCRIPT ==========")
    print(script)
    print("===============================\n")

    # Extract Title & Body
    title = extract_section(script, "Title:")
    body = extract_section(script, "Body:")

    print("Title:", title)
    print("Body :", body)

    # Select Background
    image = get_random_background("finance")

    print("\nBackground Selected:")
    print(image)

    # Create output folder
    os.makedirs("output", exist_ok=True)

    # Create final image
    create_reel_image(
        background_path=image,
        title=title,
        body=body,
        output_path="output/final_image.jpg"
    )

    print("\nFinal image created!")

    # Create video
    create_reel(
        image_path="output/final_image.jpg",
        output_path="output/reel.mp4"
    )

    print("\n🎉 Reel created successfully!")