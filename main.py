# AI Video Formula — Milo the Orange Cat and the Rain Lantern

"""Writes one reusable AI animation video formula (<=1000 chars) to /output/entry.txt.

Deterministic: the formula text is a fixed constant; no randomness, clock,
or network access. The output directory is created if missing; only its
contents are cleared, never the directory itself.
"""

import os

FORMULA = (
    "FORMULA: [Milo: small orange tabby, big green eyes, blue knitted scarf] "
    "+ [ACTION] + [MOOD] + [CAMERA: slow dolly-in, eye-level]. "
    "WORKFLOW: 1 Character sheet (front/side/close-up). 2 Lock seed 4177 + ref image "
    "in every prompt. 3 Generate S1-S3. 4 Upscale, edit, grade. "
    "TOOLS: Midjourney v6.1 (image), Runway Gen-4 (video), ElevenLabs (voice), "
    "CapCut (edit). SETTINGS: 1080x1920, 9:16, 24fps, seed 4177, motion 4/10, "
    "denoise 0.35. CHARACTER: same Milo description + seed 4177 + ref image every "
    "scene. SOUND: one warm Milo voice (ElevenLabs, stability 0.5), soft rain loop, "
    "gentle piano, same meow each scene. QUALITY: Pixar-style 3D, warm soft light, "
    "smooth motion, no flicker. S1: Milo walks alone in soft rain, lantern unlit. "
    "S2: lantern glows warm yellow, rain turns to sparkle. S3: Milo shares light "
    "with friends under one big umbrella. CARRY-OVER: reuse seed 4177, ref image, "
    "voice and grade in every scene; compare S2 to S1 first before rendering S3."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
