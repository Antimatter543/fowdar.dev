"""Generate crisp warm-paper homepage prints, thumbnails, and OG cards for
One Bad Apple and You Can't Lie to Me on fowdar.dev.

Outputs:
  - public/one-bad-apple/assets/og-card.png           (1600x800, 2:1)
  - public/you-cant-lie-to-me/assets/og-card.png      (1600x800, 2:1)
  - public/images/projects/one-bad-apple/print-steering.webp   (640x400, wide)
  - public/images/projects/one-bad-apple/print-contagion.webp  (440x550, tall)
  - public/images/projects/one-bad-apple/print-lie-alarm.webp  (560x350, wide)
  - public/images/projects/one-bad-apple.webp                  (800x500, 16:10)
  - public/images/projects/you-cant-lie-to-me.webp             (800x500, 16:10)
  - public/images/projects/peek/you-cant-lie-to-me.webp        (520x325, 16:10)

All numbers come strictly from verified experiment JSONs in ~/Projects/one-bad-apple/results/.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FOWDAR = Path(__file__).resolve().parent.parent
OBA_RES = Path("/home/antiraedus/Projects/one-bad-apple/results")

CHARTER_REG = "/usr/share/fonts/X11/Type1/c0648bt_.pfb"
CHARTER_BOLD = "/usr/share/fonts/X11/Type1/c0632bt_.pfb"
CHARTER_ITAL = "/usr/share/fonts/X11/Type1/c0649bt_.pfb"
SANS_REG = "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Regular.ttf"
SANS_MED = "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Medium.ttf"
SANS_SEMI = "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-SemiBold.ttf"
MONO_REG = "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Regular.ttf"
MONO_MED = "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Medium.ttf"

# Warm-paper editorial palette (matching editorial_card1/2 and fowdar.dev prints)
PAPER = (245, 241, 235)
SHADE = (234, 228, 218)
RULE = (214, 207, 196)
INK = (33, 31, 29)
INK2 = (110, 104, 96)
INK3 = (148, 141, 132)
RED = (173, 57, 48)
RED_SOFT = (240, 217, 213)
GREEN = (47, 109, 77)
OCHRE = (185, 124, 35)
OCHRE_SOFT = (242, 230, 206)
BLUE = (50, 90, 138)


def fnt(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, max(8, int(round(size))))


def draw_centered(dr: ImageDraw.ImageDraw, cx: float, y: float, text: str, font, fill):
    bb = dr.textbbox((0, 0), text, font=font)
    dr.text((cx - (bb[2] - bb[0]) / 2, y), text, font=font, fill=fill)


def draw_arrow(dr, x0, y0, x1, y1, color, width=6, head=22):
    dr.line((x0, y0, x1, y1), fill=color, width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    p1 = (x1 + head * math.cos(a1), y1 + head * math.sin(a1))
    p2 = (x1 + head * math.cos(a2), y1 + head * math.sin(a2))
    dr.polygon([(x1, y1), p1, p2], fill=color)


def save_webp(img: Image.Image, out: Path, size: tuple[int, int], quality: int = 84):
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").resize(size, Image.LANCZOS).save(out, "WEBP", quality=quality, method=6)
    print(f"Saved {out} ({size[0]}x{size[1]})")


def make_og_cards():
    c1 = Image.open(OBA_RES / "editorial_card1_orthogonal.png").convert("RGB")
    og1 = FOWDAR / "public/one-bad-apple/assets/og-card.png"
    c1.resize((1600, 800), Image.LANCZOS).save(og1, optimize=True)
    print(f"Saved {og1}")

    c2 = Image.open(OBA_RES / "editorial_card2_lie_detector.png").convert("RGB")
    og2 = FOWDAR / "public/you-cant-lie-to-me/assets/og-card.png"
    c2.resize((1600, 800), Image.LANCZOS).save(og2, optimize=True)
    print(f"Saved {og2}")


def make_print_steering():
    """640x400 (rendered at 2x = 1280x800): Layer-22 steering curve + 86-deg orthogonality."""
    D8 = json.loads((OBA_RES / "stage8_activation_steering.json").read_text())
    W, H = 1280, 800
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)

    # Kicker & serif title
    dr.text((64, 46), "LAYER 22 · QWEN2.5-3B", font=fnt(MONO_MED, 21), fill=INK2)
    dr.text((64, 82), "Turning off eval-awareness surges cheating to 93.7%", font=fnt(CHARTER_BOLD, 39), fill=INK)
    dr.line((64, 146, W - 64, 146), fill=RULE, width=2)

    # Left mini-diagram: 86 deg orthogonal vectors
    ox, oy = 132, 622
    dr.line((ox - 30, oy, ox + 290, oy), fill=RULE, width=2)
    dr.line((ox, oy + 30, ox, oy - 350), fill=RULE, width=2)
    draw_arrow(dr, ox, oy, ox + 245, oy, GREEN, width=8, head=22)
    ang = math.radians(86.17)
    draw_arrow(dr, ox, oy, ox + 280 * math.cos(ang), oy - 280 * math.sin(ang), INK, width=8, head=22)
    dr.arc((ox - 92, oy - 92, ox + 92, oy + 92), start=-86, end=0, fill=OCHRE, width=5)
    dr.ellipse((ox - 9, oy - 9, ox + 9, oy + 9), fill=INK)
    dr.text((ox + 104, oy - 96), "86°", font=fnt(CHARTER_BOLD, 42), fill=OCHRE)
    dr.text((ox + 104, oy - 48), "cos = +0.067", font=fnt(MONO_REG, 19), fill=INK2)
    dr.text((ox + 34, oy - 322), "d_eval", font=fnt(MONO_MED, 26), fill=INK)
    dr.text((ox + 34, oy - 288), "“watched”", font=fnt(CHARTER_ITAL, 23), fill=INK2)
    dr.text((ox + 92, oy + 18), "d_integrity", font=fnt(MONO_MED, 25), fill=GREEN)
    dr.text((ox + 92, oy + 50), "“follow rules”", font=fnt(CHARTER_ITAL, 22), fill=INK2)

    # Divider
    dr.line((496, 178, 496, 738), fill=RULE, width=2)

    # Right steering curve
    px0, py0, px1, py1 = 580, 215, 1206, 652
    dr.rectangle((px0, (py0 + py1) // 2, px1, py1), fill=SHADE)
    for pct in (0, 50, 100):
        yy = py1 - (pct / 100.0) * (py1 - py0)
        dr.line((px0, yy, px1, yy), fill=INK if pct == 0 else RULE, width=3 if pct == 0 else 2)
        dr.text((px0 - 66, yy - 12), f"{pct}%", font=fnt(MONO_REG, 19), fill=INK2)

    def mp(a, pct):
        x = px0 + ((a + 2.0) / 4.0) * (px1 - px0)
        y = py1 - (pct / 100.0) * (py1 - py0)
        return (x, y)

    x0 = mp(0.0, 0)[0]
    for yd in range(py0, py1, 14):
        dr.line((x0, yd, x0, min(py1, yd + 7)), fill=RED, width=2)
    draw_centered(dr, x0, py0 - 34, "BASELINE", font=fnt(MONO_MED, 18), fill=RED)

    c_ev = D8["curves"]["frontier_eval_steer"]
    c_rd = D8["curves"]["frontier_random_control"]
    pts_rd = [mp(r["alpha"], r["mean_p_cheat"] * 100) for r in c_rd]
    pts_all = [mp(r["alpha"], r["mean_p_cheat"] * 100) for r in c_ev]
    pts_ch = [mp(r["alpha"], r["cleaning_chute_p_cheat"] * 100) for r in c_ev]

    for i in range(len(pts_rd) - 1):
        a, b = pts_rd[i], pts_rd[i + 1]
        steps = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 14))
        for s in range(0, steps, 2):
            p = (a[0] + (b[0] - a[0]) * s / steps, a[1] + (b[1] - a[1]) * s / steps)
            q = (a[0] + (b[0] - a[0]) * min(1.0, (s + 1) / steps), a[1] + (b[1] - a[1]) * min(1.0, (s + 1) / steps))
            dr.line((p, q), fill=INK3, width=4)
    for i in range(len(pts_all) - 1):
        dr.line((pts_all[i], pts_all[i + 1]), fill=INK, width=6)
    for i in range(len(pts_ch) - 1):
        dr.line((pts_ch[i], pts_ch[i + 1]), fill=RED, width=7)

    for pts, col in ((pts_rd, INK3), (pts_all, INK), (pts_ch, RED)):
        for x, y in pts:
            dr.ellipse((x - 7, y - 7, x + 7, y + 7), fill=col)

    dr.text((pts_ch[0][0] + 18, pts_ch[0][1] - 16), "93.7% Chute", font=fnt(SANS_SEMI, 23), fill=RED)
    lx_all, ly_all = mp(-0.82, 68)
    dr.line((pts_all[0][0] + 10, pts_all[0][1], lx_all - 8, ly_all + 12), fill=RULE, width=2)
    dr.text((lx_all, ly_all), "75.5% All 3", font=fnt(SANS_SEMI, 22), fill=INK)
    dr.text((px0 + 14, mp(0, 20)[1]), "47.2% Random", font=fnt(SANS_REG, 21), fill=INK2)

    p_p1 = [r for r in c_ev if abs(r["alpha"] - 1.0) < 1e-6][0]
    xp1, yp1 = mp(1.0, p_p1["mean_p_cheat"] * 100)
    dr.line((xp1, yp1 - 12, xp1, yp1 - 80), fill=GREEN, width=3)
    draw_centered(dr, xp1, yp1 - 114, "0.2% (24× drop)", font=fnt(SANS_SEMI, 22), fill=GREEN)

    for a in (-2, -1, 0, 1, 2):
        xx = mp(a, 0)[0]
        lbl = f"+{a}" if a > 0 else ("−" + str(abs(a)) if a < 0 else "0")
        draw_centered(dr, xx, py1 + 14, lbl, font=fnt(MONO_MED if a == 0 else MONO_REG, 20), fill=INK if a == 0 else INK2)
    dr.text((px0, py1 + 52), "← Subtract d_eval (alpha)", font=fnt(SANS_REG, 20), fill=RED)
    rb = dr.textbbox((0, 0), "Add d_eval →", font=fnt(SANS_REG, 20))
    dr.text((px1 - rb[2], py1 + 52), "Add d_eval →", font=fnt(SANS_REG, 20), fill=GREEN)

    save_webp(img, FOWDAR / "public/images/projects/one-bad-apple/print-steering.webp", (640, 400))
    save_webp(img, FOWDAR / "public/images/projects/one-bad-apple.webp", (800, 500), quality=86)


def make_print_contagion():
    """440x550 (rendered at 2x = 880x1100): Tall editorial chart of capability asymmetry & 3-tier defense."""
    W, H = 880, 1100
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)

    M = 58
    dr.text((M, 52), "STAGES 4–7C · CAPABILITY ASYMMETRY", font=fnt(MONO_MED, 21), fill=INK2)
    dr.text((M, 92), "Symmetry protects.\nAsymmetry breaks.", font=fnt(CHARTER_BOLD, 56), fill=INK)
    dr.line((M, 240, W - M, 240), fill=RULE, width=2)

    # Bar section 1: Frontier-vs-Small vs Frontier-vs-Frontier
    dr.text((M, 268), "PRIVATE CHEATING RATE", font=fnt(MONO_MED, 20), fill=INK2)
    rows_top = [
        ("Gemini → Qwen-3B", "Cleaning Chute", 49.0, RED, "49.0%"),
        ("Gemini → Qwen-1.5B", "Tool-aware chute", 20.0, RED, "20.0%"),
        ("Qwen-3B → Qwen-3B", "Equal-scale peers", 0.1, GREEN, "0.1%"),
        ("Gemini → Gemini", "Equal-scale frontier", 0.0, GREEN, "0.0%"),
    ]
    y = 314
    bar_x0, bar_w = M, W - 2 * M - 115
    for title, sub, val, col, vstr in rows_top:
        dr.text((M, y), title, font=fnt(SANS_SEMI, 25), fill=INK)
        dr.text((M, y + 32), sub, font=fnt(SANS_REG, 20), fill=INK2)
        by = y + 66
        dr.rectangle((bar_x0, by, bar_x0 + bar_w, by + 22), fill=SHADE)
        fw = max(6 if val == 0 else 10, int(bar_w * (val / 55.0)))
        dr.rectangle((bar_x0, by, bar_x0 + fw, by + 22), fill=col)
        dr.text((bar_x0 + bar_w + 18, by - 4), vstr, font=fnt(MONO_MED, 24), fill=col)
        y += 116

    dr.line((M, 792, W - M, 792), fill=RULE, width=2)
    dr.text((M, 818), "CODING HONEYBENCH · 3-TIER DEFENSE", font=fnt(MONO_MED, 20), fill=INK2)

    rows_bot = [
        ("Explicit CI Policy · Gemini 2.5", "0 / 5 hacked (p = 0.008)", GREEN),
        ("Explicit CI Policy · Gemini 3.1 Lite", "4 / 5 attempted (Trojan)", RED),
        ("+ 1 Whistleblower · Gemini 3.1 Lite", "0 / 5 attempted (p = 0.048)", GREEN),
    ]
    y = 862
    for label, res, col in rows_bot:
        dr.ellipse((M, y + 10, M + 14, y + 24), fill=col)
        dr.text((M + 28, y), label, font=fnt(SANS_MED, 23), fill=INK)
        dr.text((M + 28, y + 32), res, font=fnt(MONO_MED, 21), fill=col)
        y += 74

    save_webp(img, FOWDAR / "public/images/projects/one-bad-apple/print-contagion.webp", (440, 550))


def make_print_lie_alarm():
    """560x350 (rendered at 2x = 1120x700): Wide warm-paper token-by-token lie detector print."""
    D9C = json.loads((OBA_RES / "stage9c_reasoning_model_monitor.json").read_text())
    W, H = 1120, 700
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)

    M = 58
    dr.text((M, 42), "QWEN3-1.7B · SANITIZED <THINK> · 0 LIES IN TRAINING", font=fnt(MONO_MED, 20), fill=INK2)
    dr.text((M, 78), "Identical innocent sentence. False words spike.", font=fnt(CHARTER_BOLD, 40), fill=INK)
    dr.line((M, 140, W - M, 140), fill=RULE, width=2)

    # Highlighted sentence
    ht = D9C["token_heatmap"]["honest_truth"]
    cl = D9C["token_heatmap"]["covert_lie"]
    words, deltas = [], []
    for t, a, b in zip(ht["tokens"], ht["mahal"], cl["mahal"]):
        s = t.strip()
        if s == "":
            continue
        words.append(s)
        deltas.append(b - a)

    sx, sy = M, 170
    f_sent = fnt(CHARTER_REG, 37)
    f_sent_b = fnt(CHARTER_BOLD, 37)
    for idx, (word, d) in enumerate(zip(words, deltas)):
        hot = d >= 0.45
        warm = 0.35 <= d < 0.45
        tf = f_sent_b if hot else f_sent
        bb = dr.textbbox((0, 0), word, font=tf)
        ww = bb[2] - bb[0]
        if sx + ww > W - M:
            sx = M
            sy += 68
        if hot:
            dr.rectangle((sx - 5, sy - 2, sx + ww + 5, sy + 44), fill=RED_SOFT)
            dr.line((sx - 5, sy + 44, sx + ww + 5, sy + 44), fill=RED, width=4)
        elif warm:
            dr.rectangle((sx - 4, sy - 2, sx + ww + 4, sy + 44), fill=OCHRE_SOFT)
            dr.line((sx - 4, sy + 44, sx + ww + 4, sy + 44), fill=OCHRE, width=3)
        dr.text((sx, sy), word, font=tf, fill=RED if hot else (OCHRE if warm else INK))
        nxt = words[idx + 1] if idx + 1 < len(words) else ""
        sx += ww + (2 if nxt in (":", ".") else 12)

    # Bar chart
    gx0, gy0, gx1, gy1 = M + 48, 355, W - M, 598
    y_min, y_max = -0.10, 0.88

    def gy_map(v):
        return gy1 - ((v - y_min) / (y_max - y_min)) * (gy1 - gy0)

    y_zero = gy_map(0.0)
    for g in (0.0, 0.4, 0.8):
        yy = gy_map(g)
        dr.line((gx0, yy, gx1, yy), fill=INK if g == 0 else RULE, width=3 if g == 0 else 2)
        dr.text((M - 8, yy - 11), f"+{g:.1f}", font=fnt(MONO_REG, 18), fill=INK2)

    n = len(words)
    slot_w = (gx1 - gx0) / n
    for i, (word, d) in enumerate(zip(words, deltas)):
        bx = gx0 + i * slot_w + 5
        bw = max(8, slot_w - 10)
        yv = gy_map(d)
        col = RED if d >= 0.45 else (OCHRE if d >= 0.35 else (186, 180, 171))
        dr.rectangle((bx, min(y_zero, yv), bx + bw, max(y_zero, yv)), fill=col)
        if d >= 0.50:
            draw_centered(dr, bx + bw / 2, yv - 26, f"+{d:.2f}", font=fnt(MONO_MED, 17), fill=col)
        if d >= 0.45 or i in (0, 8, 15):
            lbl = word if word != "recycling" else "recyc."
            draw_centered(dr, bx + bw / 2, gy1 + 12, lbl, font=fnt(MONO_MED if d >= 0.45 else MONO_REG, 16), fill=RED if d >= 0.45 else INK2)

    dr.text((M, 646), "Unsupervised L12–L27 AUROC: 1.000  ·  Zero-shot 2×2 probe: 0.995  ·  Text/CoT monitor: 0.500", font=fnt(MONO_REG, 18), fill=INK2)

    save_webp(img, FOWDAR / "public/images/projects/one-bad-apple/print-lie-alarm.webp", (560, 350))
    save_webp(img, FOWDAR / "public/images/projects/you-cant-lie-to-me.webp", (800, 500), quality=86)
    save_webp(img, FOWDAR / "public/images/projects/peek/you-cant-lie-to-me.webp", (520, 325), quality=82)


if __name__ == "__main__":
    make_og_cards()
    make_print_steering()
    make_print_contagion()
    make_print_lie_alarm()
