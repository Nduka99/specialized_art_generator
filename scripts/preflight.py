"""
Phase 1 Pre-Flight Checklist — Environment & Dependency Verification
=====================================================================
Agent: A2 (Dependency Auditor) | Manager: M1 (DevOps Lead)

Run this script after installing requirements.txt to verify
that the environment is correctly configured for LoRA training.

Usage:
    python scripts/preflight.py
"""

# Fix Windows console encoding for emoji/unicode output
import os
os.environ["PYTHONIOENCODING"] = "utf-8"
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

import importlib
from pathlib import Path


def check(label: str, condition: bool, detail: str = "") -> bool:
    """Print a pass/fail check line."""
    icon = "✅" if condition else "❌"
    msg = f"  {icon} {label}"
    if detail:
        msg += f": {detail}"
    print(msg)
    return condition


def main() -> int:
    print("=" * 60)
    print("  🔧 Phase 1 Pre-Flight Checklist")
    print("  Agent: A2 (Dependency Auditor)")
    print("=" * 60)
    print()

    all_pass = True

    # ── 1. Python Version ──────────────────────────────────────
    print("── Python ──")
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    all_pass &= check("Python version", sys.version_info >= (3, 10), py_ver)
    print()

    # ── 2. PyTorch & CUDA ──────────────────────────────────────
    print("── PyTorch & CUDA ──")
    try:
        import torch
        all_pass &= check("PyTorch installed", True, torch.__version__)
        cuda_ok = torch.cuda.is_available()
        all_pass &= check("CUDA available", cuda_ok)

        if cuda_ok:
            gpu_name = torch.cuda.get_device_name(0)
            vram_gb = torch.cuda.get_device_properties(0).total_memory / 1e9
            all_pass &= check("GPU detected", True, gpu_name)
            all_pass &= check("VRAM", vram_gb >= 7.0, f"{vram_gb:.1f} GB")
            all_pass &= check("CUDA version", True, torch.version.cuda or "N/A")
        else:
            all_pass = False
            print("  ⚠️  CUDA not available — GPU training will not work.")
    except ImportError:
        all_pass = False
        check("PyTorch installed", False, "NOT FOUND")
    print()

    # ── 3. Critical Packages ───────────────────────────────────
    print("── Critical Packages ──")
    critical = [
        ("torchvision", "torchvision"),
        ("torchaudio", "torchaudio"),
        ("diffusers", "diffusers"),
        ("transformers", "transformers"),
        ("accelerate", "accelerate"),
        ("peft", "peft"),
        ("safetensors", "safetensors"),
        ("bitsandbytes", "bitsandbytes"),
    ]
    for display_name, module_name in critical:
        try:
            mod = importlib.import_module(module_name)
            ver = getattr(mod, "__version__", "OK")
            all_pass &= check(display_name, True, ver)
        except ImportError:
            all_pass &= check(display_name, False, "NOT FOUND")
    print()

    # ── 4. VRAM Optimization ──────────────────────────────────
    print("── VRAM Optimization ──")
    try:
        import xformers
        ver = getattr(xformers, "__version__", "OK")
        all_pass &= check("xformers", True, ver)
    except ImportError:
        all_pass &= check("xformers", False, "NOT FOUND — memory-efficient attention unavailable")
    print()

    # ── 5. Image Processing ────────────────────────────────────
    print("── Image Processing ──")
    img_pkgs = [
        ("Pillow (PIL)", "PIL"),
        ("OpenCV", "cv2"),
        ("NumPy", "numpy"),
    ]
    for display_name, module_name in img_pkgs:
        try:
            mod = importlib.import_module(module_name)
            ver = getattr(mod, "__version__", "OK")
            all_pass &= check(display_name, True, ver)
        except ImportError:
            all_pass &= check(display_name, False, "NOT FOUND")
    print()

    # ── 6. Utilities ───────────────────────────────────────────
    print("── Utilities ──")
    util_pkgs = [("tqdm", "tqdm"), ("matplotlib", "matplotlib")]
    for display_name, module_name in util_pkgs:
        try:
            mod = importlib.import_module(module_name)
            ver = getattr(mod, "__version__", "OK")
            all_pass &= check(display_name, True, ver)
        except ImportError:
            all_pass &= check(display_name, False, "NOT FOUND")
    print()

    # ── 7. Folder Structure ────────────────────────────────────
    print("── Folder Structure ──")
    project_root = Path(__file__).resolve().parent.parent
    expected_dirs = [
        "Art",
        "References/Poses",
        "References/Interiors",
        "References/Outdoors_Nature",
        "References/Outdoors_Urban",
        "References/Animals",
        "notebooks",
        "scripts",
        "training",
        "outputs/test_grids",
        "outputs/approved",
    ]
    for d in expected_dirs:
        dir_path = project_root / d
        all_pass &= check(d, dir_path.is_dir())
    print()

    # ── 8. Art Files ───────────────────────────────────────────
    print("── Dataset ──")
    art_dir = project_root / "Art"
    if art_dir.is_dir():
        art_files = list(art_dir.glob("*.*"))
        count = len(art_files)
        all_pass &= check("Artworks found", count > 0, f"{count} files")
    else:
        all_pass &= check("Art/ directory", False, "NOT FOUND")
    print()

    # ── Summary ────────────────────────────────────────────────
    print("=" * 60)
    if all_pass:
        print("  🟢 ALL CHECKS PASSED — Environment is ready!")
        print("  M1 (DevOps Lead): Phase 1 SIGNED OFF ✔")
    else:
        print("  🔴 SOME CHECKS FAILED — Review errors above.")
        print("  M1 (DevOps Lead): Phase 1 sign-off BLOCKED ✘")
    print("=" * 60)

    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
