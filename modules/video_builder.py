from moviepy import ImageClip
import os


def create_reel(image_path, output_path):

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    clip = (
        ImageClip(image_path)
        .with_duration(15)
        .resized((1080, 1920))
    )

    clip.write_videofile(
        output_path,
        fps=30,
        codec="libx264"
    )

    print("Video created successfully!")