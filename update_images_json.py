"""
Update images.json with current comparison images
Run this after generating new comparison images
"""

import json
from pathlib import Path

# Get all comparison images
images_dir = Path(__file__).parent / "images"
comparison_images = sorted([
    f.name for f in images_dir.glob("*_comparison.*")
    if f.suffix.lower() in ['.jpg', '.jpeg', '.png']
])

# Write to images.json
output_file = Path(__file__).parent / "images.json"
with open(output_file, 'w') as f:
    json.dump(comparison_images, f, indent=2)

print(f"✅ Updated images.json with {len(comparison_images)} images")
