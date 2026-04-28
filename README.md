# AI Image Generator

A clean, light-themed MVP web interface for an AI image generation app. Built with **Gradio Blocks** and designed to feel like a modern startup product (Midjourney / Leonardo AI vibes).

The UI is fully wired and ready — drop in your real diffusion / ControlNet / IP-Adapter pipeline inside `generate_image()` and ship.

## Features

- Modern light theme with rounded containers, soft shadows, centered max-width layout
- Multiline prompt input with empty-state validation (button disabled until prompt exists)
- Mode selector: **Balanced**, **Prioritize Structure**, **Prioritize Style**
- Sliders for **Style Strength** (0.0–1.0) and **Structure Strength** (0.0–1.5)
- Optional **Structure Image** and **Style Image** uploads with previews
- Generated image output with built-in loading spinner and download button
- Clean separation between UI and model — easy to extend
- Production-ready launch config (`0.0.0.0:7860`) for any GPU VM (Azure / AWS / GCP)

## Project structure

```
ai-image-generator/
├── app.py              # Gradio Blocks UI + model stub
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
git clone <your-repo-url>
cd ai-image-generator

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Then open http://localhost:7860 (or `http://<vm-ip>:7860` on a remote VM).

## Plugging in a real model

Open `app.py` and replace the body of `generate_image(...)` with your pipeline call. The signature must stay the same:

```python
generate_image(
    prompt: str,
    content_image: PIL.Image | None,
    style_image: PIL.Image | None,
    style_strength: float,
    structure_strength: float,
    mode: str,
) -> PIL.Image
```

Typical integrations:

- Stable Diffusion / SDXL via `diffusers`
- ControlNet for structure conditioning (use `content_image`)
- IP-Adapter for style transfer (use `style_image`)
- Map `mode` to your conditioning weights

## Screenshots

> _Add screenshots here once the app is running._
>
> - `docs/screenshot-home.png`
> - `docs/screenshot-result.png`

## Deployment on a GPU VM

```bash
# On the VM
git clone <your-repo-url> && cd ai-image-generator
pip install -r requirements.txt
python app.py
```

Make sure port `7860` is open in your security group / firewall rules.

For a long-running deployment, run under `tmux`, `systemd`, or a process manager like `pm2`.

## GitHub: initialize and push

```bash
git init
git add .
git commit -m "initial commit"

git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

### Best practices

- `.gitignore` is included — keeps `__pycache__/`, `venv/`, `flagged/`, model weights out of the repo
- Keep `app.py` focused on UI; move heavy model code into a separate `model.py` as the project grows
- Pin versions in `requirements.txt` once you ship to production
- Don't commit API keys — use environment variables or a `.env` file (already gitignored)

## License

MIT
