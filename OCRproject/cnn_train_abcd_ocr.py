import os
import random
import json
from PIL import Image, ImageDraw, ImageFont, ImageOps
from tqdm import tqdm

# ==== CONFIG ====
OUTPUT_DIR = "multilingual_ocr_dataset"
CLASS_INDEX_FILE = os.path.join(OUTPUT_DIR, "class_indices.json")
IMG_SIZE = (64, 64)

# English uppercase A–Z
ENGLISH_UPPER = [chr(c) for c in range(ord("A"), ord("Z") + 1)]
# English lowercase a–z
ENGLISH_LOWER = [chr(c) for c in range(ord("a"), ord("z") + 1)]

# Brahmi Unicode range U+11000–U+1107F
BRAHMI = [chr(c) for c in range(0x11000, 0x1107F + 1)]
# Sharada Unicode range U+11180–U+111DF
SHARADA = [chr(c) for c in range(0x11180, 0x111DF + 1)]

# Combine all classes
CLASSES = ENGLISH_UPPER + ENGLISH_LOWER + BRAHMI + SHARADA

# Images per class
IMAGES_PER_CLASS = 200  

# ==== FONT SETUP ====
ENGLISH_FONTS = [
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\times.ttf",
    r"C:\Windows\Fonts\calibri.ttf",
    r"C:\Windows\Fonts\comic.ttf",    # adjust depending on system
    r"C:\Windows\Fonts\cour.ttf"
]

INDIC_FONTS = [
    r"C:\Users\swath\AppData\Local\Microsoft\Windows\Fonts\NotoSansBrahmi-Regular.ttf",
    r"C:\Users\swath\AppData\Local\Microsoft\Windows\Fonts\NotoSansSharada-Regular.ttf",
    r"C:\Windows\Fonts\Nirmala.ttf"   # fallback if available
]

ROTATION_RANGE = 7
STROKE_WIDTH_RANGE = (0, 2)

# ==== ENSURE OUTPUT STRUCTURE ====
os.makedirs(OUTPUT_DIR, exist_ok=True)
for ch in CLASSES:
    folder_name = f"{ord(ch)}"  # Unicode codepoint folder
    os.makedirs(os.path.join(OUTPUT_DIR, folder_name), exist_ok=True)

# ==== DRAW CHARACTER ====
def draw_char(draw, position, char, font, text_color=0):
    stroke_width = random.randint(*STROKE_WIDTH_RANGE)
    draw.text(position, char, font=font, fill=text_color,
              stroke_width=stroke_width, stroke_fill=text_color)

# ==== GENERATE SINGLE CHARACTER IMAGE ====
def generate_char_image(char):
    if char in ENGLISH_UPPER or char in ENGLISH_LOWER:
        font_list = ENGLISH_FONTS
    else:
        font_list = INDIC_FONTS

    font_path = random.choice(font_list)
    if not os.path.exists(font_path):
        return None

    font_size = random.randint(42, 56)
    try:
        font = ImageFont.truetype(font_path, font_size)
    except Exception as e:
        print(f"⚠️ Font error for {char} ({ord(char)}): {e}")
        return None

    img = Image.new("L", IMG_SIZE, 255)  # white background
    draw = ImageDraw.Draw(img)

    try:
        bbox = draw.textbbox((0, 0), char, font=font)
    except Exception:
        return None  # character not renderable

    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pos = ((IMG_SIZE[0] - w) // 2, (IMG_SIZE[1] - h) // 2)
    draw_char(draw, pos, char, font)

    # Random rotation
    if random.random() > 0.5:
        img = img.rotate(random.uniform(-ROTATION_RANGE, ROTATION_RANGE),
                         resample=Image.BICUBIC, expand=False, fillcolor=255)

    # Ensure final size
    img = ImageOps.fit(img, IMG_SIZE, method=Image.BICUBIC, centering=(0.5, 0.5))
    return img

# ==== GENERATE DATASET ====
print(f"📂 Generating multilingual dataset in '{OUTPUT_DIR}'...")
for char in CLASSES:
    folder_name = f"{ord(char)}"
    save_dir = os.path.join(OUTPUT_DIR, folder_name)
    print(f"  - Generating {IMAGES_PER_CLASS} images for '{char}' (U+{ord(char):04X})...")
    for i in tqdm(range(IMAGES_PER_CLASS)):
        img = generate_char_image(char)
        if img is not None:
            img.save(os.path.join(save_dir, f"{ord(char)}_{i:04d}.png"))

# ==== SAVE CLASS INDEX MAPPING ====
class_indices = {str(ord(ch)): ch for ch in CLASSES}
with open(CLASS_INDEX_FILE, "w", encoding="utf-8") as f:
    json.dump(class_indices, f, ensure_ascii=False, indent=2)

print("✅ Multilingual synthetic dataset created successfully!")
print(f"📁 Dataset root: {OUTPUT_DIR}")
print(f"   Total classes: {len(CLASSES)}")
print(f"   Total images (approx): {len(CLASSES) * IMAGES_PER_CLASS}")
print(f"💾 Class mapping saved at: {CLASS_INDEX_FILE}")
