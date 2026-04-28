"""
AI Image Generator - Gradio Blocks UI
Generate images from text with optional structure and style guidance.
"""

import time
import random
import gradio as gr
from PIL import Image, ImageDraw, ImageFont


# ---------------------------------------------------------------------------
# Backend stub
# ---------------------------------------------------------------------------
def generate_image(
    prompt: str,
    content_image: Image.Image | None,
    style_image: Image.Image | None,
    style_strength: float,
    structure_strength: float,
    mode: str,
):
    """
    Placeholder generation function.

    Replace the body of this function with a real diffusion / ControlNet /
    IP-Adapter pipeline call. The signature must remain unchanged so the UI
    keeps working without modification.
    """
    # Simulate model latency
    time.sleep(1.2)

    # Build a simple, deterministic-ish placeholder image so the UI feels alive
    width, height = 768, 512
    seed = abs(hash((prompt, mode))) % (2**32)
    rng = random.Random(seed)
    base_color = (
        rng.randint(180, 240),
        rng.randint(180, 240),
        rng.randint(200, 250),
    )
    img = Image.new("RGB", (width, height), base_color)
    draw = ImageDraw.Draw(img)

    # Soft gradient strip
    for y in range(height):
        shade = int(255 - (y / height) * 40)
        draw.line(
            [(0, y), (width, y)],
            fill=(
                min(255, base_color[0] + (shade - 220) // 4),
                min(255, base_color[1] + (shade - 220) // 4),
                min(255, base_color[2] + (shade - 220) // 4),
            ),
        )

    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
        small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
    except Exception:
        font = ImageFont.load_default()
        small = ImageFont.load_default()

    draw.text((24, 24), "AI Image Generator", fill=(40, 40, 60), font=font)
    draw.text(
        (24, 60),
        f"Mode: {mode}  •  Style: {style_strength:.2f}  •  Structure: {structure_strength:.2f}",
        fill=(80, 80, 100),
        font=small,
    )

    # Wrap prompt
    prompt_preview = (prompt or "").strip()
    if len(prompt_preview) > 220:
        prompt_preview = prompt_preview[:217] + "..."
    draw.multiline_text(
        (24, 110),
        f'Prompt:\n"{prompt_preview}"',
        fill=(50, 50, 70),
        font=small,
        spacing=4,
    )

    refs = []
    if content_image is not None:
        refs.append("structure")
    if style_image is not None:
        refs.append("style")
    if refs:
        draw.text(
            (24, height - 40),
            f"References: {', '.join(refs)}",
            fill=(90, 90, 110),
            font=small,
        )

    return img


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
:root {
    --bg: #f9fafb;
    --surface: #ffffff;
    --border: #e5e7eb;
    --text: #111827;
    --muted: #6b7280;
    --primary: #4f46e5;
    --primary-hover: #4338ca;
    --shadow: 0 1px 2px rgba(16,24,40,.04), 0 4px 12px rgba(16,24,40,.06);
}

.gradio-container {
    background: var(--bg) !important;
    max-width: 1100px !important;
    margin: 0 auto !important;
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
}

#header {
    text-align: center;
    padding: 32px 16px 8px;
}
#header h1 {
    font-size: 34px;
    font-weight: 700;
    color: var(--text);
    margin: 0 0 8px;
    letter-spacing: -0.02em;
}
#header p {
    color: var(--muted);
    font-size: 16px;
    margin: 0;
}

.panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    box-shadow: var(--shadow);
    padding: 20px !important;
}

.panel label, .panel .label-wrap span {
    font-weight: 500 !important;
    color: var(--text) !important;
}

#generate-btn {
    background: var(--primary) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    height: 48px !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    box-shadow: var(--shadow);
    transition: background .15s ease;
}
#generate-btn:hover:not([disabled]) {
    background: var(--primary-hover) !important;
}
#generate-btn[disabled] {
    opacity: 0.5 !important;
    cursor: not-allowed !important;
}

#output-panel {
    margin-top: 20px;
}
#output-image {
    border-radius: 10px;
    overflow: hidden;
}

footer { display: none !important; }
"""


def _toggle_button(prompt: str):
    """Disable the generate button when the prompt is empty."""
    return gr.update(interactive=bool(prompt and prompt.strip()))


def build_ui() -> gr.Blocks:
    with gr.Blocks(
        title="AI Image Generator",
        theme=gr.themes.Soft(
            primary_hue="indigo",
            neutral_hue="slate",
        ),
        css=CUSTOM_CSS,
    ) as demo:

        # Header
        gr.HTML(
            """
            <div id="header">
                <h1>AI Image Generator</h1>
                <p>Generate images from text with structure and style control</p>
            </div>
            """
        )

        # Main two-column layout
        with gr.Row(equal_height=False):
            # LEFT — inputs
            with gr.Column(scale=1, elem_classes="panel"):
                prompt = gr.Textbox(
                    label="Prompt",
                    placeholder="e.g. A futuristic city in the desert at sunset",
                    lines=4,
                    max_lines=8,
                )

                mode = gr.Radio(
                    choices=["Balanced", "Prioritize Structure", "Prioritize Style"],
                    value="Balanced",
                    label="Mode",
                )

                style_strength = gr.Slider(
                    minimum=0.0,
                    maximum=1.0,
                    value=0.6,
                    step=0.05,
                    label="Style Strength",
                )

                structure_strength = gr.Slider(
                    minimum=0.0,
                    maximum=1.5,
                    value=1.0,
                    step=0.05,
                    label="Structure Strength",
                )

                generate_btn = gr.Button(
                    "Generate",
                    elem_id="generate-btn",
                    variant="primary",
                    interactive=False,
                )

            # RIGHT — image references
            with gr.Column(scale=1, elem_classes="panel"):
                content_image = gr.Image(
                    label="Structure Image (optional)",
                    type="pil",
                    height=240,
                    sources=["upload", "clipboard"],
                )
                style_image = gr.Image(
                    label="Style Image (optional)",
                    type="pil",
                    height=240,
                    sources=["upload", "clipboard"],
                )

        # Output
        with gr.Column(elem_classes="panel", elem_id="output-panel"):
            output_image = gr.Image(
                label="Generated Result",
                type="pil",
                interactive=False,
                show_download_button=True,
                elem_id="output-image",
            )

        # Wiring
        prompt.change(_toggle_button, inputs=prompt, outputs=generate_btn)

        generate_btn.click(
            fn=generate_image,
            inputs=[
                prompt,
                content_image,
                style_image,
                style_strength,
                structure_strength,
                mode,
            ],
            outputs=output_image,
            show_progress="full",
        )

    return demo


if __name__ == "__main__":
    demo = build_ui()
    demo.queue()
    demo.launch(server_name="0.0.0.0", server_port=7860)
