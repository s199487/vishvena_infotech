import os
import shutil

# ==== CONFIGURATION ====
SYNTHETIC_DIR = r"C:\Users\swath\OneDrive\Documents\OCR2\synthetic_uppercase_lowercase_ocr"
REALISTIC_DIR = r"C:\Users\swath\OneDrive\Documents\OCR2\real_ocr_emnist"
OUTPUT_DIR = r"C:\Users\swath\OneDrive\Documents\OCR2\combined_uppercase_lowercase_ocr"

# ==== CREATE OUTPUT FOLDER ====
os.makedirs(OUTPUT_DIR, exist_ok=True)

def merge_datasets(src, dest):
    """Merge all letter folders from src into dest."""
    for class_name in os.listdir(src):
        src_class_dir = os.path.join(src, class_name)
        if not os.path.isdir(src_class_dir):
            continue  # Skip files

        dest_class_dir = os.path.join(dest, class_name)
        os.makedirs(dest_class_dir, exist_ok=True)

        for fname in os.listdir(src_class_dir):
            src_file = os.path.join(src_class_dir, fname)
            dest_file = os.path.join(dest_class_dir, fname)

            # Avoid overwriting by adding a counter
            if os.path.exists(dest_file):
                base, ext = os.path.splitext(fname)
                counter = 1
                while os.path.exists(dest_file):
                    dest_file = os.path.join(dest_class_dir, f"{base}_{counter}{ext}")
                    counter += 1

            shutil.copy2(src_file, dest_file)

        print(f"✅ Merged {class_name}: {len(os.listdir(src_class_dir))} files added.")

# ==== MERGE BOTH DATASETS ====
print("📂 Merging synthetic dataset...")
merge_datasets(SYNTHETIC_DIR, OUTPUT_DIR)

print("📂 Merging realistic dataset...")
merge_datasets(REALISTIC_DIR, OUTPUT_DIR)

# ==== FINAL COUNTS ====
print("\n📊 Final class counts:")
for class_name in sorted(os.listdir(OUTPUT_DIR)):
    class_dir = os.path.join(OUTPUT_DIR, class_name)
    if os.path.isdir(class_dir):
        print(f"{class_name}: {len(os.listdir(class_dir))} images")

print("\n🎯 Merge complete!")
print(f"📁 Final merged dataset saved in: {OUTPUT_DIR}")
