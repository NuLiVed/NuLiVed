"""Generate a text-scramble (decode) SVG: each letter flickers through random
glyphs before settling on the right one, then scrambles out for the next line.
Pure CSS animation, so it works inside a GitHub README (no JavaScript)."""
import random
import sys

LINES = [
    "ESP32 > Raspberry Pi > Cloud > App",
    "I build the circuit, the model and the app",
    "Embedded / Edge AI / Full-Stack",
]
GLYPHS = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#%&*+=<>/?"

W, H = 1000, 56
FONT = 22
CW = 13.6            # horizontal step per character
STAGGER = 0.035      # delay between letters starting to scramble
IN_FRAMES = 5        # random glyphs before the right letter
OUT_FRAMES = 2       # random glyphs on the way out
FD = 0.06            # seconds per random glyph
LINE_TIME = 5.0      # seconds each line occupies
HOLD = 3.0           # seconds each letter stays resolved
T = LINE_TIME * len(LINES)

random.seed(7)


def esc(c):
    return {"&": "&amp;", "<": "&lt;", ">": "&gt;"}.get(c, c)


def pct(s):
    return f"{s / T * 100:.3f}%"


out = []
for li, line in enumerate(LINES):
    base = li * LINE_TIME
    x0 = (W - len(line) * CW) / 2
    for i, ch in enumerate(line):
        if ch == " ":
            continue
        x = x0 + i * CW
        t = base + i * STAGGER
        for _ in range(IN_FRAMES):
            out.append(f'<text x="{x:.1f}" class="f" style="animation-delay:{t:.3f}s">{esc(random.choice(GLYPHS))}</text>')
            t += FD
        out.append(f'<text x="{x:.1f}" class="h" style="animation-delay:{t:.3f}s">{esc(ch)}</text>')
        t += HOLD
        for _ in range(OUT_FRAMES):
            out.append(f'<text x="{x:.1f}" class="f" style="animation-delay:{t:.3f}s">{esc(random.choice(GLYPHS))}</text>')
            t += FD

label = " | ".join(LINES)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">
<style>
text{{font-family:Consolas,Menlo,'Courier New',monospace;font-size:{FONT}px;font-weight:600;opacity:0;animation-iteration-count:infinite;animation-duration:{T:.2f}s;animation-timing-function:steps(1,end)}}
.f{{fill:#b3001b;animation-name:f}}
.h{{fill:#c9a227;animation-name:h}}
@keyframes f{{0%{{opacity:1}}{pct(FD)}{{opacity:0}}100%{{opacity:0}}}}
@keyframes h{{0%{{opacity:1}}{pct(HOLD)}{{opacity:0}}100%{{opacity:0}}}}
</style>
<g transform="translate(0,{H / 2 + FONT * 0.35:.1f})">
{chr(10).join(out)}
</g>
</svg>
'''
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    f.write(svg)
print(len(out), "glyph elements,", len(svg) // 1024, "KB")
