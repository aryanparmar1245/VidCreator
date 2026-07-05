from PIL import Image, ImageDraw, ImageFont
import textwrap


def create_reel_image(background_path, title, body, output_path):

    # Open and resize background
    image = Image.open(background_path).convert("RGB")
    image = image.resize((1080, 1920))

    draw = ImageDraw.Draw(image)

    # Load font
    try:
        font_path = "C:/Windows/Fonts/arial.ttf"
        title_font = ImageFont.truetype(font_path, 75)
        body_font = ImageFont.truetype(font_path, 45)
    except:
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()

    # Wrap text
    wrapped_title = "\n".join(textwrap.wrap(title, width=18))
    wrapped_body = "\n".join(textwrap.wrap(body, width=32))

    # Calculate text size
    title_box = draw.multiline_textbbox(
        (0, 0),
        wrapped_title,
        font=title_font
    )

    body_box = draw.multiline_textbbox(
        (0, 0),
        wrapped_body,
        font=body_font
    )

    title_height = title_box[3] - title_box[1]
    body_height = body_box[3] - body_box[1]

    padding = 60

    card_height = (
        title_height +
        body_height +
        padding * 3
    )

    top = 180
    left = 60
    right = 1020
    bottom = top + card_height

    # Dark card
    draw.rounded_rectangle(
        [left, top, right, bottom],
        fill=(0, 0, 0),
        radius=30
    )

    # Draw title
    draw.multiline_text(
        (100, top + 40),
        wrapped_title,
        fill="white",
        font=title_font,
        spacing=15
    )

    # Draw body
    draw.multiline_text(
        (100, top + 80 + title_height),
        wrapped_body,
        fill="white",
        font=body_font,
        spacing=12
    )

    image.save(output_path)