---
description: Phase 1 Environment & Tooling — setup workflow for the AI Art Generator project
---

# Phase 1: Environment & Tooling Workflow

> **Manager:** 🔧 DevOps Lead (M1)
> **Workers:** Environment Architect (A1), Dependency Auditor (A2)

## Pre-Requisites
- Python 3.10+ installed on system
- NVIDIA GPU with CUDA-compatible drivers
- Git installed and configured

## Steps

### A1 (Environment Architect) Tasks

1. Create the virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

// turbo
2. Install all dependencies
```bash
pip install -r requirements.txt
```

3. Install Jupyter kernel for the project
```bash
python -m ipykernel install --user --name artgen --display-name "Art Generator (Phase 1)"
```

### A2 (Dependency Auditor) Tasks

// turbo
4. Run the pre-flight checklist
```bash
python scripts/preflight.py
```

5. Verify all checks pass (CUDA, GPU, VRAM, packages, folder structure)

### M1 (DevOps Lead) Sign-Off

- [ ] CUDA detected and functional
- [ ] xformers compiled successfully
- [ ] All packages installed without version conflicts
- [ ] Folder structure matches §10 of implementation plan
- [ ] Git repository initialized with .gitignore applied
- [ ] Initial commit pushed to GitHub

## Troubleshooting

- **xformers fails to install:** Try `pip install xformers --no-build-isolation`
- **CUDA not detected:** Ensure NVIDIA drivers are up to date (`nvidia-smi`)
- **bitsandbytes errors on Windows:** Install the Windows-compatible fork: `pip install bitsandbytes-windows` or use `pip install bitsandbytes>=0.43.1`
