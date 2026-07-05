print("===== TEST STARTED =====")

from modules.text_overlay import create_text_image

print("Import successful")

create_text_image(
    title="HELLO",
    body="THIS IS A TEST",
    output_path="output/text.png"
)

print("Image created")