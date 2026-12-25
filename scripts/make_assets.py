"""Generate every SVG panel used by the profile README.

Look: prescript paper slips with blue-grey bands (Index-like), red brush
slashes, stamps and gold brackets (Limbus-like), and ruler ticks, grids and
barcodes (corporate Wing-like). All original artwork, no logos.

Run from the repo root:   python scripts/make_assets.py
Edit the CONTENT section, re-run, then commit README.md and assets/.
The activity graph is made separately by scripts/make_activity.py.
"""
import random
from pathlib import Path

# ── CONTENT ────────────────────────────────────────────────────────────────
NAME = "CASTER ORTICIO"
LINES = [
    "ESP32 > Raspberry Pi > Cloud > App",
    "I build the circuit, the model and the app",
    "Embedded / Edge AI / Full-Stack",
]
ABOUT = [
    ("NAME", "Caster Orticio (NuLi)"),
    ("STUDYING", "Computer Engineering, aiming for embedded systems"),
    ("WHAT I BUILD", "Firmware ↔ edge AI ↔ backend ↔ mobile and desktop apps"),
    ("FOCUS", "Cyber-physical and IoT systems: sensors in, decisions out"),
]
SKILLS = [
    ("Hardware & Firmware", ["C / C++", "Arduino", "ESP32", "Raspberry Pi 5", "Linux / systemd"]),
    ("Vision & Edge AI", ["Python", "OpenCV", "YOLO", "ONNX", "Roboflow"]),
    ("Backend", ["FastAPI", "ASP.NET Core", "EF Core", "SignalR", "Identity", "Rust"]),
    ("Data", ["PostgreSQL", "SQL Server", "SQLite"]),
    ("Frontend & Apps", ["TypeScript", "JavaScript", "React Native", "Expo", "Tkinter"]),
    ("Ops", ["Git", "GitHub Actions", "Docker", "Nginx", "DigitalOcean", "Tailscale"]),
]
PROJECTS = [
    dict(file="proj-autoprint", title="AutoPrint", private=True,
         sub="3D printer monitoring · team project",
         desc="A Raspberry Pi 5 system that watches a 3D printer through cameras and sensor data and "
              "steps in when a print goes wrong, with a web dashboard for the people running it.",
         part="Worked on the Raspberry Pi service and the web dashboard, including tests and CI.",
         tags=["Raspberry Pi 5", "Python", "ASP.NET Core"]),
    dict(file="proj-shelvy", title="Shelvy", url="https://github.com/NuLiVed/my-expo-app",
         sub="Thesis · bread freshness control with vision-based mold detection",
         desc="ESP32 sensor and relay nodes watch and control storage conditions. A Raspberry Pi 5 runs a "
              "YOLO model, trained with Ultralytics and Roboflow and exported to ONNX, to spot early mold "
              "through OpenCV, and streams live video. A React Native (Expo) app shows the dashboard, "
              "alerts, logs and device manager.",
         tags=["ESP32", "Raspberry Pi 5", "YOLO", "ONNX", "OpenCV", "React Native", "Expo"]),
    dict(file="proj-heishou", title="Heishou Ledger", url="https://github.com/NuLiVed/heishou-ledger",
         sub="Personal budgeting app · in progress",
         desc="Runs on Windows and Android. Tracks spending against budgets and projects bills, income "
              "and savings goals months ahead. Data stays on your own devices, and the PC and phone sync "
              "directly over Tailscale, with no cloud or account.",
         tags=["Flutter", "Windows", "Android", "Tailscale"]),
    dict(file="proj-3dpcal", title="3DP Cost Calculator", url="https://github.com/NuLiVed/3DP-Cal",
         sub="Desktop pricing tool for 3D printing",
         desc="Prices prints from material, weight, print time and electricity cost. Stores filament "
              "profiles in SQLite, exports PNG/PDF receipts and monthly CSV reports, and is tested with pytest.",
         tags=["Python", "Tkinter", "SQLite", "ReportLab", "pytest"]),
]
EARLIER = [
    dict(file="proj-dalloh", title="DALLOH Workforce Platform",
         url="https://github.com/NuLiVed/DALLOH-Workforce-Platform-WebApp",
         sub="Internship at Nimbus Solutions",
         desc="Built a reporting engine and an interactive CRUD calendar for an MVP productivity platform. "
              "Sped up data retrieval with EF Core and SQL grouping, and fixed layout issues with CSS Flexbox.",
         tags=["C#", "ASP.NET Core MVC", "EF Core", "SQL Server"]),
    dict(file="proj-braille", title="Refreshable Braille Display",
         sub="IoT assistive device",
         desc="Turns digital text into physical Braille characters in real time with Arduino boards, "
              "as a portable reading aid for visually impaired users.",
         tags=["Arduino", "C++"]),
]
QUOTE = "Building the future, one sensor and one line of code at a time."
NOTE = "Also contributing to private team projects in web development and Rust tooling."
CONTACT = [("btn-email", "EMAIL", "caster.orticio@gmail.com")]

# ── PALETTE / TYPE ─────────────────────────────────────────────────────────
INK = "#0d1117"      # matches GitHub's dark background
PAPER = "#ebe6da"
PAPER2 = "#dcd5c5"
PAPER3 = "#aaa393"
DARK = "#1c1e24"
BLUE = "#5d7f9e"
BLUE_L = "#8fb0cc"
RED = "#b3001b"
GOLD = "#c9a227"
GLYPHS = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#%&*+=<>/?"
TYPE = "'Courier New',Courier,monospace"            # typewriter: names, slips
MONO = "Consolas,'SF Mono',Menlo,monospace"         # UI labels, chips
SERIF = "Georgia,'Times New Roman',serif"           # titles, body text
MONO_W = 0.62                                       # safe width per char (em)

OUT = Path(__file__).resolve().parent.parent / "assets"
rnd = random.Random(7)


# ── HELPERS ────────────────────────────────────────────────────────────────
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def wrap(text, width):
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > width:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur] if cur else lines


def svg(w, h, body, label="", defs="", css=""):
    role = f'role="img" aria-label="{esc(label)}"' if label else 'role="presentation"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {role}>\n'
            f'<defs>{FILTERS}{defs}</defs>\n<style>{css}</style>\n{body}\n</svg>\n')


FILTERS = f'''
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
  <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .09  0 0 0 0 .07  0 0 0 .16 0"/>
  <feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="shadow" x="-5%" y="-10%" width="110%" height="140%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000" flood-opacity=".35"/></filter>
<pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
  <path d="M20 0H0V20" fill="none" stroke="{BLUE_L}" stroke-opacity=".06"/></pattern>'''


def cut(x, y, w, h, c=22, c2=10):
    """Polygon points for a panel with a big cut top-right and a small cut bottom-left."""
    return f"{x},{y} {x + w - c},{y} {x + w},{y + c} {x + w},{y + h} {x + c2},{y + h} {x},{y + h - c2}"


def paper(x, y, w, h, band=True):
    """A prescript slip cut like a Limbus panel: paper, grain, gold hairline, blue band."""
    pts, c = cut(x, y, w, h), 22
    s = (f'<g filter="url(#shadow)"><polygon points="{pts}" fill="{PAPER}"/></g>'
         f'<polygon points="{pts}" fill="{PAPER}" filter="url(#grain)"/>'
         f'<polygon points="{cut(x + 5, y + 5, w - 10, h - 10, c - 3, 7)}" fill="none" stroke="{GOLD}" stroke-opacity=".55"/>')
    if band:
        s += f'<polygon points="{x},{y} {x + w - c},{y} {x + w - c + 6},{y + 6} {x},{y + 6}" fill="{BLUE}"/>'
    return s


def wax(cx, cy, n):
    """Red wax seal with a wobbly edge and a Roman numeral (syndicate-style)."""
    import math
    r = [14 + (1.6 if i % 2 else -0.4) + rnd.uniform(-.6, .6) for i in range(16)]
    pts = " ".join(f"{cx + r[i] * math.cos(i * math.pi / 8):.1f},{cy + r[i] * math.sin(i * math.pi / 8):.1f}" for i in range(16))
    num = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"][n - 1]
    return (f'<polygon points="{pts}" fill="{RED}"/><circle cx="{cx}" cy="{cy}" r="10.5" fill="none" stroke="#7d0013" stroke-width="1.2"/>'
            f'<text x="{cx}" y="{cy + 4.5}" text-anchor="middle" font-family="{SERIF}" font-size="{12 if len(num) < 3 else 9.5}" font-weight="700" fill="{PAPER}">{num}</text>')


def slash_mark(x, y):
    return f'<path d="M{x} {y + 13} L{x + 40} {y} L{x + 43} {y + 4} L{x + 3} {y + 16} Z" fill="{RED}" opacity=".85"/>'


def chips(items, x, y, max_w, size=12):
    """Dark ink tag chips that wrap to new rows. Returns (svg, height used)."""
    out, cx, cy, h, gap = [], x, y, size + 12, 8
    for it in items:
        w = len(it) * size * MONO_W + 18
        if cx + w > x + max_w and cx > x:
            cx, cy = x, cy + h + gap
        out.append(f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="{h}" fill="{DARK}"/>'
                   f'<rect x="{cx:.1f}" y="{cy}" width="3" height="{h}" fill="{RED}"/>'
                   f'<text x="{cx + 10:.1f}" y="{cy + h - 7}" font-family="{MONO}" font-size="{size}" '
                   f'fill="{PAPER}" letter-spacing=".3">{esc(it)}</text>')
        cx += w + gap
    return "".join(out), cy + h - y


def brackets(x, y, w, h, size=22, color=GOLD, width=2):
    p = (f"M{x} {y + size}V{y}H{x + size} M{x + w - size} {y}H{x + w}V{y + size} "
         f"M{x + w} {y + h - size}V{y + h}H{x + w - size} M{x + size} {y + h}H{x}V{y + h - size}")
    return f'<path d="{p}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def scramble(text, x0, cw, *, start=0.0, stagger=0.04, in_frames=6, out_frames=2, fd=0.06, hold=3.0):
    """Text-scramble (decode) letters: random glyphs, the real letter, then scramble out."""
    els = []
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x, t = x0 + i * cw, start + i * stagger
        for _ in range(in_frames):
            els.append(f'<text x="{x:.1f}" class="g" style="animation-delay:{t:.3f}s">{esc(rnd.choice(GLYPHS))}</text>')
            t += fd
        els.append(f'<text x="{x:.1f}" class="k" style="animation-delay:{t:.3f}s">{esc(ch)}</text>')
        t += hold
        for _ in range(out_frames):
            els.append(f'<text x="{x:.1f}" class="g" style="animation-delay:{t:.3f}s">{esc(rnd.choice(GLYPHS))}</text>')
            t += fd
    return els


def scramble_css(T, fd, hold, glyph_fill, final_fill, font, size):
    pct = lambda s: f"{s / T * 100:.3f}%"
    return (f".g,.k{{font-family:{font};font-size:{size}px;font-weight:700;opacity:0;animation-iteration-count:infinite;"
            f"animation-duration:{T:.2f}s;animation-timing-function:steps(1,end)}}"
            f".g{{fill:{glyph_fill};animation-name:g}}.k{{fill:{final_fill};animation-name:k}}"
            f"@keyframes g{{0%{{opacity:1}}{pct(fd)}{{opacity:0}}100%{{opacity:0}}}}"
            f"@keyframes k{{0%{{opacity:1}}{pct(hold)}{{opacity:0}}100%{{opacity:0}}}}")


def skull(color):
    """Small skull and crossbones in one colour (used faintly on the seal)."""
    bones = "".join(
        f'<g transform="rotate({a})"><path d="M-15 0H15" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{sx}" cy="{sy}" r="2.6" fill="{color}"/>' for sx in (-16, 16) for sy in (-2, 2)) + "</g>"
        for a in (38, -38))
    return (bones + f'<circle cx="0" cy="-3" r="9" fill="{color}"/><rect x="-5.5" y="2" width="11" height="7" rx="2" fill="{color}"/>'
            f'<circle cx="-3.6" cy="-3" r="2.5" fill="{BLUE}"/><circle cx="3.6" cy="-3" r="2.5" fill="{BLUE}"/>'
            f'<polygon points="0,0.6 -1.3,3 1.3,3" fill="{BLUE}"/>')


def mecha_head(NAVY, YEL, WHITE, GREY):
    """Original mecha helmet (a nod, not a copy): single crest blade with swept
    side horns, navy forehead plate with a skull and crossbones, one-slit visor."""
    sk = (f'<g transform="translate(0,-21) scale(.42)">'
          + "".join(f'<g transform="rotate({a})"><path d="M-15 0H15" stroke="{WHITE}" stroke-width="4" stroke-linecap="round"/>'
                    + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{WHITE}"/>' for x in (-16, 16) for y in (-2, 2)) + "</g>"
                    for a in (38, -38))
          + f'<circle cx="0" cy="-3" r="9" fill="{WHITE}"/><rect x="-5.5" y="2" width="11" height="7" rx="2" fill="{WHITE}"/>'
            f'<circle cx="-3.6" cy="-3" r="2.5" fill="{NAVY}"/><circle cx="3.6" cy="-3" r="2.5" fill="{NAVY}"/>'
            f'<polygon points="0,0.6 -1.3,3 1.3,3" fill="{NAVY}"/></g>')
    return f'''<path d="M33 -22L44 -58" stroke="{GREY}" stroke-width="2"/>
<polygon points="-5,-30 0,-66 5,-30" fill="{YEL}" stroke="#b9801a" stroke-width=".8"/>
<polygon points="-18,-30 -48,-42 -24,-22" fill="{YEL}" stroke="#b9801a" stroke-width=".8"/>
<polygon points="18,-30 48,-42 24,-22" fill="{YEL}" stroke="#b9801a" stroke-width=".8"/>
<polygon points="-30,-32 30,-32 40,-12 40,22 28,40 -28,40 -40,22 -40,-12" fill="{WHITE}" stroke="#8a909c" stroke-width="1"/>
<polygon points="0,-32 30,-32 40,-12 40,22 28,40 0,40" fill="{GREY}" fill-opacity=".45"/>
<polygon points="-15,-34 15,-34 12,-6 -12,-6" fill="{NAVY}" stroke="#1c2440" stroke-width="1"/>
{sk}
<polygon points="-31,-2 31,-2 27,8 -27,8" fill="#10151d"/>
<path d="M-22 3H22" stroke="#39d0c8" stroke-width="2.4" stroke-linecap="round"/>
<path class="tip" d="M-22 3H22" stroke="#9ff5ee" stroke-width="1" stroke-linecap="round"/>
<polygon points="-22,11 22,11 16,34 -16,34" fill="{WHITE}" stroke="#8a909c" stroke-width=".8"/>
<path d="M-12 18H12M-10 23H10M-8 28H8" stroke="#5a606c" stroke-width="1.4"/>
<rect x="-39" y="-2" width="7" height="20" fill="{NAVY}"/><rect x="32" y="-2" width="7" height="20" fill="{NAVY}"/>
<path d="M-37 2V14M-34 2V14M34 2V14M37 2V14" stroke="#7d8aa8" stroke-width=".8"/>
<path d="M-38 -14L-22 -24M38 -14L22 -24" stroke="{RED}" stroke-width="1.6"/>'''


# ── PANELS ─────────────────────────────────────────────────────────────────
def banner():
    W, H = 1000, 260
    sx, sy, sw, sh = 110, 72, 700, 120
    cx, cy = sx + sw / 2, sy + sh / 2
    size, cw, T, fd, hold = 50, 30.5, 12.0, 0.06, 10.0
    nx = sx + 48
    letters = scramble(NAME, nx, cw, start=0.3, stagger=0.045, fd=fd, hold=hold)
    ticks = "".join(f'<path d="M{x} 14V{20 if x % 100 else 26}"/>' for x in range(40, 961, 20))
    # hidden: the barcode is "XM-X1" in 8-bit ASCII, thick bar = 1, thin bar = 0
    bars, bx = [], 856.0
    for bit in "".join(f"{ord(c):08b}" for c in "XM-X1"):
        bars.append(f'<rect x="{bx:.1f}" y="196" width="{1.9 if bit == "1" else 0.7}" height="34"/>')
        bx += 2.6
    splats = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                     [(668, 30, 4), (690, 22, 2), (652, 48, 2.5), (82, 236, 3), (64, 246, 1.8), (704, 40, 1.5)])
    seal_x, seal_y = sx + sw - 52, sy + sh / 2
    # X thrusters behind the head: navy fins, white edge, yellow nozzles
    NAVY, YEL, WHITE, GREY = "#2e3a5c", "#f2b134", "#e9ecf1", "#b9bec8"
    fin = "-9,-26 9,-26 7,-70 0,-80 -7,-70"
    thrusters = "".join(
        f'<g transform="rotate({a})"><polygon points="{fin}" fill="{NAVY}" stroke="{WHITE}" stroke-opacity=".55"/>'
        f'<path d="M-3 -32V-66" stroke="{WHITE}" stroke-opacity=".25"/>'
        f'<rect x="-6" y="-84" width="12" height="7" fill="{YEL}"/><rect class="tip" x="-4" y="-90" width="8" height="5" fill="{RED}"/></g>'
        for a in (50, 130, 230, 310))
    head = mecha_head(NAVY, YEL, WHITE, GREY)
    css = (scramble_css(T, fd, hold, RED, DARK, TYPE, size) +
           f"@keyframes spin{{to{{transform:rotate(360deg)}}}}"
           f".ring{{transform-origin:{seal_x}px {seal_y}px;animation:spin 30s linear infinite}}"
           f"@keyframes drift{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}"
           f".slip{{animation:drift 6s ease-in-out infinite}}"
           f"@keyframes tip{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}.tip{{animation:tip 2.2s ease-in-out infinite}}")
    body = f'''<rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<g stroke="{BLUE_L}" stroke-opacity=".35">{ticks}</g>
<path d="M40 238H330" stroke="{BLUE_L}" stroke-opacity=".3"/><path d="M40 244H220" stroke="{BLUE_L}" stroke-opacity=".18"/>
{brackets(12, 8, W - 24, H - 16)}
<path d="M70 250 C200 200 420 110 700 18 L716 26 C470 120 250 214 92 258 Z" fill="{RED}" opacity=".9"/>
<path d="M120 252 C300 190 480 120 640 62 L646 68 C500 128 320 198 132 256 Z" fill="{RED}" opacity=".45"/>
<g fill="{RED}" opacity=".85">{splats}</g>
<g transform="translate(902,128)">{thrusters}</g>
<g class="slip">
<rect x="{sx + 30}" y="{sy - 6}" width="{sw}" height="{sh}" fill="{PAPER3}" transform="rotate(4 {cx} {cy})"/>
<rect x="{sx + 14}" y="{sy - 2}" width="{sw}" height="{sh}" fill="{PAPER2}" transform="rotate(-5 {cx} {cy})"/>
<g transform="rotate(-1.5 {cx} {cy})">
  {paper(sx, sy, sw, sh)}
  <path d="M{sx + 26} {sy + 14}V{sy + sh - 8}" stroke="{PAPER3}" stroke-dasharray="3 5"/>
  <path d="M{nx} {sy + sh - 26}H{nx + 300}" stroke="{BLUE}" stroke-opacity=".5"/>
  <path d="M{nx} {sy + sh - 19}H{nx + 180}" stroke="{BLUE}" stroke-opacity=".3"/>
  <circle cx="{seal_x}" cy="{seal_y}" r="27" fill="{BLUE}"/>
  <circle cx="{seal_x}" cy="{seal_y}" r="21" fill="none" stroke="{PAPER}" stroke-opacity=".7" stroke-width="1.5"/>
  <g class="ring"><circle cx="{seal_x}" cy="{seal_y}" r="34" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="3 6"/></g>
  <g transform="translate({seal_x},{seal_y}) scale(.85)">{skull("#688aaa")}</g>
  <g transform="translate(0,{seal_y + size * 0.3:.1f})">{"".join(letters)}</g>
</g></g>
<g fill="{BLUE_L}" fill-opacity=".6">{"".join(bars)}</g>
<g fill="{BLUE_L}"><rect x="858" y="40" width="22" height="6" fill-opacity=".7"/><rect x="884" y="40" width="22" height="6" fill-opacity=".45"/>
<rect x="910" y="40" width="22" height="6" fill-opacity=".25"/><rect x="936" y="40" width="22" height="6" fill="{RED}"/></g>
<path d="M858 56H958M858 62H930" stroke="{BLUE_L}" stroke-opacity=".3"/>
<g transform="translate(902,128)">{head}</g>'''
    return svg(W, H, body, NAME.title(), css=css)


def subtitle():
    W, H, size, cw = 1000, 50, 22, 13.6
    T, fd, hold, lt = 5.0 * len(LINES), 0.06, 3.0, 5.0
    els = []
    for li, line in enumerate(LINES):
        els += scramble(line, (W - len(line) * cw) / 2, cw, start=li * lt, stagger=0.035, in_frames=5, fd=fd, hold=hold)
    body = f'<g transform="translate(0,{H / 2 + size * 0.35:.1f})">{"".join(els)}</g>'
    return svg(W, H, body, " | ".join(LINES), css=scramble_css(T, fd, hold, RED, BLUE, MONO, size))


def button(label, value):
    lw = len(label) * 12 * MONO_W + 24
    vw = len(value) * 14 * MONO_W + 28
    W, H = int(lw + vw + 10), 40
    body = f'''<polygon points="0,0 {lw},0 {lw + 10},{H} 0,{H}" fill="{RED}"/>
<text x="12" y="25" font-family="{MONO}" font-size="12" font-weight="700" fill="{PAPER}" letter-spacing="2">{esc(label)}</text>
<polygon points="{lw + 4},0 {W},0 {W},{H} {lw + 14},{H}" fill="{PAPER}"/>
<rect x="{lw + 4}" y="0" width="{W - lw - 4}" height="{H}" fill="{PAPER}" filter="url(#grain)"/>
<rect x="{W - 4}" y="0" width="4" height="{H}" fill="{BLUE}"/>
<text x="{lw + 22}" y="26" font-family="{MONO}" font-size="14" font-weight="700" fill="{DARK}">{esc(value)}</text>'''
    return svg(W, H, body, f"{label}: {value}")


def header(word, num):
    W, H = 1000, 56
    pw = len(word) * 22 * 0.75 + 110
    ticks = "".join(f'<path d="M{x} 30V{34 if x % 100 else 38}"/>' for x in range(int(pw) + 40, 820, 20))
    defs = (f'<pattern id="hz" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="5" height="10" fill="{GOLD}"/></pattern>')
    body = f'''<path d="M4 46 C{pw * .4} 40 {pw * .8} 30 {pw + 40} 14 L{pw + 44} 22 C{pw * .8} 38 {pw * .4} 48 8 54 Z" fill="{RED}"/>
<polygon points="0,6 {pw},6 {pw + 14},20 {pw},40 0,40" fill="{DARK}"/>
<polygon points="0,6 48,6 40,40 0,40" fill="{GOLD}"/>
<text x="21" y="30" text-anchor="middle" font-family="{SERIF}" font-size="17" font-weight="700" fill="{DARK}">{num}</text>
<path d="M{pw - 8} 10L{pw + 6} 20L{pw - 8} 36" fill="none" stroke="{GOLD}" stroke-opacity=".6"/>
<text x="62" y="31" font-family="{SERIF}" font-size="22" fill="{PAPER}" letter-spacing="4">{esc(word)}</text>
<rect x="836" y="26" width="70" height="8" fill="url(#hz)" opacity=".8"/>
<path d="M{pw + 24} 30H826M916 30H1000" stroke="{BLUE}" stroke-opacity=".6"/>
<g stroke="{BLUE}" stroke-opacity=".6">{ticks}</g>
<rect x="920" y="20" width="18" height="5" fill="{BLUE}" fill-opacity=".7"/><rect x="942" y="20" width="18" height="5" fill="{BLUE}" fill-opacity=".4"/>
<rect x="964" y="20" width="18" height="5" fill="{RED}"/>'''
    return svg(W, H, body, word.title(), defs=defs)


def about():
    W, row = 1000, 40
    H = 40 + len(ABOUT) * row + 20
    rows = []
    for i, (k, v) in enumerate(ABOUT):
        y = 40 + i * row
        rows.append(f'<text x="44" y="{y + 20}" font-family="{MONO}" font-size="12" font-weight="700" fill="{BLUE}" letter-spacing="2">{esc(k)}</text>'
                    f'<text x="230" y="{y + 21}" font-family="{SERIF}" font-size="18" fill="{DARK}">{esc(v)}</text>')
        if i < len(ABOUT) - 1:
            rows.append(f'<path d="M44 {y + row - 6}H{W - 44}" stroke="{PAPER3}" stroke-dasharray="2 4"/>')
    body = (paper(4, 8, W - 8, H - 18) + f'<path d="M204 26V{H - 24}" stroke="{BLUE}" stroke-opacity=".35"/>'
            + "".join(rows) + slash_mark(W - 70, H - 34))
    return svg(W, H, body, "About. " + "; ".join(f"{k.title()}: {v}" for k, v in ABOUT))


def skills():
    W, cw, gap = 1000, 316, 22
    cards, heights = [], []
    for n, (title, items) in enumerate(SKILLS):
        ch_svg, ch_h = chips(items, 22, 70, cw - 44)
        heights.append(70 + ch_h + 30)
        cards.append((n, title, ch_svg))
    row_h = [max(heights[i:i + 3]) for i in range(0, len(SKILLS), 3)]
    H = 8 + sum(row_h) + gap * (len(row_h) - 1) + 14
    out, y = [], 8
    for r, rh in enumerate(row_h):
        for n, title, ch_svg in cards[r * 3:r * 3 + 3]:
            x = 4 + (n % 3) * (cw + gap)
            out.append(f'<g transform="translate({x},{y})">{paper(0, 0, cw, rh)}'
                       f'{wax(34, 30, n + 1)}'
                       f'<text x="58" y="37" font-family="{SERIF}" font-size="20" fill="{DARK}">{esc(title)}</text>'
                       f'<path d="M22 54H{cw - 22}" stroke="{PAPER3}" stroke-dasharray="2 4"/>'
                       f'{ch_svg}{slash_mark(cw - 56, rh - 22)}</g>')
        y += rh + gap
    names = "; ".join(f"{t}: {', '.join(i)}" for t, i in SKILLS)
    return svg(W, H, "".join(out), "Skills. " + names)


def project(p, idx):
    W, pad = 1000, 60
    desc = wrap(p["desc"], 104)
    part = wrap(p.get("part", ""), 98) if p.get("part") else []
    y = 102
    body = []
    for i, ln in enumerate(desc):
        body.append(f'<text x="{pad}" y="{y + i * 24}" font-family="{SERIF}" font-size="16" fill="{DARK}">{esc(ln)}</text>')
    y += len(desc) * 24 + 6
    if part:
        ph = 34 + len(part) * 22
        body.append(f'<rect x="{pad}" y="{y}" width="{W - 2 * pad - 8}" height="{ph}" fill="{PAPER2}"/>'
                    f'<rect x="{pad}" y="{y}" width="4" height="{ph}" fill="{RED}"/>'
                    f'<text x="{pad + 20}" y="{y + 22}" font-family="{MONO}" font-size="11" font-weight="700" fill="{BLUE}" letter-spacing="2">MY PART</text>')
        for i, ln in enumerate(part):
            body.append(f'<text x="{pad + 20}" y="{y + 44 + i * 22}" font-family="{SERIF}" font-size="15" fill="{DARK}">{esc(ln)}</text>')
        y += ph + 18
    ch_svg, ch_h = chips(p["tags"], pad, y, W - 2 * pad - 60)
    body.append(ch_svg)
    H = y + ch_h + 34
    if p.get("private"):
        corner = (f'<g transform="rotate(-6 {W - 120} 44)"><rect x="{W - 190}" y="28" width="134" height="32" fill="none" stroke="{RED}" stroke-width="2.5"/>'
                  f'<text x="{W - 123}" y="50" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{RED}" letter-spacing="3">PRIVATE</text></g>')
    elif p.get("url"):
        corner = (f'<rect x="{W - 150}" y="26" width="102" height="28" fill="{DARK}"/>'
                  f'<text x="{W - 99}" y="45" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{PAPER}" letter-spacing="2">REPO ↗</text>')
    else:
        corner = ""
    head = (f'<text x="{pad}" y="{48}" font-family="{SERIF}" font-size="26" fill="{DARK}">{esc(p["title"])}</text>'
            f'<text x="{pad}" y="{70}" font-family="{MONO}" font-size="13" fill="{BLUE}">{esc(p["sub"])}</text>'
            f'<text x="{W - 40}" y="{H - 18}" text-anchor="end" font-family="{TYPE}" font-size="13" font-weight="700" fill="{PAPER3}">No. {idx:02d}</text>')
    label = f'{p["title"]}. {p["sub"]}. {p["desc"]} {("My part: " + p["part"]) if p.get("part") else ""} Stack: {", ".join(p["tags"])}.'
    spine = (f'<polygon points="4,6 26,6 26,{H - 8} 14,{H - 8} 4,{H - 18}" fill="{DARK}"/>'
             f'<polygon points="15,20 20,26 15,32 10,26" fill="{GOLD}"/>'
             f'<polygon points="15,{H - 34} 20,{H - 28} 15,{H - 22} 10,{H - 28}" fill="{GOLD}"/>'
             f'<path d="M15 40V{H - 42}" stroke="{GOLD}" stroke-opacity=".35" stroke-dasharray="2 5"/>')
    return svg(W, H, paper(4, 6, W - 8, H - 14) + spine + head + corner + "".join(body) + slash_mark(W - 150, H - 30), label)


def footer():
    W, H = 1000, 70
    body = f'''<path d="M380 14H620" stroke="{BLUE}" stroke-opacity=".5"/>
<path d="M488 18 C496 14 504 12 512 10 L513 13 C505 15 497 17 489 21 Z" fill="{RED}"/>
<text x="500" y="42" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="17" fill="{BLUE}">“{esc(QUOTE)}”</text>
<text x="500" y="62" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{BLUE}" fill-opacity=".8">{esc(NOTE)}</text>'''
    return svg(W, H, body, f"{QUOTE} {NOTE}")


ROMAN = {"ACTIVITY": "I", "ABOUT": "II", "SKILLS": "III", "PROJECTS": "IV", "EARLIER WORK": "V"}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    jobs = [("banner", banner), ("scramble", subtitle), ("about", about), ("skills", skills), ("footer", footer)]
    jobs += [(f"hdr-{w.lower().replace(' ', '-')}", lambda w=w: header(w, ROMAN[w])) for w in ["ACTIVITY", "ABOUT", "SKILLS", "PROJECTS", "EARLIER WORK"]]
    jobs += [(f, lambda l=l, v=v: button(l, v)) for f, l, v in CONTACT]
    jobs += [(p["file"], lambda p=p, i=i: project(p, i)) for i, p in enumerate(PROJECTS + EARLIER, 1)]
    for name, fn in jobs:
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8", newline="\n")
    print(len(jobs), "panels written to", OUT)
