import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# === Load test results ===
df = pd.read_csv("ocr_test_results.csv")

# === Calculate per-character accuracy ===
total_per_class = df['true_label'].value_counts().sort_index()
correct_df = df[df["true_label"] == df["predicted_label"]]
correct_per_class = correct_df['true_label'].value_counts().sort_index()

# Align both series
accuracy_per_class = (correct_per_class / total_per_class).fillna(0) * 100

# === Plot per-character accuracy ===
# === Plot per-character accuracy with hue fix
plt.figure(figsize=(18, 6))
sns.barplot(
    x=accuracy_per_class.index,
    y=accuracy_per_class.values,
    hue=accuracy_per_class.index,
    palette="viridis",
    dodge=False,
    legend=False
)
plt.title("Per-Character Accuracy (%)")
plt.xlabel("Character")
plt.ylabel("Accuracy (%)")
plt.xticks(rotation=0)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()

