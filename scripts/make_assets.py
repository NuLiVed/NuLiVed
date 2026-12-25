"""Generate the profile README's SVG assets.

Style: prescript paper slips and cold blue-grey (Index-like), dark ink with a
red brush slash and gold corner brackets (Limbus-like), and a technical grid
with ruler ticks and a barcode (corporate Wing-like). All original artwork.

Run from the repo root:  python scripts/make_assets.py
Edit NAME, LINES or SKILLS below, re-run, and commit the assets/ folder.
"""
import random
from pathlib import Path

NAME = "CASTER JARETTE ORTICIO"
LINES = [
    "ESP32 > Raspberry Pi > Cloud > App",
    "I build the circuit, the model and the app",
    "Embedded / Edge AI / Full-Stack",
]
SKILLS = [
    ("Hardware & Firmware", ["C / C++ · Arduino", "ESP32 · Raspberry Pi 5", "Linux systemd services"]),
    ("Vision & Edge AI", ["Python · OpenCV", "YOLO (Ultralytics) · ONNX", "Roboflow datasets"]),
    ("Backend", ["Python FastAPI", "C# ASP.NET Core · EF Core", "Identity · SignalR · Rust"]),
    ("Data", ["PostgreSQL", "SQL Server", "SQLite"]),
    ("Frontend & Apps", ["TypeScript · JavaScript", "React Native (Expo)", "Python Tkinter"]),
    ("Ops", ["Git · GitHub Actions", "Docker · Nginx · Linux", "DigitalOcean · Tailscale"]),
]

INK = "#0f1013"      # background
PAPER = "#ebe6da"    # prescript slip
PAPER2 = "#cfc8b8"
PAPER3 = "#aaa393"
DARK = "#1c1e24"     # ink on paper
BLUE = "#5d7f9e"     # Index blue-grey
BLUE_L = "#8fb0cc"
RED = "#b3001b"      # brush slash
GOLD = "#c9a227"     # corner brackets
GLYPHS = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#%&*+=<>/?"
MONO = "'Courier New',Courier,Consolas,monospace"
SERIF = "Georgia,'Times New Roman',serif"

OUT = Path(__file__).resolve().parent.parent / "assets"
rnd = random.Random(7)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def grid_defs(pid="grid"):
    return f'''<pattern id="{pid}s" width="20" height="20" patternUnits="userSpaceOnUse">
  <path d="M20 0H0V20" fill="none" stroke="{BLUE_L}" stroke-opacity=".05"/></pattern>
<pattern id="{pid}" width="100" height="100" patternUnits="userSpaceOnUse">
  <rect width="100" height="100" fill="url(#{pid}s)"/>
  <path d="M100 0H0V100" fill="none" stroke="{BLUE_L}" stroke-opacity=".12"/></pattern>'''


def brackets(x, y, w, h, size=22, color=GOLD, width=2):
    p = (f"M{x} {y + size}V{y}H{x + size} "
         f"M{x + w - size} {y}H{x + w}V{y + size} "
         f"M{x + w} {y + h - size}V{y + h}H{x + w - size} "
         f"M{x + size} {y + h}H{x}V{y + h - size}")
    return f'<path d="{p}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def scramble(text, x0, cw, *, start=0.0, stagger=0.04, in_frames=6, out_frames=2,
             fd=0.06, hold=3.0, glyph_cls="g", final_cls="k"):
    """Per-letter decode: random glyphs, then the real letter, then scramble out.
    Returns text elements; timing comes from CSS classes and animation-delay."""
    els = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x = x0 + i * cw
        t = start + i * stagger
        for _ in range(in_frames):
            els.append(f'<text x="{x:.1f}" class="{glyph_cls}" style="animation-delay:{t:.3f}s">{esc(rnd.choice(GLYPHS))}</text>')
            t += fd
        els.append(f'<text x="{x:.1f}" class="{final_cls}" style="animation-delay:{t:.3f}s">{esc(ch)}</text>')
        t += hold
        for _ in range(out_frames):
            els.append(f'<text x="{x:.1f}" class="{glyph_cls}" style="animation-delay:{t:.3f}s">{esc(rnd.choice(GLYPHS))}</text>')
            t += fd
    return els


def anim_css(T, fd, hold, glyph_cls, final_cls, glyph_fill, final_fill, font, size, weight):
    pct = lambda s: f"{s / T * 100:.3f}%"
    return f'''.{glyph_cls},.{final_cls}{{font-family:{font};font-size:{size}px;font-weight:{weight};opacity:0;
  animation-iteration-count:infinite;animation-duration:{T:.2f}s;animation-timing-function:steps(1,end)}}
.{glyph_cls}{{fill:{glyph_fill};animation-name:{glyph_cls}}}
.{final_cls}{{fill:{final_fill};animation-name:{final_cls}}}
@keyframes {glyph_cls}{{0%{{opacity:1}}{pct(fd)}{{opacity:0}}100%{{opacity:0}}}}
@keyframes {final_cls}{{0%{{opacity:1}}{pct(hold)}{{opacity:0}}100%{{opacity:0}}}}'''


def banner():
    W, H = 1000, 260
    # main slip geometry (drawn inside a group rotated around its centre)
    sx, sy, sw, sh = 110, 72, 700, 120
    cx, cy = sx + sw / 2, sy + sh / 2
    size, cw = 38, 23.0
    name_x0 = sx + 48
    T, fd, hold = 12.0, 0.06, 10.0
    letters = scramble(NAME, name_x0, cw, start=0.3, stagger=0.045, fd=fd, hold=hold,
                       glyph_cls="g", final_cls="k")

    ticks = "".join(f'<path d="M{x} 14V{20 if x % 100 else 26}"/>' for x in range(40, 961, 20))
    bars, bx = [], 858
    while bx < 958:
        w = rnd.choice([1, 1, 2, 3, 4])
        bars.append(f'<rect x="{bx}" y="196" width="{w}" height="34"/>')
        bx += w + rnd.choice([2, 3, 4])
    splats = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                     [(668, 30, 4), (690, 22, 2), (652, 48, 2.5), (82, 236, 3), (64, 246, 1.8), (704, 40, 1.5)])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME.title()}">
<defs>
{grid_defs()}
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>
  <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .09  0 0 0 0 .07  0 0 0 .18 0"/>
  <feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="shadow" x="-10%" y="-20%" width="120%" height="160%"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#000" flood-opacity=".55"/></filter>
</defs>
<style>
{anim_css(T, fd, hold, "g", "k", RED, DARK, MONO, size, 700)}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.ring{{transform-origin:{sx + sw - 52}px {sy + sh / 2}px;animation:spin 30s linear infinite}}
@keyframes drift{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
.slip{{animation:drift 6s ease-in-out infinite}}
</style>

<rect width="{W}" height="{H}" fill="{INK}"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
<g stroke="{BLUE_L}" stroke-opacity=".35">{ticks}</g>
<path d="M40 238H330" stroke="{BLUE_L}" stroke-opacity=".3"/>
<path d="M40 244H220" stroke="{BLUE_L}" stroke-opacity=".18"/>
{brackets(12, 8, W - 24, H - 16)}

<!-- red brush slash (Limbus) -->
<path d="M70 250 C200 200 420 110 700 18 L716 26 C470 120 250 214 92 258 Z" fill="{RED}" opacity=".9"/>
<path d="M120 252 C300 190 480 120 640 62 L646 68 C500 128 320 198 132 256 Z" fill="{RED}" opacity=".45"/>
<g fill="{RED}" opacity=".85">{splats}</g>

<!-- stacked slips (Index prescripts) -->
<g class="slip">
<rect x="{sx + 30}" y="{sy - 6}" width="{sw}" height="{sh}" fill="{PAPER3}" transform="rotate(4 {cx} {cy})"/>
<rect x="{sx + 14}" y="{sy - 2}" width="{sw}" height="{sh}" fill="{PAPER2}" transform="rotate(-5 {cx} {cy})"/>
<g transform="rotate(-1.5 {cx} {cy})" filter="url(#shadow)">
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{PAPER}"/>
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" filter="url(#grain)" fill="{PAPER}"/>
  <rect x="{sx}" y="{sy}" width="{sw}" height="7" fill="{BLUE}"/>
  <path d="M{sx + 26} {sy + 14}V{sy + sh - 8}" stroke="{PAPER3}" stroke-dasharray="3 5"/>
  <path d="M{sx + sw - 110} {sy + 7}L{sx + sw} {sy + sh * .62}" stroke="{PAPER2}" stroke-opacity=".8"/>
  <path d="M{name_x0} {sy + sh - 26}H{name_x0 + 300}" stroke="{BLUE}" stroke-opacity=".5"/>
  <path d="M{name_x0} {sy + sh - 19}H{name_x0 + 180}" stroke="{BLUE}" stroke-opacity=".3"/>
  <!-- seal -->
  <circle cx="{sx + sw - 52}" cy="{sy + sh / 2}" r="27" fill="{BLUE}"/>
  <circle cx="{sx + sw - 52}" cy="{sy + sh / 2}" r="21" fill="none" stroke="{PAPER}" stroke-opacity=".7" stroke-width="1.5"/>
  <g class="ring"><circle cx="{sx + sw - 52}" cy="{sy + sh / 2}" r="34" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="3 6"/></g>
  <polygon points="{sx + sw - 52},{sy + sh / 2 - 11} {sx + sw - 41},{sy + sh / 2} {sx + sw - 52},{sy + sh / 2 + 11} {sx + sw - 63},{sy + sh / 2}" fill="{PAPER}"/>
  <g transform="translate(0,{sy + sh / 2 + size * 0.3:.1f})">
{chr(10).join(letters)}
  </g>
</g>
</g>

<!-- barcode + status blocks (Wing) -->
<g fill="{BLUE_L}" fill-opacity=".6">{''.join(bars)}</g>
<g fill="{BLUE_L}">
  <rect x="858" y="40" width="22" height="6" fill-opacity=".7"/><rect x="884" y="40" width="22" height="6" fill-opacity=".45"/>
  <rect x="910" y="40" width="22" height="6" fill-opacity=".25"/><rect x="936" y="40" width="22" height="6" fill="{RED}"/>
</g>
<path d="M858 56H958M858 62H930" stroke="{BLUE_L}" stroke-opacity=".3"/>
</svg>
'''


def subtitle():
    W, H, size, cw = 1000, 56, 22, 13.6
    T, fd, hold, line_time = 5.0 * len(LINES), 0.06, 3.0, 5.0
    els = []
    for li, line in enumerate(LINES):
        x0 = (W - len(line) * cw) / 2
        els += scramble(line, x0, cw, start=li * line_time, stagger=0.035, in_frames=5,
                        fd=fd, hold=hold, glyph_cls="g", final_cls="k")
    label = esc(" | ".join(LINES))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<style>
{anim_css(T, fd, hold, "g", "k", RED, BLUE_L, MONO, size, 700)}
</style>
<g transform="translate(0,{H / 2 + size * 0.35:.1f})">
{chr(10).join(els)}
</g>
</svg>
'''


def skills():
    W, H = 1000, 470
    cw, ch, gap, top = 300, 160, 25, 92
    cards = []
    for n, (title, items) in enumerate(SKILLS):
        col, row = n % 3, n // 3
        x, y = 25 + col * (cw + gap), top + row * (ch + 22)
        tilt = [-1.2, 0.8, -0.6, 1.0, -0.9, 0.7][n]
        lines = "".join(
            f'<text x="20" y="{88 + k * 24}" font-family="{MONO}" font-size="14" font-weight="700" fill="{DARK}">'
            f'<tspan fill="{RED}">▸ </tspan>{esc(it)}</text>' for k, it in enumerate(items))
        cards.append(f'''<g transform="translate({x},{y}) rotate({tilt} {cw / 2} {ch / 2})" filter="url(#shadow)">
  <rect width="{cw}" height="{ch}" fill="{PAPER}"/>
  <rect width="{cw}" height="{ch}" fill="{PAPER}" filter="url(#grain)"/>
  <rect width="{cw}" height="6" fill="{BLUE}"/>
  <path d="M{cw - 64} 6L{cw} 60" stroke="{PAPER2}"/>
  <text x="20" y="30" font-family="{MONO}" font-size="12" font-weight="700" fill="{BLUE}" letter-spacing="3">{n + 1:02d}</text>
  <text x="20" y="54" font-family="{SERIF}" font-size="20" fill="{DARK}">{esc(title)}</text>
  <path d="M20 64H{cw - 20}" stroke="{PAPER3}" stroke-dasharray="2 4"/>
  {lines}
  <path d="M{cw - 58} {ch - 5} L{cw - 18} {ch - 18} L{cw - 15} {ch - 14} L{cw - 55} {ch - 2} Z" fill="{RED}" opacity=".85"/>
</g>''')
    names = "; ".join(f"{t}: {', '.join(i)}" for t, i in SKILLS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Skills. {esc(names)}">
<defs>
{grid_defs()}
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5"/>
  <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .09  0 0 0 0 .07  0 0 0 .16 0"/>
  <feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity=".5"/></filter>
</defs>
<rect width="{W}" height="{H}" fill="{INK}"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
{brackets(10, 8, W - 20, H - 16)}
<path d="M28 58 C90 40 170 30 250 22 L254 30 C176 40 96 52 32 66 Z" fill="{RED}" opacity=".9"/>
<text x="40" y="52" font-family="{SERIF}" font-size="26" fill="{PAPER}" letter-spacing="4">SKILLS</text>
<path d="M270 40H970" stroke="{BLUE_L}" stroke-opacity=".35"/>
<g fill="{BLUE_L}"><rect x="900" y="30" width="16" height="5" fill-opacity=".6"/><rect x="920" y="30" width="16" height="5" fill-opacity=".35"/><rect x="940" y="30" width="16" height="5" fill="{RED}"/></g>
{chr(10).join(cards)}
</svg>
'''


def divider():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="24" viewBox="0 0 1000 24" role="presentation">
<path d="M0 12H440M560 12H1000" stroke="{BLUE_L}" stroke-opacity=".4"/>
<g stroke="{BLUE_L}" stroke-opacity=".4">{''.join(f'<path d="M{x} 8V16"/>' for x in range(0, 441, 40))}{''.join(f'<path d="M{x} 8V16"/>' for x in range(560, 1001, 40))}</g>
<path d="M452 20 C480 12 510 6 548 2 L550 6 C514 10 484 16 456 23 Z" fill="{RED}"/>
<rect x="494" y="9" width="12" height="6" fill="{PAPER}"/>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in [("banner.svg", banner), ("scramble.svg", subtitle),
                     ("loadout.svg", skills), ("divider.svg", divider)]:
        data = fn()
        (OUT / name).write_text(data, encoding="utf-8", newline="\n")
        print(f"{name}: {len(data) // 1024} KB")
