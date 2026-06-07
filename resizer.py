from PIL import Image
import os

def resize_icon(source, sizes):
    img = Image.open(source)
    for size in sizes:
        # Resize using LANCZOS for high quality
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        target = f"static/img/icon-{size}.png"
        resized.save(target)
        print(f"Created {target}")

if __name__ == "__main__":
    src = "static/img/jarvis_orig.png"
    if os.path.exists(src):
        resize_icon(src, [192, 512])
    else:
        print(f"Error: {src} not found")
