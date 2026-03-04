# 🎨 Personal AI Art Generator — Phase 1

> Train a custom LoRA on 64 original colored digital artworks to generate new, on-brand art via text prompts, guided by extensive reference libraries.

## Hardware

| Component | Specification |
|-----------|---------------|
| **CPU** | AMD Ryzen 7000 Series |
| **RAM** | 64 GB System RAM |
| **GPU** | NVIDIA RTX 4060 (8 GB VRAM) |
| **OS** | Windows (Lenovo LOQ) |

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Nduka99/specialized_art_generator.git
cd specialized_art_generator

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run pre-flight checks
python scripts/preflight.py
```

## Project Structure

```
phase1_art_generator/
├── .agents/                    # Agent workflow definitions
├── .gitignore                  # Security policy
├── README.md                   # This file
├── requirements.txt            # Python dependencies
├── implementation_plan.md      # Full pipeline blueprint
├── plan.md                     # Original research notes
│
├── Art/                        # 64 original artworks           [GITIGNORED]
├── References/                 # Reference images for generation [GITIGNORED]
│   ├── Poses/
│   ├── Interiors/
│   ├── Outdoors_Nature/
│   ├── Outdoors_Urban/
│   └── Animals/
│
├── notebooks/                  # Jupyter notebooks
│   └── artgen.ipynb            # Main project notebook
│
├── scripts/                    # Utility scripts
│   └── preflight.py            # GPU & dependency verification
│
├── training/                   # Kohya sd-scripts + configs
│   └── config.toml             # Training hyperparameters
│
├── outputs/                    # Generated artwork              [GITIGNORED]
│   ├── test_grids/
│   └── approved/
│
└── venv/                       # Virtual environment            [GITIGNORED]
```

## Agent Team

This project follows a multi-agent management structure. See `implementation_plan.md` §0 for the full organizational chart and agent roster.

| Phase | Manager | Workers |
|-------|---------|---------|
| §1 Environment & Tooling | 🔧 DevOps Lead (M1) | Environment Architect (A1), Dependency Auditor (A2) |
| §2 Dataset Preparation | 🎨 Data Curator Lead (M2) | Image Processor (A3), Caption Writer (A4), Reference Librarian (A5), Validator (A6) |
| §3–4 Model & Training | 🧠 ML Architect Lead (M3) | Model Researcher (A7), HP Tuner (A8), Training Monitor (A9) |
| §5–6 Inference & Composition | 🖥️ Platform Engineer Lead (M4) | ComfyUI Engineer (A10), ControlNet Specialist (A11), IP-Adapter Specialist (A12) |
| §7 Evaluation | 🔍 QA Director (M5) | Style Analyst (A13), Prompt Tester (A14), Regression Tester (A15) |
| §8 Data Banking | 📦 Asset Archivist Lead (M6) | Metadata Cataloger (A16), Approval Gatekeeper (A17) |

## Security Policy

See `.gitignore` and `implementation_plan.md` §11. Original artworks, trained models, and generated outputs are **never committed** to the repository.

## License

Private project. All artworks and generated content are proprietary intellectual property.
