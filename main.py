"""Lock the Character, Lock the Look.

A reusable AI-video formula that keeps one original character
identical across every shot: identity anchors first, then a fixed
shot template, continuity rules, sound, QC, and quick fixes.
Revision note (2026-12-14): comment-only touch-up, entry unchanged.
Approved for submission 2026-12-14; wording left exactly as reviewed.
"""
import os

ENTRY = (
    "LOCK Mira (original): 28, round face, amber eyes, thick brows, "
    "black bob + teal streak, brown skin, 165cm athletic, mustard "
    "raincoat, red scarf, brass compass; #E9A13B/#B33A3A/#173F35. "
    "1) Sheet: front/side/back/3-4 + face close-up, neutral pose/"
    "light/bg; save REF. "
    "2) Every shot: 'REF Mira, same face/hair/outfit/palette, [action], "
    "[place], [shot size+lens], [camera move], [lighting], [style]; "
    "negative: morphing, extra fingers, hair/outfit change, text, "
    "watermark.' 3) Continuity: reuse REF + fixed seed, wardrobe/prop/"
    "bg checklist, last frame = next first frame, match eyeline/screen "
    "direction. 4) Sound: one voice profile (age/accent/pitch/pace), "
    "dialogue <=12 words/5s, lip-sync on close-ups, room ambience "
    "under lines, music -18dB, SFX on action beats. 5) QC: check "
    "face/hands/outfit per cut, deflicker, interpolate to "
    "24/30fps, upscale last, export H.264. Fix: drift = raise REF "
    "weight, lower motion; flicker = lock seed/light; bad lips = "
    "shorter line, frontal shot."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
print(ENTRY)
