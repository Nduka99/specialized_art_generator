# Phase 2 — Definitive Implementation Plan: Autonomous Spatial Commerce Pipeline (The Virtual Fitting Room)

> **Thesis Title:** From Generative Art to Spatial Commerce — An End-to-End Agentic Pipeline for AI-Driven Virtual Fashion
>
> **Prerequisite:** Phase 1 (Personal AI Art Generator) — LoRA-trained diffusion model producing on-brand 1024×1024 artwork via ComfyUI. **Status: Nearing Completion.**
>
> **Hardware:** Lenovo LOQ — AMD Ryzen 7000, 64 GB System RAM, NVIDIA RTX 4060 (8 GB VRAM).
>
> **Budget:** £0.00 — Strictly open-source models, local inference, free-tier hosting.
>
> **Objective:** Build a zero-cost, browser-based, interactive 3D virtual fitting room proof-of-concept. Users generate a photorealistic animated digital twin from a selfie and standard clothing measurements. The avatar tries on S/M/L/XL garments adorned with Phase 1 AI-generated art inside a themed 3D closet environment with real-time cloth physics.

---

## Table of Contents

0. [Grand Unified Pipeline Overview](#0-grand-unified-pipeline-overview)
1. [Agent Team & Governance (Phase 2)](#1-agent-team--governance-phase-2)
2. [The Asset Bridge — Phase 1 → Phase 2 Handoff](#2-the-asset-bridge--phase-1--phase-2-handoff)
3. [Environment & Tooling Setup](#3-environment--tooling-setup)
4. [The Themed 3D Environment — "The Recovery Closet"](#4-the-themed-3d-environment--the-recovery-closet)
5. [Agentic Avatar Generation — The Digital Twin](#5-agentic-avatar-generation--the-digital-twin)
6. [Seamless Skin Pipeline & Edge Case Hardening](#6-seamless-skin-pipeline--edge-case-hardening)
7. [Digital Tailoring — 3D Garment Construction & AI Art Integration](#7-digital-tailoring--3d-garment-construction--ai-art-integration)
8. [In-Browser Physics, Animation & UX](#8-in-browser-physics-animation--ux)
9. [Agentic Orchestration Architecture (LangChain/LangGraph)](#9-agentic-orchestration-architecture-langchainlanggraph)
10. [Backend Infrastructure — The Local Server Strategy](#10-backend-infrastructure--the-local-server-strategy)
11. [Testing, Evaluation & Iteration Protocol](#11-testing-evaluation--iteration-protocol)
12. [Project Folder Structure](#12-project-folder-structure)
13. [Full Requirements & Dependencies](#13-full-requirements--dependencies)
14. [Execution Timeline & Milestones](#14-execution-timeline--milestones)
15. [Version Control & Security Policy](#15-version-control--security-policy)
16. [Beyond the PoC — Scaling Roadmap](#16-beyond-the-poc--scaling-roadmap)

---

## 0. Grand Unified Pipeline Overview

This section establishes the continuous data flow from Phase 1 outputs into Phase 2 interactive assets. Every stage builds on the previous one — nothing is disconnected.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    THE GRAND UNIFIED PIPELINE                              │
│                                                                             │
│  PHASE 1 (Complete)              BRIDGE                PHASE 2              │
│  ┌──────────────┐    ┌──────────────────┐    ┌──────────────────────────┐  │
│  │ ComfyUI      │    │ Background       │    │ 3D Environment Build     │  │
│  │ + LoRA       │───▶│ Removal (rembg)  │───▶│ (Blender + Baked Light)  │  │
│  │ + ControlNet │    │ + AI Upscale     │    │                          │  │
│  │ = 1024×1024  │    │ (Real-ESRGAN)    │    │ Garment Construction     │  │
│  │   Artwork    │    │ = 4K Texture     │    │ (Blender MCP / Agentic)  │  │
│  └──────────────┘    │   Asset (.PNG)   │    │ + UV Map + PBR Materials │  │
│                      └──────────────────┘    │ = .glb Garment Files     │  │
│                                              │                          │  │
│  USER INPUT                                  │ Avatar Generation        │  │
│  ┌──────────────┐                            │ (FLAME Head + SMPL Body) │  │
│  │ Selfie       │───────────────────────────▶│ + Seamless Skin Blend    │  │
│  │ Height/Weight│                            │ = Rigged .glb Avatar     │  │
│  │ S/M/L/XL    │                            │                          │  │
│  │ Waist/Inseam│                            │ Browser Assembly         │  │
│  │ Shoe Size   │                            │ (React Three Fiber)      │  │
│  └──────────────┘                            │ + Cloth Physics (WebGPU) │  │
│                                              │ + Procedural Animation   │  │
│                                              │ = LIVE FITTING ROOM      │  │
│                                              └──────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

**The Lifecycle of a Single Artwork:**

1. You prompt ComfyUI with a recovery/wholesome theme using your `nwagb_style` LoRA trigger.
2. The diffusion model generates a 1024×1024 image in your exact artistic style.
3. The Asset Bridge removes the background (for decal graphics) or tiles it (for all-over prints), then AI-upscales to 4K.
4. The 4K texture is UV-mapped onto pre-modeled 3D garments in Blender, layered with PBR cotton/fabric materials.
5. The textured garment is exported as an optimized `.glb` file.
6. A user enters the browser, creates their digital twin, selects your art from the wardrobe, and the garment drapes over their avatar with real-time physics.

---

## 1. Agent Team & Governance (Phase 2)

Phase 2 extends the agentic governance model from Phase 1. The Manager Agent pattern continues — no phase completes without Manager sign-off.

### Organizational Chart

```
🎯 Project Director (You — The Artist & Architect)
│
├── M7: Asset Bridge Lead (Manager) ─── §2
│   ├── A18: Background Removal Engineer
│   ├── A19: AI Upscaling Specialist
│   └── A20: Texture Format Validator
│
├── M8: Environment Architect Lead (Manager) ─── §4
│   ├── A21: 3D Scene Designer (Blender)
│   ├── A22: Lighting & Bake Specialist
│   └── A23: Web Scene Optimizer (.glb export)
│
├── M9: Avatar Engineering Lead (Manager) ─── §5–6
│   ├── A24: FLAME Face Reconstruction Engineer
│   ├── A25: SMPL-X Body Morphing Engineer
│   ├── A26: Translation Layer Developer (Sizes → Geometry)
│   ├── A27: Skin Segmentation & Blending Specialist
│   └── A28: Avatar Assembly & Stitching Agent
│
├── M10: Digital Tailoring Lead (Manager) ─── §7
│   ├── A29: Garment Modeler (Blender MCP / ChatGarment)
│   ├── A30: UV Mapping & Texture Artist
│   ├── A31: PBR Material Engineer
│   └── A32: Size Grading Specialist (S/M/L/XL)
│
├── M11: Frontend & UX Lead (Manager) ─── §8
│   ├── A33: React Three Fiber Scene Engineer
│   ├── A34: Cloth Physics Integrator (WebGPU)
│   ├── A35: Procedural Animation Developer
│   ├── A36: UI/UX Designer (Wardrobe, Forms, Camera)
│   └── A37: GSAP Camera Transition Specialist
│
├── M12: Backend & Orchestration Lead (Manager) ─── §9–10
│   ├── A38: LangChain/LangGraph Pipeline Architect
│   ├── A39: FastAPI Server Developer
│   ├── A40: Blender Headless Script Writer
│   └── A41: Tunnel & Deployment Engineer (Cloudflare/Ngrok)
│
└── M13: QA & Thesis Defense Lead (Manager) ─── §11
    ├── A42: Avatar Accuracy Tester
    ├── A43: Cloth Physics Stress Tester
    ├── A44: Cross-Browser Compatibility Tester
    └── A45: Performance Profiler (FPS, VRAM, Latency)
```

### Full Agent Roster

| ID | Agent Role | Phase(s) | Responsibility |
|---|---|---|---|
| **M7** | **Asset Bridge Lead** (Manager) | §2 | Oversees processing of Phase 1 art into 4K texture assets. Verifies background removal quality, upscale fidelity, and format compliance. |
| A18 | Background Removal Engineer | §2B | Runs rembg on decal-type artworks, handles edge refinement and alpha channel quality. |
| A19 | AI Upscaling Specialist | §2C | Operates Real-ESRGAN pipeline, validates 4K output quality with no artifacts. |
| A20 | Texture Format Validator | §2D | Final QC pass on every texture: resolution, color space, file size, visual inspection. |
| **M8** | **Environment Architect Lead** (Manager) | §4 | Owns the 3D closet environment. Ensures the scene looks premium, loads fast, and reserves GPU for physics. |
| A21 | 3D Scene Designer | §4A–B | Models the Recovery Closet geometry in Blender: walls, furniture, plants, wardrobe zones. |
| A22 | Lighting & Bake Specialist | §4C | Sets up Golden Hour lighting, bakes all illumination into texture maps. |
| A23 | Web Scene Optimizer | §4C | Exports optimized `.glb`, ensures under 5 MB, validates browser load time. |
| **M9** | **Avatar Engineering Lead** (Manager) | §5–6 | Owns the entire digital twin pipeline from selfie to rigged avatar. |
| A24 | FLAME Face Reconstruction Engineer | §5B | Runs FLAME/DECA inference, generates textured 3D head mesh from selfie. |
| A25 | SMPL-X Body Morphing Engineer | §5C | Generates parametric body from β parameters, handles body proportion accuracy. |
| A26 | Translation Layer Developer | §5A | Builds and maintains the size-to-geometry conversion system. |
| A27 | Skin Segmentation & Blending Specialist | §6 | Runs MediaPipe segmentation, OpenCV tinting, and Poisson neck blending. |
| A28 | Avatar Assembly & Stitching Agent | §5D | Executes Blender headless scripts to merge head + body, transfer skeleton, export `.glb`. |
| **M10** | **Digital Tailoring Lead** (Manager) | §7 | Owns all garment assets: modeling, UV mapping, PBR materials, and size grading. |
| A29 | Garment Modeler | §7A–B | Creates base garment meshes via Blender MCP, ChatGarment, or manual modeling. |
| A30 | UV Mapping & Texture Artist | §7C | Unwraps garment UVs, positions Phase 1 art on the correct panels. |
| A31 | PBR Material Engineer | §7D | Applies Normal Maps (cotton thread texture), Roughness Maps (matte fabric), and AO. |
| A32 | Size Grading Specialist | §7E | Creates S/M/L/XL variants with correct proportions, exports all sized `.glb` files. |
| **M11** | **Frontend & UX Lead** (Manager) | §8 | Owns the browser experience: 3D rendering, physics, animations, and UI. |
| A33 | React Three Fiber Scene Engineer | §8A | Assembles the R3F canvas, loads environment + avatar + garments. |
| A34 | Cloth Physics Integrator | §8B | Implements garment collision and draping behavior in the browser. |
| A35 | Procedural Animation Developer | §8C | Builds breathing, cursor tracking, and Mixamo gesture systems. |
| A36 | UI/UX Designer | §8D | Creates the wardrobe tabs, art thumbnails, size selectors, and measurement form. |
| A37 | GSAP Camera Transition Specialist | §8D | Implements cinematic camera swoops between wardrobe zones. |
| **M12** | **Backend & Orchestration Lead** (Manager) | §9–10 | Owns the agentic pipeline, FastAPI server, and tunnel infrastructure. |
| A38 | LangChain/LangGraph Pipeline Architect | §9 | Designs and implements the multi-model orchestration state machine. |
| A39 | FastAPI Server Developer | §10A | Builds the REST API, handles file uploads, returns `.glb` responses. |
| A40 | Blender Headless Script Writer | §9C | Generates temporary Python scripts for Blender execution. |
| A41 | Tunnel & Deployment Engineer | §10B | Configures Cloudflare Tunnel/Ngrok, deploys frontend to Vercel. |
| **M13** | **QA & Thesis Defense Lead** (Manager) | §11 | Runs all test suites, captures demo recordings, prepares thesis defense materials. |
| A42 | Avatar Accuracy Tester | §11A | Validates facial resemblance, body proportions, skin consistency. |
| A43 | Cloth Physics Stress Tester | §11B | Tests size mismatches, animation interactions, swap speed. |
| A44 | Cross-Browser Compatibility Tester | §11C | Validates Chrome, Firefox, Safari, and mobile browser support. |
| A45 | Performance Profiler | §11D | Measures FPS, load times, VRAM usage, and overall responsiveness. |

### Agent Workflow Protocol (Inherited from Phase 1)

1. Manager receives phase assignment from the Project Director.
2. Manager delegates tasks to worker agents in parallel where possible.
3. Each worker completes their task and reports status + output to the Manager.
4. Manager verifies all outputs against the acceptance criteria defined in each section.
5. Manager signs off — phase is marked complete. Failures loop back for correction.
6. Cross-phase handoffs — output of one Manager becomes input for the next.

---

## 2. The Asset Bridge — Phase 1 → Phase 2 Handoff

> **Assigned Team:** 🌉 **Asset Bridge Lead** (M7) → A18 + A19 + A20

This is the critical missing link. A raw 1024×1024 AI-generated image cannot be directly applied to a 3D garment. It must be processed into a production-ready Texture Asset.

### 2A. Phase 1 Output Requirements

Before any Phase 2 work begins, the following Phase 1 deliverables must exist:

| Deliverable | Specification | Location |
|---|---|---|
| Trained LoRA weights | `nwagb_style_v1.safetensors` (best epoch checkpoint) | `phase1_art_generator/ComfyUI/models/loras/` |
| Approved art bank | Minimum 10–20 approved generations with full metadata | `phase1_art_generator/outputs/approved/` |
| ComfyUI workflows | Saved `.json` workflow files for reproducible generation | `phase1_art_generator/ComfyUI/` |
| Metadata catalog | Prompt, seed, LoRA weight, ControlNet config per image | `phase1_art_generator/outputs/approved/metadata.json` |

**M7 Intake Criteria:** All Phase 1 deliverables verified present and complete before any Phase 2 processing begins.

### 2B. Background Removal Pipeline

**A18 (Background Removal Engineer)** processes each approved artwork based on its intended garment placement:

**Decal Graphics** (graphic centered on chest/thigh):
```python
# Tool: rembg (open-source, runs on CPU, zero cost)
# pip install rembg[gpu] for RTX acceleration
from rembg import remove
from PIL import Image

input_img = Image.open("approved/art_001.png")
output_img = remove(input_img)
output_img.save("textures/decals/art_001_decal.png")  # Transparent background
```

**All-Over Prints** (repeating pattern across entire garment):
- The image retains its full background.
- A19 tiles and mirrors the pattern to create a seamless repeat using `Pillow` or `OpenCV`.

**Solid Color Backgrounds** (art on a colored t-shirt face):
- Background is replaced with the target fabric base color (white, black, heather grey) rather than transparency.

### 2C. AI Upscaling Pipeline

**A19 (AI Upscaling Specialist)** ensures textures are high-resolution enough for 3D close-up without pixelation:

```python
# Tool: Real-ESRGAN (open-source, GPU-accelerated on RTX 4060)
# Repository: https://github.com/xinntao/Real-ESRGAN
# Upscales 1024×1024 → 4096×4096 (4K) cleanly

# Command-line usage:
# python inference_realesrgan.py -n RealESRGAN_x4plus \
#   -i textures/decals/art_001_decal.png \
#   -o textures/upscaled/art_001_4k.png \
#   --fp32  # Use fp32 for maximum quality on 8GB VRAM
```

| Input Resolution | Output Resolution | VRAM Usage | Time per Image |
|---|---|---|---|
| 1024×1024 | 4096×4096 | ~2–3 GB | ~5–15 seconds |

### 2D. Texture Format Validation

**A20 (Texture Format Validator)** runs final quality checks:

| Check | Pass Criteria |
|---|---|
| File format | `.PNG` with alpha channel (for decals) |
| Resolution | Exactly 4096×4096 pixels |
| Color space | sRGB |
| File size | Under 15 MB per texture (web delivery) |
| Visual QC | No upscaling artifacts, no halo around edges |

**M7 Sign-Off Criteria:** Every approved Phase 1 artwork has been processed into a validated 4K texture asset. Minimum 10 decal textures and 2 all-over print textures ready for UV mapping.

---

## 3. Environment & Tooling Setup

> **Assigned Team:** 🔧 **Backend & Orchestration Lead** (M12) → A39 + A41

### 3A. Phase 2 Python Backend Environment

| Component | Tool / Version | Purpose |
|---|---|---|
| Language | Python 3.10+ | Backend orchestration |
| Virtual Env | `python -m venv venv` inside `phase2_fitting_room/` | Isolated dependencies |
| GPU Framework | PyTorch 2.6+ with CUDA 12.1 | FLAME/SMPL inference |
| Web Framework | FastAPI 0.100+ | REST API serving avatar generation |
| Agentic Framework | LangChain 0.2+ / LangGraph | Multi-model orchestration |
| 3D Automation | Blender 4.0+ (headless mode via `bpy`) | Garment construction, avatar assembly |
| Tunnel | Cloudflare Tunnel (primary) / Ngrok (fallback) | Expose local backend to web |

### 3B. Phase 2 Frontend Environment

| Component | Tool / Version | Purpose |
|---|---|---|
| Framework | React 18+ | UI components |
| 3D Engine | React Three Fiber (R3F) + Three.js r160+ | 3D scene rendering |
| Physics | Cannon.js / custom WebGPU cloth solver | Cloth simulation |
| Animation | GSAP 3.12+ | Camera transitions, UI motion |
| Hosting | Vercel (free tier) | Frontend deployment |
| Build Tool | Vite 5+ | Fast dev server + production builds |

### 3C. AI Model Downloads (All Open-Source, All Free)

| Model | Size | Purpose | Source |
|---|---|---|---|
| FLAME 2020 | ~50 MB | Parametric head/face mesh | flame.is.tue.mpg.de (academic license) |
| SMPL-X | ~100 MB | Parametric full-body mesh | smpl-x.is.tue.mpg.de |
| DECA / FaceLift | ~300 MB | Single-image 3D face reconstruction | GitHub (open-source) |
| MediaPipe Face Mesh | ~5 MB | Semantic face segmentation | Google MediaPipe (Apache 2.0) |
| Real-ESRGAN x4plus | ~64 MB | AI image upscaling | GitHub (BSD license) |
| rembg (U2-Net) | ~170 MB | Background removal | PyPI (MIT license) |

**Pre-Flight Checklist:**
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
print(f"VRAM: {torch.cuda.get_device_properties(0).total_mem / 1e9:.1f} GB")

# Verify Blender headless
import subprocess
result = subprocess.run(["blender", "--version"], capture_output=True, text=True)
print(f"Blender: {result.stdout.strip()}")

# Verify Node.js for frontend
result = subprocess.run(["node", "--version"], capture_output=True, text=True)
print(f"Node.js: {result.stdout.strip()}")
```

**M12 Sign-Off Criteria:** Both Python and Node environments functional. All AI models downloaded and verified. Blender launches in headless mode. FastAPI serves a test endpoint. Tunnel connects successfully.

---

## 4. The Themed 3D Environment — "The Recovery Closet"

> **Assigned Team:** 🏠 **Environment Architect Lead** (M8) → A21 + A22 + A23

The 3D environment is not decorative — it is a core UX element that reinforces the brand identity of your Phase 1 artwork. The environment must feel like a premium digital boutique, not a tech demo.

### 4A. Aesthetic Direction

Since your Phase 1 art revolves around wholesome themes — recovery, resilience, rising above hardship — the environment must subconsciously reinforce this:

| Design Element | Implementation | Symbolic Meaning |
|---|---|---|
| Lighting | Golden Hour / Sunrise — warm directional light from a digital window | New beginnings, hope, clarity |
| Materials | Light natural woods (ash, birch), soft textile rugs | Warmth, groundedness |
| Accents | Resilient potted plants, subtle greenery | Growth, life, renewal |
| Atmosphere | Open, uncluttered, serene | Safety, calm, self-acceptance |
| Color Palette | Warm neutrals, soft greens, sunrise golds | Aligned with Phase 1 art themes |

### 4B. Interactive Spatial Layout

```
┌──────────────────────────────────────────────────┐
│                THE RECOVERY CLOSET               │
│                                                  │
│   ┌─────────┐                    ┌─────────┐    │
│   │  SHIRT  │                    │ TROUSER │    │
│   │  RACK   │                    │  SHELF  │    │
│   │ (hang)  │                    │ (fold)  │    │
│   └─────────┘                    └─────────┘    │
│                                                  │
│              ┌──────────────┐                    │
│              │   AVATAR     │                    │
│              │  (pedestal)  │                    │
│              └──────────────┘                    │
│                                                  │
│          ┌──────────────────┐                    │
│          │    SHOE BENCH    │                    │
│          │   (illuminated)  │                    │
│          └──────────────────┘                    │
│                                                  │
│   [Window — Golden Hour Light Source]            │
└──────────────────────────────────────────────────┘
```

**Clickable Zones:**
- **Shirt Rack** — hanging rack displaying Phase 1 art thumbnails for t-shirts/hoodies.
- **Trouser Shelf** — clean folded display for trousers with pattern/graphic options.
- **Shoe Bench** — low illuminated wooden bench for sneaker/boot selection.
- **Avatar Pedestal** — center stage where the digital twin stands.

### 4C. Technical Build (Performance-First)

**The Baked Lighting Strategy (Critical for Browser Performance):**

Running real-time dynamic shadows for the entire room alongside cloth physics would crush any mobile browser. The solution is a classic AAA game optimization:

1. **Model the room in Blender** — A21 creates the geometry (walls, floor, furniture, window, plants).
2. **Light the scene in Blender** — A22 places warm directional lights simulating golden hour. Adds ambient occlusion and soft shadows.
3. **Bake ALL lighting into texture maps** — A22 "bakes" the global illumination, soft shadows, and light bounces directly into the 2D texture images of each surface. The room becomes a lightweight painted shell.
4. **Export as optimized `.glb`** — A23 exports the room. Target: under 5 MB total.

**Result:** The browser renders the room as a static shell that looks photoreal but costs almost zero GPU. 100% of the device's GPU power is reserved for the avatar and cloth physics.

**Agentic Build Option (Blender MCP):**
```
Agent Prompt → Blender MCP:
"Create a minimalist rectangular room (6m × 4m × 3m). Add a large window on 
the left wall. Place a wooden hanging rack against the back wall, a low shelf 
on the right, and a wooden bench near the front. Use warm birch wood materials. 
Add 3 small potted plants on the shelf. Set up golden hour lighting from the 
window. Bake all lighting to texture maps at 2048×2048 resolution."
```

### 4D. Camera Navigation (GSAP Integration)

When a user clicks different wardrobe zones, the camera cinematically transitions:

| User Action | Camera Behavior | GSAP Implementation |
|---|---|---|
| Click "Shirts" | Smooth orbit to torso-level, slight zoom | `gsap.to(camera.position, {y: 1.5, z: 2.5, duration: 1.2, ease: "power2.inOut"})` |
| Click "Trousers" | Pan down to leg-level | `gsap.to(camera.position, {y: 0.8, z: 2.0, duration: 1.0})` |
| Click "Shoes" | Swoop down to floor level | `gsap.to(camera.position, {y: 0.3, z: 1.5, duration: 1.0})` |
| Click "Full View" | Pull back to show entire avatar | `gsap.to(camera.position, {y: 1.2, z: 4.0, duration: 1.5})` |
| Idle | Slow auto-orbit around avatar | Continuous `gsap.to` with `repeat: -1` |

**M8 Sign-Off Criteria:** Room renders in browser at 60 FPS on the Lenovo LOQ. Baked lighting looks warm and inviting. All three wardrobe zones are clickable. Camera transitions are smooth and cinematic. Total scene under 5 MB.

---

## 5. Agentic Avatar Generation — The Digital Twin

> **Assigned Team:** 🧬 **Avatar Engineering Lead** (M9) → A24 + A25 + A26 + A28

This is the technical heart of Phase 2. The goal is NBA 2K-quality face scanning combined with parametric body morphing — all running locally on the RTX 4060.

### 5A. The Translation Layer (Sizes → Geometry)

**A26 (Translation Layer Developer)** builds a deterministic mapping function that converts standard commercial clothing sizes into physical measurements in centimeters:

```python
# translation_layer.py
# Converts user-friendly inputs into SMPL-X β parameters

SIZE_CHARTS = {
    "shirts": {
        "S":  {"chest_cm": 91,  "shoulder_cm": 43, "sleeve_cm": 62},
        "M":  {"chest_cm": 100, "shoulder_cm": 46, "sleeve_cm": 64},
        "L":  {"chest_cm": 109, "shoulder_cm": 49, "sleeve_cm": 66},
        "XL": {"chest_cm": 118, "shoulder_cm": 52, "sleeve_cm": 68},
    },
    "trousers": {
        "30": {"waist_cm": 76,  "inseam_cm": 76},
        "32": {"waist_cm": 81,  "inseam_cm": 81},
        "34": {"waist_cm": 86,  "inseam_cm": 84},
        "36": {"waist_cm": 91,  "inseam_cm": 86},
    },
    "shoes": {
        "UK7":  {"foot_length_cm": 25.5},
        "UK8":  {"foot_length_cm": 26.5},
        "UK9":  {"foot_length_cm": 27.5},
        "UK10": {"foot_length_cm": 28.5},
        "UK11": {"foot_length_cm": 29.5},
    }
}

def translate_to_geometry(height_cm, weight_kg, shirt_size, trouser_size, shoe_size):
    """
    Converts standard clothing sizes + height/weight into
    centimeter-based body measurements for SMPL-X β parameters.
    """
    shirt = SIZE_CHARTS["shirts"][shirt_size]
    trouser = SIZE_CHARTS["trousers"][trouser_size]
    shoe = SIZE_CHARTS["shoes"][shoe_size]
    
    # Height and weight are the anchoring constraints
    # The shirt/trouser sizes distribute volume across the frame
    body_params = {
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "chest_circumference_cm": shirt["chest_cm"],
        "shoulder_width_cm": shirt["shoulder_cm"],
        "sleeve_length_cm": shirt["sleeve_cm"],
        "waist_circumference_cm": trouser["waist_cm"],
        "inseam_cm": trouser["inseam_cm"],
        "foot_length_cm": shoe["foot_length_cm"],
    }
    
    # Feed into SMPL-X β parameter optimizer
    beta_params = optimize_smpl_betas(body_params)
    return beta_params
```

### 5B. Head & Face Reconstruction (FLAME Pipeline)

**A24 (FLAME Face Reconstruction Engineer)** handles the NBA 2K-style face scanning:

**Input:** Single well-lit selfie (or 3-second left-to-right face pan video).

**Process:**
1. Feed the selfie into an open-source FLAME-based reconstruction model (DECA, FaceLift, or HiFi3DFace).
2. The model outputs a 3D FLAME mesh with:
   - Exact skull geometry (forehead, jawline, nose depth, chin shape).
   - Full neck down to the collarbone (not just a face mask).
   - Eye sockets, eyeballs positioned correctly.
   - UV texture map — the actual pixels of the user's face (pores, eyebrows, skin tone) projected onto the 3D mesh.

**Critical Detail — Full Head Coverage:**
FLAME generates the entire 3D skull, jawbone, eyeballs, ears, and the full neck down to the collarbone. This ensures seamless integration with the t-shirt collar line.

**VRAM Budget:** ~1–2 GB for inference. Completes in 3–10 seconds on RTX 4060.

### 5C. Body Morphing (SMPL-X Pipeline)

**A25 (SMPL-X Body Morphing Engineer)** generates the parametric body:

**Input:** The centimeter-based measurements from the Translation Layer (§5A).

**Process:**
1. Load the base SMPL-X neutral mesh.
2. Feed the translated measurements into an optimization loop that finds the β (shape) parameters best matching the target measurements.
3. The SMPL-X model morphs the default mesh — shoulders broaden, legs lengthen, torso scales — to match the user's exact proportions.

**Output:** A headless, fully rigged 3D body mesh with a standard skeleton (armature) for animation.

**Key β Parameters:**

| β Index | Controls | Driven By |
|---|---|---|
| β₀ | Overall body size / height | Height input |
| β₁ | Body mass distribution | Weight input |
| β₂–β₃ | Chest/shoulder breadth | Shirt size (S/M/L/XL) |
| β₄–β₅ | Waist/hip ratio | Trouser waist size |
| β₆–β₇ | Leg length proportion | Inseam measurement |
| β₈–β₉ | Foot scaling | Shoe size |

### 5D. Avatar Assembly & Stitching

**A28 (Avatar Assembly Agent)** merges the FLAME head onto the SMPL-X body:

Because FLAME and SMPL-X share a mathematically compatible neck boundary (they originate from the same SMPL-X super-model), the stitching is clean:

1. Identify the ring of vertices at the base of the FLAME neck mesh.
2. Identify the matching ring at the top of the SMPL-X torso mesh.
3. Align the vertex rings precisely in 3D space.
4. Merge the meshes, welding the shared vertices.
5. Transfer the FLAME skeleton (jaw, eyes, neck) into the SMPL-X armature.
6. Export the unified, fully rigged `.glb` avatar.

**Agentic Execution (Blender Headless):**
```python
# The LangChain agent generates and executes this Blender Python script
import bpy

# Clear default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# Import FLAME head
bpy.ops.import_scene.gltf(filepath="temp/flame_head.glb")
head = bpy.data.objects["flame_head"]

# Import SMPL-X body
bpy.ops.import_scene.gltf(filepath="temp/smplx_body.glb")
body = bpy.data.objects["smplx_body"]

# Align neck vertices and merge
# [Agent-generated vertex alignment code]

# Export unified avatar
bpy.ops.export_scene.gltf(filepath="temp/avatar_final.glb", export_format='GLB')
```

**M9 Sign-Off Criteria:** Avatar visually resembles the test subject's face. Body proportions match the input measurements. Head-to-body transition is seamless (no visible seam). Avatar has a functional skeleton with jaw, eye, spine, and limb bones. Total avatar `.glb` under 10 MB.

---

## 6. Seamless Skin Pipeline & Edge Case Hardening

> **Assigned Team:** 🧬 **Avatar Engineering Lead** (M9) → **A27 (Skin Specialist)**

A photorealistic face stitched onto a generic grey body instantly shatters immersion. The skin tone, texture, and blending must be flawless.

### 6A. Semantic Face Parsing (The Beard Problem & More)

**The Problem:** If a user has a large beard, glasses, or is wearing a scarf, a naive skin-color sampling algorithm will grab the wrong pixels (brown beard instead of skin, or glare from glasses).

**The Solution:** MediaPipe Face Mesh semantic segmentation.

```python
# Runs on CPU in milliseconds — zero VRAM cost
import mediapipe as mp
import cv2
import numpy as np

mp_face_mesh = mp.solutions.face_mesh

def extract_skin_color(selfie_path):
    """
    Uses semantic segmentation to isolate ONLY skin pixels,
    bypassing beards, glasses, hair, and clothing.
    Returns the average RGB skin tone.
    """
    img = cv2.imread(selfie_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    with mp_face_mesh.FaceMesh(static_image_mode=True) as face_mesh:
        results = face_mesh.process(img_rgb)
        
    # Extract landmarks for forehead + cheek regions (guaranteed skin)
    # MediaPipe face mesh has 468 landmarks
    # Forehead: landmarks 10, 67, 109, 151, 299, 337
    # Cheeks: landmarks 50, 123, 187, 280, 352, 411
    
    skin_pixels = sample_pixels_at_landmarks(img_rgb, results, 
        landmark_indices=[10, 50, 67, 109, 123, 151, 187, 280, 299, 337, 352, 411])
    
    avg_rgb = np.mean(skin_pixels, axis=0).astype(int)
    return tuple(avg_rgb)
```

### 6B. Full-Body Tinting

Once we have the exact RGB skin tone:

1. Start with a high-resolution **greyscale SMPL-X diffuse map** — this contains all the realistic shading, pores, muscle definition, and highlights, but no color.
2. Mathematically multiply the user's extracted RGB values across the entire greyscale texture.
3. Result: arms, torso, legs, and feet perfectly match the face's skin tone while retaining realistic human skin detail.

```python
from PIL import Image, ImageOps
import numpy as np

def tint_body_texture(greyscale_path, rgb_color, output_path):
    """Applies the extracted skin RGB to the greyscale body texture."""
    grey = Image.open(greyscale_path).convert("L")
    grey_array = np.array(grey, dtype=np.float32) / 255.0
    
    r, g, b = rgb_color
    tinted = np.stack([
        (grey_array * r).astype(np.uint8),
        (grey_array * g).astype(np.uint8),
        (grey_array * b).astype(np.uint8),
    ], axis=-1)
    
    Image.fromarray(tinted).save(output_path)
```

### 6C. Neck Seam Elimination (Poisson Blending)

Even with matching colors, the exact line where FLAME meets SMPL-X can show a subtle edge. The fix:

**Poisson Image Editing** — a classic computer vision algorithm that mathematically bleeds pixels across a boundary, creating an invisible gradient. OpenCV provides `cv2.seamlessClone()` for exactly this.

```python
import cv2

# Blend the face texture into the body texture at the neck boundary
result = cv2.seamlessClone(
    face_texture_region,    # The FLAME neck area pixels
    body_texture_full,      # The tinted SMPL body texture
    neck_mask,              # Binary mask of the blend region
    center_point,           # Center of the neck boundary
    cv2.NORMAL_CLONE        # Smooth blending mode
)
```

### 6D. UX Failsafe — Manual Skin Tone Slider

Even the best AI gets confused by extreme lighting or unusual selfie conditions. The UI includes a simple skin tone adjustment:

- A React slider component allows the user to manually shift the body tint.
- Updates the Three.js PBR material's color multiplication factor in real-time.
- No backend round-trip required — purely client-side.

### 6E. Edge Cases Handled

| Edge Case | Detection Method | Resolution |
|---|---|---|
| Large beard covering neck | MediaPipe segments [BEARD] vs [SKIN] | Sample from forehead/cheeks instead |
| Glasses with glare | MediaPipe excludes eye region landmarks | Sample from lower cheeks/forehead |
| Bad lighting (too warm/cool) | White balance estimation via OpenCV | Auto-correct color temperature before sampling |
| Hat covering forehead | Reduced landmark availability | Fall back to cheek-only sampling |
| All methods fail | N/A | UX Failsafe: manual skin tone slider |

**M9 (continued) Sign-Off Criteria:** Skin tone matches seamlessly from face to body. Tested with at least 3 different skin tones (light, medium, deep). Beard edge case handled correctly. Poisson blend eliminates visible neck seam. Slider provides smooth manual override.

---

## 7. Digital Tailoring — 3D Garment Construction & AI Art Integration

> **Assigned Team:** 👔 **Digital Tailoring Lead** (M10) → A29 + A30 + A31 + A32

### 7A. Garment Construction Strategy

Each garment type requires four distinct 3D meshes — one per size. These are static, pre-built assets that do not change per user. The physics engine handles the fit dynamically.

**T-Shirts (4 sizes × N designs):**

| Size | Chest Width (3D) | Shoulder Span | Length | Notes |
|---|---|---|---|---|
| S | 48 cm | 43 cm | 68 cm | Slimmer cut, shorter sleeves |
| M | 52 cm | 46 cm | 72 cm | Standard proportions |
| L | 56 cm | 49 cm | 74 cm | Relaxed fit |
| XL | 60 cm | 52 cm | 76 cm | Generous drape |

**Trousers (4 sizes × N designs):**

| Size | Waist | Inseam | Leg Opening | Notes |
|---|---|---|---|---|
| 30 | 76 cm | 76 cm | 18 cm | Slim/straight |
| 32 | 81 cm | 81 cm | 19 cm | Standard |
| 34 | 86 cm | 84 cm | 20 cm | Relaxed |
| 36 | 91 cm | 86 cm | 21 cm | Generous |

**Shoes (Standard sizes mapped to foot length):**
- Base sneaker/boot meshes, scaled per shoe size via foot_length_cm.
- Simpler physics (rigid body attachment to ankle bone, no cloth sim needed).

### 7B. Build Methods (Agentic + Manual)

**Method 1 — Blender MCP (Primary):**
```
Agent Prompt → Blender MCP:
"In Blender, create a men's crew-neck t-shirt mesh. Size Medium: 52cm chest 
width, 46cm shoulder span, 72cm total length. Use clean quad topology suitable 
for cloth simulation. UV unwrap the front panel as a single rectangular region 
for graphic placement. Export as tshirt_M.glb."
```

**Method 2 — ChatGarment VLM (Experimental, Cutting-Edge):**
ChatGarment can generate sewing patterns from text descriptions, producing simulation-ready garments with proper topology. Feed it a description and it outputs a JSON sewing pattern that can be draped into a 3D garment. This is the bleeding edge of text-to-3D fashion research and a strong thesis talking point.

**Method 3 — Tailor Framework (Advanced Alternative):**
An integrated text-to-3D pipeline specifically for generating avatars with simulation-ready, physically compatible garments. Uses LLMs to interpret text descriptions and generates body-aligned garments using topology-preserving deformation.

**Method 4 — Manual Blender Modeling (Fallback):**
Traditional 3D modeling of garment geometry using Blender's built-in cloth tools.

### 7C. UV Mapping & AI Art Application

**A30 (UV Mapping & Texture Artist)** applies your Phase 1 art to the garments:

1. **UV Unwrap** — Flatten the 3D garment's front panel into a 2D rectangle.
2. **Place the Art** — Import the 4K texture asset from §2 and position it on the UV map:
   - Decal graphics: centered on the chest region of the UV layout.
   - All-over prints: tiled across the entire UV space.
3. **Alignment Check** — Verify in Blender's 3D viewport that the art sits correctly on the garment when it wraps back into 3D.

### 7D. PBR Material Stack (The "Not a Sticker" Layer)

**A31 (PBR Material Engineer)** makes the digital garment look like real physical clothing:

| Material Layer | Purpose | Source |
|---|---|---|
| **Albedo (Color)** | Your AI-generated art | Phase 1 → Asset Bridge output |
| **Normal Map** | Cotton weave thread pattern — creates micro-geometry bumps that make the graphic look woven into fabric | Free texture from ambientcg.com or Poly Haven |
| **Roughness Map** | Controls light scatter — fabric is matte, not glossy/plastic | Generated from Normal Map or sourced free |
| **Ambient Occlusion** | Darkens creases and folds for depth | Baked in Blender or generated procedurally |

**The Effect:** When these four layers combine, the AI art appears physically screen-printed into real cotton. Light scatters like fabric. Thread texture is visible on zoom. Creases darken naturally. This is what separates "shiny sticker on a 3D model" from "this looks like a real garment."

### 7E. Size Grading & Export

**A32 (Size Grading Specialist):**

1. Create the Medium garment first as the base.
2. Scale and adjust the mesh to create S, L, and XL variants.
3. Apply identical PBR materials and textures to all sizes.
4. Export each size as an individual `.glb` file.

**File Organization:**
```
garments/
├── shirts/
│   ├── design_001/
│   │   ├── shirt_S_design_001.glb
│   │   ├── shirt_M_design_001.glb
│   │   ├── shirt_L_design_001.glb
│   │   └── shirt_XL_design_001.glb
│   └── design_002/
│       └── ...
├── trousers/
│   └── design_001/
│       ├── trouser_30_design_001.glb
│       ├── trouser_32_design_001.glb
│       ├── trouser_34_design_001.glb
│       └── trouser_36_design_001.glb
└── shoes/
    ├── sneaker_UK7.glb
    ├── sneaker_UK8.glb
    └── ...
```

**M10 Sign-Off Criteria:** Minimum 2 shirt designs × 4 sizes = 8 `.glb` shirt files. Minimum 1 trouser design × 4 sizes. Minimum 1 shoe model × 3 sizes. All garments under 3 MB each. PBR materials look realistic (not plastic/glossy). AI art is correctly positioned and oriented on every garment.

---

## 8. In-Browser Physics, Animation & UX

> **Assigned Team:** 🎮 **Frontend & UX Lead** (M11) → A33 + A34 + A35 + A36 + A37

This is where the user experience comes alive. The avatar must feel like a living, breathing character in a AAA video game character creation menu.

### 8A. React Three Fiber Scene Assembly

**A33 (R3F Scene Engineer)** constructs the 3D scene in React:

```jsx
// Simplified scene structure
import { Canvas } from '@react-three/fiber'
import { OrbitControls } from '@react-three/drei'

function FittingRoom() {
  return (
    <Canvas camera={{ position: [0, 1.5, 4], fov: 45 }}>
      {/* The Recovery Closet environment */}
      <RecoveryClosetScene />
      
      {/* The user's digital twin */}
      <AvatarModel url={avatarGlbUrl} />
      
      {/* Currently equipped garments */}
      <GarmentLayer shirtUrl={selectedShirtGlb} trouserUrl={selectedTrouserGlb} />
      
      {/* Cinematic camera controls */}
      <CameraController activeZone={selectedZone} />
      
      {/* Lighting (minimal — environment is pre-baked) */}
      <ambientLight intensity={0.3} />
      <directionalLight position={[5, 5, 5]} intensity={0.5} />
    </Canvas>
  )
}
```

### 8B. Real-Time Cloth Physics

**A34 (Cloth Physics Integrator)** implements the garment simulation:

**The Core Mechanic:**
When a user selects "Size M" on their custom avatar, the physics engine:
1. Loads the Size M garment mesh.
2. "Drops" it onto the avatar mesh.
3. Continuously calculates collision between the body surface and the garment surface.

**Physics Scenarios:**

| Scenario | Physics Behavior | Visual Result |
|---|---|---|
| Slender user wears XL | Excess fabric calculated | Draping, hanging, folds over shoulders |
| Broad user wears S | Body pushes through garment boundary | Fabric stretches tight, art warps across chest |
| Perfect fit (M on M body) | Minimal collision deviation | Clean drape, art displays as intended |

**Implementation Options (ranked by feasibility for PoC):**

1. **Cannon-es (Primary)** — JavaScript physics engine that integrates directly with Three.js via `@react-three/cannon`. Provides basic soft-body collision sufficient for PoC-level cloth behavior.
2. **Custom Position-Based Dynamics Solver (Stretch Goal)** — Write a WebGPU-accelerated PBD cloth solver for maximum realism. This is the most impressive for thesis defense but the heaviest development effort.
3. **Pre-Simulated Blend Shapes (Pragmatic Fallback)** — If real-time physics proves too heavy for browser performance, pre-simulate cloth drape in Blender for each body-type/size combination. Export as morph targets (blend shapes). The browser smoothly interpolates between pre-computed drape states based on the user's body parameters. This looks great and costs almost zero runtime GPU.

### 8C. Procedural Animation (The "Alive" Factor)

**A35 (Procedural Animation Developer)** makes the avatar feel alive with zero AI inference cost:

**1. Cursor Tracking (Inverse Kinematics):**
```javascript
// The avatar watches the user's mouse — instant engagement
useFrame(({ mouse }) => {
  const neck = avatarRef.current.getObjectByName('Neck');
  const targetRotationY = mouse.x * 0.3;  // ±30 degrees horizontal
  const targetRotationX = mouse.y * 0.15; // ±15 degrees vertical
  
  // Smooth interpolation prevents jittery movement
  neck.rotation.y = THREE.MathUtils.lerp(neck.rotation.y, targetRotationY, 0.05);
  neck.rotation.x = THREE.MathUtils.lerp(neck.rotation.x, targetRotationX, 0.05);
});
```

**2. Breathing Animation (Sine Wave on Spine):**
```javascript
useFrame(({ clock }) => {
  const spine = avatarRef.current.getObjectByName('Spine1');
  const breathAmount = Math.sin(clock.elapsedTime * 1.5) * 0.008;
  spine.rotation.x = breathAmount;
  
  // Subtle shoulder rise
  const shoulders = avatarRef.current.getObjectByName('Spine2');
  shoulders.position.y += Math.sin(clock.elapsedTime * 1.5) * 0.001;
});
```

**3. Idle Gesture Animations (Mixamo — Free):**
Download 2–3 free motion-capture animations from Adobe Mixamo:
- "Idle Breathing" — subtle weight shifting, looks natural.
- "Looking Around" — head turns, slight shoulder movement.
- "Checking Sleeves" — avatar pulls at shirt sleeve, examines fit.

Attach to UI buttons: "Preview Fit" triggers the checking animation, causing the cloth physics to react dynamically.

**4. AI Motion Synthesis (Thesis Bonus — Optional):**
If time permits, integrate a Motion Diffusion Model (MDM or ReMoDiffuse):
- Text prompt like "Person happily checking the fit of their new shirt" generates skeletal joint rotation keyframes.
- Applied to the avatar in real-time.
- This demonstrates another agentic AI integration and scores extra thesis points.

### 8D. The Wardrobe UI (HTML/CSS Overlay)

**A36 (UI/UX Designer)** creates the selection interface overlaid on the 3D canvas:

```
┌────────────────────────────────────────────────┐
│ ┌─────────────────────────────────────────────┐│
│ │              3D VIEWPORT                    ││
│ │         (Avatar + Closet Scene)             ││
│ │                                             ││
│ │                                             ││
│ └─────────────────────────────────────────────┘│
│                                                │
│ ┌──────┐ ┌──────┐ ┌──────┐  ← Zone Tabs      │
│ │Shirts│ │Pants │ │Shoes │                     │
│ └──────┘ └──────┘ └──────┘                     │
│                                                │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐  ← Art Thumbnails │
│ │Art1│ │Art2│ │Art3│ │Art4│                     │
│ └────┘ └────┘ └────┘ └────┘                     │
│                                                │
│ [ S ] [ M ] [ L ] [ XL ]     ← Size Selector  │
│                                                │
│ [ Rotate ] [ Preview Fit ] [ Full View ]       │
└────────────────────────────────────────────────┘
```

**User Flow:**
1. Click "Shirts" tab → camera swoops to torso level.
2. Click an art thumbnail → the corresponding `.glb` shirt loads onto the avatar.
3. Click a size → the engine swaps the garment mesh and recalculates physics.
4. Click "Preview Fit" → avatar performs the checking animation.
5. Click "Full View" → camera pulls back to show the complete outfit.
6. Rotate freely → orbit controls allow 360-degree inspection.

**M11 Sign-Off Criteria:** Scene runs at 30+ FPS on the Lenovo LOQ's browser. Avatar breathes and tracks cursor. Garment swapping is instantaneous (under 500ms). Camera transitions are smooth. Size switching triggers visible physics changes (stretch vs. drape). UI is intuitive and responsive.

---

## 9. Agentic Orchestration Architecture (LangChain/LangGraph)

> **Assigned Team:** 🤖 **Backend & Orchestration Lead** (M12) → A38

This is the core thesis requirement — demonstrating efficient use of Agentic AI to orchestrate a complex, multi-model spatial pipeline.

### 9A. Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                   LANGCHAIN ORCHESTRATOR                 │
│                                                         │
│  ┌──────────┐    ┌──────────────────────────────────┐  │
│  │ PERCEIVE │───▶│ Receive user payload:             │  │
│  │          │    │   - selfie.jpg                     │  │
│  │          │    │   - height, weight, sizes          │  │
│  └──────────┘    └──────────────────────────────────┘  │
│       │                                                 │
│       ▼                                                 │
│  ┌──────────┐    ┌──────────────────────────────────┐  │
│  │ DELEGATE │───▶│ Parallel task dispatch:            │  │
│  │          │    │   Task A: FLAME face reconstruction│  │
│  │          │    │   Task B: MediaPipe skin extraction│  │
│  │          │    │   Task C: SMPL-X body morphing     │  │
│  └──────────┘    └──────────────────────────────────┘  │
│       │                                                 │
│       ▼                                                 │
│  ┌──────────┐    ┌──────────────────────────────────┐  │
│  │ EXECUTE  │───▶│ Sequential assembly:              │  │
│  │          │    │   1. Skin tone tinting             │  │
│  │          │    │   2. Blender headless: stitch      │  │
│  │          │    │      head + body + blend textures  │  │
│  │          │    │   3. Export .glb avatar             │  │
│  └──────────┘    └──────────────────────────────────┘  │
│       │                                                 │
│       ▼                                                 │
│  ┌──────────┐    ┌──────────────────────────────────┐  │
│  │ DELIVER  │───▶│ Send .glb to browser via tunnel   │  │
│  └──────────┘    └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### 9B. LangGraph State Machine

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

class AvatarState(TypedDict):
    selfie_path: str
    measurements: dict
    flame_mesh_path: str
    smplx_mesh_path: str
    skin_rgb: tuple
    body_texture_path: str
    final_avatar_path: str
    status: str

def perceive(state: AvatarState) -> AvatarState:
    """Validate inputs and prepare for processing."""
    state["status"] = "perceived"
    return state

def extract_face(state: AvatarState) -> AvatarState:
    """Run FLAME face reconstruction on the selfie."""
    state["flame_mesh_path"] = run_flame_reconstruction(state["selfie_path"])
    return state

def extract_skin(state: AvatarState) -> AvatarState:
    """Run MediaPipe segmentation and extract skin RGB."""
    state["skin_rgb"] = extract_skin_color(state["selfie_path"])
    return state

def morph_body(state: AvatarState) -> AvatarState:
    """Generate SMPL-X body from translated measurements."""
    beta_params = translate_to_geometry(**state["measurements"])
    state["smplx_mesh_path"] = generate_smplx_body(beta_params)
    return state

def tint_and_blend(state: AvatarState) -> AvatarState:
    """Apply skin tone to body texture and Poisson-blend the seam."""
    state["body_texture_path"] = apply_skin_pipeline(
        state["skin_rgb"], state["flame_mesh_path"]
    )
    return state

def assemble_avatar(state: AvatarState) -> AvatarState:
    """Run Blender headless to stitch head + body, export .glb."""
    state["final_avatar_path"] = run_blender_assembly(
        state["flame_mesh_path"],
        state["smplx_mesh_path"],
        state["body_texture_path"]
    )
    state["status"] = "complete"
    return state

# Build the graph
workflow = StateGraph(AvatarState)
workflow.add_node("perceive", perceive)
workflow.add_node("extract_face", extract_face)
workflow.add_node("extract_skin", extract_skin)
workflow.add_node("morph_body", morph_body)
workflow.add_node("tint_and_blend", tint_and_blend)
workflow.add_node("assemble_avatar", assemble_avatar)

workflow.set_entry_point("perceive")
workflow.add_edge("perceive", "extract_face")
workflow.add_edge("perceive", "extract_skin")
workflow.add_edge("perceive", "morph_body")
workflow.add_edge("extract_face", "tint_and_blend")
workflow.add_edge("extract_skin", "tint_and_blend")
workflow.add_edge("morph_body", "tint_and_blend")
workflow.add_edge("tint_and_blend", "assemble_avatar")
workflow.add_edge("assemble_avatar", END)

app = workflow.compile()
```

### 9C. Blender MCP Integration

The agent uses Model Context Protocol to command Blender programmatically:

```python
def run_blender_assembly(flame_path, smplx_path, texture_path):
    """Write a Blender script, execute headless, return .glb path."""
    
    script = f"""
import bpy

# Clear scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# Import meshes
bpy.ops.import_scene.gltf(filepath="{flame_path}")
bpy.ops.import_scene.gltf(filepath="{smplx_path}")

# [Agent-generated stitching logic]
# Align neck vertices, merge meshes, apply textures, transfer armature

# Export final avatar
bpy.ops.export_scene.gltf(filepath="temp/avatar_final.glb", export_format='GLB')
"""
    
    with open("temp/assemble.py", "w") as f:
        f.write(script)
    
    subprocess.run([
        "blender", "--background", "--python", "temp/assemble.py"
    ], check=True)
    
    return "temp/avatar_final.glb"
```

**M12 Sign-Off Criteria:** LangGraph pipeline executes end-to-end from selfie + measurements to exported `.glb` avatar. Total processing time under 60 seconds. All three parallel tasks (face, skin, body) execute correctly. Blender headless assembly completes without errors.

---

## 10. Backend Infrastructure — The Local Server Strategy

> **Assigned Team:** 🤖 **Backend & Orchestration Lead** (M12) → A39 + A41

### 10A. FastAPI Server

```python
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Recovery Closet Avatar API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-app.vercel.app"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate-avatar")
async def generate_avatar(
    selfie: UploadFile = File(...),
    height_cm: float = Form(...),
    weight_kg: float = Form(...),
    shirt_size: str = Form(...),
    trouser_size: str = Form(...),
    shoe_size: str = Form(...),
):
    """
    Receives user inputs, runs the LangGraph pipeline,
    returns the completed .glb avatar file.
    """
    selfie_path = f"temp/{selfie.filename}"
    with open(selfie_path, "wb") as f:
        f.write(await selfie.read())
    
    result = app_workflow.invoke({
        "selfie_path": selfie_path,
        "measurements": {
            "height_cm": height_cm,
            "weight_kg": weight_kg,
            "shirt_size": shirt_size,
            "trouser_size": trouser_size,
            "shoe_size": shoe_size,
        },
    })
    
    return FileResponse(
        result["final_avatar_path"],
        media_type="model/gltf-binary",
        filename="avatar.glb"
    )

@app.get("/health")
async def health():
    return {"status": "ok", "gpu": torch.cuda.is_available()}
```

### 10B. Tunnel Configuration

**Primary — Cloudflare Tunnel (free, stable, no rate limits):**
```bash
cloudflared tunnel --url http://localhost:8000
# Returns: https://random-name.trycloudflare.com
```

**Fallback — Ngrok (free tier, rate limited):**
```bash
ngrok http 8000
# Returns: https://abc123.ngrok.io
```

### 10C. The Request Flow

```
User's Browser (anywhere in the world)
    │
    │  POST /generate-avatar  (selfie + measurements)
    ▼
Vercel Frontend (free hosting, global CDN)
    │
    │  Proxy request to tunnel URL
    ▼
Cloudflare Tunnel (free, encrypted)
    │
    │  Secure tunnel to localhost:8000
    ▼
Your Lenovo LOQ (the RTX 4060 does all the heavy lifting)
    │
    │  FastAPI → LangGraph → FLAME + SMPL-X + Blender
    │  Processing time: ~30-60 seconds
    │
    │  Returns: avatar.glb (~5-10 MB)
    ▼
User's Browser
    │
    │  Three.js loads the .glb
    │  Avatar appears in the Recovery Closet
    │  Cloth physics begins
    │  User starts trying on clothes
```

**M12 Sign-Off Criteria:** Full round-trip from browser → tunnel → local processing → browser works reliably. Avatar generation completes in under 60 seconds. `.glb` file transfers successfully through the tunnel. Server handles at least 2 consecutive requests without crashing (thesis demo scope).

---

## 11. Testing, Evaluation & Iteration Protocol

> **Assigned Team:** 🔍 **QA & Thesis Defense Lead** (M13) → A42 + A43 + A44 + A45

### 11A. Avatar Accuracy Testing

**A42 (Avatar Accuracy Tester):**

| Test | Method | Pass Criteria |
|---|---|---|
| Facial resemblance | Side-by-side comparison with selfie | Recognizable as the same person |
| Body proportions | Measure avatar height vs. input height | Within ±2% error |
| Skin tone consistency | Compare face RGB to body RGB | Delta E < 3 (imperceptible difference) |
| Neck seam | Visual inspection at maximum zoom | No visible line or color discontinuity |
| Beard edge case | Test with bearded subject | Skin tone extracted from cheeks, not beard |
| Glasses edge case | Test with glasses-wearing subject | No glare artifacts in face texture |

### 11B. Cloth Physics Stress Testing

**A43 (Cloth Physics Stress Tester):**

| Test | Setup | Expected Result |
|---|---|---|
| XL on slim body | 170cm/60kg avatar, XL shirt | Visible fabric draping off shoulders |
| S on broad body | 185cm/95kg avatar, S shirt | Visible stretching across chest, art warps |
| Perfect fit | M avatar, M shirt | Clean drape, art displays correctly |
| Animation stress | Trigger "checking fit" animation | Cloth follows movement, no clipping through body |
| Size swap speed | Rapidly switch S → M → L → XL | Each swap loads under 500ms |
| Multi-garment | Shirt + trousers + shoes simultaneously | No physics conflicts between garment layers |

### 11C. Cross-Browser Testing

**A44 (Cross-Browser Compatibility Tester):**

| Browser | Target FPS | WebGPU Support | Fallback Strategy |
|---|---|---|---|
| Chrome 120+ | 30+ FPS | Full | N/A (primary target) |
| Firefox 120+ | 30+ FPS | Partial | WebGL2 renderer |
| Safari 17+ | 25+ FPS | Limited | WebGL2 + reduced poly |
| Mobile Chrome (Android) | 20+ FPS | Varies | Lower LOD models |

### 11D. Performance Profiling

**A45 (Performance Profiler):**

| Metric | Target | Measurement Tool |
|---|---|---|
| Scene initial load time | < 3 seconds | Lighthouse / Chrome DevTools |
| Avatar generation (server-side) | < 60 seconds | FastAPI timing middleware |
| Garment swap time (client-side) | < 500 ms | Three.js performance monitor |
| Cloth physics FPS | 30+ FPS | R3F Stats component |
| Total page weight (initial load) | < 25 MB | Chrome DevTools Network tab |
| GPU memory usage (browser) | < 2 GB | Chrome Task Manager |
| Tunnel latency (round-trip) | < 200 ms | Network timing headers |

### 11E. Iteration Cycle

```
Build Feature → Test → Evaluate →
  ├── Avatar looks wrong?       → Adjust FLAME parameters or retrain segmentation
  ├── Cloth doesn't drape?      → Tune physics solver, adjust garment topology/vertex weights
  ├── Performance too slow?     → Reduce polygon count, bake more, simplify physics (use fallback)
  ├── Skin tone mismatch?       → Improve MediaPipe sampling regions, adjust Poisson blend radius
  ├── Art looks pixelated?      → Re-run upscaler at higher quality, check UV mapping alignment
  ├── Neck seam visible?        → Increase Poisson blend radius, check vertex alignment
  └── UI feels clunky?          → Refine GSAP timings, improve button feedback, add loading states
```

### 11F. Thesis Demo Capture

**The Final Deliverable:** A 3-minute screen recording showing the complete user journey:

1. User opens the Recovery Closet website (0:00–0:15).
2. User uploads selfie and enters measurements (0:15–0:45).
3. Avatar generates and appears in the closet (0:45–1:15).
4. User browses shirt designs, selects one (1:15–1:45).
5. User switches between S/M/L/XL — visible physics differences (1:45–2:15).
6. User adds trousers and shoes — full outfit assembled (2:15–2:45).
7. Camera orbits the fully dressed, breathing avatar (2:45–3:00).

**M13 Sign-Off Criteria:** All test categories pass. At least 2 test subjects successfully generate avatars that are recognizably them. Cloth physics produces visibly different results for different body types wearing different sizes. The demo runs smoothly for at least 10 minutes without crashes. The 3-minute demo recording is captured and ready for thesis presentation.

---

## 12. Project Folder Structure

```
phase2_fitting_room/
├── .gitignore                          # Security policy                     [TRACKED]
├── requirements.txt                    # Python backend dependencies         [TRACKED]
├── package.json                        # Frontend dependencies               [TRACKED]
├── phase2_implementation_plan.md       # This document                       [TRACKED]
│
├── backend/                            # Python FastAPI + LangGraph
│   ├── main.py                         # FastAPI server entry point          [TRACKED]
│   ├── orchestrator.py                 # LangGraph pipeline definition       [TRACKED]
│   ├── translation_layer.py            # Sizes → geometry conversion         [TRACKED]
│   ├── flame_processor.py              # FLAME face reconstruction           [TRACKED]
│   ├── smplx_processor.py              # SMPL-X body morphing                [TRACKED]
│   ├── skin_pipeline.py                # MediaPipe + OpenCV skin blending    [TRACKED]
│   ├── blender_scripts/                # Headless Blender Python scripts     [TRACKED]
│   │   ├── assemble_avatar.py
│   │   └── export_garment.py
│   └── temp/                           # Temporary processing files          [GITIGNORED]
│
├── frontend/                           # React + Three.js application
│   ├── src/
│   │   ├── App.jsx                     # Main application                    [TRACKED]
│   │   ├── components/
│   │   │   ├── FittingRoom.jsx         # Main 3D canvas                     [TRACKED]
│   │   │   ├── AvatarModel.jsx         # Avatar loader + animations         [TRACKED]
│   │   │   ├── GarmentLayer.jsx        # Garment loading + physics          [TRACKED]
│   │   │   ├── WardrobeUI.jsx          # Tab bar + thumbnails + sizes       [TRACKED]
│   │   │   ├── AvatarCreator.jsx       # Selfie upload + measurement form   [TRACKED]
│   │   │   ├── CameraController.jsx    # GSAP camera transitions            [TRACKED]
│   │   │   └── SkinToneSlider.jsx      # Manual skin tone override          [TRACKED]
│   │   └── scenes/
│   │       └── RecoveryCloset.jsx      # 3D environment loader              [TRACKED]
│   ├── public/
│   │   ├── models/
│   │   │   ├── environment/
│   │   │   │   └── recovery_closet.glb # Baked 3D environment               [GITIGNORED]
│   │   │   ├── garments/               # All sized garment .glb files       [GITIGNORED]
│   │   │   └── animations/             # Mixamo .glb animation clips        [GITIGNORED]
│   │   └── thumbnails/                 # 2D art previews for wardrobe UI    [GITIGNORED]
│   └── vite.config.js                                                       [TRACKED]
│
├── models/                             # AI model weights                    [GITIGNORED]
│   ├── flame/
│   ├── smplx/
│   ├── deca/
│   ├── mediapipe/
│   └── realesrgan/
│
├── textures/                           # Processed Phase 1 art              [GITIGNORED — IP]
│   ├── decals/
│   ├── allover/
│   └── upscaled/
│
├── base_assets/                        # Reusable base textures
│   ├── skin_greyscale_diffuse.png      # Generic SMPL body texture          [TRACKED]
│   ├── cotton_normal_map.png           # Fabric thread texture              [TRACKED]
│   └── cotton_roughness_map.png        # Fabric roughness                   [TRACKED]
│
└── docs/                               # Thesis documentation
    ├── thesis_proposal.md                                                   [TRACKED]
    ├── architecture_diagrams/                                               [TRACKED]
    └── demo_recordings/                                                     [GITIGNORED]
```

---

## 13. Full Requirements & Dependencies

### Python Backend (`requirements.txt`)

```txt
# Core PyTorch with CUDA 12.1
--extra-index-url https://download.pytorch.org/whl/cu121
torch>=2.6.0
torchvision
torchaudio

# Web Framework
fastapi>=0.100.0
uvicorn[standard]>=0.25.0
python-multipart

# Agentic Orchestration
langchain>=0.2.0
langgraph>=0.1.0

# 3D Human Models
smplx>=0.1.28
chumpy

# Computer Vision
opencv-python>=4.8.0
mediapipe>=0.10.0
numpy>=1.24.0
Pillow>=10.0.0

# Background Removal
rembg[gpu]>=2.0.50

# AI Upscaling (install from source)
# git clone https://github.com/xinntao/Real-ESRGAN
# pip install basicsr facexlib gfpgan

# Face Reconstruction (install from source)
# git clone https://github.com/yfeng95/DECA
# pip install -r requirements.txt

# Utilities
tqdm
matplotlib
requests
```

### Frontend (`package.json` core dependencies)

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "@react-three/fiber": "^8.15.0",
    "@react-three/drei": "^9.88.0",
    "three": "^0.160.0",
    "gsap": "^3.12.0",
    "cannon-es": "^0.20.0",
    "@react-three/cannon": "^6.6.0"
  },
  "devDependencies": {
    "vite": "^5.0.0",
    "@vitejs/plugin-react": "^4.2.0"
  }
}
```

### External Tools (Manual Installation)

| Tool | Installation | Purpose |
|---|---|---|
| Blender 4.0+ | Download from blender.org | 3D modeling, avatar assembly (headless mode) |
| Node.js 18+ | Download from nodejs.org | Frontend build tooling |
| Cloudflare Tunnel | `brew install cloudflared` or download binary | Expose local server |
| Mixamo | Free account at mixamo.com | Download idle animations |

---

## 14. Execution Timeline & Milestones

> **Assumption:** Phase 1 completes by end of Week 0. Phase 2 begins immediately after.

| Week | Section(s) | Milestone | Key Deliverable | Sign-Off |
|---|---|---|---|---|
| **0** | Phase 1 Done | LoRA trained, art bank populated | `nwagb_style_v1.safetensors` + 10–20 approved artworks | M5 + M6 |
| **1** | §2, §3 | Asset Bridge complete, environments set up | 4K texture assets + working Python/Node environments | M7, M12 |
| **2** | §4 | Recovery Closet built | `recovery_closet.glb` renders at 60 FPS in browser | M8 |
| **2–3** | §5A–C | Avatar sub-systems working individually | Translation layer, FLAME face, SMPL-X body each produce valid output | M9 |
| **3** | §5D, §6 | Full avatar pipeline end-to-end | Selfie + sizes → complete stitched avatar with seamless skin | M9 |
| **3–4** | §7 | Digital tailoring complete | 2 shirt designs × 4 sizes + 1 trouser × 4 + 1 shoe × 3 (all .glb with PBR) | M10 |
| **4** | §9 | Agentic pipeline operational | LangGraph runs full avatar generation in < 60s | M12 |
| **4–5** | §8 | Frontend assembled | R3F scene with physics, animations, wardrobe UI all functional | M11 |
| **5** | §10 | Backend deployed | FastAPI + Tunnel serving real avatar requests from browser | M12 |
| **5–6** | §11 | Testing & QA complete | All tests pass, 2 test subjects validated, demo recorded | M13 |
| **6** | All | **THESIS DEMO READY** | 3-minute recording of complete user journey | All Managers |

**Total Phase 2 Timeline: ~6 weeks from Phase 1 completion.**

---

## 15. Version Control & Security Policy

> **Repository:** Extend `specialized_art_generator` repo or create new `phase2_fitting_room` (Private).

### File Sensitivity Classification

| Classification | What It Covers | Git Policy |
|---|---|---|
| 🟢 TRACKED | All source code, configs, scripts, docs, base textures | Commit to repo |
| 🔴 GITIGNORED — Proprietary IP | Phase 1 artworks, processed textures, generated avatars | Never commit |
| 🟡 GITIGNORED — Large Binaries | AI model weights, `.glb` 3D assets, Mixamo animations | Never commit |
| 🟠 GITIGNORED — Environment | `venv/`, `node_modules/`, `temp/`, `__pycache__/`, `.env` | Never commit |

### `.gitignore` (Phase 2)

```gitignore
# === PROPRIETARY IP ===
textures/
frontend/public/thumbnails/
docs/demo_recordings/

# === LARGE BINARIES / AI MODELS ===
models/
frontend/public/models/
*.glb
*.gltf

# === ENVIRONMENT ===
venv/
node_modules/
backend/temp/
__pycache__/
*.pyc
dist/
build/
.env

# === OS / EDITOR ===
.DS_Store
Thumbs.db
.vscode/
.idea/
```

---

## 16. Beyond the PoC — Scaling Roadmap

Once the thesis PoC proves the concept with 1–2 test subjects, the path to a fundable product:

### Immediate Post-Thesis (Months 1–3)
- **Cloud GPU Migration:** Move FLAME/SMPL-X inference to RunPod or Lambda Labs for multi-user concurrency.
- **Pre-Generated Avatar Library:** Create 15–20 diverse pre-made body types as a scalable fallback.
- **Expanded Wardrobe:** Hoodies, jackets, accessories, seasonal collections.

### Product Development (Months 3–6)
- **Mobile Optimization:** Progressive loading, LOD meshes for mobile browsers.
- **AR Try-On Mode:** WebXR to overlay garments on the user's real body via phone camera.
- **E-Commerce Integration:** "Buy This Design" buttons linking to print-on-demand (Printful, Gelato).
- **Social Sharing:** Screenshot/video export of avatar wearing outfits for social media.

### Enterprise / Funding (Months 6–12)
- **White-Label Platform:** License the fitting room technology to other brands/artists.
- **Multi-Artist Marketplace:** Other creators upload their generative art as garment graphics.
- **Physical Production:** Bridge to actual manufacturing — the exact art/size the user selected gets printed and shipped.

### Funding Pitch Differentiators
1. **End-to-End AI Pipeline:** From generative art to spatial commerce — no competitor offers this full stack.
2. **Zero-Infrastructure PoC:** Proven to work on consumer hardware at zero cost.
3. **Thesis-Validated:** Academic rigor backing every architectural decision.
4. **Recovery/Wholesome Brand:** Emotionally resonant identity in a market saturated with generic streetwear.
5. **Agentic Architecture:** Proves you can orchestrate multi-model AI systems as a solo developer.

---

> **Execution Order Summary:**
>
> Phase 1 (Complete) → Asset Bridge (§2) → Environment Setup (§3) → Recovery Closet Build (§4) → Avatar Pipeline (§5–6) → Digital Tailoring (§7) → Agentic Orchestration (§9) → Frontend Assembly (§8) → Backend Deploy (§10) → Testing & QA (§11) → Thesis Demo.

---

*This document is the authoritative blueprint for Phase 2. All agents read this before beginning work. No phase begins without the prerequisite Manager sign-off. The Project Director (you) has final approval on all creative and architectural decisions.*
