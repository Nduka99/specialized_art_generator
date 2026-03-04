# Phase 1 — Definitive Implementation Plan: Personal AI Art Generator

> **Goal:** Train a custom LoRA on all 64 colored digital artworks to generate new, on-brand art via text prompts, guided by extensive reference libraries (poses, environments, animals).
>
> **Hardware:** Lenovo LOQ — AMD Ryzen 7000, 64 GB System RAM, NVIDIA RTX 4060 (8 GB VRAM).

---

## Table of Contents
0. [Agent Team & Governance](#0-agent-team--governance)
1. [Environment & Tooling](#1-environment--tooling)
2. [Dataset Preparation](#2-dataset-preparation)
3. [Model Selection & Architecture](#3-model-selection--architecture)
4. [LoRA Training Configuration](#4-lora-training-configuration)
5. [Inference & Generation Pipeline (ComfyUI)](#5-inference--generation-pipeline-comfyui)
6. [Advanced Compositional Techniques](#6-advanced-compositional-techniques)
7. [Evaluation & Iteration Protocol](#7-evaluation--iteration-protocol)
8. [Phase 2 Data Banking](#8-phase-2-data-banking)
9. [Full Requirements & Dependencies](#9-full-requirements--dependencies)
10. [Project Folder Structure](#10-project-folder-structure)
11. [Version Control & Security Policy](#11-version-control--security-policy)

---

## 0. Agent Team & Governance

Every phase of this pipeline is managed by a **Manager Agent** who delegates work to specialized worker agents, verifies their output, and escalates issues. No phase is complete until the Manager Agent signs off.

### Organizational Chart

```mermaid
graph TD
    PM["🎯 Project Director<br/>(You — The Artist)"]
    PM --> M1["Phase 1 Manager:<br/>🔧 DevOps Lead"]
    PM --> M2["Phase 2 Manager:<br/>🎨 Data Curator Lead"]
    PM --> M3["Phase 3 Manager:<br/>🧠 ML Architect Lead"]
    PM --> M4["Phase 4 Manager:<br/>🖥️ Platform Engineer Lead"]
    PM --> M5["Phase 5 Manager:<br/>🔍 QA Director"]
    PM --> M6["Phase 6 Manager:<br/>📦 Asset Archivist Lead"]

    M1 --> A1["Environment Architect"]
    M1 --> A2["Dependency Auditor"]

    M2 --> A3["Image Processing Specialist"]
    M2 --> A4["Caption Writer"]
    M2 --> A5["Reference Librarian"]
    M2 --> A6["Dataset Integrity Validator"]

    M3 --> A7["Model Researcher"]
    M3 --> A8["Hyperparameter Tuning Engineer"]
    M3 --> A9["Training Monitor"]

    M4 --> A10["ComfyUI Integration Engineer"]
    M4 --> A11["ControlNet Specialist"]
    M4 --> A12["IP-Adapter Specialist"]

    M5 --> A13["Style Fidelity Analyst"]
    M5 --> A14["Prompt Adherence Tester"]
    M5 --> A15["Regression Tester"]

    M6 --> A16["Metadata Cataloger"]
    M6 --> A17["Approval Gatekeeper"]
```

### Full Agent Roster

| ID | Agent Role | Phase(s) | Responsibility |
|---|---|---|---|
| **M1** | **DevOps Lead** (Manager) | §1 | Oversees environment creation, dependency installation, CUDA verification. Signs off that the machine is ready. |
| A1 | Environment Architect | §1 | Creates venv, installs PyTorch + CUDA, configures paths. |
| A2 | Dependency Auditor | §1 | Verifies every package version, confirms `xformers` compiles, runs pre-flight checklist. |
| **M2** | **Data Curator Lead** (Manager) | §2 | Oversees the entire dataset pipeline. Ensures all 64 images are formatted, captioned, and validated. |
| A3 | Image Processing Specialist | §2A | Converts JPG→PNG, resizes/crops to 1024×1024, configures bucketing. |
| A4 | Caption Writer | §2B | Writes exhaustive `.txt` caption for every artwork following the Golden Rule. Works directly with you (the artist). |
| A5 | Reference Librarian | §2C | Organizes Poses, Interiors, Outdoors, Animals folders. Sources and categorizes 200–500+ reference images per category. |
| A6 | Dataset Integrity Validator | §2 | Final check: confirms 1:1 `.png`↔`.txt` pairing, validates trigger token presence, flags missing descriptions. |
| **M3** | **ML Architect Lead** (Manager) | §3–4 | Owns model selection and training. Makes the FLUX vs SDXL decision. Tunes all hyperparameters. |
| A7 | Model Researcher | §3 | Evaluates base model options (FLUX.1 dev, SDXL, emerging alternatives). Recommends primary and fallback. |
| A8 | Hyperparameter Tuning Engineer | §4 | Configures Kohya sd-scripts: rank, alpha, LR, scheduler, precision, gradient checkpointing. Optimizes for 8 GB VRAM. |
| A9 | Training Monitor | §4 | Watches loss curves, VRAM usage, and gradient norms during training. Saves checkpoints at epochs 5, 10, 15. Flags NaN losses or OOM errors immediately. |
| **M4** | **Platform Engineer Lead** (Manager) | §5–6 | Owns the ComfyUI installation, model downloads, node graph construction, and all advanced composition workflows. |
| A10 | ComfyUI Integration Engineer | §5 | Clones ComfyUI, installs custom nodes, downloads all required models, verifies the core generation graph works end-to-end. |
| A11 | ControlNet Specialist | §6A | Builds and tests Multi-ControlNet workflows (Pose + Depth + Canny). Ensures skeletons and depth maps extract cleanly from reference images. |
| A12 | IP-Adapter Specialist | §6B | Configures IP-Adapter nodes for multi-reference conceptual blending. Tunes strength values for optimal style fusion. |
| **M5** | **QA Director** (Manager) | §7 | Runs the full evaluation & iteration protocol. Makes the final call on whether the LoRA is production-ready. |
| A13 | Style Fidelity Analyst | §7A–B | Generates weight stress test grids (0.6–1.2) and epoch comparison grids. Determines the optimal weight and checkpoint. |
| A14 | Prompt Adherence Tester | §7C–D | Runs catastrophic forgetting tests and thematic stress tests. Verifies the model handles novel concepts and recovery/hardship themes. |
| A15 | Regression Tester | §7E | After any re-training iteration, re-runs all previous test suites to confirm improvements didn't break something else. |
| **M6** | **Asset Archivist Lead** (Manager) | §8 | Governs the Phase 2 Data Banking workflow. Ensures every approved generation is cataloged with full metadata. |
| A16 | Metadata Cataloger | §8 | Logs prompt, seed, LoRA weight, ControlNet config, and IP-Adapter references for every saved image. |
| A17 | Approval Gatekeeper | §8 | Final quality gate: only images explicitly approved by you (the artist) enter the Approved bank. Rejects near-misses. |

### Agent Workflow Protocol

1. **Manager receives phase assignment** from the Project Director (you).
2. **Manager delegates tasks** to their worker agents in parallel where possible.
3. **Each worker agent completes their task** and reports status + output to the Manager.
4. **Manager verifies all outputs** against the acceptance criteria defined in each section.
5. **Manager signs off** — phase is marked complete. If any check fails, the Manager loops the relevant worker agent back for correction before sign-off.
6. **Cross-phase handoffs** — the output of one Manager becomes the input for the next (e.g., M2's validated dataset → M3's training pipeline).

---

## 1. Environment & Tooling

> **Assigned Team:** 🔧 **DevOps Lead** (M1) → **Environment Architect** (A1) + **Dependency Auditor** (A2)

| Component | Tool / Version |
|---|---|
| **Language** | Python 3.10+ |
| **Virtual Env** | `python -m venv venv` inside `phase1_art_generator/` |
| **GPU Framework** | PyTorch 2.6+ with CUDA 12.1 (`--extra-index-url https://download.pytorch.org/whl/cu121`) |
| **Training Framework** | **Kohya sd-scripts** (v0.10+) — industry-standard CLI for SDXL/FLUX LoRA training |
| **Generation UI** | **ComfyUI** (latest) — node-based generation interface |
| **Attention Backend** | `xformers` (memory-efficient attention, critical for 8 GB VRAM) |

**A1 (Environment Architect)** creates the venv, installs all packages, and configures CUDA paths.
**A2 (Dependency Auditor)** runs the pre-flight checklist and verifies every dependency:

### Pre-Flight Checklist
```python
# Verify CUDA & VRAM after installing requirements
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
print(f"VRAM: {torch.cuda.get_device_properties(0).total_mem / 1e9:.1f} GB")
```

**M1 Sign-Off Criteria:** CUDA detected, `xformers` compiled, all packages installed without version conflicts.

---

## 2. Dataset Preparation

> **Assigned Team:** 🎨 **Data Curator Lead** (M2) → **Image Processing Specialist** (A3) + **Caption Writer** (A4) + **Reference Librarian** (A5) + **Dataset Integrity Validator** (A6)

### 2A. Style Dataset (All 64 Artworks)

| Step | Action | Details |
|---|---|---|
| **Resize** | All 64 images to **1024×1024** | Use smart center-crop or pad-to-square to avoid distortion. Kohya supports "bucketing" (variable aspect ratios), which is preferred — it automatically groups images by aspect ratio so you don't lose composition. |
| **Format** | Save as `.png` (lossless) | JPEG compression artifacts can be learned as "style." Convert your `.jpg` files to `.png`. |
| **Caption** | One `.txt` file per image, same filename | Place the `.txt` next to the `.png` in the same folder. |

### 2B. Captioning Rules (The Most Critical Step)

> [!CAUTION]
> **Captioning quality is the single largest factor in LoRA quality.** Poor captions = the model bakes content into your style token. Detailed captions = the model isolates your pure brushwork, color grading, and line art.

**The Golden Rule:** Describe everything you see *except* your art style. Whatever is left un-described gets absorbed into your trigger token.

**Caption Format (Natural Language, recommended for FLUX.1):**
```
A full-body illustration of a muscular man with dark skin and a large brown
afro, wearing segmented wooden prosthetic legs, standing on a rocky cliff
at sunset. Green vines with pink flowers wrap around his arms. The background
features a textured light-green gradient with a subtle leaf overlay.
Clean line art, flat but vibrant colors, surreal fantasy aesthetic, nwagb_style
```

**Mandatory elements to describe per image:**
1. **Subjects** — gender, skin tone, hair, expression, clothing, accessories
2. **Pose & Action** — standing, sitting, falling, looking at viewer
3. **Setting/Background** — specific environment, colors, patterns
4. **Composition** — full body, portrait, close-up, from below
5. **Medium/Mood** — (only if it varies per piece) e.g., "heavy film grain", "dark shadows"
6. **Trigger token** — always end with `nwagb_style` (or your chosen unique token)

**Pro Tip:** If a visual trait appears in *every single one* of your 64 images (e.g., you always use clean line art), you can *omit* it from captions. The model will absorb it into `nwagb_style` automatically. Only describe traits that vary between images.

**A3 (Image Processing Specialist)** handles Step 2A (resizing and format conversion for all 64 images).
**A4 (Caption Writer)** handles Step 2B (writes all captions, works with you for accuracy).
**A6 (Dataset Integrity Validator)** runs a final sweep: confirms every `.png` has a matching `.txt`, every `.txt` ends with the trigger token, and no file is corrupted.

**M2 Sign-Off Criteria:** Exactly 64 paired `.png`/`.txt` files, all 1024×1024 or bucketed, trigger token confirmed in every caption.

### 2C. Reference Libraries (NOT for Training)

> [!IMPORTANT]
> These folders are used **only during generation** (Step 5–6), never during training. The base model already understands these concepts. You use these images to *steer* the generation structurally.

```
References/
├── Poses/              # Humans in all positions: sitting, standing, jumping, flying, expressions
├── Interiors/           # Bedrooms, kitchens, common areas, libraries
├── Outdoors_Nature/     # Forests, trees, fields, close-range and panoramic
├── Outdoors_Urban/      # City streets, skylines, neon alleys
└── Animals/             # Dogs, cats, birds, etc.
```
Aim for **200–500+ images per category**. More references = more creative control during generation.

**A5 (Reference Librarian)** sources, downloads, and organizes all reference images into the correct subfolders. Validates that no duplicates exist and images are high-resolution.

---

## 3. Model Selection & Architecture

> **Assigned Team:** 🧠 **ML Architect Lead** (M3) → **Model Researcher** (A7)

### FLUX.1 [dev] vs. SDXL — Decision Matrix

| Criteria | FLUX.1 [dev] | SDXL |
|---|---|---|
| **Prompt Adherence** | ★★★★★ Superior | ★★★☆☆ Good |
| **Text Rendering** | ★★★★★ Excellent | ★★☆☆☆ Weak |
| **Anatomy / Hands** | ★★★★★ Excellent | ★★★☆☆ Decent |
| **Stylized Art** | ★★★★☆ Strong | ★★★★★ Excellent |
| **LoRA Consistency** | ★★★★★ Very consistent | ★★★★☆ Good |
| **8 GB VRAM Training** | ✅ Achievable (~7.1 GB with optimizations) | ✅ Comfortable |
| **Generation Speed** | Slower (~4× SDXL) | Faster |
| **Ecosystem Maturity** | Growing rapidly | Very mature |
| **ControlNet Support** | Available (XLabs, InstantX) | Extensive |

### Recommendation: **Train on BOTH, compare, keep the best**
1. **Primary:** FLUX.1 [dev] — superior prompt adherence + anatomy means your complex "recovery/hardship" prompts will be understood more faithfully.
2. **Fallback:** SDXL — if FLUX LoRA shows undesirable "plastic skin" artifacts or your art style is better captured by SDXL's stronger stylization engine.

Both models can be trained with Kohya sd-scripts. The LoRA files are small (~100–300 MB), so training both costs minimal disk space.

**A7 (Model Researcher)** evaluates the latest available checkpoints on Hugging Face and CivitAI, benchmarks prompt adherence on test prompts, and recommends the final base model.
**M3 Sign-Off Criteria:** Base model selected with documented rationale. Fallback model identified.

---

## 4. LoRA Training Configuration

> **Assigned Team:** 🧠 **ML Architect Lead** (M3) → **Hyperparameter Tuning Engineer** (A8) + **Training Monitor** (A9)

### Kohya sd-scripts Command (FLUX.1 [dev])

**A8 (Hyperparameter Tuning Engineer)** configures and owns every parameter below.
These hyperparameters are specifically tuned for your RTX 4060 (8 GB VRAM):

| Parameter | Value | Rationale |
|---|---|---|
| `--pretrained_model_name_or_path` | `black-forest-labs/FLUX.1-dev` | Base model |
| `--mixed_precision` | `bf16` | RTX 4060 supports bf16 natively; halves VRAM usage vs fp32 |
| `--gradient_checkpointing` | `True` | Trades speed for ~40% VRAM savings. Essential for 8 GB. |
| `--optimizer_type` | `AdamW8bit` | 8-bit optimizer via `bitsandbytes`. Cuts optimizer VRAM by 75%. |
| `--network_dim` (Rank) | `32` | Sweet spot: enough capacity to learn complex art styles without OOM. Start here; increase to 64 only if style is under-learned. |
| `--network_alpha` | `16` | Set to half of rank. Controls regularization strength. |
| `--learning_rate` | `1e-4` | Conservative starting point. If style is weak after training, try `3e-4`. |
| `--lr_scheduler` | `cosine_with_restarts` | Smooth decay with periodic resets prevents getting stuck in local minima. |
| `--train_batch_size` | `1` | Mandatory for 8 GB VRAM. |
| `--gradient_accumulation_steps` | `4` | Effective batch size = 4 without extra VRAM. |
| `--max_train_epochs` | `15` | 64 images × 15 epochs = ~960 training steps. Save checkpoints at 5, 10, 15. |
| `--resolution` | `1024` | Native FLUX resolution. Bucketing handles variable aspect ratios. |
| `--cache_text_encoder_outputs` | `True` | Pre-computes text embeddings; frees VRAM during training. |
| `--network_train_unet_only` | `True` | Focuses all VRAM on the visual model, not the text encoder. |
| `--xformers` | `True` | Memory-efficient attention. |
| `--enable_bucket` | `True` | Allows mixed aspect ratios without cropping. |
| `--save_every_n_epochs` | `5` | Checkpoint at epoch 5, 10, 15 for comparison. |
| `--output_name` | `nwagb_style_v1` | Your LoRA filename. |

### SDXL Variant
Same parameters, except:
- `--pretrained_model_name_or_path`: `stabilityai/stable-diffusion-xl-base-1.0`
- `--network_dim`: Can push to `64` since SDXL is smaller in memory footprint.
- Consider `--min_snr_gamma 5` for training stability.

### Expected Training Time
| Model | Estimated Time | Output |
|---|---|---|
| FLUX.1 [dev] | 1–3 hours | `nwagb_style_v1.safetensors` (~150–300 MB) |
| SDXL | 30–90 minutes | `nwagb_style_v1_sdxl.safetensors` (~100–200 MB) |

**A9 (Training Monitor)** watches the training run in real-time: monitors loss curves, VRAM utilization, and gradient norms. Saves checkpoints at epochs 5, 10, and 15. Immediately halts training and alerts M3 if NaN losses or OOM errors occur.

**M3 Sign-Off Criteria:** Training completed without errors. At least 3 checkpoint files saved. Loss curve shows convergence (not divergence or flatline).

---

## 5. Inference & Generation Pipeline (ComfyUI)

> **Assigned Team:** 🖥️ **Platform Engineer Lead** (M4) → **ComfyUI Integration Engineer** (A10)

### Installation
```bash
# Clone ComfyUI
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt

# Install essential custom nodes
cd custom_nodes
git clone https://github.com/XLabs-AI/x-flux-comfyui.git          # FLUX samplers + IP-Adapter + ControlNet
git clone https://github.com/InstantX/ComfyUI-IPAdapter-Flux.git   # FLUX IP-Adapter nodes
git clone https://github.com/Fannovel16/comfyui_controlnet_aux.git # ControlNet preprocessors (Pose, Depth, Canny)
```

### Required Model Downloads

| Model | Path in ComfyUI | Source |
|---|---|---|
| FLUX.1 [dev] base | `models/unet/` | Hugging Face: `black-forest-labs/FLUX.1-dev` |
| FLUX VAE | `models/vae/` | Included with FLUX.1 |
| CLIP-L + T5-XXL | `models/clip/` | Included with FLUX.1 |
| Your trained LoRA | `models/loras/nwagb_style_v1.safetensors` | Your output from Step 4 |
| ControlNet Pose (FLUX) | `models/xlabs/controlnets/` | XLabs-AI or InstantX |
| ControlNet Depth (FLUX) | `models/xlabs/controlnets/` | XLabs-AI or InstantX |
| ControlNet Canny (FLUX) | `models/xlabs/controlnets/` | XLabs-AI or InstantX |
| IP-Adapter (FLUX) | `models/xlabs/ipadapters/` | InstantX: `flux-ip-adapter.safetensors` |
| CLIP Vision | `models/clip_vision/` | `google/siglip-so400m-patch14-384` |

### Core Generation Node Graph
```
[Load FLUX.1 Base] ──→ [Load LoRA: nwagb_style_v1] ──→ [CLIP Text Encode: Prompt] ──→ [KSampler] ──→ [VAE Decode] ──→ [Save Image]
```

**A10 (ComfyUI Integration Engineer)** clones the repo, installs all custom nodes, downloads every model in the table above, and verifies the core node graph produces an image end-to-end before handing off to the composition specialists.

**M4 Sign-Off Criteria:** ComfyUI launches without errors. Core graph generates a test image with the LoRA applied. All ControlNet and IP-Adapter nodes load successfully.

---

## 6. Advanced Compositional Techniques

> **Assigned Team:** 🖥️ **Platform Engineer Lead** (M4) → **ControlNet Specialist** (A11) + **IP-Adapter Specialist** (A12)

These are the techniques that allow you to generate complex, novel artwork even when no single reference image matches your vision.

### 6A. Multi-ControlNet (Structural Blueprints)

**Use Case:** You want a character in a specific pose inside a specific room.

```
[Load Pose Photo] ──→ [Pose Preprocessor] ──→ [Apply ControlNet Pose] ──┐
                                                                         ├──→ [KSampler] ──→ [Output]
[Load Room Photo]  ──→ [Depth Preprocessor] ──→ [Apply ControlNet Depth] ──┘
```

- The AI extracts the **skeleton** from the pose photo and the **spatial layout** from the room photo.
- Your **LoRA** paints the result in your unique style.
- The **text prompt** fills in the narrative details ("a woman rising from a chair, hopeful expression, morning light, nwagb_style").

### 6B. IP-Adapter (Conceptual Blending)

**Use Case:** Your prompt is a creative stretch. You have images that capture *parts* of the vision but nothing exact.

```
[Reference Image 1: color vibe]  ──→ [IP-Adapter Node (strength 0.5)] ──┐
                                                                          ├──→ [KSampler]
[Reference Image 2: composition] ──→ [IP-Adapter Node (strength 0.3)] ──┘
```

- IP-Adapter strips **conceptual essence** (color palette, mood, density) from reference images.
- Multiple IP-Adapters can run simultaneously with different strength values.
- The base model **fuses** these concepts into something entirely new, rendered in your style.

### 6C. Regional Inpainting (Targeted Fixes)

**Use Case:** A generated image is 90% perfect but one element (a hand, an animal, a background detail) is wrong.

1. Load the generated image.
2. Draw a **mask** over the problematic area.
3. Provide a specific prompt or reference image for *just* that region.
4. The model regenerates only the masked area, matching the surrounding lighting, colors, and style.

### 6D. Conceptual Blending (The Base Model's Brain)

**Use Case:** Truly abstract prompts like "a living room made of woven storm clouds."

- No reference image needed.  The base model (FLUX.1/SDXL) understands the *semantics* of "living room" and "storm clouds" from its billions-image pre-training.
- Your LoRA forces the rendering into your style.
- This is the power of combining a massive general-purpose model with a hyper-specific style adapter.

**A11 (ControlNet Specialist)** owns §6A and §6D. Builds, tests, and documents Multi-ControlNet workflows.
**A12 (IP-Adapter Specialist)** owns §6B and §6C. Configures multi-reference blending and regional inpainting workflows.

**M4 Sign-Off Criteria:** At least one successful Multi-ControlNet generation (pose + depth), one IP-Adapter blend, and one inpainting fix — all rendered in the custom style.

---

## 7. Evaluation & Iteration Protocol

> **Assigned Team:** 🔍 **QA Director** (M5) → **Style Fidelity Analyst** (A13) + **Prompt Adherence Tester** (A14) + **Regression Tester** (A15)

### 7A. LoRA Weight Stress Test
Generate the **exact same prompt** at weights `0.6`, `0.8`, `1.0`, `1.2`:
- **< 0.6:** Style barely visible. Under-trained or rank too low.
- **0.8–1.0:** Sweet spot. Style is present, base model knowledge retained.
- **> 1.2:** "Fried" / oversaturated. Colors blow out, anatomy distorts. Over-trained.

### 7B. Epoch Comparison
Compare outputs from checkpoints at **Epoch 5, 10, 15**:
- Epoch 5 is often the cleanest (less overfitting).
- Epoch 15 captures more style detail but risks burn-in.
- Pick the epoch that best balances style fidelity vs. prompt flexibility.

### 7C. Catastrophic Forgetting Test
Prompt for things **not in your training data**:
- "A golden retriever playing in snow, nwagb_style" — Does the dog look correct, or is it distorted?
- "A futuristic city skyline at night, nwagb_style" — Does the architecture make sense?
- If these fail, reduce epochs or learning rate and retrain.

### 7D. Thematic Stress Test
Prompt for your specific wholesome/recovery themes:
- "A person breaking free from chains, sunlight streaming through, hope, nwagb_style"
- "Two friends helping each other climb a mountain, golden hour, nwagb_style"
- "A woman planting a tree in an urban wasteland, new growth, nwagb_style"

**A13 (Style Fidelity Analyst)** owns §7A and §7B. Generates all weight/epoch test grids and determines optimal settings.
**A14 (Prompt Adherence Tester)** owns §7C and §7D. Runs all forgetting and thematic tests.

### 7E. Iteration Cycle
```
Train LoRA → Generate test grid → Evaluate →
  ├── Style too weak?     → Increase rank (32→64), increase epochs, or increase LR
  ├── Style too strong?   → Decrease weight at inference, or reduce epochs
  ├── Content leaking?    → Improve captions (describe the leaked element explicitly)
  └── Anatomy broken?     → Switch base model (FLUX↔SDXL), or reduce rank
```

**A15 (Regression Tester)** re-runs the full §7A–D test suite after every re-training iteration to confirm fixes didn't introduce new regressions.

**M5 Sign-Off Criteria:** All test grids reviewed. Optimal weight and epoch identified. No catastrophic forgetting detected. Thematic prompts produce coherent, on-brand artwork. Regression suite passes.

---

## 8. Phase 2 Data Banking

> **Assigned Team:** 📦 **Asset Archivist Lead** (M6) → **Metadata Cataloger** (A16) + **Approval Gatekeeper** (A17)

Every approved generation feeds back into your personal dataset for the public-facing Phase 2:

1. **Approved Generations Folder** — Save every image you approve alongside its full metadata:
   - Exact text prompt used
   - LoRA weight applied
   - Seed number (for reproducibility)
   - ControlNet inputs used (if any)
2. **Self-Reinforcement** — These AI-generated images are *perfectly consistent* (no human hand wobble or style drift). They become elite training data.
3. **Phase 2 Training** — Train a new, stronger LoRA (or full fine-tune on a cloud GPU) exclusively on this curated "Approved" bank. This model will be hyper-locked to your brand with zero drift.

**A16 (Metadata Cataloger)** logs every detail (prompt, seed, LoRA weight, ControlNet config) for each saved image.
**A17 (Approval Gatekeeper)** presents generated images to you for final approval. Only explicitly approved images enter the bank. Near-misses are rejected.

**M6 Sign-Off Criteria:** Every image in the Approved bank has complete metadata. No unapproved images present. Bank is organized and ready for Phase 2 training.

---

## 9. Full Requirements & Dependencies

```txt
# requirements.txt

# Core PyTorch with CUDA 12.1
--extra-index-url https://download.pytorch.org/whl/cu121
torch>=2.6.0
torchvision
torchaudio

# Hugging Face Ecosystem
diffusers>=0.28.0
transformers>=4.40.0
accelerate>=0.29.0
peft>=0.11.0
safetensors

# VRAM Optimization (CRITICAL for 8 GB)
xformers>=0.0.26
bitsandbytes>=0.43.1

# Image Processing
Pillow
opencv-python
numpy

# Training CLI
# Install Kohya sd-scripts separately:
#   git clone https://github.com/kohya-ss/sd-scripts.git
#   cd sd-scripts && pip install -r requirements.txt

# Utilities
tqdm
matplotlib
```

---

## 10. Project Folder Structure

```
phase1_art_generator/
├── .gitignore                      # Security policy (see §11)
├── venv/                           # Python virtual environment         [GITIGNORED]
├── requirements.txt                # Pip dependencies                   [TRACKED]
├── implementation_plan.md          # This document                      [TRACKED]
│
├── Art/                            # YOUR 64 artworks                   [GITIGNORED — proprietary IP]
│   ├── afro_tech_3_fin.png
│   ├── afro_tech_3_fin.txt
│   └── ...
│
├── References/                     # Reference images                   [GITIGNORED — large binaries]
│   ├── Poses/
│   ├── Interiors/
│   ├── Outdoors_Nature/
│   ├── Outdoors_Urban/
│   └── Animals/
│
├── training/                       # Kohya sd-scripts + configs
│   ├── sd-scripts/                 # Cloned Kohya repo                  [GITIGNORED — external dep]
│   └── config.toml                 # Training hyperparameters           [TRACKED]
│
├── ComfyUI/                        # Generation interface               [GITIGNORED — external dep]
│   ├── models/                     #   Base models, LoRAs, ControlNets  [GITIGNORED — massive files]
│   └── custom_nodes/               #   Custom node repos                [GITIGNORED — external dep]
│
├── outputs/                        # Generated artwork
│   ├── test_grids/                 # Weight & epoch comparison grids    [GITIGNORED]
│   └── approved/                   # Phase 2 data bank                  [GITIGNORED — proprietary IP]
│
└── plan.md                         # Original research notes            [TRACKED]
```

---

## 11. Version Control & Security Policy

> **Repository:** [`https://github.com/Nduka99/specialized_art_generator.git`](https://github.com/Nduka99/specialized_art_generator.git) (Private)

> [!CAUTION]
> This is a **private project**. Your original artworks, trained LoRA weights, and generated outputs are proprietary intellectual property. They must **never** be committed to the repository, even if the repo is private — this protects against accidental exposure if the repo visibility changes.

### File Sensitivity Classification

| Classification | What It Covers | Git Policy |
|---|---|---|
| 🟢 **TRACKED** | Config files, scripts, documentation, `requirements.txt`, `config.toml`, `implementation_plan.md`, `plan.md`, `.gitignore`, `README.md` | ✅ Commit to repo |
| 🔴 **GITIGNORED — Proprietary IP** | `Art/` (your original artworks + captions), `outputs/approved/` (banked generations), trained LoRA `.safetensors` files | ❌ Never commit |
| 🟡 **GITIGNORED — Large Binaries** | `References/` (pose/environment/animal images), `ComfyUI/models/` (multi-GB base models, ControlNets, IP-Adapters) | ❌ Never commit (too large for Git, re-downloadable) |
| 🟠 **GITIGNORED — Environment** | `venv/`, `ComfyUI/` (full install), `training/sd-scripts/` (cloned Kohya repo), `__pycache__/`, `*.pyc` | ❌ Never commit (reproducible from instructions) |

### `.gitignore` (to be created at project root)

```gitignore
# =============================================
# PROPRIETARY IP — Never commit original art or generated outputs
# =============================================
Art/
outputs/
*.safetensors
*.ckpt

# =============================================
# LARGE BINARY REFERENCES — Re-downloadable, too large for Git
# =============================================
References/

# =============================================
# ENVIRONMENT & EXTERNAL DEPENDENCIES — Reproducible from instructions
# =============================================
venv/
ComfyUI/
training/sd-scripts/

# =============================================
# PYTHON ARTIFACTS
# =============================================
__pycache__/
*.pyc
*.pyo
*.egg-info/
dist/
build/

# =============================================
# OS & EDITOR ARTIFACTS
# =============================================
.DS_Store
Thumbs.db
*.swp
*.swo
.vscode/
.idea/
```

### What WILL Be on GitHub

| File | Purpose |
|---|---|
| `README.md` | Project overview, setup instructions, hardware requirements |
| `requirements.txt` | Python dependencies |
| `implementation_plan.md` | This document (the full pipeline blueprint) |
| `plan.md` | Original research notes |
| `training/config.toml` | Kohya training hyperparameters (reproducibility) |
| `.gitignore` | Security policy |
| Any utility scripts | Data preprocessing, validation scripts |

---

> [!TIP]
> **Execution Order:** Environment Setup (§1) → Git Init & `.gitignore` (§11) → Data Prep & Captioning (§2) → Train FLUX LoRA (§4) → Install ComfyUI (§5) → Download models → Generate & Evaluate (§6–7) → Bank approved outputs (§8).
