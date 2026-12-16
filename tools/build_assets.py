"""Regenerate the profile SVGs:  python tools/build_assets.py"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, EDGE, TEXT, MUTED = "#070B1A", "#24345F", "#EEF3FF", "#A7B4D6"
BLUE, CYAN, VIOLET, PURPLE = "#3B82F6", "#22D3EE", "#8B5CF6", "#C084FC"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
W = 840

def t(x, y, s, size=20, fill=TEXT, w=400, anchor="start", font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{w}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

def poly(pts, fill, op=1, stroke="none"):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-linejoin="round"/>'

def box(cx, cy, w, h, color):
    """Isometric block; (cx, cy) is the centre of its top face."""
    a, b = w / 2, w / 4
    top = [(cx, cy - b), (cx + a, cy), (cx, cy + b), (cx - a, cy)]
    left = [(cx - a, cy), (cx, cy + b), (cx, cy + b + h), (cx - a, cy + h)]
    right = [(cx, cy + b), (cx + a, cy), (cx + a, cy + h), (cx, cy + b + h)]
    return (poly(left, color, .55) + poly(left, BG, .25) + poly(right, color, .28)
            + poly(top, color, .9, "#FFFFFF55"))

def db(cx, cy, color):
    s = ""
    for i in (2, 1, 0):
        y = cy + i * 22
        s += (f'<path d="M{cx-38},{y} v16 a38,14 0 0 0 76,0 v-16z" fill="{color}" fill-opacity=".4"/>'
              f'<ellipse cx="{cx}" cy="{y}" rx="38" ry="14" fill="{color}" stroke="#FFFFFF66"/>')
    return s

def link(d, color):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" stroke-opacity=".35"/>'
            f'<path class="flow" d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>')

def floor(y0, h, color):
    s = f'<g stroke="{color}" stroke-opacity=".13">'
    for k in range(-900, 1700, 70):
        s += f'<path d="M{k},{y0} l{2*h},{h} M{k},{y0} l{-2*h},{h}"/>'
    return s + "</g>"

def svg(name, h, title, body):
    (OUT / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<defs>
<radialGradient id="g1"><stop offset="0" stop-color="{BLUE}" stop-opacity=".35"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".48" stop-color="#B9C8EE"/><stop offset=".52" stop-color="#6F86C4"/><stop offset="1" stop-color="#E4ECFF"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{h}" rx="18"/></clipPath>
</defs>
<style>.flow{{stroke-dasharray:6 22;animation:f 2.4s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-56}}}}@media (prefers-reduced-motion:reduce){{.flow{{animation:none}}}}</style>
<g clip-path="url(#c)"><rect width="{W}" height="{h}" fill="{BG}"/>
<ellipse cx="640" cy="{h*.4}" rx="420" ry="{h*.8}" fill="url(#g1)"/><ellipse cx="80" cy="{h}" rx="380" ry="{h*.7}" fill="url(#g2)"/>
{body}</g>
<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="18" fill="none" stroke="{EDGE}"/>
</svg>
''', encoding="utf-8")

# Hero: a layered system, software as the big base and intelligence on top
b = floor(300, 180, BLUE)
for i, c in enumerate((BLUE, CYAN, VIOLET)):
    b += box(650, 300 - i * 90, 280 - i * 62, 26, c)
b += link("M650,236 V180", CYAN) + link("M650,146 V104", PURPLE)
b += box(535, 110, 40, 22, CYAN) + box(775, 180, 46, 30, BLUE) + box(765, 70, 30, 16, PURPLE)
for i in range(7, 0, -1):
    b += t(40 + i * .7, 116 + i, "KUNAL KUMAR", 54, "#1B2A55", 800)
b += t(40, 116, "KUNAL KUMAR", 54, "url(#metal)", 800)
b += t(40, 176, "Software Developer", 38, TEXT, 700)
b += t(40, 214, "AI/ML Engineer", 24, PURPLE, 600)
b += t(40, 282, "Building Reliable Software.", 24, CYAN, 600)
b += t(40, 314, "Engineering Intelligent Systems.", 24, MUTED, 600)
b += t(40, 380, "Backend engineering  /  AI/ML systems", 20, MUTED, font=MONO)
svg("hero.svg", 420, "Kunal Kumar, Software Developer and AI/ML Engineer. Building reliable software, engineering intelligent systems.", b)

# Software architecture
b = t(36, 56, "Software engineering", 34, w=700) + t(36, 88, "The core: APIs, data and delivery", 21, MUTED) + floor(250, 200, BLUE)
b += link("M140,240 L300,240", CYAN) + link("M390,240 C460,240 450,170 560,170", BLUE) + link("M390,255 C470,255 470,330 590,330", CYAN) + link("M345,330 V385", VIOLET)
b += box(100, 215, 100, 50, CYAN) + t(100, 310, "Client", 20, anchor="middle")
b += box(345, 205, 150, 75, BLUE) + t(345, 355, "REST API", 22, w=700, anchor="middle")
b += db(630, 140, CYAN) + t(690, 170, "PostgreSQL", 20) + t(690, 196, "SQLite", 20)
b += box(640, 310, 110, 45, VIOLET) + t(710, 340, "Services", 20)
b += box(345, 405, 90, 20, PURPLE) + t(410, 420, "CI: GitHub Actions", 20) + t(280, 420, "Docker", 20, anchor="end")
b += f'<rect x="36" y="368" width="150" height="76" rx="10" fill="#0E1730" stroke="{EDGE}"/>' + t(50, 398, "$ pytest", 20, CYAN, font=MONO) + t(50, 428, "$ git push", 20, MUTED, font=MONO)
svg("software-engineering.svg", 470, "Isometric backend architecture: client, REST API, PostgreSQL and SQLite, services, Docker and GitHub Actions.", b)

# AI/ML pipeline
b = t(36, 56, "AI/ML specialization", 34, w=700) + t(36, 88, "Models, retrieval and agents inside real systems", 21, MUTED)
cols = [(330, [180, 240, 300]), (420, [150, 210, 270, 330]), (510, [210, 270])]
for (x1, a), (x2, c) in zip(cols, cols[1:]):
    for y1 in a:
        for y2 in c:
            b += f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{VIOLET}" stroke-opacity=".3"/>'
for x, ys in cols:
    for y in ys:
        b += f'<circle cx="{x}" cy="{y}" r="15" fill="{VIOLET}" fill-opacity=".25"/><circle cx="{x}" cy="{y}" r="8" fill="{PURPLE}"/>'
b += link("M170,240 H310", CYAN) + link("M530,240 H640", PURPLE) + link("M420,348 V395", BLUE) + link("M690,280 C690,400 560,420 480,420", VIOLET)
for i in range(3):
    b += box(110, 250 - i * 30, 110, 14, CYAN)
b += t(110, 325, "Data", 22, anchor="middle") + t(420, 122, "Models", 22, anchor="middle")
b += box(690, 215, 90, 45, PURPLE) + box(630, 150, 46, 22, VIOLET) + box(765, 155, 46, 22, BLUE)
b += link("M642,175 L680,200", VIOLET) + link("M755,180 L712,205", BLUE) + t(700, 325, "Agents", 22, anchor="middle")
for r in range(2):
    for c in range(4):
        b += box(360 + c * 36 - r * 36, 415 + c * 10 + r * 18, 34, 12, BLUE)
b += t(310, 448, "Vector index", 21, anchor="end")
svg("ai-ml-architecture.svg", 500, "AI/ML pipeline: data feeds neural models, which connect to AI agents and a vector index.", b)

# Stack
def card(x, y, w, h, title, lines, color):
    s = f'<rect x="{x+6}" y="{y+8}" width="{w}" height="{h}" rx="12" fill="{color}" fill-opacity=".22"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#0E1730" stroke="{color}" stroke-opacity=".7"/>'
    s += t(x + 20, y + 36, title, 22, color, 700)
    return s + "".join(t(x + 20, y + 70 + i * 30, l, 20) for i, l in enumerate(lines))

b = t(36, 56, "Languages", 34, w=700) + card(36, 80, 320, 170, "1. Python", [], CYAN)
b += t(56, 165, "Primary language", 28, TEXT, 700) + t(56, 205, "Backend and ML", 20, MUTED) + box(300, 190, 74, 24, CYAN)
for i, (n, c) in enumerate((("C++", BLUE), ("C", VIOLET), ("Java", PURPLE))):
    x = 384 + i * 144
    b += box(x + 62, 140, 96, 40, c) + t(x + 62, 238, f"{i+2}. {n}", 26, w=700, anchor="middle")
b += t(36, 310, "Software development", 30, w=700)
b += card(36, 332, 248, 150, "Backend", ["Python", "FastAPI", "REST APIs"], BLUE)
b += card(296, 332, 248, 150, "Databases", ["PostgreSQL", "SQLite", "SQL"], CYAN)
b += card(556, 332, 248, 150, "Foundations", ["DSA", "OOP", "Problem solving"], VIOLET)
b += card(36, 500, 768, 90, "Delivery and infrastructure", ["Git, GitHub, Docker, GitHub Actions, CI/CD, AWS EC2"], BLUE)
b += t(36, 650, "AI/ML engineering", 30, w=700)
b += card(36, 672, 378, 150, "Machine learning", ["scikit-learn, XGBoost", "Gradient boosting", "Uplift modeling"], VIOLET)
b += card(426, 672, 378, 150, "Deep learning and vision", ["PyTorch, neural networks", "LSTM with attention", "OpenCV"], PURPLE)
b += card(36, 840, 510, 150, "Generative AI", ["LLM integration, AI agents, LangGraph", "RAG, FAISS, Sentence Transformers", "Ollama, MCP"], CYAN)
b += card(558, 840, 246, 150, "Data", ["NumPy", "Pandas"], BLUE)
svg("technology-stack.svg", 1020, "Languages in order: Python (primary), C++, C, Java. Software development: Python, FastAPI, REST APIs, PostgreSQL, SQLite, SQL, DSA, OOP, Git, Docker, GitHub Actions, AWS EC2. AI/ML: scikit-learn, XGBoost, PyTorch, LSTM, OpenCV, LangGraph, RAG, FAISS, Ollama, MCP, NumPy, Pandas.", b)

# Project banners, each with its own small structure
def project(file, name, l1, l2, tech, color, art):
    b = t(32, 60, name, 36, "url(#metal)", 800) + t(32, 102, l1, 21) + t(32, 130, l2, 21) + t(32, 178, tech, 18, color, font=MONO) + art
    svg(file, 210, f"{name}: {l1} {l2} Built with {tech}", b)

project("project-recoup.svg", "Recoup", "AI revenue recovery decision system", "Shortlisted, Razorpay AI Buildathon", "Python, FastAPI, scikit-learn, SQLite", CYAN,
        "".join(box(645 + i * 55, 140 - h, 46, h, c) for i, (h, c) in enumerate(((34, BLUE), (62, VIOLET), (92, CYAN)))))
project("project-cryptosentinel.svg", "CryptoSentinel", "Crypto risk intelligence platform", "Wallet risk, price forecast, retrieval", "FastAPI, XGBoost, PyTorch, LangGraph, FAISS", BLUE,
        box(705, 125, 140, 20, BLUE) + f'<path d="M705,38 l40,16 v30 q-6,30 -40,44 q-34,-14 -40,-44 v-30z" fill="{CYAN}" fill-opacity=".35" stroke="{CYAN}" stroke-width="2"/>')
project("project-orchestrator.svg", "Self-Evolving Orchestrator", "Local-first multi-agent engineering runtime", "Plan, code, review, refine prompts", "Python, LangGraph, Ollama, MCP, Docker", VIOLET,
        link("M660,70 L750,70 L750,135 L660,135 Z", PURPLE) + "".join(box(x, y, 46, 18, VIOLET) for x, y in ((660, 65), (750, 65), (750, 130), (660, 130))))
project("project-prism.svg", "PRISM", "Persistent, retrieval-indexed memory", "for mobile agents (team project)", "Python, FAISS, Sentence Transformers, Ollama", PURPLE,
        "".join(box(705, 135 - i * 38, 130, 14, c) for i, c in enumerate((BLUE, VIOLET, PURPLE))))
