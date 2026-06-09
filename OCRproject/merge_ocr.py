import os
import shutil
import random

# ==== CONFIG ====
PROJECT_DIR = r"C:\Users\swath\OneDrive\Documents\OCRproject"

# Source datasets
SYNTHETIC_DATASET = os.path.join(PROJECT_DIR, "ocr_abcd_single_font_dataset")
REAL_DATASET = os.path.join(PROJECT_DIR, "real_abcd_ocr")

# Destination combined dataset
COMBINED_DIRS = {
    "train": os.path.join(PROJECT_DIR, "combined_train_abcd"),
    "val":   os.path.join(PROJECT_DIR, "combined_val_abcd"),
    "test":  os.path.join(PROJECT_DIR, "combined_test_abcd"),
}

CLASSES = ["a", "b", "c", "d"]

# Train/Val/Test split ratio
SPLIT_RATIOS = {
    "train": 0.7,   # 70% training
    "val":   0.15,  # 15% validation
    "test":  0.15   # 15% testing
}

# ==== STEP 1: CREATE DESTINATION STRUCTURE ====
print("📂 Preparing combined dataset structure...")
for split, dest in COMBINED_DIRS.items():
    for cls in CLASSES:
        os.makedirs(os.path.join(dest, cls), exist_ok=True)

# ==== STEP 2: COLLECT FILES FROM BOTH DATASETS ====
def collect_files(dataset_dir, cls):
    """Return list of file paths for a given class folder in dataset."""
    cls_path = os.path.join(dataset_dir, cls)
    if not os.path.exists(cls_path):
        print(f"⚠️ Skipping missing class folder: {cls_path}")
        return []
    return [os.path.join(cls_path, f) for f in os.listdir(cls_path)
            if f.lower().endswith((".png", ".jpg", ".jpeg"))]

all_files = {cls: [] for cls in CLASSES}

for cls in CLASSES:
    all_files[cls].extend(collect_files(SYNTHETIC_DATASET, cls))
    all_files[cls].extend(collect_files(REAL_DATASET, cls))

# ==== STEP 3: SPLIT AND COPY ====
print("\n📂 Splitting into Train/Val/Test...")
for cls, files in all_files.items():
    random.shuffle(files)  # shuffle for randomness
    total = len(files)
    if total == 0:
        print(f"⚠️ No files found for class '{cls}' — skipping.")
        continue

    train_end = int(total * SPLIT_RATIOS["train"])
    val_end = train_end + int(total * SPLIT_RATIOS["val"])

    split_map = {
        "train": files[:train_end],
        "val":   files[train_end:val_end],
        "test":  files[val_end:]
    }

    for split, file_list in split_map.items():
        dest_cls = os.path.join(COMBINED_DIRS[split], cls)
        for src_path in file_list:
            fname = os.path.basename(src_path)
            dest_path = os.path.join(dest_cls, fname)
            shutil.copy(src_path, dest_path)

# ==== STEP 4: SUMMARY ====
print("\n✅ Combined dataset created successfully!")
for split, dest in COMBINED_DIRS.items():
    print(f"   {split.capitalize()}: {dest}")
    for cls in CLASSES:
        cls_path = os.path.join(dest, cls)
        count = len(os.listdir(cls_path))
        print(f"      {cls}: {count} images")
