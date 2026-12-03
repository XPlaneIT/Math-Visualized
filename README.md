# Math Visualized

This repository/file contains Python/Manim animations visualizing various mathematical concepts. 

## 📂 Repository Structure
*   `_011quadratic_portrait.py`: Visualizing quadratic equations (Portrait format).
*   `_012inverse_portrait.py`: Visualizing inverse functions (Portrait format).



## ⚙️ How to Run
To render these scenes, use the following command:
```bash
uv run python -m manim -pqh -r 1080,1920 <filename.py> <SceneName>
```
## more descriptions
# 3D Vectors, Unit Vectors & Dot Product Animations

Modular **Manim Community** scenes illustrating 3D vector representation, unit vectors and direction cosines, and the 3D dot product—built with a **silent-first layout workflow** (tuning framing, safe margins, upright 3D labels, and camera angles before layering voiceovers).

## Watch on YouTube
* **YouTube Channel:** *[Insert Your YouTube Channel URL or @Handle Here — e.g. https://www.youtube.com/@YourChannelHandle]*

---

## Modules Included

| File | Scene Class | Focus |
| :--- | :--- | :--- |
| `_017a_force_and_unit_vector_3d.py` | `ForceAndUnitVector3D` | 3D vector components ($\mathbf{i}, \mathbf{j}, \mathbf{k}$), magnitude, unit vector $\mathbf{u}_A$, direction angles ($\alpha, \beta, \gamma$), and narration |
| `_018a_dot_product_3d.py` | `DotProduct3D` | Two 3D vectors with distinct magnitudes, angle $\theta$ ($0^\circ \le \theta \le 180^\circ$), camera orbit, and sequential projections |
| `_018ba_dot_product_formulas_3d.py` | `DotProductFormulas3D` | Cartesian dot product, angle between tails, and scalar projection $A_a = \mathbf{A} \cdot \mathbf{u}_a$ along line $aa$ |
| `_018da_dot_product_3d_code.py` | `DotProduct3DWithCode` | Split 3D scene pairing a Manim `Code` block with sleek 3D arrows, dotted projection outline first, then projection vector |

---

## Prerequisites & System Setup

1. **Python 3.10+**, **FFmpeg** (required by Manim for video/audio encoding), and **LaTeX** (e.g., MiKTeX or TeX Live, required for `MathTex` rendering).
2. **Environment & Voiceover Tools:**
   * **Manim Community (`v0.22.1`)** for 3D scenes and code panels.
   * **`manim-voiceover` + `edge-tts`** (via `_010voice_helper.py`) when rendering narration tracks.
   * *(Optional)* **SoX** if you use audio post-processing/effects that invoke `sox` directly.

---

## Installation

### Option A: Using `uv` (Recommended)
```powershell
uv venv
uv pip install "manim==0.22.1" "manim-voiceover[edge-tts]" numpy



