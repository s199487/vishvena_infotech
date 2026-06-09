import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import matplotlib.font_manager as fm

IMG_SIZE = (64, 64)
FONT_SIZE = 48
AUGMENTED_DIR = "boosted_samples"
NUM_SAMPLES_PER_CHAR = 100  # You can change this

# Sample input (replace with your list)
confused_chars = ['R', 'K', 'G', 'D', 'N', 'W', 'A', 'L', 'M', 'S', 'I', 'J', 'U', 'Y', 'F']

# Ensure base directory exists
os.makedirs(AUGMENTED_DIR, exist_ok=True)

# Load system fonts
font_files = [f for f in fm.findSystemFonts(fontpaths=None, fontext='ttf') if "emoji" not in f.lower()]
if not font_files:
    print("❌ No fonts found.")
    exit()

def generate_augmented_image(char, font_path, index):
    try:
        font = ImageFont.truetype(font_path, FONT_SIZE + random.randint(-3, 3))

        # Test if the font can render the character
        test_img = Image.new("L", IMG_SIZE, color=255)
        test_draw = ImageDraw.Draw(test_img)
        bbox = test_draw.textbbox((0, 0), char, font=font)

        if bbox is None or (bbox[2] - bbox[0] == 0 or bbox[3] - bbox[1] == 0):
            print(f"⚠️ Skipped: '{char}' not renderable by font: {os.path.basename(font_path)}")
            return

        # Draw character
        img = Image.new("L", IMG_SIZE, color=255)
        draw = ImageDraw.Draw(img)

        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (IMG_SIZE[0] - w) // 2 - bbox[0] + random.randint(-2, 2)
        y = (IMG_SIZE[1] - h) // 2 - bbox[1] + random.randint(-2, 2)
        draw.text((x, y), char, fill=0, font=font)

        # Rotate + Blur
        img = img.rotate(random.choice([-5, 0, 5]), fillcolor=255)
        if random.random() < 0.3:
            img = img.filter(ImageFilter.GaussianBlur(radius=random.uniform(0.1, 1.0)))

        # Save image
        char_dir = os.path.join(AUGMENTED_DIR, char)
        os.makedirs(char_dir, exist_ok=True)
        filename = os.path.join(char_dir, f"{char}_{index}.png")
        img.save(filename)
        print(f"✅ Saved: {filename}")

    except Exception as e:
        print(f"❌ Error for '{char}' with font {os.path.basename(font_path)}: {e}")

def boost_confused_classes(confused_chars, num_samples=100):
    for char in confused_chars:
        count = 0
        tries = 0
        while count < num_samples and tries < num_samples * 5:
            font_path = random.choice(font_files)
            generate_augmented_image(char, font_path, count)
            count += 1
            tries += 1
    print(f"\n✅ Finished generating {num_samples} samples per character.")

# 🔁 Call the booster function
boost_confused_classes(confused_chars, NUM_SAMPLES_PER_CHAR)
