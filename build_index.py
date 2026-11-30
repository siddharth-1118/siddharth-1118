import json

# Load neural graph data for all 82 repositories
with open('repos_neural_graph.json', encoding='utf-8') as f:
    graph_data = json.load(f)

graph_json_str = json.dumps(graph_data)

# Chapter metadata definition
chapters = [
    {
        "id": 0,
        "title": "Siddharth",
        "sub": "Designer & Creative Technologist · AI/ML Engineer",
        "num": "",
        "t": 0.00,
        "on": 0.40,
        "off": 4.80,
        "fx": "50%",
        "still": "assets/profile.jpg",
        "center": True,
        "desc": "Vooka Sai Siddharth is an AI/ML engineer, full-stack developer, and compiler designer. Crafting autonomous decision models, high-throughput systems, and university-scale utilities at SRM Institute of Science and Technology.",
        "tags": ["AI/ML Engineer", "Compiler Designer", "SRM KTR CS", "Open Source Builder"],
        "github": "https://github.com/siddharth-1118",
        "cam": { "pos": [0, 2.0, 13.5], "target": [0, 1.2, 0] }
    },
    {
        "id": 1,
        "title": "About",
        "sub": "SRM KTR CS · Full-Stack & AI Builder",
        "num": "01",
        "t": 5.50,
        "on": 5.90,
        "off": 10.50,
        "fx": "60%",
        "still": "assets/profile.jpg",
        "center": False,
        "desc": "Undergraduate student in Computer Science & Engineering at SRM Institute of Science and Technology. Focused on autonomous PyTorch decision models, recursive descent compilers, and production web utilities serving 1,200+ daily peers.",
        "tags": ["Algorithms", "Deep Learning", "Systems Architecture", "Full-Stack"],
        "github": "https://github.com/siddharth-1118",
        "cam": { "pos": [-21, 3.2, 9], "target": [-21, 2.0, 0] }
    },
    {
        "id": 2,
        "title": "VSS Agent",
        "sub": "Autonomous 1-Pass Decision Engine in PyTorch",
        "num": "02",
        "t": 11.20,
        "on": 11.60,
        "off": 17.20,
        "fx": "40%",
        "still": "assets/vss-agent-arch.svg",
        "center": False,
        "desc": "Flagship System-One decision intelligence framework engineered from scratch in PyTorch. Implements a single-pass parallel decision engine for autonomous goal resolution with sub-15ms edge inference, eliminating multi-turn deliberation latency.",
        "tags": ["PyTorch", "Python", "Autonomous Agents", "Decision Systems"],
        "github": "https://github.com/siddharth-1118/vss-self-deciding-agent",
        "cam": { "pos": [22, 5.0, -4.5], "target": [22, 3.0, -6] }
    },
    {
        "id": 3,
        "title": "Creatorlang",
        "sub": "Custom Compiler Pipeline & AST Evaluator",
        "num": "03",
        "t": 18.00,
        "on": 18.40,
        "off": 24.20,
        "fx": "45%",
        "still": "assets/creatorlang.svg",
        "center": False,
        "desc": "Custom programming language architecture designed and implemented from the lexer up. Features an intuitive Abstract Syntax Tree, recursive descent parser, and custom stack-based bytecode evaluation engine with fine-grained error reporting.",
        "tags": ["Compilers", "AST", "Language Design", "Bytecode VM"],
        "github": "https://github.com/siddharth-1118/creatorlang",
        "cam": { "pos": [24, -1.0, 0.5], "target": [25, -2.0, -2] }
    },
    {
        "id": 4,
        "title": "Campus ERP",
        "sub": "Academia Nexus & Classivo · 1,200+ Students",
        "num": "04",
        "t": 25.00,
        "on": 25.40,
        "off": 31.20,
        "fx": "55%",
        "still": "assets/academia-nexus.svg",
        "center": False,
        "desc": "Enterprise academic intelligence portal and automated timetable resolver for SRM Institute of Science & Technology. Delivers real-time attendance margin calculations, clash resolution, and automated GPA predictive planning for 1,200+ active university students.",
        "tags": ["TypeScript", "React", "Node.js", "Academic Automation"],
        "github": "https://github.com/siddharth-1118/academia-nexus",
        "cam": { "pos": [25, 4.5, 3.5], "target": [25, 3.0, 2] }
    },
    {
        "id": 5,
        "title": "Vision Suite",
        "sub": "21-Point Skeletal Hand Landmark Tracking",
        "num": "05",
        "t": 32.00,
        "on": 32.40,
        "off": 38.20,
        "fx": "45%",
        "still": "assets/vision-suite.svg",
        "center": False,
        "desc": "Real-time contactless human-computer interaction system powered by OpenCV and MediaPipe. Tracks 21 3D hand landmarks at 60 FPS for spatial air-drawing, virtual cursor steering, and biometric gesture triggers with zero GPU lag.",
        "tags": ["Computer Vision", "MediaPipe", "OpenCV", "Python"],
        "github": "https://github.com/siddharth-1118/hand-gesture",
        "cam": { "pos": [17, 5.5, -6.5], "target": [18, 5.0, -8] }
    },
    {
        "id": 6,
        "title": "83 Repos",
        "sub": "Synaptic Neural Constellation of Code",
        "num": "06",
        "t": 39.00,
        "on": 39.40,
        "off": 43.20,
        "fx": "50%",
        "still": "assets/signal-os.svg",
        "center": False,
        "desc": "An expansive open-source ecosystem spanning 83 interconnected repositories across AI/ML models, campus portals, computer vision suites, compiler DSLs, chat systems, and full-stack web platforms. Fully linked via synaptic take-lines to the central architect.",
        "tags": ["83 Repositories", "Neural Graph", "Open Source", "Ecosystem"],
        "github": "https://github.com/siddharth-1118",
        "cam": { "pos": [0, 8.5, 26], "target": [0, 1.5, 0] }
    },
    {
        "id": 7,
        "title": "Contact",
        "sub": "Initiate Encrypted Transmission",
        "num": "07",
        "t": 44.00,
        "on": 44.30,
        "off": 47.80,
        "fx": "50%",
        "still": "assets/profile.jpg",
        "center": True,
        "desc": "Open for collaborations on autonomous AI systems, compiler engineering, and high-impact digital products. Send a direct telemetry dispatch or reach out via email.",
        "tags": ["Available for Impact", "Full-Stack & AI", "Chennai, India"],
        "github": "https://github.com/siddharth-1118",
        "cam": { "pos": [0, -20.5, 17], "target": [0, -22, 10] }
    }
]

chapters_json_str = json.dumps(chapters)

html_template = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>VOOKA SAI SIDDHARTH — Designer &amp; Creative Technologist · AI/ML Engineer</title>
<meta name="description" content="Sai Siddharth designs and builds autonomous AI systems, custom compilers, and university-scale digital worlds. The film is the website.">
<meta name="theme-color" content="#03050a">
<meta property="og:type" content="website">
<meta property="og:url" content="https://siddharth-1118.github.io/siddharth-1118/">
<meta property="og:title" content="VOOKA SAI SIDDHARTH — 3D Cinematic Portfolio">
<meta property="og:description" content="Cinematic website, autonomous AI agent architecture, and 83+ open-source neural repositories.">
<meta property="og:image" content="assets/profile.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="VOOKA SAI SIDDHARTH — Designer &amp; Creative Technologist">
<meta name="twitter:description" content="Autonomous AI systems, compiler engineering, and 83 connected repositories.">
<meta name="twitter:image" content="assets/profile.jpg">

<!-- Google Fonts: Tektur, JetBrains Mono, Saira -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,300..700;1,300..700&family=Saira:ital,wght@0,300..800;1,300..800&family=Tektur:wght@400..900&display=swap" rel="stylesheet">

<!-- Font Awesome Icons -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

<!-- Three.js, Controls & TWEEN for Live 3D Cinematic Background -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/tween.js/18.6.4/tween.umd.js"></script>

<style>
:root {{
  --text: #eef3fa;
  --soft: #cbd5e2;
  --mute: #8b98ad;
  --line: rgba(65, 216, 255, .18);
  --line-strong: rgba(65, 216, 255, .45);
  --cyan: #41d8ff;
  --blue: #2f7bff;
  --violet: #8b5cf6;
  --violet-strong: #7c3aed;
  --display: 'Tektur', 'Saira', sans-serif;
  --body: 'Saira', system-ui, sans-serif;
  --mono: 'JetBrains Mono', ui-monospace, monospace;
  --pad: clamp(20px, 4.4vw, 72px);
  --header: 68px;
  --ease: cubic-bezier(.2, .7, .1, 1);
}}

html {{ font-size: clamp(12.5px, .9vw + 2px, 15px); }}
* {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; -webkit-user-select: none; }}
html, body {{ height: 100%; overflow: hidden; background: #03050a; color: var(--text); overscroll-behavior: none; }}
body {{ font-family: var(--body); -webkit-font-smoothing: antialiased; }}
a {{ color: inherit; text-decoration: none; }}
button {{ font: inherit; color: inherit; background: none; border: 0; cursor: pointer; }}
.label {{ font-family: var(--mono); font-size: .72rem; letter-spacing: .2em; text-transform: uppercase; color: var(--cyan); }}

/* ---------- the film / live 3d canvas ---------- */
#canvas3d {{
  position: fixed; inset: 0; width: 100vw; height: 100vh; height: 100dvh; display: block; z-index: 1; background: #03050a; cursor: grab;
}}
#canvas3d:active {{ cursor: grabbing; }}

.film {{
  position: fixed; inset: 0; width: 100vw; height: 100vh; height: 100dvh; object-fit: cover; object-position: var(--fx, 50%) 50%;
  background: #03050a; z-index: 2; transition: object-position 1.2s var(--ease); display: none;
}}
.film.active {{ display: block; }}

.shade {{
  position: fixed; inset: 0; pointer-events: none; z-index: 3;
  background:
    linear-gradient(180deg, rgba(3, 5, 10, .75) 0%, rgba(3, 5, 10, 0) 18%),
    linear-gradient(0deg, rgba(3, 5, 10, .75) 0%, rgba(3, 5, 10, 0) 28%);
}}

.grain {{
  position: fixed; inset: -50%; pointer-events: none; z-index: 4; opacity: .045;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  animation: grain .9s steps(4) infinite;
}}
@keyframes grain {{ 25% {{ transform: translate(-3%, 2%); }} 50% {{ transform: translate(2%, -3%); }} 75% {{ transform: translate(-2%, -1%); }} }}

/* ---------- header ---------- */
.header {{
  position: fixed; inset: 0 0 auto 0; z-index: 25; height: var(--header);
  display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 0 var(--pad);
}}
.brand {{
  display: flex; align-items: center; gap: 12px; font-family: var(--display);
  font-weight: 800; letter-spacing: .16em; font-size: 1.15rem; width: max-content;
}}
.brand .mark {{
  width: 32px; height: 32px; border-radius: 50%; border: 1.5px solid var(--cyan);
  display: grid; place-items: center; box-shadow: 0 0 14px rgba(65, 216, 255, .45) inset, 0 0 12px rgba(65, 216, 255, .35);
}}
.brand .mark i {{
  width: 10px; height: 10px; border-radius: 50%; background: var(--cyan);
  box-shadow: 0 0 10px var(--cyan); animation: pulse 2.4s ease-in-out infinite;
}}
@keyframes pulse {{ 50% {{ transform: scale(.55); opacity: .6; }} }}

.nav {{
  display: flex; gap: 1.6rem; font-family: var(--mono); font-size: .75rem; letter-spacing: .18em; text-transform: uppercase;
}}
.nav button {{
  color: #c4d1e2; position: relative; padding: 6px 0; text-transform: uppercase; letter-spacing: inherit;
  text-shadow: 0 1px 8px rgba(0, 0, 0, .8); transition: color .25s;
}}
.nav button::after {{
  content: ''; position: absolute; left: 0; right: 100%; bottom: 0; height: 1px;
  background: var(--cyan); box-shadow: 0 0 8px var(--cyan); transition: right .35s var(--ease);
}}
.nav button:hover, .nav button.on {{ color: #fff; }}
.nav button.on::after, .nav button:hover::after {{ right: 0; }}

.head-right {{ display: flex; justify-content: flex-end; align-items: center; gap: 14px; }}
.tc {{
  font-family: var(--mono); font-size: .74rem; letter-spacing: .14em; color: var(--soft);
  font-variant-numeric: tabular-nums; text-shadow: 0 1px 8px rgba(0, 0, 0, .8);
}}
.tc b {{ color: #fff; font-weight: 500; }}

.menu-pill {{
  height: 48px; padding: 0 20px; border-radius: 999px; border: 1px solid var(--line-strong);
  background: rgba(6, 10, 18, .6); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  display: flex; align-items: center; gap: 10px; font-family: var(--mono); font-size: .76rem;
  letter-spacing: .22em; text-transform: uppercase; transition: background .25s, color .25s, border-color .25s;
}}
.menu-pill:hover, .menu-pill:focus-visible {{ background: var(--cyan); color: #05070c; border-color: var(--cyan); outline: none; }}
.menu-pill .bars {{ width: 18px; display: grid; gap: 3.5px; }}
.menu-pill .bars i {{ height: 2px; background: currentColor; border-radius: 2px; }}

.progress {{
  position: absolute; left: 0; bottom: 0; height: 2px; width: 100%; transform-origin: left;
  transform: scaleX(0); background: linear-gradient(90deg, var(--violet-strong), var(--cyan)); box-shadow: 0 0 10px var(--cyan);
}}

/* ---------- names: kinetic staggered typography ---------- */
.names {{ position: fixed; inset: 0; z-index: 12; pointer-events: none; }}
.name {{
  position: absolute; left: var(--pad); bottom: calc(82px + env(safe-area-inset-bottom));
  display: grid; justify-items: start; gap: 8px; max-width: 85vw;
}}
.name.center {{
  left: 0; right: 0; bottom: auto; top: 50%; transform: translateY(-50%);
  justify-items: center; text-align: center; max-width: 100vw;
}}
.word {{
  font-family: var(--display); font-weight: 800; text-transform: uppercase; line-height: .92;
  letter-spacing: .04em; font-size: clamp(3.2rem, 8.5vw, 9.2rem); text-shadow: 0 4px 40px rgba(0, 0, 0, .7);
}}
.name.center .word {{ letter-spacing: .12em; padding-left: .12em; }}
#n0 .word {{ font-size: clamp(3.4rem, 10.5vw, 11rem); }}

.word .ch {{
  display: inline-block; opacity: 0; filter: blur(14px); transform: translateY(.18em) scale(1.08);
  transition: opacity .55s var(--ease), filter .55s var(--ease), transform .7s var(--ease);
  transition-delay: calc(var(--i) * 40ms);
}}
.num, .sub {{
  font-family: var(--mono); font-size: .8rem; letter-spacing: .24em; text-transform: uppercase;
  color: var(--cyan); text-shadow: 0 1px 10px rgba(0, 0, 0, .9); opacity: 0;
  transform: translateY(10px); transition: opacity .6s var(--ease), transform .6s var(--ease);
}}
.sub {{ color: #e3ecf7; transition-delay: .3s; font-size: .85rem; }}

.action-row {{
  display: flex; align-items: center; gap: 14px; opacity: 0; transform: translateY(12px);
  transition: opacity .6s var(--ease), transform .6s var(--ease); transition-delay: .4s;
  pointer-events: auto; margin-top: 6px;
}}
.name.on .action-row {{ opacity: 1; transform: none; }}
.name.off .action-row {{ opacity: 0; transition-duration: .3s; }}

.inspect-pill {{
  font-family: var(--mono); font-size: .74rem; letter-spacing: .18em; text-transform: uppercase;
  padding: 8px 18px; border-radius: 999px; border: 1px solid var(--line-strong);
  background: rgba(6, 10, 18, .6); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
  color: var(--cyan); transition: all .25s; display: inline-flex; align-items: center; gap: 8px;
}}
.inspect-pill:hover {{ background: var(--cyan); color: #03050a; border-color: var(--cyan); box-shadow: 0 0 16px rgba(65, 216, 255, .4); }}

.mail {{
  pointer-events: auto; color: var(--cyan); font-size: 1rem; letter-spacing: .12em; text-transform: none;
  background: rgba(6, 10, 18, .65); border: 1px solid var(--line-strong); border-radius: 999px;
  padding: 9px 20px; backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); transition: all .25s;
}}
.mail:hover {{ background: var(--cyan); color: #05070c; border-color: var(--cyan); }}

.name.on .ch {{ opacity: 1; filter: blur(0); transform: none; }}
.name.on .num, .name.on .sub {{ opacity: 1; transform: none; }}
.name.off .ch {{ opacity: 0; filter: blur(10px); transform: translateY(-.08em); transition-delay: calc(var(--i) * 18ms); transition-duration: .45s; }}
.name.off .num, .name.off .sub {{ opacity: 0; transition-delay: 0s; transition-duration: .35s; }}

/* Legibility background halo for centered titles */
.name.center::before {{
  content: ''; position: absolute; inset: -24% -16%; z-index: -1;
  background: radial-gradient(ellipse at center, rgba(3, 5, 10, .7) 0%, rgba(3, 5, 10, .35) 45%, rgba(3, 5, 10, 0) 75%);
  opacity: 0; transition: opacity .6s var(--ease); pointer-events: none;
}}
.name.center.on::before {{ opacity: 1; }}

/* ---------- bottom: chapter ticks + transport controls ---------- */
.bottom {{
  position: fixed; left: var(--pad); right: var(--pad); bottom: calc(24px + env(safe-area-inset-bottom));
  z-index: 25; display: flex; align-items: center; gap: 16px;
}}
.chapters {{ flex: 1; display: flex; gap: 4px; height: 3.5px; cursor: pointer; }}
.chapters span {{
  position: relative; height: 100%; background: rgba(255, 255, 255, .18); border-radius: 2px; overflow: hidden;
  transition: background .2s;
}}
.chapters span:hover {{ background: rgba(255, 255, 255, .35); }}
.chapters span i {{
  position: absolute; inset: 0; transform-origin: left; transform: scaleX(0);
  background: var(--cyan); box-shadow: 0 0 8px var(--cyan);
}}

.transport-btn {{
  width: 42px; height: 42px; border-radius: 50%; border: 1px solid var(--line-strong);
  background: rgba(6, 10, 18, .5); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
  display: flex; align-items: center; justify-content: center; transition: background .25s, border-color .25s;
}}
.transport-btn:hover {{ background: rgba(65, 216, 255, .25); border-color: var(--cyan); }}

.pause i {{ width: 3px; height: 12px; background: #fff; border-radius: 1px; margin: 0 1.5px; }}
.pause.paused i:first-child {{
  width: 0; height: 0; background: none; border-left: 11px solid #fff;
  border-top: 7px solid transparent; border-bottom: 7px solid transparent; margin-left: 3px;
}}
.pause.paused i:last-child {{ display: none; }}

/* ---------- full-screen menu overlay ---------- */
.menu {{
  position: fixed; inset: 0; z-index: 50; display: grid; grid-template-columns: 1.1fr 1fr;
  background: rgba(3, 5, 10, .975); backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
  opacity: 0; visibility: hidden; transition: opacity .45s var(--ease), visibility 0s .45s;
}}
.menu.open {{ opacity: 1; visibility: visible; transition: opacity .45s var(--ease); }}
.menu-head {{
  position: absolute; inset: 0 0 auto 0; height: var(--header); display: flex;
  align-items: center; justify-content: space-between; padding: 0 var(--pad); z-index: 2;
}}
.menu .links {{
  padding: calc(var(--header) + 40px) var(--pad) 40px; display: flex;
  flex-direction: column; justify-content: space-between; gap: 24px; overflow-y: auto;
}}
.menu ol {{ list-style: none; display: grid; gap: 4px; }}
.menu li {{ opacity: 0; transform: translateY(20px); transition: opacity .5s var(--ease), transform .5s var(--ease); }}
.menu.open li {{ opacity: 1; transform: none; }}
.menu.open li:nth-child(2) {{ transition-delay: .03s; }}
.menu.open li:nth-child(3) {{ transition-delay: .06s; }}
.menu.open li:nth-child(4) {{ transition-delay: .09s; }}
.menu.open li:nth-child(5) {{ transition-delay: .12s; }}
.menu.open li:nth-child(6) {{ transition-delay: .15s; }}
.menu.open li:nth-child(7) {{ transition-delay: .18s; }}
.menu.open li:nth-child(8) {{ transition-delay: .21s; }}

.menu li button {{
  display: flex; align-items: baseline; gap: 20px; font-family: var(--display);
  font-weight: 800; text-transform: uppercase; font-size: clamp(2.2rem, 4.4vw, 4.4rem);
  line-height: 1.05; color: #5d6a7e; transition: color .25s, transform .35s var(--ease);
}}
.menu li button span {{ font-family: var(--mono); font-size: .8rem; font-weight: 400; color: var(--mute); letter-spacing: .2em; }}
.menu li button.on, .menu li button:hover, .menu li button:focus-visible {{ color: #fff; outline: none; }}
.menu li button:hover {{ transform: translateX(10px); }}
.menu li button.on span, .menu li button:hover span {{ color: var(--cyan); }}

.menu-mail {{ display: block; font-family: var(--display); font-size: 1.35rem; letter-spacing: .06em; margin-top: 6px; }}
.menu-mail:hover {{ color: var(--cyan); }}

.menu .preview {{
  position: relative; margin: calc(var(--header) + 24px) var(--pad) 36px 0;
  border-radius: 8px; overflow: hidden; border: 1px solid var(--line); background: #060913;
}}
.menu .preview img {{
  position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; padding: 20px;
  opacity: 0; transform: scale(1.05); transition: opacity .45s var(--ease), transform 1.2s var(--ease);
}}
.menu .preview img.on {{ opacity: 1; transform: none; }}

.close-pill {{
  height: 48px; padding: 0 20px; border-radius: 999px; border: 1px solid var(--cyan);
  background: var(--cyan); color: #05070c; display: flex; align-items: center; gap: 10px;
  font-family: var(--mono); font-size: .78rem; letter-spacing: .22em; text-transform: uppercase;
}}
.close-pill .x {{ position: relative; width: 14px; height: 14px; }}
.close-pill .x::before, .close-pill .x::after {{
  content: ''; position: absolute; left: 0; right: 0; top: 6px; height: 2px;
  background: currentColor; transform: rotate(45deg);
}}
.close-pill .x::after {{ transform: rotate(-45deg); }}

/* ---------- holographic telemetry drawer (right side) ---------- */
.drawer {{
  position: fixed; top: 0; right: 0; bottom: 0; width: min(480px, 94vw); z-index: 60;
  background: rgba(3, 5, 10, .96); backdrop-filter: blur(24px); -webkit-backdrop-filter: blur(24px);
  border-left: 1px solid var(--line); padding: 32px 28px; display: flex; flex-direction: column;
  justify-content: space-between; transform: translateX(100%); transition: transform .5s var(--ease);
  box-shadow: -10px 0 40px rgba(0, 0, 0, .8); overflow-y: auto;
}}
.drawer.open {{ transform: translateX(0); }}
.drawer-head {{ display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--line); padding-bottom: 16px; margin-bottom: 24px; }}
.drawer-media {{ width: 100%; aspect-ratio: 16/9; border-radius: 8px; border: 1px solid var(--line); background: #060913; overflow: hidden; margin-bottom: 20px; display: grid; place-items: center; padding: 12px; }}
.drawer-media img {{ width: 100%; height: 100%; object-fit: contain; }}
.drawer-title {{ font-family: var(--display); font-weight: 800; font-size: 1.8rem; text-transform: uppercase; line-height: 1.1; margin-bottom: 8px; }}
.drawer-desc {{ font-size: .9rem; line-height: 1.6; color: var(--soft); margin-bottom: 20px; }}
.drawer-badges {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }}
.drawer-badge {{ font-family: var(--mono); font-size: .72rem; padding: 4px 10px; border-radius: 6px; background: rgba(65, 216, 255, .1); border: 1px solid var(--line); color: var(--cyan); }}
.drawer-actions {{ display: grid; gap: 10px; border-top: 1px solid var(--line); padding-top: 20px; }}
.btn-primary {{
  display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; padding: 14px;
  border-radius: 10px; background: linear-gradient(90deg, var(--violet-strong), var(--cyan));
  color: #fff; font-family: var(--mono); font-size: .76rem; letter-spacing: .16em; text-transform: uppercase; font-weight: 700;
  box-shadow: 0 0 20px rgba(65, 216, 255, .3); transition: opacity .25s;
}}
.btn-primary:hover {{ opacity: .9; }}
.btn-secondary {{
  display: flex; align-items: center; justify-content: center; gap: 10px; width: 100%; padding: 12px;
  border-radius: 10px; background: rgba(255, 255, 255, .05); border: 1px solid var(--line);
  color: var(--soft); font-family: var(--mono); font-size: .74rem; letter-spacing: .12em; text-transform: uppercase;
  transition: all .25s;
}}
.btn-secondary:hover {{ color: #fff; border-color: var(--cyan); background: rgba(65, 216, 255, .1); }}

/* Search Overlay */
.search-box {{
  position: fixed; top: 18px; right: 280px; z-index: 30; width: 220px;
}}
.search-input {{
  width: 100%; height: 38px; border-radius: 999px; border: 1px solid var(--line);
  background: rgba(6, 10, 18, .7); backdrop-filter: blur(8px); padding: 0 16px 0 34px;
  color: #fff; font-family: var(--mono); font-size: .75rem; outline: none; transition: all .25s;
}}
.search-input:focus {{ border-color: var(--cyan); width: 260px; box-shadow: 0 0 14px rgba(65, 216, 255, .3); }}
.search-icon {{ position: absolute; left: 12px; top: 50%; transform: translateY(-50%); font-size: .75rem; color: var(--mute); pointer-events: none; }}
.search-dropdown {{
  position: absolute; top: 44px; right: 0; width: 280px; max-height: 280px; overflow-y: auto;
  border-radius: 10px; background: rgba(3, 5, 10, .96); border: 1px solid var(--line); padding: 6px;
  display: none; box-shadow: 0 12px 32px rgba(0,0,0,.8);
}}
.search-dropdown.open {{ display: block; }}
.search-item {{ padding: 8px 12px; border-radius: 6px; font-family: var(--mono); font-size: .74rem; cursor: pointer; display: flex; justify-content: space-between; }}
.search-item:hover {{ background: rgba(65, 216, 255, .15); color: #fff; }}

/* ---------- loader: holds until 3d scene / film can play ---------- */
.loader {{
  position: fixed; inset: 0; z-index: 100; background: #03050a; display: grid;
  place-content: center; justify-items: center; gap: 18px; transition: opacity .8s var(--ease);
}}
.loader .boot {{
  font-family: var(--display); font-weight: 800; letter-spacing: .42em; padding-left: .42em;
  font-size: clamp(1.8rem, 3.4vw, 2.8rem); min-height: 1.2em; text-shadow: 0 0 24px rgba(65, 216, 255, .7);
}}
.loader .boot::after {{ content: '_'; color: var(--cyan); animation: blink .7s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
.loader .bootbar {{ width: min(300px, 64vw); height: 2px; background: rgba(255, 255, 255, .14); position: relative; overflow: hidden; }}
.loader .bootbar i {{
  position: absolute; inset: 0; transform-origin: left; transform: scaleX(0);
  background: var(--cyan); box-shadow: 0 0 12px var(--cyan); transition: transform .3s;
}}
.loader.out {{ opacity: 0; pointer-events: none; }}

/* Toast Notification */
.toast {{
  position: fixed; top: 80px; left: 50%; transform: translateX(-50%) translateY(-10px); z-index: 70;
  padding: 8px 18px; border-radius: 999px; background: rgba(6, 10, 18, .9); border: 1px solid var(--cyan);
  font-family: var(--mono); font-size: .75rem; color: #fff; opacity: 0; pointer-events: none;
  transition: all .3s var(--ease); box-shadow: 0 0 20px rgba(65, 216, 255, .3);
}}
.toast.show {{ opacity: 1; transform: translateX(-50%) translateY(0); }}

/* ---------- phones ---------- */
@media (max-width: 860px) {{
  :root {{ --header: 64px; }}
  .header {{ grid-template-columns: 1fr auto; }}
  .nav, .tc, .search-box {{ display: none; }}
  .menu-pill {{ height: 44px; padding: 0 16px; font-size: .72rem; }}
  .brand {{ font-size: 1rem; letter-spacing: .12em; }}
  .brand .mark {{ width: 28px; height: 28px; }}
  .word {{ font-size: clamp(2.6rem, 13vw, 4.4rem); }}
  #n0 .word {{ font-size: clamp(2.4rem, 12vw, 4.2rem); }}
  .name.center .word {{ letter-spacing: .08em; padding-left: .08em; }}
  .sub {{ font-size: .72rem; letter-spacing: .16em; }}
  .mail {{ font-size: .88rem; letter-spacing: .08em; }}
  .menu {{ grid-template-columns: 1fr; }}
  .menu .preview {{ display: none; }}
  .menu .links {{ padding-top: calc(var(--header) + 20px); }}
  .menu li button {{ font-size: 2.3rem; gap: 14px; }}
}}
@media (prefers-reduced-motion: reduce) {{
  .grain, .brand .mark i {{ animation: none; }}
  .word .ch {{ filter: none; transition-duration: .2s; }}
}}
</style>
</head>
<body>

<!-- Live 3D Cinematic Canvas (Primary Engine) -->
<canvas id="canvas3d"></canvas>

<!-- Video Element (Fallback or when MP4 is supplied) -->
<video class="film" id="film" muted playsinline loop preload="auto" poster="assets/profile.jpg"
       data-d="assets/v/film-1080.mp4" data-m="assets/v/film-720.mp4"></video>

<div class="shade" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>

<!-- Top HUD Header -->
<header class="header" id="header">
  <button class="brand" data-ch="0" aria-label="Siddharth, return to start">
    <span class="mark"><i></i></span>SIDDHARTH
  </button>
  
  <nav class="nav" aria-label="Chapters">
    <button data-ch="1">About</button>
    <button data-ch="2">VSS Agent</button>
    <button data-ch="3">Creatorlang</button>
    <button data-ch="4">Campus</button>
    <button data-ch="5">Vision</button>
    <button data-ch="6">83 Repos</button>
    <button data-ch="7">Contact</button>
  </nav>
  
  <!-- Right Controls -->
  <div class="head-right">
    <div class="search-box">
      <i class="fa-solid fa-magnifying-glass search-icon"></i>
      <input type="text" id="repoSearch" class="search-input" placeholder="Search 83 repos...">
      <div id="searchDropdown" class="search-dropdown"></div>
    </div>
    <span class="tc"><b id="tcNow">00:00</b> / 00:48</span>
    <button class="menu-pill" id="menuBtn" aria-expanded="false" aria-controls="menu">
      <span class="bars"><i></i><i></i><i></i></span>Menu
    </button>
  </div>
  
  <i class="progress" id="progress"></i>
</header>

<!-- Chapter Names: Staggered typography appearing on timecode -->
<div class="names" aria-live="polite">
  <!-- 00: Hero -->
  <div class="name center" id="n0">
    <h1 class="word">Siddharth</h1>
    <span class="sub">Designer &amp; Creative Technologist · AI/ML Engineer</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(0)">
        <i class="fa-solid fa-circle-nodes"></i><span>Digital Identity</span>
      </button>
      <button class="inspect-pill" onclick="go(2)">
        <i class="fa-solid fa-bolt"></i><span>Flagship AI</span>
      </button>
    </div>
  </div>

  <!-- 01: About -->
  <div class="name" id="n1">
    <span class="num">01</span>
    <h2 class="word">About</h2>
    <span class="sub">SRM KTR CS · Full-Stack &amp; AI Builder</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(1)"><i class="fa-solid fa-user-astronaut"></i><span>View Bio</span></button>
    </div>
  </div>

  <!-- 02: VSS Agent -->
  <div class="name" id="n2">
    <span class="num">02</span>
    <h2 class="word">VSS Agent</h2>
    <span class="sub">Autonomous 1-Pass Decision Engine in PyTorch</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(2)"><i class="fa-solid fa-microchip"></i><span>Inspect Architecture</span></button>
      <a href="https://github.com/siddharth-1118/vss-self-deciding-agent" target="_blank" rel="noopener" class="inspect-pill"><i class="fa-brands fa-github"></i><span>GitHub</span></a>
    </div>
  </div>

  <!-- 03: Creatorlang -->
  <div class="name" id="n3">
    <span class="num">03</span>
    <h2 class="word">Creatorlang</h2>
    <span class="sub">Custom Compiler Pipeline &amp; AST Evaluator</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(3)"><i class="fa-solid fa-code"></i><span>Compiler Specs</span></button>
      <a href="https://github.com/siddharth-1118/creatorlang" target="_blank" rel="noopener" class="inspect-pill"><i class="fa-brands fa-github"></i><span>GitHub</span></a>
    </div>
  </div>

  <!-- 04: Campus ERP -->
  <div class="name" id="n4">
    <span class="num">04</span>
    <h2 class="word">Campus ERP</h2>
    <span class="sub">Academia Nexus &amp; Classivo · 1,200+ Students</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(4)"><i class="fa-solid fa-graduation-cap"></i><span>Platform Telemetry</span></button>
      <a href="https://github.com/siddharth-1118/academia-nexus" target="_blank" rel="noopener" class="inspect-pill"><i class="fa-brands fa-github"></i><span>GitHub</span></a>
    </div>
  </div>

  <!-- 05: Vision Suite -->
  <div class="name" id="n5">
    <span class="num">05</span>
    <h2 class="word">Vision Suite</h2>
    <span class="sub">21-Point Skeletal Hand Landmark Tracking</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(5)"><i class="fa-solid fa-hand"></i><span>Vision Pipeline</span></button>
      <a href="https://github.com/siddharth-1118/hand-gesture" target="_blank" rel="noopener" class="inspect-pill"><i class="fa-brands fa-github"></i><span>GitHub</span></a>
    </div>
  </div>

  <!-- 06: 83 Repos -->
  <div class="name" id="n6">
    <span class="num">06</span>
    <h2 class="word">83 Repos</h2>
    <span class="sub">Synaptic Neural Constellation of Code</span>
    <div class="action-row">
      <button class="inspect-pill" onclick="openDrawer(6)"><i class="fa-solid fa-network-wired"></i><span>Explore Constellation</span></button>
      <a href="https://github.com/siddharth-1118" target="_blank" rel="noopener" class="inspect-pill"><i class="fa-brands fa-github"></i><span>GitHub Matrix</span></a>
    </div>
  </div>

  <!-- 07: Contact -->
  <div class="name center" id="n7">
    <span class="num">07</span>
    <h2 class="word">Contact</h2>
    <span class="sub">hello@siddharth.studio · Initiate Transmission</span>
    <div class="action-row">
      <a class="mail" href="mailto:siddharthvooka@gmail.com"><i class="fa-regular fa-envelope" style="margin-right:8px;"></i>siddharthvooka@gmail.com</a>
      <button class="inspect-pill" onclick="copyEmail()"><i class="fa-regular fa-copy"></i><span>Copy Email</span></button>
    </div>
  </div>
</div>

<!-- Bottom Transport & Chapter Ticks -->
<div class="bottom">
  <div class="chapters" id="chapters" aria-label="Chapter timeline scrubber"></div>
  <button class="transport-btn pause" id="pauseBtn" aria-label="Pause the cinematic reel"><i></i><i></i></button>
  <button class="transport-btn" id="audioBtn" aria-label="Toggle Sound FX"><i class="fa-solid fa-volume-high" id="audioIcon" style="font-size:12px; color:#fff;"></i></button>
</div>

<!-- Full-Screen Cinematic Menu -->
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Cinematic Navigation Menu">
  <div class="menu-head">
    <span class="brand"><span class="mark"><i></i></span>SIDDHARTH</span>
    <button class="close-pill" id="closeBtn"><span class="x"></span>Close</button>
  </div>
  
  <div class="links">
    <ol>
      <li><button data-ch="1" data-pv="0"><span>01</span>About</button></li>
      <li><button data-ch="2" data-pv="1"><span>02</span>VSS Agent</button></li>
      <li><button data-ch="3" data-pv="2"><span>03</span>Creatorlang</button></li>
      <li><button data-ch="4" data-pv="3"><span>04</span>Campus ERP</button></li>
      <li><button data-ch="5" data-pv="4"><span>05</span>Vision Suite</button></li>
      <li><button data-ch="6" data-pv="5"><span>06</span>83 Repos</button></li>
      <li><button data-ch="7" data-pv="6"><span>07</span>Contact</button></li>
    </ol>
    <div>
      <span class="label">Initiate Transmission</span>
      <a class="menu-mail" href="mailto:siddharthvooka@gmail.com">siddharthvooka@gmail.com</a>
    </div>
  </div>
  
  <div class="preview" id="preview">
    <img src="assets/profile.jpg" alt="About Siddharth" class="on">
    <img src="assets/vss-agent-arch.svg" alt="VSS Agent Architecture" loading="lazy">
    <img src="assets/creatorlang.svg" alt="Creatorlang Compiler" loading="lazy">
    <img src="assets/academia-nexus.svg" alt="Academia Nexus Portal" loading="lazy">
    <img src="assets/vision-suite.svg" alt="Vision Suite Rig" loading="lazy">
    <img src="assets/signal-os.svg" alt="83 Repositories" loading="lazy">
    <img src="assets/profile.jpg" alt="Contact Siddharth" loading="lazy">
  </div>
</div>

<!-- Holographic Telemetry Drawer -->
<aside class="drawer" id="drawer" role="complementary" aria-label="Project Details">
  <div>
    <div class="drawer-head">
      <div style="display:flex; align-items:center; gap:8px;">
        <span style="width:8px; height:8px; border-radius:50%; background:var(--cyan); box-shadow:0 0 8px var(--cyan);"></span>
        <span class="label" id="drawerLabel">CHAPTER TELEMETRY</span>
      </div>
      <button onclick="closeDrawer()" style="color:var(--mute); hover:color:#fff;"><i class="fa-solid fa-xmark" style="font-size:16px;"></i></button>
    </div>
    
    <div class="drawer-media">
      <img id="drawerImg" src="assets/vss-agent-arch.svg" alt="Preview">
    </div>
    
    <h3 class="drawer-title" id="drawerTitle">VSS Agent</h3>
    <div class="drawer-badges" id="drawerBadges"></div>
    <p class="drawer-desc" id="drawerDesc"></p>
  </div>
  
  <div class="drawer-actions">
    <a id="drawerGithub" href="#" target="_blank" rel="noopener" class="btn-primary">
      <i class="fa-brands fa-github" style="font-size:16px;"></i><span>Open on GitHub</span>
    </a>
    <button onclick="copyCloneCommand()" class="btn-secondary" id="cloneBtn">
      <i class="fa-regular fa-clone"></i><span id="cloneBtnText">Copy git clone command</span>
    </button>
  </div>
</aside>

<!-- Loader / Boot Sequence -->
<div class="loader" id="loader" aria-hidden="true">
  <div class="boot" id="boot"></div>
  <div class="bootbar"><i id="bootbar"></i></div>
</div>

<!-- Toast Notice -->
<div class="toast" id="toast">Notification</div>

<script>
(() => {{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const qs = new URLSearchParams(location.search);
  const phone = matchMedia('(max-width: 860px)').matches;
  const DUR = 48.0; // 48-second cinematic timeline
  const mmss = (s) => `${{String(Math.floor(s / 60)).padStart(2, '0')}}:${{String(Math.floor(s % 60)).padStart(2, '0')}}`;

  const CH = {chapters_json_str};
  const ends = CH.map((c, i) => (CH[i + 1] ? CH[i + 1].t : DUR));
  const NEURAL_GRAPH = {graph_json_str};

  /* ---------- Sound Synthesizer FX ---------- */
  let audioCtx = null, soundEnabled = true;
  function initAudio() {{ if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)(); }}
  function playSound(freq = 600, duration = 0.05, type = 'sine', vol = 0.035) {{
    if (!soundEnabled) return;
    try {{
      initAudio();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
      gain.gain.setValueAtTime(vol, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + duration);
      osc.connect(gain); gain.connect(audioCtx.destination);
      osc.start(); osc.stop(audioCtx.currentTime + duration);
    }} catch (e) {{}}
  }}

  $('#audioBtn').addEventListener('click', () => {{
    soundEnabled = !soundEnabled;
    const icon = $('#audioIcon');
    if (soundEnabled) {{
      icon.className = 'fa-solid fa-volume-high';
      playSound(720, 0.08);
      showToast('Sound FX Enabled');
    }} else {{
      icon.className = 'fa-solid fa-volume-xmark';
      showToast('Sound FX Muted');
    }}
  }});

  function showToast(msg) {{
    const t = $('#toast');
    t.textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 2200);
  }}
  window.showToast = showToast;

  window.copyEmail = function() {{
    playSound(880, 0.08);
    navigator.clipboard.writeText('siddharthvooka@gmail.com');
    showToast('Copied: siddharthvooka@gmail.com');
  }};

  /* ---------- Letters: Split Into Staggered Spans ---------- */
  $$('.word').forEach((w) => {{
    const txt = w.textContent; w.textContent = ''; w.setAttribute('aria-label', txt);
    [...txt].forEach((c, i) => {{
      const s = document.createElement('span');
      s.className = 'ch'; s.style.setProperty('--i', i);
      s.textContent = c; s.setAttribute('aria-hidden', 'true');
      w.append(s);
    }});
  }});
  const names = CH.map((_, i) => $('#n' + i));

  /* ---------- Bottom Chapter Ticks ---------- */
  const bar = $('#chapters');
  CH.forEach((c, i) => {{
    const s = document.createElement('span');
    s.style.flex = String(ends[i] - c.t);
    s.innerHTML = '<i></i>';
    s.title = c.title;
    s.addEventListener('click', (e) => {{ e.stopPropagation(); go(i); }});
    bar.append(s);
  }});
  const ticks = $$('#chapters i');

  /* ---------- Video Setup (If user loads MP4 or passes ?video=) ---------- */
  const film = $('#film');
  let hasVideo = false;
  if (qs.has('video') || film.dataset.d) {{
    // Check if video file actually exists
    film.src = film.dataset[phone ? 'm' : 'd'];
    film.addEventListener('loadeddata', () => {{
      hasVideo = true;
      film.classList.add('active');
    }}, {{ once: true }});
  }}

  /* ---------- 3D Three.js Cinematic Scene (Hybrid Engine) ---------- */
  let scene, camera, renderer, controls;
  let characterGroup, headMesh, coreLight, daisRings = [];
  let actionPotentials = [], clusterHubMeshes = [];
  let clock = new THREE.Clock();

  function init3DScene() {{
    const canvas = $('#canvas3d');
    renderer = new THREE.WebGLRenderer({{ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' }});
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.15;

    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x03050a);
    scene.fog = new THREE.FogExp2(0x03050a, 0.012);

    camera = new THREE.PerspectiveCamera(50, window.innerWidth / window.innerHeight, 0.1, 1000);
    camera.position.set(0, 2.0, 13.5);

    controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;
    controls.maxDistance = 55;
    controls.minDistance = 3.0;
    controls.target.set(0, 1.2, 0);

    const ambient = new THREE.AmbientLight(0xffffff, 0.65);
    scene.add(ambient);
    const sun = new THREE.DirectionalLight(0x7c3aed, 1.4);
    sun.position.set(16, 30, 20);
    scene.add(sun);
    const rim = new THREE.DirectionalLight(0x41d8ff, 1.2);
    rim.position.set(-20, -15, -15);
    scene.add(rim);

    buildStars();
    buildAvatar();
    buildAboutStructure();
    buildFlagshipPavilions();
    buildConstellation();
  }}

  function buildStars() {{
    const count = 2600;
    const geom = new THREE.BufferGeometry();
    const pos = new Float32Array(count * 3);
    const colors = new Float32Array(count * 3);
    const cV = new THREE.Color(0x8b5cf6), cC = new THREE.Color(0x41d8ff), cW = new THREE.Color(0xffffff);
    for (let i = 0; i < count * 3; i += 3) {{
      pos[i] = (Math.random() - 0.5) * 320;
      pos[i + 1] = (Math.random() - 0.5) * 320;
      pos[i + 2] = (Math.random() - 0.5) * 320;
      const r = Math.random();
      const col = r > 0.6 ? cV : r > 0.3 ? cC : cW;
      colors[i] = col.r; colors[i + 1] = col.g; colors[i + 2] = col.b;
    }}
    geom.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geom.setAttribute('color', new THREE.BufferAttribute(colors, 3));
    const mat = new THREE.PointsMaterial({{ size: 1.5, vertexColors: true, transparent: true, opacity: 0.75, blending: THREE.AdditiveBlending }});
    scene.add(new THREE.Points(geom, mat));

    const grid = new THREE.GridHelper(140, 70, 0x7c3aed, 0x11162b);
    grid.position.y = -5.0; grid.material.transparent = true; grid.material.opacity = 0.22;
    scene.add(grid);
  }}

  function buildAvatar() {{
    characterGroup = new THREE.Group();
    const dais = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.8, 0.45, 32), new THREE.MeshStandardMaterial({{ color: 0x070712, roughness: 0.2, metalness: 0.9 }}));
    dais.position.y = -2.6;
    characterGroup.add(dais);

    for (let i = 1; i <= 3; i++) {{
      const ring = new THREE.Mesh(new THREE.TorusGeometry(1.4 + i * 0.45, 0.025, 16, 64), new THREE.MeshBasicMaterial({{ color: i % 2 === 0 ? 0x41d8ff : 0x8b5cf6, transparent: true, opacity: 0.85 }}));
      ring.rotation.x = Math.PI / 2; ring.position.y = -2.35 + i * 0.02;
      characterGroup.add(ring); daisRings.push(ring);
    }}

    const darkMat = new THREE.MeshStandardMaterial({{ color: 0x0d0d1a, roughness: 0.3, metalness: 0.85 }});
    const chest = new THREE.Mesh(new THREE.BoxGeometry(1.25, 1.15, 0.75), darkMat);
    chest.position.y = 0.2; characterGroup.add(chest);

    const chestCore = new THREE.Mesh(new THREE.OctahedronGeometry(0.26, 1), new THREE.MeshStandardMaterial({{ color: 0x41d8ff, emissive: 0x41d8ff, emissiveIntensity: 1.3, wireframe: true }}));
    chestCore.position.set(0, 0.25, 0.41); characterGroup.add(chestCore);

    coreLight = new THREE.PointLight(0x7c3aed, 2.5, 9);
    coreLight.position.set(0, 0.25, 0.55); characterGroup.add(coreLight);

    headMesh = new THREE.Group(); headMesh.position.y = 1.38;
    new THREE.TextureLoader().load('assets/profile.jpg', (tex) => {{
      const face = new THREE.Mesh(new THREE.PlaneGeometry(0.88, 0.88), new THREE.MeshBasicMaterial({{ map: tex, side: THREE.FrontSide }}));
      face.position.z = 0.42; headMesh.add(face);
    }});
    const headShell = new THREE.Mesh(new THREE.BoxGeometry(0.92, 0.96, 0.82), darkMat); headMesh.add(headShell);
    const visor = new THREE.Mesh(new THREE.TorusGeometry(0.56, 0.025, 16, 32), new THREE.MeshBasicMaterial({{ color: 0x8b5cf6 }}));
    visor.position.z = 0.43; headMesh.add(visor);
    characterGroup.add(headMesh);
    scene.add(characterGroup);
  }}

  function buildAboutStructure() {{
    const aboutGroup = new THREE.Group(); aboutGroup.position.set(-21, 2.0, 0);
    const core = new THREE.Mesh(new THREE.IcosahedronGeometry(1.3, 1), new THREE.MeshStandardMaterial({{ color: 0x8b5cf6, emissive: 0x7c3aed, emissiveIntensity: 0.8, wireframe: true }}));
    aboutGroup.add(core);
    const inner = new THREE.Mesh(new THREE.SphereGeometry(0.65, 16, 16), new THREE.MeshBasicMaterial({{ color: 0x41d8ff }}));
    aboutGroup.add(inner);
    scene.add(aboutGroup);
  }}

  function buildFlagshipPavilions() {{
    const pavs = [
      {{ pos: [22, 3.0, -6], color: 0x7c3aed }},
      {{ pos: [25, -2.0, -2], color: 0xa855f7 }},
      {{ pos: [25, 3.0, 2], color: 0x41d8ff }},
      {{ pos: [18, 5.0, -8], color: 0xf59e0b }},
      {{ pos: [0, -22, 10], color: 0x10b981 }}
    ];
    pavs.forEach(p => {{
      const g = new THREE.Group(); g.position.set(...p.pos);
      const m = new THREE.Mesh(new THREE.BoxGeometry(1.2, 1.8, 0.9), new THREE.MeshStandardMaterial({{ color: p.color, emissive: p.color, emissiveIntensity: 0.8, wireframe: true }}));
      g.add(m);
      const ring = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.02, 16, 48), new THREE.MeshBasicMaterial({{ color: p.color, transparent: true, opacity: 0.7 }}));
      ring.rotation.x = Math.PI / 2.5; g.add(ring);
      scene.add(g);
    }});
  }}

  function buildConstellation() {{
    Object.entries(NEURAL_GRAPH.clusters).forEach(([k, cfg]) => {{
      const hubCenter = new THREE.Vector3(...cfg.center);
      const hub = new THREE.Mesh(new THREE.IcosahedronGeometry(0.85, 1), new THREE.MeshStandardMaterial({{ color: cfg.color, emissive: cfg.color, emissiveIntensity: 0.6, wireframe: true }}));
      hub.position.copy(hubCenter);
      scene.add(hub); clusterHubMeshes.push(hub);
    }});
    NEURAL_GRAPH.nodes.forEach((r, idx) => {{
      const pos = new THREE.Vector3(...r.pos);
      const col = NEURAL_GRAPH.clusters[r.cluster].color;
      const n = new THREE.Mesh(new THREE.SphereGeometry(0.25, 12, 12), new THREE.MeshStandardMaterial({{ color: col, emissive: col, emissiveIntensity: 0.5 }}));
      n.position.copy(pos); scene.add(n);
      if (idx % 2 === 0) {{
        const hubPos = new THREE.Vector3(...NEURAL_GRAPH.clusters[r.cluster].center);
        const curve = new THREE.LineCurve3(hubPos, pos);
        const photon = new THREE.Mesh(new THREE.SphereGeometry(0.06, 8, 8), new THREE.MeshBasicMaterial({{ color: 0xffffff }}));
        scene.add(photon); actionPotentials.push({{ curve, photon, speed: 0.2 + (idx % 4) * 0.05 }});
      }}
    }});
  }}

  /* ---------- Loader: Boot sequence ---------- */
  const loader = $('#loader'), boot = $('#boot'), bootbar = $('#bootbar');
  const skipIntro = qs.has('nointro');
  let ready = false, t0 = performance.now();
  setTimeout(() => {{ ready = true; }}, 1100);

  (function loading(now) {{
    const p = Math.min(1, (now - t0) / 1200);
    boot.textContent = 'SIDDHARTH'.slice(0, Math.ceil(p * 9));
    bootbar.style.transform = `scaleX(${{p}})`;
    if ((ready && p >= 1) || skipIntro) {{
      bootbar.style.transform = 'scaleX(1)';
      loader.classList.add('out');
      setTimeout(() => loader.remove(), 800);
      return;
    }}
    requestAnimationFrame(loading);
  }})(t0);
  if (skipIntro) loader.style.transition = 'none';

  /* ---------- Timecode, Camera & Animation Clock ---------- */
  let isPlaying = !qs.has('pause');
  let virtualTime = qs.has('t') ? +qs.get('t') : 0;
  let cur = -1;
  const tcNow = $('#tcNow'), prog = $('#progress');
  const navBtns = $$('.nav [data-ch]'), menuBtns = $$('.menu [data-ch]');

  function frame() {{
    const delta = clock.getDelta();
    if (isPlaying) {{
      if (hasVideo && !film.paused) {{
        virtualTime = film.currentTime || 0;
      }} else {{
        virtualTime = (virtualTime + delta) % DUR;
      }}
    }}

    tcNow.textContent = mmss(virtualTime);
    prog.style.transform = `scaleX(${{virtualTime / DUR}})`;

    let k = 0;
    CH.forEach((c, i) => {{ if (virtualTime >= c.t) k = i; }});
    if (k !== cur) {{
      cur = k;
      navBtns.forEach((b) => b.classList.toggle('on', +b.dataset.ch === k));
      menuBtns.forEach((b) => b.classList.toggle('on', +b.dataset.ch === k));
      if (phone && hasVideo) film.style.setProperty('--fx', CH[k].fx);
    }}

    ticks.forEach((tk, i) => {{
      tk.style.transform = `scaleX(${{Math.min(1, Math.max(0, (virtualTime - CH[i].t) / (ends[i] - CH[i].t)))}})`;
    }});

    names.forEach((n, i) => {{
      const show = virtualTime >= CH[i].on && virtualTime < CH[i].off;
      if (show && !n.classList.contains('on')) {{ n.classList.remove('off'); n.classList.add('on'); }}
      else if (!show && n.classList.contains('on')) {{ n.classList.remove('on'); n.classList.add('off'); }}
    }});

    // 3D Cinematic Camera Animation (Interpolate according to chapter)
    if (camera && controls) {{
      const cCurrent = CH[k];
      const nextIdx = (k + 1) % CH.length;
      const cNext = CH[nextIdx];
      const span = ends[k] - cCurrent.t;
      const progressInCh = Math.min(1, Math.max(0, (virtualTime - cCurrent.t) / span));

      const camP = new THREE.Vector3(...cCurrent.cam.pos).lerp(new THREE.Vector3(...cNext.cam.pos), progressInCh * 0.35);
      const camT = new THREE.Vector3(...cCurrent.cam.target).lerp(new THREE.Vector3(...cNext.cam.target), progressInCh * 0.35);

      // Subtle organic breathing drift
      camP.y += Math.sin(virtualTime * 0.8) * 0.08;
      camP.x += Math.cos(virtualTime * 0.6) * 0.08;

      camera.position.lerp(camP, 0.06);
      controls.target.lerp(camT, 0.06);
      controls.update();
    }}

    // Subtle Avatar & Rings Animation
    const elapsed = clock.getElapsedTime();
    if (characterGroup) characterGroup.position.y = Math.sin(elapsed * 1.5) * 0.12;
    daisRings.forEach((r, idx) => {{ r.rotation.z += (idx % 2 === 0 ? 0.008 : -0.008); }});
    if (coreLight) coreLight.intensity = 2.0 + Math.sin(elapsed * 3) * 0.8;
    clusterHubMeshes.forEach(h => {{ h.rotation.y += 0.01; }});
    actionPotentials.forEach(ap => {{
      const t = (elapsed * ap.speed) % 1.0;
      ap.photon.position.copy(ap.curve.getPointAt(t));
    }});

    TWEEN.update();
    if (renderer && scene && camera) renderer.render(scene, camera);

    requestAnimationFrame(frame);
  }}
  requestAnimationFrame(frame);

  /* ---------- Jump to Chapter ---------- */
  function go(k) {{
    names.forEach((n) => n.classList.remove('on', 'off'));
    virtualTime = CH[k].t + 0.01;
    if (hasVideo) {{
      film.currentTime = virtualTime;
      film.play().catch(() => {{}});
    }}
    isPlaying = true;
    updatePauseBtn();
    playSound(750, 0.08);

    // Camera quick glide
    const dest = CH[k].cam;
    new TWEEN.Tween(camera.position).to({{ x: dest.pos[0], y: dest.pos[1], z: dest.pos[2] }}, 1100).easing(TWEEN.Easing.Cubic.Out).start();
    new TWEEN.Tween(controls.target).to({{ x: dest.target[0], y: dest.target[1], z: dest.target[2] }}, 1100).easing(TWEEN.Easing.Cubic.Out).start();

    closeMenu();
  }}
  window.go = go;
  $$('[data-ch]').forEach((b) => b.addEventListener('click', () => go(+b.dataset.ch)));

  /* ---------- Play / Pause Controls ---------- */
  const pauseBtn = $('#pauseBtn');
  function updatePauseBtn() {{
    pauseBtn.classList.toggle('paused', !isPlaying);
    pauseBtn.setAttribute('aria-label', isPlaying ? 'Pause the cinematic reel' : 'Play the cinematic reel');
  }}
  function togglePlay() {{
    isPlaying = !isPlaying;
    playSound(isPlaying ? 700 : 500, 0.06);
    if (hasVideo) {{
      if (isPlaying) film.play().catch(() => {{}});
      else film.pause();
    }}
    updatePauseBtn();
  }}
  pauseBtn.addEventListener('click', togglePlay);

  /* ---------- Full-Screen Menu ---------- */
  const menu = $('#menu'), menuBtn = $('#menuBtn'), pv = $$('#preview img');
  function openMenu() {{
    playSound(650, 0.08);
    menu.classList.add('open');
    menuBtn.setAttribute('aria-expanded', 'true');
    setTimeout(() => $('#closeBtn').focus(), 60);
  }}
  function closeMenu() {{
    if (!menu.classList.contains('open')) return;
    playSound(550, 0.06);
    menu.classList.remove('open');
    menuBtn.setAttribute('aria-expanded', 'false');
  }}
  menuBtn.addEventListener('click', openMenu);
  $('#closeBtn').addEventListener('click', closeMenu);
  $$('.menu [data-pv]').forEach((b) => {{
    const show = () => pv.forEach((im, i) => im.classList.toggle('on', i === +b.dataset.pv));
    b.addEventListener('mouseenter', show);
    b.addEventListener('focus', show);
  }});

  /* ---------- Holographic Detail Drawer ---------- */
  const drawer = $('#drawer');
  window.openDrawer = function(chIdx) {{
    const c = CH[chIdx];
    if (!c) return;
    playSound(880, 0.08);
    $('#drawerLabel').textContent = `CHAPTER // ${{c.title.toUpperCase()}}`;
    $('#drawerTitle').textContent = c.title;
    $('#drawerDesc').textContent = c.desc;
    $('#drawerImg').src = c.still;
    $('#drawerGithub').href = c.github;
    $('#cloneBtn').setAttribute('data-clone', `${{c.github}}.git`);
    $('#cloneBtnText').textContent = 'Copy git clone command';
    const bBox = $('#drawerBadges');
    bBox.innerHTML = c.tags.map(t => `<span class="drawer-badge">${{t}}</span>`).join('');
    drawer.classList.add('open');
  }};
  window.closeDrawer = function() {{
    playSound(500, 0.05);
    drawer.classList.remove('open');
  }};
  window.copyCloneCommand = function() {{
    playSound(800, 0.08);
    const cmd = `git clone ${{ $('#cloneBtn').getAttribute('data-clone') || 'https://github.com/siddharth-1118/siddharth-1118.git' }}`;
    navigator.clipboard.writeText(cmd);
    $('#cloneBtnText').textContent = 'Copied to clipboard!';
    showToast('Clone command copied');
    setTimeout(() => {{ $('#cloneBtnText').textContent = 'Copy git clone command'; }}, 2000);
  }};

  /* ---------- Live Repository Search ---------- */
  const searchInput = $('#repoSearch'), searchDropdown = $('#searchDropdown');
  if (searchInput) {{
    searchInput.addEventListener('input', (e) => {{
      const q = e.target.value.toLowerCase().trim();
      if (!q) {{ searchDropdown.classList.remove('open'); return; }}
      const matches = NEURAL_GRAPH.nodes.filter(n => n.name.toLowerCase().includes(q) || n.description.toLowerCase().includes(q)).slice(0, 7);
      if (matches.length > 0) {{
        searchDropdown.innerHTML = matches.map((m, idx) => `
          <div class="search-item" onclick="selectSearchRepo(${{idx}})">
            <span style="font-weight:600; color:#fff;">${{m.name}}</span>
            <span style="color:var(--cyan); font-size:10px;">${{m.language}}</span>
          </div>
        `).join('');
        window.currentSearchMatches = matches;
        searchDropdown.classList.add('open');
      }} else {{
        searchDropdown.innerHTML = '<div style="padding:8px; color:var(--mute); font-family:var(--mono); font-size:11px;">No repository found</div>';
        searchDropdown.classList.add('open');
      }}
    }});
  }}
  window.selectSearchRepo = function(idx) {{
    const r = window.currentSearchMatches[idx];
    if (!r) return;
    playSound(880, 0.08);
    searchDropdown.classList.remove('open');
    searchInput.value = '';
    // Open in drawer
    $('#drawerLabel').textContent = `NEURAL SYNAPSE // REPOSITORY`;
    $('#drawerTitle').textContent = r.name;
    $('#drawerDesc').textContent = r.description;
    $('#drawerImg').src = 'assets/vss-agent-arch.svg';
    $('#drawerGithub').href = r.url;
    $('#cloneBtn').setAttribute('data-clone', `${{r.url}}.git`);
    $('#drawerBadges').innerHTML = `<span class="drawer-badge">${{r.language}}</span><span class="drawer-badge">Active Repository</span>`;
    drawer.classList.add('open');
  }};

  /* ---------- Keyboard Shortcuts ---------- */
  addEventListener('keydown', (e) => {{
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
    if (e.key === 'Escape') {{ closeMenu(); closeDrawer(); return; }}
    if (menu.classList.contains('open')) return;
    if (e.key === ' ') {{ e.preventDefault(); togglePlay(); }}
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {{ e.preventDefault(); go((cur + 1) % CH.length); }}
    if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {{ e.preventDefault(); go(Math.max(0, virtualTime - CH[cur].t < 1.5 ? cur - 1 : cur)); }}
    if (e.key.toLowerCase() === 'm') {{ $('#audioBtn').click(); }}
  }});

  window.addEventListener('resize', () => {{
    if (camera && renderer) {{
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
    }}
  }});

  if (qs.has('menu')) openMenu();
  window.addEventListener('DOMContentLoaded', init3DScene);
}})();
</script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Successfully generated Gireesh-style cinematic index.html ({len(html_template)} bytes)!")
