import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageOps
from tqdm import tqdm

# ==== CONFIGURATION ====
OUTPUT_DIR = "ocr_abcd_single_font_dataset"  # where images will be saved
CHARS = ["a", "b", "c", "d"]                # first four letters
IMAGES_PER_CLASS = 500                      # number of images per letter
IMG_SIZE = (64, 64)                          # image size (width, height)
FONT_PATH = r"C:\Windows\Fonts\ARLRDBD.ttf"          # path to single font (.ttf file)
MAX_SLANT = 0.35                             # slant intensity
ROTATION_RANGE = 7                           # max degrees to rotate
STROKE_WIDTH_RANGE = (0, 3)                  # min/max stroke thickness

# ==== ENSURE OUTPUT STRUCTURE ====
os.makedirs(OUTPUT_DIR, exist_ok=True)
for ch in CHARS:
    os.makedirs(os.path.join(OUTPUT_DIR, ch), exist_ok=True)

# ==== SLANT FUNCTION ====
def apply_slant(image, max_shear=MAX_SLANT):
    """Apply horizontal shear to mimic slanted handwriting."""
    width, height = image.size
    shear = random.uniform(-max_shear, max_shear)
    matrix = (1, shear, 0, 0, 1, 0)
    return image.transform((width, height), Image.AFFINE, matrix, resample=Image.BICUBIC, fillcolor=255)

# ==== DRAW CHARACTER WITH RANDOM STROKE ====
def draw_char(draw, position, char, font, text_color=0):
    """Draw a character with random stroke thickness."""
    stroke_width = random.randint(*STROKE_WIDTH_RANGE)
    draw.text(position, char, font=font, fill=text_color, stroke_width=stroke_width, stroke_fill=text_color)

# ==== GENERATE SINGLE CHARACTER IMAGE ====
def generate_char_image(char):
    # Random font size (to vary thickness and spacing)
    font_size = random.randint(42, 54)
    font = ImageFont.truetype(FONT_PATH, font_size)

    # Create blank white image
    img = Image.new("L", IMG_SIZE, 255)
    draw = ImageDraw.Draw(img)

    # Get text size
    bbox = draw.textbbox((0, 0), char, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]


    # Center text on image
    pos = ((IMG_SIZE[0] - w) // 2, (IMG_SIZE[1] - h) // 2)
    draw_char(draw, pos, char, font)

    # Apply slant
    img = apply_slant(img)

    # Optional random rotation
    if random.random() > 0.5:
        img = img.rotate(random.uniform(-ROTATION_RANGE, ROTATION_RANGE), resample=Image.BICUBIC, expand=False, fillcolor=255)

    # Final size check & centering
    img = ImageOps.fit(img, IMG_SIZE, method=Image.BICUBIC, centering=(0.5, 0.5))
    return img

# ==== GENERATE DATASET ====
print(f"📂 Generating dataset in '{OUTPUT_DIR}'...")
for char in CHARS:
    print(f"  - Generating {IMAGES_PER_CLASS} images for '{char}'...")
    save_dir = os.path.join(OUTPUT_DIR, char)
    for i in tqdm(range(IMAGES_PER_CLASS)):
        img = generate_char_image(char)
        img.save(os.path.join(save_dir, f"{char}_{i:04d}.png"))

print("✅ Synthetic dataset created successfully!")
print(f"📁 Dataset folder: {OUTPUT_DIR}")
print(f"   Classes: {CHARS}")
print(f"   Total images: {len(CHARS) * IMAGES_PER_CLASS}")
