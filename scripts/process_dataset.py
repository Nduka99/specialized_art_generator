"""
Step 2A: Image Processing & Formatting
========================================
Agent: A3 (Image Processing Specialist) | Manager: M2 (Data Curator Lead)

Converts all 64 raw JPG artworks in Art/ to pristine lossless PNG files
in training/dataset/, preserving original quality and aspect ratios.

Kohya sd-scripts supports bucketing (variable aspect ratios), so we do
NOT force-crop or resize. We keep the original composition intact.

Usage:
    python scripts/process_dataset.py
"""

import os
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from pathlib import Path
from PIL import Image


def sanitize_filename(name: str) -> str:
    """
    Convert a messy filename like 'afro tech 3 fin(1).jpg'
    into a clean, filesystem-safe stem: 'afro_tech_3_fin_1'
    """
    stem = Path(name).stem
    # Replace spaces, parentheses, and dashes with underscores
    for ch in " ()-":
        stem = stem.replace(ch, "_")
    # Collapse multiple underscores
    while "__" in stem:
        stem = stem.replace("__", "_")
    # Strip leading/trailing underscores
    stem = stem.strip("_").lower()
    return stem


def process_dataset():
    project_root = Path(__file__).resolve().parent.parent
    src_dir = project_root / "Art"
    dst_dir = project_root / "training" / "dataset"

    if not src_dir.is_dir():
        print("❌ Art/ directory not found!")
        return 1

    # Create output directory
    dst_dir.mkdir(parents=True, exist_ok=True)

    # Gather all image files
    jpg_files = sorted(
        [f for f in src_dir.iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png")],
        key=lambda f: f.name.lower(),
    )

    if len(jpg_files) == 0:
        print("❌ No image files found in Art/!")
        return 1

    print("=" * 60)
    print("  🎨 Step 2A: Image Processing & Formatting")
    print("  Agent: A3 (Image Processing Specialist)")
    print("=" * 60)
    print()
    print(f"  Source:      {src_dir}")
    print(f"  Destination: {dst_dir}")
    print(f"  Files found: {len(jpg_files)}")
    print()

    success = 0
    errors = []
    manifest = []  # Track original -> clean name mapping

    for i, src_file in enumerate(jpg_files, 1):
        clean_name = sanitize_filename(src_file.name)
        dst_file = dst_dir / f"{clean_name}.png"

        try:
            img = Image.open(src_file)

            # Convert to RGB if necessary (some JPGs may have CMYK or palette modes)
            if img.mode not in ("RGB", "RGBA"):
                img = img.convert("RGB")

            # Save as lossless PNG (maximum quality, no compression artifacts)
            img.save(dst_file, format="PNG", optimize=False)

            w, h = img.size
            src_size_mb = src_file.stat().st_size / 1e6
            dst_size_mb = dst_file.stat().st_size / 1e6

            print(f"  ✅ [{i:2d}/{len(jpg_files)}] {src_file.name}")
            print(f"       → {dst_file.name}  ({w}×{h}, {src_size_mb:.1f} MB → {dst_size_mb:.1f} MB)")

            manifest.append({
                "index": i,
                "original": src_file.name,
                "clean": f"{clean_name}.png",
                "width": w,
                "height": h,
            })

            success += 1
            img.close()

        except Exception as e:
            print(f"  ❌ [{i:2d}/{len(jpg_files)}] {src_file.name} — ERROR: {e}")
            errors.append((src_file.name, str(e)))

    # Print summary
    print()
    print("=" * 60)
    print("  Processing Summary")
    print("=" * 60)
    print(f"  ✅ Successfully converted: {success}/{len(jpg_files)}")
    if errors:
        print(f"  ❌ Errors: {len(errors)}")
        for name, err in errors:
            print(f"       • {name}: {err}")
    print()

    # Print filename mapping for reference
    print("  Filename Mapping (original → clean):")
    print("  " + "-" * 56)
    for m in manifest:
        print(f"  {m['index']:2d}. {m['original']}")
        print(f"      → {m['clean']}  ({m['width']}×{m['height']})")
    print()

    # Final verdict
    if success == len(jpg_files) and not errors:
        print("  🟢 ALL FILES PROCESSED SUCCESSFULLY")
        print("  A3 (Image Processing Specialist): Step 2A complete.")
        print()
        print("  ⏸️  STOP POINT 1: Please visually inspect the PNG files in:")
        print(f"     {dst_dir}")
        print("  Confirm colors are unaltered and no corruption occurred.")
        return 0
    else:
        print("  🔴 SOME FILES FAILED — Review errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(process_dataset())
