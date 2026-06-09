import os
import random
import string
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
from tqdm import tqdm

# ⚙️ Configuration
SHARADA_CHARS = [
    '𑆀', '𑆁', '𑆂', '𑆃', '𑆄', '𑆅', '𑆆', '𑆇', '𑆈', '𑆉',
    '𑆊', '𑆋', '𑆌', '𑆍', '𑆎', '𑆏', '𑆐', '𑆑', '𑆒', '𑆓',
    '𑆔', '𑆕', '𑆖', '𑆗', '𑆘', '𑆙', '𑆚', '𑆛', '𑆜', '𑆝',
    '𑆞', '𑆟', '𑆠', '𑆡', '𑆢', '𑆣', '𑆤', '𑆥', '𑆦', '𑆧',
    '𑆨', '𑆩', '𑆪', '𑆫', '𑆬', '𑆭', '𑆮', '𑆯'
]

OUTPUT_DIR = "synthetic_sharada_ocr"
SAMPLES_PER_CLASS = 100
IMAGE_SIZE = (64, 64)
FONTS = ["arial.ttf", "times.ttf", "calibri.ttf"]  # Update with paths to Unicode-supporting fonts

# 📦 Create folders
def create_folders():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for char in SHARADA_CHARS:
        label_folder = os.path.join(OUTPUT_DIR, f"{ord(char)}")
        os.makedirs(label_folder, exist_ok=True)

# 🔁 Augmentation
def augment_image(img):
    if random.random() < 0.5:
        img = ImageOps.mirror(img)
    if random.random() < 0.5:
        img = ImageOps.invert(img)
    if random.random() < 0.3:
        img = img.filter(ImageFilter.GaussianBlur(radius=1))
    angle = random.randint(-15, 15)
    img = img.rotate(angle, expand=0, fillcolor=255)
    return img

# 🖼️ Render character
def render_character(char, font_path):
    img = Image.new("L", IMAGE_SIZE, color=255)
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype(font_path, 48)
    except Exception as e:
        print(f"⚠️ Font error with {font_path}: {e}")
        return None

    w, h = draw.textbbox((0, 0), char, font=font)[2:]
    x = (IMAGE_SIZE[0] - w) // 2
    y = (IMAGE_SIZE[1] - h) // 2

    draw.text((x, y), char, font=font, fill=0)
    return img

# 🚀 Main generator
def generate_synthetic_dataset():
    create_folders()
    total_images = 0

    for char in tqdm(SHARADA_CHARS, desc="🔤 Generating Sharada OCR dataset"):
        label_folder = os.path.join(OUTPUT_DIR, f"{ord(char)}")

        for i in range(SAMPLES_PER_CLASS):
            font_path = random.choice(FONTS)
            img = render_character(char, font_path)
            if img is None:
                continue

            img = augment_image(img)
            img_path = os.path.join(label_folder, f"{ord(char)}_{i}.png")
            img.save(img_path)
            total_images += 1

    print(f"✅ Generated {total_images} synthetic Sharada OCR images.")

# ▶️ Run
if __name__ == "__main__":
    generate_synthetic_dataset()
