"""Module 5: Staleness and scheduling

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 5: Staleness and scheduling'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 5: Staleness and scheduling</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&display=swap">
<style>
:root{--bg:#f3f6fa;--surf:#fff;--ink:#0f1b2d;--mute:#5a6b82;--line:#d5dde8;--acc:#1f5eff;
--c0:#e4572e;--c1:#12a37f;--c2:#9b5de5;--c3:#e09f00;--c4:#00a6d6;--c5:#d6336c;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#070d1a;--surf:#0f1a2e;--ink:#e8eef8;--mute:#93a3bb;--line:#243350;--acc:#6b9bff;
--c0:#ff7a52;--c1:#3dd6ac;--c2:#c08bff;--c3:#ffc233;--c4:#4cd0f5;--c5:#ff6b9f}}
:root[data-theme="dark"]{--bg:#070d1a;--surf:#0f1a2e;--ink:#e8eef8;--mute:#93a3bb;--line:#243350;--acc:#6b9bff;
--c0:#ff7a52;--c1:#3dd6ac;--c2:#c08bff;--c3:#ffc233;--c4:#4cd0f5;--c5:#ff6b9f}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Space Grotesk",system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1000px;margin:0 auto;padding:28px 18px 48px}
h1{font-size:clamp(26px,4.5vw,40px);line-height:1.1;margin:4px 0 10px;letter-spacing:-.02em}
h2{font-size:18px;margin:0 0 8px}
.lede{color:var(--mute);max-width:62ch;margin:0 0 22px}
.tag{display:inline-block;font-size:13px;color:var(--acc);border:1px solid var(--acc);border-radius:99px;padding:1px 10px}
.grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:16px}
@media(max-width:760px){.grid{grid-template-columns:minmax(0,1fr)}}
.box{min-width:0;background:var(--surf);border:1px solid var(--line);border-radius:10px;padding:14px}
svg{display:block;width:100%;height:auto}
.ctl{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
button{font:inherit;font-weight:500;border:1px solid var(--line);background:var(--surf);color:var(--ink);border-radius:8px;padding:8px 14px;cursor:pointer}
button.p{background:var(--acc);border-color:var(--acc);color:#fff}
button:focus-visible,input:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.sl{display:grid;grid-template-columns:130px 1fr 36px;align-items:center;gap:8px;font-size:14px;margin-top:8px;color:var(--mute)}
.sl output{color:var(--ink);text-align:right}
.sl input[type=range]{min-width:0;width:100%}
.steps{display:flex;gap:6px;margin-bottom:10px}
.st{flex:1;font-size:13px;padding:6px 8px;border-radius:8px;border:1px solid var(--line);color:var(--mute);text-align:center}
.st.on{border-color:var(--acc);color:var(--ink);background:color-mix(in srgb,var(--acc) 12%,transparent)}
.say{min-height:76px;margin:0 0 12px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13px;font-variant-numeric:tabular-nums}
td,th{text-align:left;padding:5px 6px;border-bottom:1px solid var(--line);white-space:nowrap}
th{color:var(--mute);font-weight:500}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}
.stats{display:flex;gap:18px;flex-wrap:wrap;margin:0 0 6px}
.stats b{font-size:26px;display:block;line-height:1.1}
.stats span{font-size:13px;color:var(--mute)}
.f{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;background:color-mix(in srgb,var(--acc) 8%,transparent);border-radius:8px;padding:10px 12px;margin-top:12px;overflow-x:auto;white-space:pre}
.key{font-size:13px;color:var(--mute);margin-top:8px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
@media(max-width:760px){.two{grid-template-columns:minmax(0,1fr)}}
.loop{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:12px}
.loop.l3{grid-template-columns:repeat(3,1fr)}
.loop.l4{grid-template-columns:repeat(4,1fr)}
.loop.l2{grid-template-columns:repeat(2,1fr)}
.loop.l2 div,.loop.l3 div{line-height:1.5}
table.wrap td,table.wrap th{white-space:normal;vertical-align:top}
table.wrap td:first-child{min-width:110px}
@media(max-width:760px){.loop.l3{grid-template-columns:1fr}.loop.l4{grid-template-columns:1fr 1fr}.loop.l2{grid-template-columns:1fr}}
@media(max-width:760px){.loop{grid-template-columns:1fr 1fr}}
.loop div{border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:13px;color:var(--mute)}
.loop b{display:block;color:var(--ink);font-size:14px}
.cap{font-size:13px;color:var(--mute);margin:4px 0 0}
.q button{display:block;width:100%;text-align:left;margin-top:6px}
#qa{min-height:44px;margin:10px 0 0;font-size:14px}
.sec{margin-bottom:16px}
@media (prefers-reduced-motion:reduce){.pk{display:none}}
svg text{font-family:inherit}
.nav{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 16px}
.nav a{font-size:13px;border:1px solid var(--line);border-radius:99px;padding:2px 10px;text-decoration:none;background:var(--surf);color:var(--ink)}
.dg{display:grid;grid-template-columns:78px repeat(10,1fr);gap:4px;align-items:center;margin-top:10px;font-size:13px}
.dg span{text-align:center;border-radius:4px;padding:3px 0;border:1px solid var(--line)}
.dg .no{background:color-mix(in srgb,var(--c0) 25%,transparent);color:var(--c0);text-decoration:line-through}
.dg .ok{background:color-mix(in srgb,var(--c1) 18%,transparent)}
.sl.w{grid-template-columns:150px 1fr 52px}
.lg{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:var(--mute);margin-top:6px}
.lg i{display:inline-block;width:18px;height:3px;border-radius:2px;margin-right:6px;vertical-align:middle}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px}
@media(max-width:480px){.sl.w{grid-template-columns:110px 1fr 46px}}

.sl.v{grid-template-columns:170px 1fr 60px}
@media(max-width:480px){.sl.v{grid-template-columns:1fr 60px}.sl.v label{grid-column:1/-1}}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@media(max-width:760px){.trio{grid-template-columns:minmax(0,1fr)}}
.fig{min-width:0;border:1px solid var(--line);border-radius:10px;padding:10px;background:var(--surf)}
.fig .cap{margin-top:6px}
.sl.c{grid-template-columns:90px 1fr 46px;margin-top:4px}
h3.sub{font-size:15px;margin:16px 0 6px}

.sl.v{grid-template-columns:170px 1fr 84px}
@media(max-width:480px){.sl.v{grid-template-columns:1fr 84px}.sl.v label{grid-column:1/-1}}
a{color:var(--acc)}
.nav a{color:var(--ink)}
.ctl button.p{color:#fff}
.lg span{display:inline-flex;align-items:center}
.lg i{width:14px;height:10px}
.five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.six{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
@media(max-width:900px){.five{grid-template-columns:repeat(3,minmax(0,1fr))}.six{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:520px){.five{grid-template-columns:repeat(2,minmax(0,1fr))}}
.fig svg{width:100%;height:auto;display:block}
.fig .cap{font-size:12px}

[hidden]{display:none!important}
.lv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr)) auto;gap:8px;margin:0 0 10px}
.lv button{text-align:left;padding:8px 12px;line-height:1.3}
.lv button b{display:block;font-size:15px}
.lv button span,.lv button i{display:block;font-size:12px;font-style:normal;color:var(--mute);font-weight:400}
.lv button i{color:var(--c1);min-height:16px}
.lv button[aria-selected=true]{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 12%,transparent)}
@media(max-width:760px){.lv{grid-template-columns:minmax(0,1fr)}}
.devbar{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;font-size:14px;margin:0 0 14px}
.devbar label{display:flex;align-items:center;gap:6px;font-weight:500}
.devbar input{width:18px;height:18px}
.bl{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;border-radius:4px;padding:1px 6px;margin-right:6px;background:color-mix(in srgb,var(--acc) 14%,transparent);color:var(--acc);vertical-align:middle}
.obj ul{margin:4px 0 0;padding-left:20px;font-size:14px}
.obj li{margin-top:4px}
.dv{display:none;margin-top:12px;border:1px dashed var(--acc);border-radius:10px;padding:10px 12px;background:var(--surf);font-size:14px}
body.dev .dv{display:block}
.dv details{margin-top:8px}
.dv summary{cursor:pointer;font-weight:500}
.dv pre{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;line-height:1.45;overflow:auto;max-height:340px;margin:8px 0 0;padding:10px;border-radius:8px;background:color-mix(in srgb,var(--ink) 6%,transparent);white-space:pre;tab-size:2}
.act{border-top:1px solid var(--line);margin-top:14px;padding-top:12px}
.act h3{font-size:15px;margin:0 0 4px}
.nw .row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr) 18px;gap:8px;align-items:center;font-size:14px;margin-top:8px}
.nw .why{margin:2px 0 0}
.nw select,.nw textarea,.nw input[type=number],.nw input[type=text]{font:inherit;font-size:14px;color:var(--ink);background:var(--surf);border:1px solid var(--line);border-radius:8px;padding:6px 8px;max-width:100%;min-width:0}
.nw textarea{display:block;width:100%;min-height:76px;margin-top:6px}
.nw textarea.code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;min-height:200px;white-space:pre;overflow:auto;tab-size:2}
.nw input[type=number]{width:84px}
.nw .inl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:14px;margin-top:8px}
.nw .inl label{display:flex;align-items:center;gap:6px}
.nw .inl.qn label{flex:1 1 100%}
.nw .mixg{display:grid;grid-template-columns:44px repeat(4,minmax(0,1fr));gap:4px 6px;align-items:center;font-size:13px;margin-top:6px;max-width:420px}
.nw .mixg input[type=number]{width:100%}
.nw .mixg b{text-align:center;font-weight:500;color:var(--mute)}
.okc{color:var(--c1)}.noc{color:var(--c0)}
.mk{font-weight:700}
.go{margin:0 0 16px}
@media(max-width:600px){.nw .row{grid-template-columns:minmax(0,1fr) 18px}.nw .row label{grid-column:1 / -1}}

[hidden]{display:none!important}
.lv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr)) auto;gap:8px;margin:0 0 10px}
.lv button{text-align:left;padding:8px 12px;line-height:1.3}
.lv button b{display:block;font-size:15px}
.lv button span,.lv button i{display:block;font-size:12px;font-style:normal;color:var(--mute);font-weight:400}
.lv button i{color:var(--c1);min-height:16px}
.lv button[aria-selected=true]{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 12%,transparent)}
@media(max-width:760px){.lv{grid-template-columns:minmax(0,1fr)}}
.devbar{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center;font-size:14px;margin:0 0 14px}
.devbar label{display:flex;align-items:center;gap:6px;font-weight:500}
.devbar input{width:18px;height:18px}
.bl{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;border-radius:4px;padding:1px 6px;margin-right:6px;background:color-mix(in srgb,var(--acc) 14%,transparent);color:var(--acc);vertical-align:middle}
.obj ul{margin:4px 0 0;padding-left:20px;font-size:14px}
.obj li{margin-top:4px}
.dv{display:none;margin-top:12px;border:1px dashed var(--acc);border-radius:10px;padding:10px 12px;background:var(--surf);font-size:14px}
body.dev .dv{display:block}
.dv details{margin-top:8px}
.dv summary{cursor:pointer;font-weight:500}
.dv pre{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;line-height:1.45;overflow:auto;max-height:340px;margin:8px 0 0;padding:10px;border-radius:8px;background:color-mix(in srgb,var(--ink) 6%,transparent);white-space:pre;tab-size:2}
.act{border-top:1px solid var(--line);margin-top:14px;padding-top:12px}
.act h3{font-size:15px;margin:0 0 4px}
.nw .row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr) 18px;gap:8px;align-items:center;font-size:14px;margin-top:8px}
.nw .why{margin:2px 0 0}
.nw select,.nw textarea,.nw input[type=number],.nw input[type=text]{font:inherit;font-size:14px;color:var(--ink);background:var(--surf);border:1px solid var(--line);border-radius:8px;padding:6px 8px;max-width:100%;min-width:0}
.nw textarea{display:block;width:100%;min-height:76px;margin-top:6px}
.nw textarea.code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;min-height:200px;white-space:pre;overflow:auto;tab-size:2}
.nw input[type=number]{width:84px}
.nw .inl{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:14px;margin-top:8px}
.nw .inl label{display:flex;align-items:center;gap:6px}
.nw .inl.qn label{flex:1 1 100%}
.nw .mixg{display:grid;grid-template-columns:44px repeat(4,minmax(0,1fr));gap:4px 6px;align-items:center;font-size:13px;margin-top:6px;max-width:420px}
.nw .mixg input[type=number]{width:100%}
.nw .mixg b{text-align:center;font-weight:500;color:var(--mute)}
.okc{color:var(--c1)}.noc{color:var(--c0)}
.mk{font-weight:700}
.go{margin:0 0 16px}
@media(max-width:600px){.nw .row{grid-template-columns:minmax(0,1fr) 18px}.nw .row label{grid-column:1 / -1}}

.steps button.st{font-size:13px;padding:6px 8px;font-weight:400;min-width:0;white-space:normal}
.rf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:10px}
@media(max-width:760px){.rf{grid-template-columns:minmax(0,1fr)}}
.rf svg{border:1px solid var(--line);border-radius:8px;background:var(--surf)}
.src li{margin-top:6px}

.lc{margin:12px 0 4px;border:1px solid var(--line);border-left:4px solid var(--acc);border-radius:8px;padding:10px 12px;background:color-mix(in srgb,var(--acc) 5%,var(--surf));font-size:14px;line-height:1.5}
.lc p{margin:0;color:var(--ink)}
.lc p+p{margin-top:7px}
.lc .lk{display:block;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--acc);margin-bottom:1px}
.lc .lc-now{display:inline}
.lc .lc-live{min-height:3em}
.lc .say{min-height:0;margin:0}
.lc-say{border-left:4px solid var(--acc);padding:6px 0 0 12px;margin:0 0 10px}
.lc-say .lk{display:block;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--acc);margin-bottom:1px}
.lc-say .say{margin:0}
</style>
</head>
<body>
<main>
<p style="margin:0 0 6px"><span class="tag">Module 5 of 8 · Live demo</span></p>
<h1>Staleness and scheduling: when updates arrive late</h1>
<p class="lede">In Module 4 the server waited for each round to close, so every update it averaged was computed from the model it had just sent. With rarely seen satellites that waiting is slow. An asynchronous server stops waiting and uses each update as it arrives, but by then the model it was computed from may be many versions old. This module measures that staleness, shows when it costs accuracy and when it does not, and shows how choosing <em>when</em> a satellite takes the model removes most of it. Every number you can move is defined.</p>
<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module5_pytorch.py and run it</summary><pre>"""Module 5 (staleness and scheduling) in PyTorch: the same contact patterns, the same server rules
and the same results as the visualizations on the Module 5 page.

Run it with:  python module5_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the page,
which computes in JavaScript double precision. Accuracies, update counts and staleness come out
identical; weights agree to about 1e-14, because the browser and Python round cos, log and exp
differently in the last bit. A 14-day asynchronous run trains about 1,250 local models, so the
full script takes a few minutes.
"""
import math
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C, K = 4, 12                                               # 4 classes, 12 satellites
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]
SD, NE, LR = 1.0, 20, 0.5                                  # class spread; local steps and step size per update
GFREQ, GMED = 2, 6                                         # gaps (hours) of the often- and sometimes-seen groups


# --- random numbers: the page's seeded generator, so both sides draw the same values ---
def rng(seed):
    """Seeded generator (mulberry32). Returns a function that gives numbers in [0, 1)."""
    a = seed &amp; 0xFFFFFFFF
    def imul(x, y):
        return (x * y) &amp; 0xFFFFFFFF
    def nxt():
        nonlocal a
        a = (a + 0x6D2B79F5) &amp; 0xFFFFFFFF
        t = imul(a ^ (a &gt;&gt; 15), 1 | a)
        t = ((t + imul(t ^ (t &gt;&gt; 7), 61 | t)) &amp; 0xFFFFFFFF) ^ t
        return ((t ^ (t &gt;&gt; 14)) &amp; 0xFFFFFFFF) / 4294967296
    return nxt

def gauss(r):
    a = math.sqrt(-2 * math.log(1 - r()))
    return a * math.cos(6.2832 * r())

def point(c, r):
    x = CEN[c][0] + gauss(r) * SD
    y = CEN[c][1] + gauss(r) * SD
    return [x, y, c]


# --- satellites, data and contacts (as in Module 4) ---
def group(k):
    """Satellites 1-6 are seen often, 7-9 sometimes, 10-12 rarely (0, 1, 2)."""
    return 0 if k &lt; 6 else (1 if k &lt; 9 else 2)

def sat_class(k):
    """With the switch on: often-seen satellites hold A or B, sometimes-seen hold C, rarely seen hold D."""
    return k % 2 if k &lt; 6 else (2 if k &lt; 9 else 3)

def as_xy(pts):
    return (torch.tensor([[p[0], p[1], 1.0] for p in pts]), torch.tensor([p[2] for p in pts], dtype=torch.long))

def make_data(tied):
    """50 images per satellite, and 1,000 test points (250 per class)."""
    r = rng(31)
    clients = []
    for k in range(K):
        pts = []
        for _ in range(50):
            c = sat_class(k) if tied else min(3, math.floor(r() * 4))
            pts.append(point(c, r))
        clients.append(as_xy(pts))
    rt = rng(777)
    return {"clients": clients, "test": as_xy([point(i % C, rt) for i in range(1000)])}

def make_contacts(grare, cs):
    """Contact pattern cs: each gap is the group's gap times 0.8 to 1.2, and each offset is random within one gap."""
    r = rng(cs)
    base = [GFREQ, GMED, grare]
    g, o = [], []
    for k in range(K):
        gk = base[group(k)] * (0.8 + 0.4 * r())
        ok = r() * gk
        g.append(gk)
        o.append(ok)
    return {"g": g, "o": o}

def contact_list(c, H):
    """Every contact before H hours, in time order: (t, k)."""
    ev = []
    for k in range(K):
        j = 0
        while c["o"][k] + j * c["g"][k] &lt; H:
            ev.append((c["o"][k] + j * c["g"][k], k))
            j += 1
    return sorted(ev)


# --- model and training (the classifier of Modules 3 and 4) ---
def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()

def class_accuracy(W, data):
    X, y = data
    right = torch.argmax(X @ W.T, dim=1) == y
    return [right[y == c].double().mean().item() for c in range(C)]

def train(W0, data, E=NE, lr=LR):
    """E passes of full-batch gradient descent on the cross-entropy loss, starting from W0."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        grad, = torch.autograd.grad(F.cross_entropy(X @ W.T, y), W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()


# --- how the server uses an update that arrives ---
def discount(s, f="const", a=0.5, b=4):
    """FedAsync's staleness discount: constant, polynomial (s + 1)^-a, or hinge (1 up to b, then 1 / (a(s - b) + 1))."""
    if f == "poly":
        return (s + 1) ** -a
    if f == "hinge":
        return 1.0 if s &lt;= b else 1 / (a * (s - b) + 1)
    return 1.0

def fed_async(u, o):
    """FedAsync: W &lt;- (1 - a) W + a w, with a = alpha * s(staleness)."""
    a = o["alpha"] * discount(u["staleness"], o["sf"], o["sa"], o["sb"])
    return (1 - a) * u["W"] + a * u["w"]

def fed_sat(u, o):
    """FedSat: the global model is the n_k / n average of every satellite's latest model, so an arriving
    model replaces that satellite's previous one: W &lt;- W + (n_k / n)(w_new - w_previous)."""
    return u["W"] + u["share"] * (u["w"] - u["latest"][u["k"]])

RULES = {"fedasync": fed_async, "fedsat": fed_sat}


# --- asynchronous run: the server updates whenever an update arrives ---
def run_async(rule="fedsat", alpha=0.5, sf="const", sa=0.5, sb=4, sched=False, tau=2 / 60, L=5 / 60,
              tied=True, grare=24, cs=21, H=14 * 24):
    """At each contact a satellite hands in its finished update (if any), then takes the current model.
    Without scheduling it trains offline and hands in at a later contact. With scheduling, when training
    fits inside one pass (tau &lt;= L), it takes the model at the start of the pass, trains while in view and
    hands in tau later in the same pass. rule: "fedasync", "fedsat" or your own function rule(u, o)."""
    o = dict(alpha=alpha, sf=sf, sa=sa, sb=sb)
    d = make_data(tied)
    c = make_contacts(grare, cs)
    fn = rule if callable(rule) else RULES[rule]
    n = sum(len(y) for _, y in d["clients"])
    W, v = torch.zeros(C, 3), 0
    latest, pend, log, memory = [W.clone() for _ in range(K)], [None] * K, [], {}
    pts = [(0.0, accuracy(W, d["test"]))]
    in_pass = sched and tau &lt;= L

    def hand(p, t):
        nonlocal W, v
        u = {"k": p["k"], "group": group(p["k"]), "staleness": v - p["v"], "age_hours": t - p["t"], "w": p["w"].clone(),
             "base": p["base"].clone(), "W": W.clone(), "latest": [x.clone() for x in latest], "share": len(d["clients"][p["k"]][1]) / n,
             "visits_per_day": 24 / c["g"][p["k"]], "visits": [24 / g for g in c["g"]], "t": t, "memory": memory}
        new = fn(u, o)
        if new is not None:
            W, v = new.clone(), v + 1
        latest[p["k"]] = p["w"]
        log.append({"t": t, "k": p["k"], "staleness": u["staleness"], "age": u["age_hours"], "applied": new is not None})
        pts.append((t, accuracy(W, d["test"])))

    queue = []                                             # updates finished inside a pass, waiting for their moment
    for t, k in contact_list(c, H) + [(math.inf, None)]:
        while queue and queue[0]["ready"] &lt;= t:
            q = queue.pop(0)
            hand(q, q["ready"])
            pend[q["k"]] = None
        if k is None:
            break
        if pend[k] is not None and not pend[k]["in_pass"] and pend[k]["ready"] &lt;= t:
            hand(pend[k], t)
            pend[k] = None
        if pend[k] is None:
            p = {"k": k, "w": train(W, d["clients"][k]), "v": v, "base": W.clone(), "t": t, "ready": t + tau, "in_pass": in_pass}
            pend[k] = p
            if in_pass:
                j = len(queue)
                while j &gt; 0 and queue[j - 1]["ready"] &gt; p["ready"]:
                    j -= 1
                queue.insert(j, p)
    return {"pts": pts, "log": log, "W": W, "test": d["test"], "updates": len(log), "versions": v, "contacts": c}


# --- synchronous FedAvg (wait for all), as in Module 4 ---
def first_at(g, o, x):
    """The first contact at or after time x of a satellite with gap g and offset o."""
    return o if x &lt;= o else o + math.ceil((x - o) / g) * g

def run_sync(sched=False, tau=2 / 60, L=5 / 60, tied=True, grare=24, cs=21, H=14 * 24, **unused):
    """Each round every satellite takes the model at its first contact after the round starts and returns its
    update at the first contact after training (or, with scheduling and tau &lt;= L, at the end of training)."""
    d = make_data(tied)
    c = make_contacts(grare, cs)
    n = sum(len(y) for _, y in d["clients"])
    W, t0, rounds, log = torch.zeros(C, 3), 0.0, 0, []
    pts = [(0.0, accuracy(W, d["test"]))]
    in_pass = sched and tau &lt;= L
    while True:
        recv = [first_at(c["g"][k], c["o"][k], t0) for k in range(K)]
        ret = [recv[k] + tau if in_pass else first_at(c["g"][k], c["o"][k], recv[k] + tau) for k in range(K)]
        end = max(ret)
        if end &gt; H:
            break
        new = torch.zeros(C, 3)
        for k in range(K):
            new = new + len(d["clients"][k][1]) / n * train(W, d["clients"][k])
            log.append({"t": ret[k], "k": k, "staleness": 0, "age": ret[k] - recv[k], "applied": True})
        W, rounds, t0 = new, rounds + 1, end
        pts.append((end, accuracy(W, d["test"])))
    return {"pts": pts, "log": log, "W": W, "test": d["test"], "updates": len(log), "versions": rounds, "rounds": rounds, "contacts": c}

def run_one(rule, **setting):
    return run_sync(**setting) if rule == "sync" else run_async(rule, **setting)


# --- measures ---
def hours_to_stay(res, thr):
    """Hours until test accuracy reaches thr and stays there to the end of the run (None if it never settles)."""
    t = None
    for x, a in res["pts"]:
        if a &gt;= thr:
            t = x if t is None else t
        else:
            t = None
    return t

def late_window(res, H, win=48):
    """Accuracy over the last `win` hours of an H-hour run: time-weighted mean, lowest and highest."""
    a, s, lo, hi, p = H - win, 0.0, 1.0, 0.0, res["pts"]
    for i, (t, acc) in enumerate(p):
        t1, t2 = max(a, t), (min(H, p[i + 1][0]) if i + 1 &lt; len(p) else H)
        if t2 &gt; t1:
            s, lo, hi = s + acc * (t2 - t1), min(lo, acc), max(hi, acc)
    return {"mean": s / win, "lo": lo, "hi": hi}

def stale_by_group(res):
    """Mean staleness (server versions) and mean age (hours) of the updates from each orbit group."""
    s, a, n = [0.0] * 3, [0.0] * 3, [0] * 3
    for x in res["log"]:
        g = group(x["k"])
        s[g], a[g], n[g] = s[g] + x["staleness"], a[g] + x["age"], n[g] + 1
    return {"staleness": [s[g] / n[g] if n[g] else None for g in range(3)], "age": [a[g] / n[g] if n[g] else None for g in range(3)], "count": n}

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

def over_patterns(rule, n=5, first=21, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians and ranges."""
    H = setting.get("H", 14 * 24)
    runs = [run_one(rule, cs=first + i, **setting) for i in range(n)]
    late = [late_window(r, H) for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sg = [stale_by_group(r) for r in runs]
    return {"late_means": [x["mean"] for x in late], "late_median": median([x["mean"] for x in late]),
            "swing_median": median([x["hi"] - x["lo"] for x in late]), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "stale_medians": [median(v) if v else None for v in ([s["staleness"][g] for s in sg if s["staleness"][g] is not None] for g in range(3))],
            "age_medians": [median(v) if v else None for v in ([s["age"][g] for s in sg if s["age"][g] is not None] for g in range(3))],
            "updates_median": median([r["updates"] for r in runs])}


# --- Intermediate: the three guided experiments (median over contact patterns 1 to 5) ---
EXPERIMENTS = {
    "alpha": [("fedasync", dict(alpha=a)) for a in (0.1, 0.5, 0.9)],
    "discount": [("fedasync", dict(sf=f)) for f in ("const", "poly", "hinge")],
    "sched": [("fedsat", dict(sched=True, tau=m / 60)) for m in (2, 4, 10)],
}

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]


# --- Advanced: the design studio ---
def run_design(design, rule):
    """design: alpha, sf, sa, sb, sched, tau_min, pass_min, grare, tied, days. rule: "sync", "fedasync", "fedsat" or your own function."""
    return over_patterns(rule, alpha=design["alpha"], sf=design["sf"], sa=design["sa"], sb=design["sb"], sched=design["sched"],
                         tau=design["tau_min"] / 60, L=design["pass_min"] / 60, tied=design["tied"], grare=design["grare"], H=design["days"] * 24)

def buffered(u, o):
    """An example of your own rule, in the spirit of FedBuff: collect the changes of 3 updates
    (each satellite's new model minus the model it started from), then add their average."""
    buf = u["memory"].setdefault("buf", [])
    buf.append(u["w"] - u["base"])
    if len(buf) &lt; 3:
        return None                                        # keep the model as it is for now
    new = u["W"] + sum(buf) / len(buf)
    u["memory"]["buf"] = []
    return new


if __name__ == "__main__":
    pct = lambda a: f"{a * 100:.1f}%"
    base = dict(alpha=0.5, sf="const", sa=0.5, sb=4, tau=2 / 60, L=5 / 60, tied=True, grare=24, H=14 * 24)
    for name, rule, sched in (("synchronous FedAvg", "sync", False), ("FedAsync", "fedasync", False), ("FedSat", "fedsat", False),
                              ("FedSat with scheduling", "fedsat", True)):
        r = run_one(rule, cs=21, sched=sched, **base)
        late, sg, t = late_window(r, base["H"]), stale_by_group(r), hours_to_stay(r, .8)
        print(f"Section 4, {name}: last 2 days {pct(late['mean'])} (swing {pct(late['hi'] - late['lo'])}) | stays at 80% after",
              "never" if t is None else f"{t:.1f} h", "| class D", pct(class_accuracy(r["W"], r["test"])[3]),
              "| staleness by group", [round(s, 1) for s in sg["staleness"]])
    for key in EXPERIMENTS:
        print("Experiment", key, [(pct(r["late_median"]), pct(r["class_medians"][3]), r["hours80_median"]) for r in experiment(key)])
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 and 2, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> staleness, age, asynchronous server, mixing weight and predictive scheduling, and <b>recall</b> the order of events when an asynchronous server uses an update.</li>
<li><span class="bl">Understand</span><b>Explain</b> why a rarely seen satellite’s updates are stale even when it trains in two minutes, and <b>contrast</b> synchronous FedAvg, FedAsync and FedSat.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured timeline and training demo in sections 3 and 4. Each guided experiment asks for a prediction first, then takes the median over five contact patterns.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> a FedAsync mixing weight and a FedSat update by hand, and <b>predict</b> what α, a staleness discount and the training time change before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> a loss of accuracy into its causes: how often each satellite reports, how stale its updates are, and what data it holds.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read what else helps and the limits of this demo, then design your own server rule and schedule. The studio takes the median over five contact patterns and judges every run against synchronous FedAvg.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> a server rule and a schedule, and <b>write</b> your own rule in code for what the server does with an arriving update.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> your designs on accuracy, steadiness, hours to 80%, class D and staleness, then <b>justify</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 What makes an update stale</h2>
<p class="cap" style="margin:0 0 8px">Each time the server changes the global model, the model gets a new <b>version</b> number: 0 at the start, then 1, 2, 3 and so on. A satellite trains on the version it received. When its update reaches the server, the server may already have moved on, because other satellites have reported in the meantime. The <b>staleness</b> of the update is how many versions the server has moved since the satellite took the model:</p>
<div class="f">staleness of an update:     s   = v_now − v_taken
age of an update (hours):   age = t_hand-in − t_taken</div>
<p class="key"><b>Symbols.</b> <b>v_taken</b>: the version the satellite received. <b>v_now</b>: the server’s version when the update arrives. <b>t_taken</b> and <b>t_hand-in</b>: the times of the two passes, in hours from the start of the run. Staleness counts versions and age counts hours. They differ because versions pile up faster when many satellites are reporting. Age is the same idea as the <em>age of information</em> used for satellite networks: it grows by one second every second, and when a fresh update arrives it drops back to that update’s delay (Wang et al., 2026).</p>
<p class="cap"><b>Why a stale update can hurt.</b> An update is a step that was downhill for the model it started from. If the server has moved far since then, that step may point the wrong way for the current model, so stale updates “do not necessarily improve the objective function” (Matthiesen et al., 2024). The more versions in between, the larger the risk. On a satellite there is a second, quieter problem: the stalest updates come from the satellites seen least often, and those may hold data nobody else has (section 5).</p>
<h3 class="sub">Follow one rarely seen satellite</h3>
<div class="steps" id="steps" role="group" aria-label="Steps"><button type="button" class="st on">1 Takes the model</button><button type="button" class="st">2 Trains, then waits</button><button type="button" class="st">3 The server moves on</button><button type="button" class="st">4 Hands in</button></div>
<div class="lc-say"><span class="lk">What you’re seeing</span><p class="say" id="stepsay" role="status"></p></div>
<svg id="stepfig" style="max-width:760px" viewBox="0 0 560 210" role="img" aria-label="The server's version count growing while one rarely seen satellite waits for its next pass"></svg>
<div class="ctl"><button type="button" id="stepPrev">Back</button><button type="button" class="p" id="stepNext">Next</button></div>
<div class="lc" id="lcbox-m5step">
<p><span class="lk">Try</span>Press <b>Next</b> through the four stages and watch the server’s version line climb while the satellite is away.</p>
<p><span class="lk">Takeaway</span>Staleness is not caused by slow training. The satellite finished in minutes, then waited a whole revisit gap for its next pass while the other satellites kept moving the model on.</p>
</div>
<p class="cap">The figure is the FedSat run of section 4 on contact pattern 1, with 2 minutes of training and no scheduling. Gray bars are the satellite’s passes; the gray line is the server’s version, which rises by one with every update it uses. The satellite hands in at the same pass where it takes the next model, which is the “overlap the two contacts” idea of Module 4, section 5.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Where the numbers in this figure come from: the first update of a rarely seen satellite in the FedSat run.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def contact_list(c, H):
    """Every contact before H hours, in time order: (t, k)."""
    ev = []
    for k in range(K):
        j = 0
        while c["o"][k] + j * c["g"][k] &lt; H:
            ev.append((c["o"][k] + j * c["g"][k], k))
            j += 1
    return sorted(ev)

def stale_by_group(res):
    """Mean staleness (server versions) and mean age (hours) of the updates from each orbit group."""
    s, a, n = [0.0] * 3, [0.0] * 3, [0] * 3
    for x in res["log"]:
        g = group(x["k"])
        s[g], a[g], n[g] = s[g] + x["staleness"], a[g] + x["age"], n[g] + 1
    return {"staleness": [s[g] / n[g] if n[g] else None for g in range(3)], "age": [a[g] / n[g] if n[g] else None for g in range(3)], "count": n}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-stale1-state"></pre></details></div>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Three ways to use an update</h2>
<p class="cap" style="margin:0 0 8px">An asynchronous server changes the global model whenever an update arrives, which lets satellites keep working while they are out of contact instead of waiting for a round to close (Matthiesen et al., 2024). There are many ways to do that. This module compares the two that the satellite literature discusses, FedAsync and FedSat, with the synchronous baseline of Module 4.</p>
<div class="loop l3">
<div><b>Synchronous FedAvg (wait for all)</b>As in Module 4: the server sends one version to every satellite, waits until every update is back, then takes their n<sub>k</sub>/n average. Every update starts from the current version, so staleness is always 0. The price is the waiting: a round lasts as long as the slowest satellite needs.</div>
<div><b>FedAsync (mix in each update)</b>From Xie, Koyejo and Gupta (2019). Each arriving model w is mixed into the global model: W ← (1 − α<sub>t</sub>)·W + α<sub>t</sub>·w. The mixing weight is α<sub>t</sub> = α·s(staleness), with α between 0 and 1 and a staleness function s that can shrink it for old updates: <em>constant</em> s = 1; <em>polynomial</em> s = (staleness + 1)<sup>−a</sup>; <em>hinge</em> s = 1 up to b versions, then 1 / (a·(staleness − b) + 1).</div>
<div><b>FedSat (replace that satellite’s share)</b>From Razmi et al. (2022), designed for satellites. The server keeps the latest model from every satellite, and the global model is their average weighted by data share n<sub>k</sub>/n. A model arriving from satellite k replaces only that satellite’s previous one: W ← W + (n<sub>k</sub>/n)·(w<sub>k,new</sub> − w<sub>k,previous</sub>). A satellite that reports rarely keeps its full share; its share is just older.</div>
</div>
<div class="rf"><svg id="rf1" viewBox="0 0 240 150" role="img" aria-label="Synchronous FedAvg waits for every satellite"></svg><svg id="rf2" viewBox="0 0 240 150" role="img" aria-label="FedAsync mixes each arriving model into the global model"></svg><svg id="rf3" viewBox="0 0 240 150" role="img" aria-label="FedSat replaces one satellite's share"></svg></div>
<div class="lg" id="rfl"></div>
<p class="cap">In the boxes, each square is one of the 12 satellites, colored by the class it holds when the data is tied to the orbit (as in Module 4): six often-seen satellites hold A or B, three sometimes-seen hold C, and the three rarely seen hold D. FedAsync’s paper also has each satellite solve a regularized local problem that stays near the model it received, like FedProx in Module 3; this demo uses plain local training for all three rules so that only the server’s rule differs.</p>
<p><b>Why class D is the one to watch.</b> A, B, C and D are the four classes of Module 3’s classification problem: four clusters of points that stand in for four kinds of image. With the data tied to the orbit, only the three rarely seen satellites, S10 to S12, hold class D, so no other satellite can teach the global model what a D looks like. That makes accuracy on class D this module’s test of whether a server rule keeps the rarely seen satellites in the model. It ends near 7% with FedAsync and near 87% with FedSat (section 5), which is about the best any model can do on this problem, because the clusters overlap. Class D also explains the 80% mark used throughout the module. The test set has 250 points of each class, so a model that never recognizes D scores at most 75% overall, even if it is perfect on A, B and C. A run can settle at 80% only after it has learned class D.</p>
<h3 class="sub">FedAsync and FedSat in more depth</h3>
<p>Both rules are asynchronous: there are no rounds, and the server changes the global model W the moment a satellite hands in a model. They differ in two things: what the server keeps between arrivals, and how much one arrival is allowed to change W. To compare them, follow the same four arrivals under each rule: rarely seen satellite S10 hands in its model, then the often-seen satellites S1, S2 and S3 report one after another. All 12 satellites hold 50 images, so each one’s data share n<sub>k</sub>/n is 1/12.</p>
<p><b>FedAsync: one model, mixed at every arrival.</b> The server keeps only the global model W. When a satellite’s model w arrives, the server moves W part of the way toward it: W ← (1 − α<sub>t</sub>)·W + α<sub>t</sub>·w. With this page’s default α = 0.5 and no staleness discount, the new W is half the old W and half the arriving model.</p>
<ul>
<li>S10 arrives: W becomes half the old W and half S10’s model, so S10’s model makes up 50% of W.</li>
<li>S1 arrives: everything already in W is halved, S10’s part included. S10 now makes up 25%, S1 50%.</li>
<li>S2 arrives: S10 12.5%, S1 25%, S2 50%.</li>
<li>S3 arrives: S10 6.25%, and it halves again with every later arrival.</li>
</ul>
<p>In general, a model that arrived j updates ago makes up α(1 − α)<sup>j</sup> of W, so W is mostly the last few arrivals: at α = 0.5 the last two make up 75% of it. That keeps W current, and the server never stores more than one model. The cost is that a satellite’s influence depends on how often it reports, not on how much data it holds. With a staleness discount, α<sub>t</sub> is smaller for an older update, so that update enters W with less than half the weight.</p>
<p><b>FedSat: one slot per satellite, averaged.</b> The server keeps a slot for each of the 12 satellites, holding that satellite’s latest model, and W is always their average weighted by data share: W = Σ<sub>k</sub> (n<sub>k</sub>/n)·w<sub>k</sub>. When satellite k hands in a model, only slot k is replaced, and W moves by (n<sub>k</sub>/n)·(w<sub>k,new</sub> − w<sub>k,previous</sub>). Both models in that difference are satellite k’s own: w<sub>k,new</sub> is the model it has just handed in, and w<sub>k,previous</sub> is the one it handed in at its last pass, which slot k held until now. The other 11 slots do not enter the update at all. The formula is only a shortcut: averaging all 12 slots again after the swap gives the same W.</p>
<p>In the same pass, right after handing in, satellite k takes a copy of the new W and trains on that, not on its own previous model. That copy already contains every other satellite’s latest work, as well as the model satellite k has just handed in. This is how knowledge travels between satellites: a satellite never sees another satellite’s model, only the average, but every time it takes W it starts from everyone’s latest work. (With scheduling, described in the next box, a satellite instead takes W at the start of a pass and hands in its model before the pass ends.) The same four arrivals:</p>
<ul>
<li>S10 arrives: slot 10 now holds S10’s new model, which makes up 1/12 ≈ 8.3% of W. S10 then takes a copy of this W, which holds the latest models of all 12 satellites, its own included, and trains on it until its next pass.</li>
<li>S1, S2 and S3 arrive: each replaces only its own slot and takes the new W, which already includes S10’s class D work. Slot 10 is untouched, so S10 still makes up 8.3%.</li>
</ul>
<p>S10 keeps that 8.3% until its next pass, when its newer model replaces the old one. Reporting more often refreshes a satellite’s slot; it never enlarges it. So W is always the same n<sub>k</sub>/n average that synchronous FedAvg takes, except that FedSat does not wait for every model to be fresh. This is what the FedSat box above means: a satellite that reports rarely keeps its full share (8.3% here), but its share is just older. The server needs room for one model per satellite, which is easy on the ground.</p>
<p><b>Following one update.</b> The table and chart continue the example: how much of S10’s model is in W as more updates from other satellites arrive. FedAsync starts S10 at a much larger weight than FedSat, falls below FedSat’s 8.3% after the third arrival, and keeps halving.</p>
<div class="two">
<div class="scroll"><table class="wrap">
<tr><th>Updates since S10 reported</th><th>S10’s weight in FedAsync</th><th>S10’s weight in FedSat</th></tr>
<tr><td>0</td><td>50%</td><td>1/12 ≈ 8.3%</td></tr>
<tr><td>1</td><td>25%</td><td>8.3%</td></tr>
<tr><td>2</td><td>12.5%</td><td>8.3%</td></tr>
<tr><td>3</td><td>6.25%</td><td>8.3%</td></tr>
<tr><td>5</td><td>1.6%</td><td>8.3%</td></tr>
<tr><td>10</td><td>0.05%</td><td>8.3%</td></tr>
</table></div>
<div><svg id="fsw" viewBox="0 0 360 200" role="img" aria-label="Weight of S10’s model in the global model against the number of later updates: FedAsync halves at each update, FedSat stays at one twelfth"></svg><div class="lg" id="fswl"></div></div>
</div>
<p>In this module about 3.7 updates arrive every hour, and about 100 come in between two reports from the same rarely seen satellite. Under FedAsync, S10’s model is down to under 0.1% of W after 10 of them, less than 3 hours, and gone long before S10 reports again. That is why class D, which only the rarely seen satellites hold, ends near 7% with FedAsync but near 87% with FedSat (section 5).</p>
<p><b>The price FedSat pays: older shares.</b> S10 trained the model in its slot from the global model it downloaded at its previous pass, about a day before it handed the model in; section 5 measures the rarely seen satellites’ updates at about 95 versions stale. That model then stays in W unchanged until S10’s next pass, so W mixes current models with one that started from an out-of-date version. In this simulation that costs fewer hours than you might expect. FedSat takes about 40 hours to settle at 80% mainly because, without scheduling, a satellite’s first pass is only a pickup: it takes the model but has nothing to hand in yet. Class D therefore first reaches W at the rarely seen satellites’ second pass, a day or more into the run. With scheduling (the next box), FedSat settles after about 11 hours, because class D arrives at their first pass and every update is fresh. Making every update fresh while class D still waited for the second pass would save only about 3 hours.</p>
<p class="cap">In short: FedAsync keeps the model current but lets the satellites that report most often outvote the rest. FedSat lets every satellite count by its data, but a rarely seen satellite’s vote can be a day or more old.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The two asynchronous server rules and the staleness discount.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def discount(s, f="const", a=0.5, b=4):
    """FedAsync's staleness discount: constant, polynomial (s + 1)^-a, or hinge (1 up to b, then 1 / (a(s - b) + 1))."""
    if f == "poly":
        return (s + 1) ** -a
    if f == "hinge":
        return 1.0 if s &lt;= b else 1 / (a * (s - b) + 1)
    return 1.0

def fed_async(u, o):
    """FedAsync: W &lt;- (1 - a) W + a w, with a = alpha * s(staleness)."""
    a = o["alpha"] * discount(u["staleness"], o["sf"], o["sa"], o["sb"])
    return (1 - a) * u["W"] + a * u["w"]

def fed_sat(u, o):
    """FedSat: the global model is the n_k / n average of every satellite's latest model, so an arriving
    model replaces that satellite's previous one: W &lt;- W + (n_k / n)(w_new - w_previous)."""
    return u["W"] + u["share"] * (u["w"] - u["latest"][u["k"]])</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-rules-state"></pre></details></div>
</section>

<section class="box sec" id="s2b" data-lv="1">
<h2>Scheduling: choosing when to take the model</h2>
<p>Without scheduling, a satellite takes the newest model at one pass, trains while out of contact, and hands in at its next pass, so its update is about one revisit gap old by the time it arrives. The satellite cannot avoid that wait. It can only choose what it carries through it:</p>
<ul>
<li><b>Without scheduling</b> it carries a finished model that keeps going out of date while the other satellites move the server on.</li>
<li><b>With scheduling</b> it carries nothing. After handing in, it does not take the model. It sits idle, takes the newest model at the start of its next pass, trains while still in view, and hands in before that pass ends. Its update is then only minutes old.</li>
</ul>
<p>The satellite can plan this because orbits are predictable: it knows in advance when its next pass starts and how long it lasts. <b>Predictive scheduling</b> (Razmi et al., 2022) uses that. At each pass the satellite checks whether a whole local training run would fit inside its <em>next</em> pass. If it would, it waits as above. If it would not, it takes the model now and trains between passes, as without scheduling. Either way it trains once and hands in once per pass, so waiting costs no updates; it changes only which version each update starts from.</p>
<svg id="schedfig" viewBox="0 0 560 176" role="img" aria-label="Two timelines: without scheduling the update waits a full revisit gap; with scheduling it is trained and handed in within one pass"></svg>
<h3 class="sub">Why the paper saw a big gain, a smaller one and none</h3>
<p>The technique works only when training fits inside a pass. The paper’s simulation had 10 satellites in 10 orbits, five at 500 km and five at 2000 km, a ground station in Bremen with a 10° minimum elevation, and a ResNet-18 trained on the CIFAR image dataset. The five low satellites held five of the labels and the five high ones held the other five.</p>
<ul>
<li><b>30 seconds of training:</b> FedSat took 48 hours to reach about 62% test accuracy. With scheduling it reached that accuracy in 16 hours, three times faster.</li>
<li><b>15 minutes:</b> scheduling still noticeably improved accuracy.</li>
<li><b>30 minutes:</b> FedSat performed the same with and without scheduling, because the satellites had to train between passes anyway.</li>
</ul>
<p>The length of a pass explains the pattern. With a 10° minimum elevation, even a pass straight over the ground station lasts at most about 7 minutes at 500 km and about 22 minutes at 2000 km, and most passes are shorter. So 30 seconds fits in almost every pass. 15 minutes fits only in the longer passes of the 2000 km satellites and never in a 500 km pass, so only some updates get fresher. 30 minutes fits in no pass, so the rule always falls back to training between passes.</p>
<p class="cap">In this module every pass lasts 5 minutes, as in Module 2, and training takes 2 minutes unless you change it. Read the 2 minutes as a small on-board run like the first case below: the module’s 12-number model would in practice train in a fraction of a second.</p>
<h3 class="sub">Does training ever fit inside a pass?</h3>
<p>Passes are short: a satellite in low Earth orbit passes over a ground station 4 to 6 times a day, for up to 7 minutes each time (Chabra et al., 2026). A full deep network trained for several local epochs on a satellite’s processor can easily take longer than that, and then scheduling has nothing to offer, as in the paper’s 30-minute case. Training fits in two situations.</p>
<ul>
<li><b>Only a small part of the model is trained on board.</b> One of the first demonstrations of training in orbit (Růžička et al., 2023) trained a one-layer cloud classifier with 129 trainable numbers on top of a frozen encoder that had been trained on the ground, using 1,305 image tiles. One epoch took 0.091 seconds on average, so thousands of epochs would fit in a 7-minute pass. In federated terms, the large encoder stays fixed and the satellites federate only the small part they train. Training is fast because only a small part is trained, not because the hardware is powerful.</li>
<li><b>The window is not a single ground pass.</b> Links between satellites give hundreds to thousands of chances to communicate each day, against 4 to 6 ground-station passes (Chabra et al., 2026). With them, the training can be sized to the time until the next global update rather than to one pass (Razmi et al., 2024; see section 6). Higher orbits also give longer passes, up to about 22 minutes at 2000 km.</li>
</ul>
<p>When training does not fit, the satellite trains between passes, its update is about one revisit gap old again, and scheduling changes nothing. Section 6 describes what can be done instead.</p>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 and 2. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Put the steps of one FedAsync update in order</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which server rule does each statement describe?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “Training takes only 2 minutes. Why are the rarely seen satellite’s updates so stale?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> Without scheduling, the satellite takes the model at one pass and can hand in its update only at its next pass, about one revisit gap later (about 24 hours here). During that wait the other satellites keep reporting, and every update they hand in moves the server to a new version, about 95 of them in this demo. So the staleness comes from the wait between passes, not from the training time. Scheduling removes most of it by having the satellite take the model at the start of the same pass in which it hands in.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said the update can only be handed in at a later pass, about one revisit gap later.</label>
<label><input type="checkbox"> I said the server moves on because other satellites keep reporting.</label>
<label><input type="checkbox"> I said the 2 minutes of training are not the cause, and that taking the model later (scheduling) helps.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec nw" id="s3" data-lv="2">
<h2>3 Staleness on the timeline</h2>
<p class="cap" style="margin:0 0 8px">The 12 satellites, groups and contact patterns of Module 4: <em>often seen</em> (6 satellites, revisit gaps near 2 hours), <em>sometimes</em> (3 satellites, near 6 hours) and <em>rarely</em> (3 satellites, with the gap you set). Each satellite’s gap is its group’s value times a random factor between 0.8 and 1.2, and its first pass is random. The server is asynchronous (FedSat), so its version rises with every update. Each arc runs from the pass where a satellite took the model to the pass where it handed in, colored by how stale the update was. The first 48 hours are shown.</p>
<svg id="tl5" style="max-width:720px" viewBox="0 0 560 360" role="img" aria-label="Arcs from taking the model to handing in, for 12 satellites over 48 hours, colored by staleness"></svg>
<div class="lg" id="tl5l"></div>
<div class="two" style="margin-top:8px">
<div>
<div class="sl v"><label for="g5">Revisit gap of the rarely seen group</label><input id="g5" type="range" min="6" max="48" step="1" value="24"><output></output></div>
<div class="sl v"><label for="t5">Training time τ</label><input id="t5" type="range" min="1" max="30" step="1" value="2"><output></output></div>
<div class="sl v"><label for="p5">Pass length</label><input id="p5" type="range" min="2" max="15" step="1" value="5"><output></output></div>
<div class="inl"><label><input type="checkbox" id="sch5"> Predictive scheduling (train inside the pass when it fits)</label></div>
<div class="ctl"><button type="button" id="ncp5">New contact pattern</button></div>
</div>
<div>
<p class="cap" style="margin:0 0 2px"><b>Mean staleness</b> over 14 days (versions)</p>
<svg id="stb" viewBox="0 0 360 110" role="img" aria-label="Mean staleness by group"></svg>
<p class="cap" style="margin:6px 0 2px"><b>Mean age</b> over 14 days</p>
<svg id="agb" viewBox="0 0 360 110" role="img" aria-label="Mean age by group"></svg>
</div>
</div>
<div class="lc" id="lcbox-m5tl">
<p><span class="lk">Try</span>Raise the <b>Revisit gap of the rarely seen group</b>. Then turn on <b>Predictive scheduling</b>, and finally make <b>Training time τ</b> longer than the <b>Pass length</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="tlnote"></span></p>
<p><span class="lk">Takeaway</span>Without scheduling, an update’s age is set by the satellite’s revisit gap, not by its training time. Training inside the pass removes that wait entirely, but only when training is shorter than the pass.</p>
</div>

<p class="cap"><b>Reading the figure.</b> Without scheduling an often-seen satellite’s update is about 2 hours old and a rarely seen one’s about a day old, whatever the training time, because each must wait for its next pass. Staleness is larger for the rarely seen group in versions too, because many updates from the others arrive during its long wait. Turn on scheduling with training shorter than the pass and every arc shrinks to a dot. Make training longer than the pass and scheduling no longer applies.</p>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: regular passes of equal length, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The contact pattern, the list of passes, and the staleness measures of the asynchronous run.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def make_contacts(grare, cs):
    """Contact pattern cs: each gap is the group's gap times 0.8 to 1.2, and each offset is random within one gap."""
    r = rng(cs)
    base = [GFREQ, GMED, grare]
    g, o = [], []
    for k in range(K):
        gk = base[group(k)] * (0.8 + 0.4 * r())
        ok = r() * gk
        g.append(gk)
        o.append(ok)
    return {"g": g, "o": o}

def contact_list(c, H):
    """Every contact before H hours, in time order: (t, k)."""
    ev = []
    for k in range(K):
        j = 0
        while c["o"][k] + j * c["g"][k] &lt; H:
            ev.append((c["o"][k] + j * c["g"][k], k))
            j += 1
    return sorted(ev)

def stale_by_group(res):
    """Mean staleness (server versions) and mean age (hours) of the updates from each orbit group."""
    s, a, n = [0.0] * 3, [0.0] * 3, [0] * 3
    for x in res["log"]:
        g = group(x["k"])
        s[g], a[g], n[g] = s[g] + x["staleness"], a[g] + x["age"], n[g] + 1
    return {"staleness": [s[g] / n[g] if n[g] else None for g in range(3)], "age": [a[g] / n[g] if n[g] else None for g in range(3)], "count": n}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-stale-state"></pre></details></div>
</section>

<section class="box sec nw" id="s4" data-lv="2">
<h2>4 Train with late updates</h2>
<p class="cap" style="margin:0 0 8px" id="cur5"></p>
<p class="cap" style="margin:0 0 8px">The same contacts, now trained for 14 days from an untrained model with each of the three server rules. Each satellite holds 50 images of Module 3’s classification problem and trains E = 20 local steps with η = 0.5 for each update, as in Module 4. The switch decides whether a satellite’s data depends on how often it is seen. <b>On:</b> the often-seen satellites hold A and B, the sometimes-seen hold C and the rarely seen hold D. <b>Off:</b> every satellite holds a random mix of all four classes.</p>
<div class="ctl" role="group" aria-label="Time range" style="margin:0 0 8px"><button type="button" id="vAll" class="p">All 14 days</button><button type="button" id="v72">First 3 days</button></div>
<div class="two">
<div>
<svg id="cv5" viewBox="0 0 360 200" role="img" aria-label="Test accuracy against hours for synchronous FedAvg, FedAsync and FedSat"></svg>
<div class="lg" id="cv5l"></div>
</div>
<div>
<div class="sl v"><label for="a5">FedAsync mixing α</label><input id="a5" type="range" min="0.05" max="1" step="0.05" value="0.5"><output></output></div>
<div class="inl" style="margin-top:10px"><label for="sf5">FedAsync staleness discount</label><select id="sf5"><option value="const">constant (none)</option><option value="poly">polynomial, a = 0.5</option><option value="hinge">hinge, a = 0.5, b = 4</option></select></div>
<div class="inl"><label><input type="checkbox" id="tied5" checked> Data depends on the orbit group (class D only on the rarely seen satellites)</label></div>
<p class="cap" style="margin:10px 0 2px"><b>Accuracy on each class</b> at the end of the run</p>
<svg id="cb5" viewBox="0 0 360 190" role="img" aria-label="Accuracy on each class for the three server rules"></svg>
</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="tb5"></table></div>
<div class="lc" id="lcbox-m5run">
<p><span class="lk">Try</span>Switch between <b>All 14 days</b> and <b>First 3 days</b>, and compare the three curves and the class bars. Lower <b>FedAsync mixing α</b> to 0.1, try the <b>polynomial</b> and <b>hinge</b> discounts, then turn off <b>Data depends on the orbit group</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v5"></span></p>
<p><span class="lk">Takeaway</span>Asynchronous updates are fast but not automatically fair. FedAsync lets the satellites that report most often dominate the model, and discounting stale updates makes that worse when the rarely seen satellites hold unique data. FedSat keeps one share per satellite, so every satellite counts in proportion to its data.</p>
</div>

<p class="cap"><b>Reading the results.</b> The curves are drawn against hours, because the clock is what contact windows change. FedAsync’s curve is a thin line that jumps at every update; <em>Last 2 days</em> gives its time-weighted mean with the lowest and highest values. <em>Stays ≥ 80% after</em> is the hour at which accuracy reaches 80% and never drops below it again. The best any rule can do on this problem is about 87%.</p>
<h3 class="sub">All 14 days or the first 3 days</h3>
<p>The two buttons above the chart answer different questions. <b>All 14 days</b> shows where each rule ends up: the <em>Last 2 days</em> column is the accuracy it settles at. <b>First 3 days</b> shows how fast it reaches that level, and that is where staleness and scheduling make most of their difference. With the defaults, FedSat and synchronous FedAvg both end near 87%, but after the first day FedSat is already near 68% while synchronous FedAvg is still at its starting 25%, because its first round has not ended.</p>
<p>Why the early days matter most: what makes a stale update wrong is not how many versions old it is but how far the global model has moved since the satellite took its copy. Early on, every update changes W substantially, so a model built on a copy 95 versions old, the typical age of a rarely seen update, started from a quite different model. Later each update barely changes W, so 95 versions back is almost the same model. With the defaults (FedSat, median of contact patterns 1 to 5):</p>
<div class="scroll"><table class="wrap">
<tr><th>Part of the run</th><th>How much W changes over 95 versions, relative to its size</th></tr>
<tr><td>Hours 24–48</td><td>about 51%</td></tr>
<tr><td>Hours 48–96</td><td>about 30%</td></tr>
<tr><td>Days 5–7</td><td>about 6.5%</td></tr>
<tr><td>Week 2</td><td>about 1.8%</td></tr>
</table></div>
<p>So the same staleness is a large error on day 2 and almost none in week 2. Both of scheduling’s effects, class D arriving at the first pass and fresher updates, fall in the first days, so scheduling changes when FedSat settles at 80%, not where it ends. The scheduling paper reports its gain the same way, as the time to reach an accuracy. Two cautions. With noisy SGD updates and a fixed learning rate, staleness can also leave a higher final error: asynchronous SGD can converge quickly but to a higher error floor than synchronous SGD (Dutta et al., 2018), which this simulation does not show. And FedAsync’s gap does not close with time, because its problem is how often each satellite reports, not how old its updates are.</p>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: simulated on the lesson’s simple model, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The asynchronous and synchronous runs, and the measures in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_async(rule="fedsat", alpha=0.5, sf="const", sa=0.5, sb=4, sched=False, tau=2 / 60, L=5 / 60,
              tied=True, grare=24, cs=21, H=14 * 24):
    """At each contact a satellite hands in its finished update (if any), then takes the current model.
    Without scheduling it trains offline and hands in at a later contact. With scheduling, when training
    fits inside one pass (tau &lt;= L), it takes the model at the start of the pass, trains while in view and
    hands in tau later in the same pass. rule: "fedasync", "fedsat" or your own function rule(u, o)."""
    o = dict(alpha=alpha, sf=sf, sa=sa, sb=sb)
    d = make_data(tied)
    c = make_contacts(grare, cs)
    fn = rule if callable(rule) else RULES[rule]
    n = sum(len(y) for _, y in d["clients"])
    W, v = torch.zeros(C, 3), 0
    latest, pend, log, memory = [W.clone() for _ in range(K)], [None] * K, [], {}
    pts = [(0.0, accuracy(W, d["test"]))]
    in_pass = sched and tau &lt;= L

    def hand(p, t):
        nonlocal W, v
        u = {"k": p["k"], "group": group(p["k"]), "staleness": v - p["v"], "age_hours": t - p["t"], "w": p["w"].clone(),
             "base": p["base"].clone(), "W": W.clone(), "latest": [x.clone() for x in latest], "share": len(d["clients"][p["k"]][1]) / n,
             "visits_per_day": 24 / c["g"][p["k"]], "visits": [24 / g for g in c["g"]], "t": t, "memory": memory}
        new = fn(u, o)
        if new is not None:
            W, v = new.clone(), v + 1
        latest[p["k"]] = p["w"]
        log.append({"t": t, "k": p["k"], "staleness": u["staleness"], "age": u["age_hours"], "applied": new is not None})
        pts.append((t, accuracy(W, d["test"])))

    queue = []                                             # updates finished inside a pass, waiting for their moment
    for t, k in contact_list(c, H) + [(math.inf, None)]:
        while queue and queue[0]["ready"] &lt;= t:
            q = queue.pop(0)
            hand(q, q["ready"])
            pend[q["k"]] = None
        if k is None:
            break
        if pend[k] is not None and not pend[k]["in_pass"] and pend[k]["ready"] &lt;= t:
            hand(pend[k], t)
            pend[k] = None
        if pend[k] is None:
            p = {"k": k, "w": train(W, d["clients"][k]), "v": v, "base": W.clone(), "t": t, "ready": t + tau, "in_pass": in_pass}
            pend[k] = p
            if in_pass:
                j = len(queue)
                while j &gt; 0 and queue[j - 1]["ready"] &gt; p["ready"]:
                    j -= 1
                queue.insert(j, p)
    return {"pts": pts, "log": log, "W": W, "test": d["test"], "updates": len(log), "versions": v, "contacts": c}

def run_sync(sched=False, tau=2 / 60, L=5 / 60, tied=True, grare=24, cs=21, H=14 * 24, **unused):
    """Each round every satellite takes the model at its first contact after the round starts and returns its
    update at the first contact after training (or, with scheduling and tau &lt;= L, at the end of training)."""
    d = make_data(tied)
    c = make_contacts(grare, cs)
    n = sum(len(y) for _, y in d["clients"])
    W, t0, rounds, log = torch.zeros(C, 3), 0.0, 0, []
    pts = [(0.0, accuracy(W, d["test"]))]
    in_pass = sched and tau &lt;= L
    while True:
        recv = [first_at(c["g"][k], c["o"][k], t0) for k in range(K)]
        ret = [recv[k] + tau if in_pass else first_at(c["g"][k], c["o"][k], recv[k] + tau) for k in range(K)]
        end = max(ret)
        if end &gt; H:
            break
        new = torch.zeros(C, 3)
        for k in range(K):
            new = new + len(d["clients"][k][1]) / n * train(W, d["clients"][k])
            log.append({"t": ret[k], "k": k, "staleness": 0, "age": ret[k] - recv[k], "applied": True})
        W, rounds, t0 = new, rounds + 1, end
        pts.append((end, accuracy(W, d["test"])))
    return {"pts": pts, "log": log, "W": W, "test": d["test"], "updates": len(log), "versions": rounds, "rounds": rounds, "contacts": c}

def hours_to_stay(res, thr):
    """Hours until test accuracy reaches thr and stays there to the end of the run (None if it never settles)."""
    t = None
    for x, a in res["pts"]:
        if a &gt;= thr:
            t = x if t is None else t
        else:
            t = None
    return t

def late_window(res, H, win=48):
    """Accuracy over the last `win` hours of an H-hour run: time-weighted mean, lowest and highest."""
    a, s, lo, hi, p = H - win, 0.0, 1.0, 0.0, res["pts"]
    for i, (t, acc) in enumerate(p):
        t1, t2 = max(a, t), (min(H, p[i + 1][0]) if i + 1 &lt; len(p) else H)
        if t2 &gt; t1:
            s, lo, hi = s + acc * (t2 - t1), min(lo, acc), max(hi, acc)
    return {"mean": s / win, "lo": lo, "hi": hi}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-run-state"></pre></details></div>
</section>

<section class="box sec" id="s5" data-lv="2">
<h2>5 Why fast is not the same as fair here</h2>
<p class="cap" style="margin:0 0 8px">With the defaults and the switch on, FedAsync never settles at 80% and learns class D poorly, while FedSat ends as accurate as waiting for all. The numbers below are medians over contact patterns 1 to 5 (rarely seen gap 24 hours, 2 minutes of training, 5-minute passes, 14 days).</p>
<div class="loop l2">
<div><b>How often each satellite reports</b>Over 14 days the six often-seen satellites hand in about 1,030 of the 1,250 updates (about 74 a day), the three rarely seen about 36 (fewer than 3 a day). FedAsync mixes in every arrival with the same α, so the global model mostly reflects the last few updates, and those nearly always come from satellites holding A or B. Its accuracy swings by about 25 points and class D ends near 7%.</div>
<div><b>How stale the updates are</b>The rarely seen satellites’ updates are about 95 versions stale, the often-seen about 6. Staleness is not the main cause here, though: with scheduling, staleness drops to almost 0 and FedAsync still ends near 70% with class D near 21%. Most of the damage comes from who reports how often.</div>
<div><b>Discounting stale updates backfires</b>A staleness discount gives old updates less weight, which sounds safe. But the stalest updates are exactly the ones from the rarely seen satellites that hold class D. With the polynomial discount class D fell from about 7% to 2%, and with the hinge to 0%. The FedSat paper uses a hinge for FedAsync that does not discount the staleness no satellite can avoid, up to about one orbital period.</div>
<div><b>One share per satellite</b>FedSat gives every satellite a fixed n<sub>k</sub>/n share of the average. Reporting more often refreshes that share; it does not enlarge it. So FedSat ends near 87%, as waiting for all does, and settles at 80% after about 40 hours instead of 44. With scheduling it settles after about 11 hours, because the rarely seen satellites deliver class D at their first pass instead of their second.</div>
</div>
<p class="cap"><b>The effect depends on the data.</b> With the switch off, every update teaches the same mix of classes, so listening mostly to the often-seen satellites costs nothing. FedAsync and FedSat then both reach 80% and stay there after about 2 hours, against about 44 hours when waiting for all. In this simulation, asynchrony is a clear win when data is similar everywhere, and a risk when what a satellite holds depends on its orbit.</p>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one thing and runs it on contact patterns 1 to 5; the table shows medians and the chart shows pattern 1. Everything else stays at the defaults: data tied to the orbit, rarely seen gap 24 hours, 2 minutes of training, 5-minute passes, 14 days.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">FedAsync with α = 0.5 and the polynomial discount with a = 0.5. An update arrives 15 versions stale. What mixing weight α<sub>t</sub> does it get?</label><input id="q1" type="number" step="any" inputmode="decimal"> <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">FedSat with 12 satellites holding the same number of images (n<sub>k</sub>/n = 1/12). One weight of the global model is 0.90. A satellite’s previous model had 0.30 there, and its new model has 0.66. What is that weight after the update?</label><input id="q2" type="number" step="any" inputmode="decimal"> <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="alpha">FedAsync: α = 0.1, 0.5 or 0.9</option><option value="discount">FedAsync: constant, polynomial or hinge discount</option><option value="sched">FedSat with scheduling: training 2, 4 or 10 minutes</option></select></div>
<p style="font-size:14px;margin:10px 0 0"><b>Predict first.</b> <span id="labq"></span></p>
<div class="inl" id="labopts" role="radiogroup" aria-label="Your prediction"></div>
<div class="ctl"><button type="button" class="p" id="labrun">Run the experiment</button></div>
<p class="cap noc" id="labmsg" role="status"></p>
<div id="labout" hidden>
<div class="two" style="margin-top:10px">
<div><svg id="labc" viewBox="0 0 360 200" role="img" aria-label="Chart of the experiment results"></svg><div class="lg" id="labl"></div></div>
<div><div class="scroll"><table class="wrap" id="labtbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="labver" role="status"></p></div>
</div>
<p class="cap"><b>Why.</b> <span id="labwhy"></span></p>
<p class="cap est" style="margin:2px 0 0;font-style:italic">Not exact: simulated on the lesson’s simple model, shown to illustrate a trend.</p>
</div>
</div>
<div class="act"><h3><span class="bl">Analyze</span>Break the result down into its causes</h3><div id="bill"></div></div>
<div class="dv"><b>Developer view</b> <span class="cap">The experiment runner: each setting on five contact patterns, and the medians in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def over_patterns(rule, n=5, first=21, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians and ranges."""
    H = setting.get("H", 14 * 24)
    runs = [run_one(rule, cs=first + i, **setting) for i in range(n)]
    late = [late_window(r, H) for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sg = [stale_by_group(r) for r in runs]
    return {"late_means": [x["mean"] for x in late], "late_median": median([x["mean"] for x in late]),
            "swing_median": median([x["hi"] - x["lo"] for x in late]), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "stale_medians": [median(v) if v else None for v in ([s["staleness"][g] for s in sg if s["staleness"][g] is not None] for g in range(3))],
            "age_medians": [median(v) if v else None for v in ([s["age"][g] for s in sg if s["age"][g] is not None] for g in range(3))],
            "updates_median": median([r["updates"] for r in runs])}

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

EXPERIMENTS = {
    "alpha": [("fedasync", dict(alpha=a)) for a in (0.1, 0.5, 0.9)],
    "discount": [("fedasync", dict(sf=f)) for f in ("const", "poly", "hinge")],
    "sched": [("fedsat", dict(sched=True, tau=m / 60)) for m in (2, 4, 10)],

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s6" data-lv="3">
<h2>6 What else helps</h2>
<div class="loop l2">
<div><b>Do not punish staleness nobody can avoid</b>In FedSat’s paper, no update can be fresher than about one orbital period, so the hinge used for FedAsync keeps s = 1 up to slightly more than the longest orbital period and only then shrinks the weight. Removing it made FedAsync converge worse (Razmi et al., 2022). In the studio, raise b to try this.</div>
<div><b>Weight by how often a satellite reports</b>FedSat’s paper also tried FedSat+, which divides each share by the number of passes a satellite gets, to favor rarely seen satellites. It converged fastest at first but reached a strictly worse final accuracy than FedSat and FedAvg with non-IID data. Here it also over-corrects: about 72%, with class B down to about 44%. Try it as an example rule in the studio.</div>
<div style="grid-column:1/-1"><b>Cap the staleness</b>Some asynchronous servers refuse any update older than a set number of versions, or make a client wait until it is close enough (bounded staleness, a semi-asynchronous design). In a constellation the stalest updates always come from the rarely seen satellites, about 95 versions old here (section 5), so a cap below that is a deadline in disguise: it drops exactly the satellites that hold class D, the failure Module 4 showed. The polynomial and hinge discounts of section 2 are the gentler version of the same idea: they shrink old updates instead of dropping them.</div>
<div><b>Buffer a few updates</b>FedBuff (Nguyen et al., 2022) collects K updates before it changes the model, a middle ground between asynchronous and synchronous. Because the server again works on a sum of several updates, it can be combined with secure aggregation, which a fully asynchronous server finds hard (Kairouz et al., 2021). There is a buffered example rule in the studio.</div>
<div><b>Keep local training near the global model</b>FedAsync’s satellites solve a regularized local problem that adds a penalty for moving far from the model they received. That limits how far a stale or unusual update can pull, the same idea as FedProx in Module 3.</div>
<div><b>Let satellites relay to each other</b>With links between satellites in the same orbit, the updates of a whole orbit can be routed through whichever satellite is in contact, which makes synchronous FL possible without long delays (Matthiesen et al., 2024). That is Module 7.</div>
<div><b>Plan for energy as well</b>Matthiesen et al. list scheduling that also takes energy consumption into account as future work. Satellites also differ in how fast they can train, which changes who is stale and who holds up a round. That is Module 6.</div>
</div>
<h3 class="sub">When training does not fit inside a pass</h3>
<p>Then no timing can make the update fresh. A satellite can take the model only during a pass, so a model it cannot finish inside the pass where it hands in must start from a model it took at an earlier pass, at least one revisit gap before. Starting the training later does not help, because the model on board does not get any newer. Three things still help.</p>
<p><b>Make the training fit.</b> Do less local training per update, or train a smaller model or only part of one, so that a run fits inside a pass. Each update then carries less progress, so this is a trade-off, not a free gain. Razmi et al. (2024) take this route: each orbit trains as many local epochs as fit in the time left before the next global update. This demo cannot show the trade-off, because its training time only moves the clock: every update does the same 20 local steps.</p>
<p><b>Shorten the wait.</b> If the update is going to be one revisit gap old, make the gap smaller, with more ground stations (Module 4) or links between satellites (Module 7). In Razmi et al. (2024), the satellites in an orbit form a ring. The global model is relayed around it, and the updates are collected at a “sink” satellite that can see the ground station and sends the orbit’s result, so a satellite no longer needs its own pass to take the model or hand in. In simulation this reached a higher test accuracy over time than runs with a fixed number of local epochs. In this demo, FedSat with 10 minutes of training, which never fits inside a 5-minute pass, gives these medians over contact patterns 1 to 5 as the rarely seen gap shrinks (you can check them in the studio):</p>
<div class="scroll"><table class="wrap">
<tr><th>Rarely seen gap</th><th>FedSat settles at 80% after</th><th>Rarely seen staleness</th></tr>
<tr><td>24 h</td><td>about 40 h</td><td>about 95 versions</td></tr>
<tr><td>12 h</td><td>about 22 h</td><td>about 48 versions</td></tr>
<tr><td>6 h</td><td>about 10 h</td><td>about 25 versions</td></tr>
</table></div>
<p><b>Use a server rule that tolerates old updates.</b> This is what FedSat is built for. A stale model still keeps its full n<sub>k</sub>/n share, so it slows learning down but is not washed out: in every row of the table FedSat still ends near 87%, with class D near 87%. Under FedAsync, the same stale updates are why class D ends near 7%.</p>
</section>

<section class="box sec" id="s7" data-lv="3">
<h2>7 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>The model is the 12-number classifier of Module 3 on a four-class problem. A deep network can react to stale updates differently; the FedAsync paper found that larger staleness slowed convergence, but that the effect was “not catastrophic”.</li>
<li>Passes are regular and all last the same time, and the model is assumed to fit inside one pass (Module 2, Lab 4). Real passes vary in length, and links lose packets (Module 2).</li>
<li>Every satellite needs the same training time. Satellites that train at different speeds are Module 6.</li>
<li>In this simulation FedSat matched synchronous accuracy even with very different revisit gaps. Its convergence proof assumes every satellite has the same altitude, so that all take part equally often, and Matthiesen et al. call properly handling different participation rates an open problem.</li>
<li>FedAsync’s regularized local problem, its server-side scheduler and its tuning are left out, so this is FedAsync’s mixing rule rather than the whole method.</li>
<li>Every number in the text is a median over contact patterns 1 to 5 with the default settings; another pattern moves them a little.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own server rule and schedule</h2>
<p class="cap" style="margin:0 0 4px">Choose the contacts, the training time, the data and the server rule, then run it. Each run uses contact patterns 1 to 5 and reports medians. It is judged against the same baseline: synchronous FedAvg without scheduling, data tied to the orbit, rarely seen gap 24 hours, 2 minutes of training, 5-minute passes, 14 days.</p>
<div class="two">
<div>
<div class="sl w"><label for="stG">Rarely seen gap</label><input id="stG" type="range" min="6" max="48" value="24"><output id="stGo">24 h</output></div>
<div class="sl w"><label for="stT">Training time τ</label><input id="stT" type="range" min="1" max="30" value="2"><output id="stTo">2 min</output></div>
<div class="sl w"><label for="stP">Pass length</label><input id="stP" type="range" min="2" max="15" value="5"><output id="stPo">5 min</output></div>
<div class="sl w"><label for="stY">Run length</label><input id="stY" type="range" min="3" max="21" value="14"><output id="stYo">14 d</output></div>
<div class="inl"><label><input type="checkbox" id="stSch"> Predictive scheduling</label></div>
<div class="inl"><label><input type="checkbox" id="stTied" checked> Data depends on the orbit group (class D only on the rarely seen satellites)</label></div>
</div>
<div>
<div class="inl"><label for="stRule">Server rule</label><select id="stRule"><option value="sync">Synchronous FedAvg (wait for all)</option><option value="fedasync">FedAsync</option><option value="fedsat">FedSat</option><option value="custom">Your own code (below)</option></select></div>
<div class="sl w"><label for="stA">FedAsync α</label><input id="stA" type="range" min="0.05" max="1" step="0.05" value="0.5"><output id="stAo">0.50</output></div>
<div class="inl"><label for="stSf">Staleness discount</label><select id="stSf"><option value="const">constant (none)</option><option value="poly">polynomial</option><option value="hinge">hinge</option></select></div>
<div class="sl w"><label for="stSa">Discount a</label><input id="stSa" type="range" min="0.1" max="2" step="0.1" value="0.5"><output id="stSao">0.5</output></div>
<div class="sl w"><label for="stSb">Hinge b (versions)</label><input id="stSb" type="range" min="0" max="200" step="1" value="4"><output id="stSbo">4</output></div>
<p class="cap" style="margin:4px 0 0">α, the discount, a and b are used by FedAsync only. Scheduling applies to every rule, including synchronous FedAvg, whenever training fits inside the pass.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: FedSat with scheduling"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="fast">Data tied to the orbit, 2 minutes of training or more, passes of 5 minutes or less: stay at 80% with class D at least 70%, in the fewest hours</option><option value="long">Data tied to the orbit, 10 minutes of training or more (longer than a 5-minute pass): stay at 80% with class D at least 70%, in the fewest hours</option><option value="steady">Data not tied to the orbit: stay at 80% in the fewest hours, swinging by less than 1 point over the last two days</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: <b>accuracy</b> over the last two days (time-weighted mean), its <b>swing</b> (highest minus lowest), the hours until it <b>stays at 80%</b> or more, the accuracy on <b>class D</b> (the class only the rarely seen satellites hold when the data is tied), the <b>staleness</b> of the rarely seen satellites’ updates, and the number of <b>updates</b> the server used. Every number is the median over 5 contact patterns.</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: medians over 5 random contact patterns on a simplified problem. The chart shows pattern 1.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your design have that effect, and would it still hold if passes were uneven or the data were not tied to the orbit (section 7)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for using an arriving update</h2>
<p class="cap" style="margin:0">This is the body of the function the server calls every time an update arrives. It sees the arriving model, the model the satellite started from, the current global model, the latest model from every satellite and how stale the update is, and returns the new global model (or null to keep the current one). Edit it, choose “Your own code” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="fedasync">Start from FedAsync</button><button type="button" data-ex="fedsat">Example: FedSat</button><button type="button" data-ex="buffer">Example: buffer 3 updates</button><button type="button" data-ex="plus">Example: FedSat+ (weight by passes)</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (u) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code> (an example, <code>buffered</code>, is below).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_design(design, rule):
    """design: alpha, sf, sa, sb, sched, tau_min, pass_min, grare, tied, days. rule: "sync", "fedasync", "fedsat" or your own function."""
    return over_patterns(rule, alpha=design["alpha"], sf=design["sf"], sa=design["sa"], sb=design["sb"], sched=design["sched"],
                         tau=design["tau_min"] / 60, L=design["pass_min"] / 60, tied=design["tied"], grare=design["grare"], H=design["days"] * 24)

def over_patterns(rule, n=5, first=21, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians and ranges."""
    H = setting.get("H", 14 * 24)
    runs = [run_one(rule, cs=first + i, **setting) for i in range(n)]
    late = [late_window(r, H) for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sg = [stale_by_group(r) for r in runs]
    return {"late_means": [x["mean"] for x in late], "late_median": median([x["mean"] for x in late]),
            "swing_median": median([x["hi"] - x["lo"] for x in late]), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "stale_medians": [median(v) if v else None for v in ([s["staleness"][g] for s in sg if s["staleness"][g] is not None] for g in range(3))],
            "age_medians": [median(v) if v else None for v in ([s["age"][g] for s in sg if s["age"][g] is not None] for g in range(3))],
            "updates_median": median([r["updates"] for r in runs])}

def buffered(u, o):
    """An example of your own rule, in the spirit of FedBuff: collect the changes of 3 updates
    (each satellite's new model minus the model it started from), then add their average."""
    buf = u["memory"].setdefault("buf", [])
    buf.append(u["w"] - u["base"])
    if len(buf) &lt; 3:
        return None                                        # keep the model as it is for now
    new = u["W"] + sum(buf) / len(buf)
    u["memory"]["buf"] = []
    return new</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>An update is stale when the server has moved on since the satellite took the model. Staleness counts versions; age counts hours.</li>
<li>Without scheduling, an update is at least one revisit gap old, whatever the training time, because it can be handed in only at a later pass.</li>
<li>An asynchronous server stops waiting. When every satellite holds similar data, that is a large gain: about 2 hours to 80% here, against about 44 when waiting for all.</li>
<li>When what a satellite holds depends on its orbit, mixing in every arrival (FedAsync) lets the often-seen satellites dominate, and discounting stale updates silences the rarely seen ones further.</li>
<li>Giving every satellite one fixed share of the average (FedSat) keeps the rarely seen satellites’ data in the model without waiting for them.</li>
<li>Predictive scheduling uses the orbit’s predictability: take the model at the start of the pass in which you hand in. It removes most staleness at no extra cost, but only when training fits inside a pass.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Remember</span>A satellite took version 40 of the model. When its update arrives, the server is at version 52. How stale is the update?</div>
<button type="button" data-m="Not quite. Staleness counts how far the server has moved since the satellite took the model, not the version it took.">40 versions</button>
<button type="button" data-m="Right. s = v_now − v_taken = 52 − 40 = 12.">12 versions</button>
<button type="button" data-m="Not quite. That is the server’s current version; subtract the version the satellite took.">52 versions</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Understand</span>Without scheduling, what mostly decides how old a satellite’s update is when it arrives?</div>
<button type="button" data-m="Not quite. Training takes minutes; the update then waits for the next pass.">Its training time</button>
<button type="button" data-m="Right. It can hand in only at a later pass, so the update is at least one revisit gap old.">The time until its next pass, about one revisit gap</button>
<button type="button" data-m="Not quite. More satellites make more versions (staleness), but the age in hours is set by the wait for the next pass.">The number of satellites</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Understand</span>What does FedSat do when an update arrives?</div>
<button type="button" data-m="Not quite. That is FedAsync.">Mixes it in with weight α</button>
<button type="button" data-m="Not quite. That is synchronous FedAvg.">Waits until every satellite has reported</button>
<button type="button" data-m="Right. W ← W + (n_k/n)(w_k,new − w_k,previous), so each satellite keeps one share however often it reports.">Replaces that satellite’s previous model in an n_k/n average of every satellite’s latest model</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Apply</span>FedAsync with α = 0.6 and the polynomial discount with a = 0.5. An update arrives 3 versions stale. What mixing weight does it get?</div>
<button type="button" data-m="Not quite. That would be the weight with no discount.">0.6</button>
<button type="button" data-m="Right. 0.6 × (3 + 1)^−0.5 = 0.6 × 0.5 = 0.3.">0.3</button>
<button type="button" data-m="Not quite. (3 + 1)^−0.5 is 1/2, not 1/4.">0.15</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Apply</span>Passes last 5 minutes and training takes 8 minutes. What does predictive scheduling change?</div>
<button type="button" data-m="Right. Scheduling needs the whole training run to fit inside the pass in which the satellite hands in.">Nothing: training does not fit inside a pass, so the satellite still trains between passes</button>
<button type="button" data-m="Not quite. With 8 minutes of training and 5-minute passes the technique cannot be used at all.">It halves the age of every update</button>
<button type="button" data-m="Not quite. That happens only when training fits inside the pass.">It makes every update 0 versions stale</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>With data tied to the orbit and scheduling on, FedAsync’s staleness is almost 0, yet class D stays near 20%. What is the main cause?</div>
<button type="button" data-m="Right. About 83% of the updates come from satellites holding A and B, so the model keeps drifting back toward them.">The often-seen satellites hand in most updates, and each is mixed in with the same α</button>
<button type="button" data-m="Not quite. With scheduling they are almost fresh; staleness is not what holds class D back.">The updates are still too stale</button>
<button type="button" data-m="Not quite. Waiting for all and FedSat both learn class D to about 87%.">Class D is harder to learn than the others</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>Why did a staleness discount lower FedAsync’s accuracy on class D in this demo?</div>
<button type="button" data-m="Not quite. It shrinks only the old ones.">It makes all updates count less</button>
<button type="button" data-m="Right. In satellite FL, old often means rare, and rare can mean unique.">The stalest updates come from the rarely seen satellites, which are the only ones holding class D</button>
<button type="button" data-m="Not quite. Synchronous FedAvg has no stale updates to discount.">Discounts only work with synchronous FedAvg</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Remember</span>In the scheduling paper (Razmi et al., 2022), what happened when local training took 30 minutes?</div>
<button type="button" data-m="Not quite. That was with 30 seconds of training.">Scheduling made FedSat three times faster</button>
<button type="button" data-m="Right. The satellites had to train between passes, so there were no fresher models to use.">FedSat with and without scheduling performed about the same</button>
<button type="button" data-m="Not quite. It simply had nothing to gain.">Scheduling stopped FedSat from converging</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Understand</span>With the switch off (every satellite holds a random mix of classes), why did FedAsync reach 80% about 20 times sooner than waiting for all?</div>
<button type="button" data-m="Right. About 2 hours against about 44 here: when data is similar everywhere, who reports most often does not matter.">Every update teaches the same mix of classes, so not waiting costs almost nothing</button>
<button type="button" data-m="Not quite. Every rule uses E = 20 local steps.">FedAsync trains more local steps per update</button>
<button type="button" data-m="Not quite. They still hold 50 images each, just a random mix.">The rarely seen satellites hold no data with the switch off</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>10.</b> <span class="bl">Evaluate</span>A team has one ground station, rarely seen satellites that hold unique data, and models that train in 2 minutes with 5-minute passes. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. The discount silences the rarely seen satellites, whose updates are the stalest; in this demo class D fell to near 0%.">FedAsync with a strong staleness discount</button>
<button type="button" data-m="Not quite. It is accurate, but every round waits for the rarely seen satellites: about 44 hours to settle at 80%, or 18 with scheduling.">Synchronous FedAvg, because it never uses a stale update</button>
<button type="button" data-m="Right. Each satellite keeps one share of the average, and training inside the pass keeps updates fresh: about 87% and about 11 hours to settle at 80% in this demo. It relies on training fitting inside a pass and on passes being predictable.">FedSat with predictive scheduling</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<section class="box sec src" id="sources" style="margin-top:16px">
<h2>Sources for this module</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>B. Matthiesen, N. Razmi, I. Leyva-Mayorga, A. Dekorsy and P. Popovski, “Federated Learning in Satellite Constellations,” <i>IEEE Network</i>, vol. 38, no. 2, 2024. <a href="https://arxiv.org/abs/2206.00307">arXiv:2206.00307</a>. Asynchronous FL, FedAsync and FedSat, staleness and predictive scheduling for satellites.</li>
<li>N. Razmi, B. Matthiesen, A. Dekorsy and P. Popovski, “Ground-Assisted Federated Learning in LEO Satellite Constellations,” <i>IEEE Wireless Communications Letters</i>, vol. 11, no. 4, pp. 717–721, 2022. <a href="https://arxiv.org/abs/2109.01348">arXiv:2109.01348</a>. FedSat, FedSat+ and the hinge staleness function used for FedAsync.</li>
<li>N. Razmi et al., “Scheduling for Ground-Assisted Federated Learning in LEO Satellite Constellations,” <i>Proc. EUSIPCO</i>, 2022, pp. 1102–1106. <a href="https://arxiv.org/abs/2206.01952">arXiv:2206.01952</a>. Predictive scheduling and its results with 30 seconds, 15 minutes and 30 minutes of training.</li>
<li>N. Razmi, B. Matthiesen, A. Dekorsy and P. Popovski, “Scheduling for On-Board Federated Learning with Satellite Clusters,” 2024. <a href="https://arxiv.org/abs/2402.09105">arXiv:2402.09105</a>. Training as many local epochs as fit before the next global update, with the satellites of an orbit linked in a ring.</li>
<li>V. Růžička, G. Mateo-García, C. Bridges, C. Brunskill, C. Purcell, N. Longépé and A. Markham, “Fast model inference and training on-board of Satellites,” <i>Proc. IGARSS</i>, 2023. <a href="https://arxiv.org/abs/2307.08700">arXiv:2307.08700</a>. A 129-parameter classifier trained in orbit on top of a frozen encoder, at 0.091 seconds per epoch.</li>
<li>O. Chabra, C. Li, K. Hsieh, S. Segarra, B. Arzani, P. Olsen and R. Chandra, “OrbitalBrain: A Distributed Framework for Training ML Models in Space,” <i>Proc. NINeS 2026</i>, OASIcs vol. 139, paper 5. <a href="https://doi.org/10.4230/OASIcs.NINeS.2026.5">doi:10.4230/OASIcs.NINeS.2026.5</a>. How often and how long ground-station passes last, and how many more chances to communicate links between satellites give.</li>
<li>S. Dutta, G. Joshi, S. Ghosh, P. Dube and P. Nagpurkar, “Slow and Stale Gradients Can Win the Race: Error-Runtime Trade-offs in Distributed SGD,” <i>Proc. AISTATS</i>, PMLR 84, 2018. <a href="https://arxiv.org/abs/1803.01113">arXiv:1803.01113</a>. Asynchronous SGD converges quickly but to a higher error floor than synchronous SGD.</li>
<li>C. Xie, O. Koyejo and I. Gupta, “Asynchronous Federated Optimization,” <i>OPT 2020 workshop</i>. <a href="https://arxiv.org/abs/1903.03934">arXiv:1903.03934</a>. FedAsync’s mixing rule and its constant, polynomial and hinge staleness functions.</li>
<li>J. Nguyen et al., “Federated Learning with Buffered Asynchronous Aggregation,” <i>AISTATS</i>, PMLR 151, pp. 3581–3607, 2022. <a href="https://proceedings.mlr.press/v151/nguyen22b.html">PMLR</a>. FedBuff.</li>
<li>P. Kairouz, H. B. McMahan et al., “Advances and Open Problems in Federated Learning,” 2021. <a href="https://arxiv.org/abs/1912.04977">arXiv:1912.04977</a>. Asynchronous updates and why they are hard to combine with secure aggregation.</li>
<li>J. Wang, T. Ouyang, S. Yu, F. Zhang, L. Cao and X. Chen, “Age-Aware and Energy-Constrained Optimization for Routing and Computation Offloading in LEO Satellite Networks,” <i>IEEE Transactions on Mobile Computing</i>, 2026. The age-of-information measure.</li>
</ul>
</section>
<p class="key" style="margin-top:16px">Next in the series: Module 6, resource heterogeneity, where satellites train at different speeds and the slowest hold up a round.</p>
</main>
<script>
/* ================= Lesson kit: levels, activities, charts, developer view, design studio ================= */
var $ = function (i) { return document.getElementById(i); };
function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function cv(n) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }
function pc(x, d) { return x === null || x === undefined ? '–' : (x * 100).toFixed(d === undefined ? 1 : d) + '%'; }
function r3(x) { return x === null || x === undefined ? null : Math.round(x * 1000) / 1000; }
function r3all(o) {                                        // round every number in a value, for the live-values panels
  if (typeof o === 'number') return isFinite(o) ? r3(o) : String(o);
  if (Array.isArray(o) || (o && o.buffer)) return Array.prototype.map.call(o, r3all);
  if (o && typeof o === 'object') { var out = {}, k; for (k in o) out[k] = r3all(o[k]); return out; }
  return o;
}

/* ---------- levels ---------- */
var KIT = { lv: 1, navs: null, tail: null, need: null, done: { 1: {}, 2: {}, 3: {} } };
function setLevel(n, jump) {
  KIT.lv = n;
  each('[data-lv]', function (e) { e.hidden = !(n === 0 || +e.getAttribute('data-lv') === n); });
  each('.lv button', function (b) { b.setAttribute('aria-selected', +b.getAttribute('data-go') === n ? 'true' : 'false'); });
  var items = (n ? KIT.navs[n] : KIT.navs[1].concat(KIT.navs[2], KIT.navs[3])).concat(KIT.tail);
  $('nav').innerHTML = items.map(function (a) { return '<a href="' + a[0] + '">' + a[1] + '</a>'; }).join('');
  if (jump) $('lvtop').scrollIntoView();
}
function mark(l, k) {
  KIT.done[l][k] = 1;
  var need = KIT.need[l], have = need.filter(function (x) { return KIT.done[l][x]; }).length;
  $('lvd' + l).textContent = have === need.length ? '✓ activities complete' : have + ' of ' + need.length + ' activities done';
}
function initLevels(cfg) {
  KIT.navs = cfg.navs; KIT.tail = cfg.tail; KIT.need = cfg.need;
  each('[data-go]', function (b) { b.addEventListener('click', function () { setLevel(+b.getAttribute('data-go'), b.hasAttribute('data-jump')); }); });
  $('nav').addEventListener('click', function (e) {          // a chip may point at a section of another level
    var a = e.target.closest ? e.target.closest('a') : null; if (!a) return;
    var t = document.querySelector(a.getAttribute('href')), host = t && t.closest('[data-lv]');
    if (host && host.hidden) setLevel(+host.getAttribute('data-lv'));
  });
  setLevel(1);
}

/* ---------- activities ---------- */
/* A set of "choose the right option" rows with one Check button. */
function quizSel(id, items, done) {
  var box = $(id), h = '';
  items.forEach(function (it, i) {
    h += '<div class="row"><label for="' + id + i + '">' + it.q + '</label><select id="' + id + i + '"><option value="">Choose…</option>' +
      it.opts.map(function (o, j) { return '<option value="' + j + '">' + o + '</option>'; }).join('') +
      '</select><span class="mk"></span></div><p class="why cap" hidden></p>';
  });
  h += '<div class="ctl"><button type="button" class="p">Check answers</button></div><p class="res cap" role="status"></p>';
  box.innerHTML = h;
  box.querySelector('button').onclick = function () {
    var ok = 0, un = 0;
    items.forEach(function (it, i) {
      var s = $(id + i), row = s.parentNode, why = row.nextElementSibling, mk = row.querySelector('.mk');
      if (s.value === '') { un++; mk.textContent = ''; why.hidden = true; return; }
      var good = +s.value === it.a;
      if (good) ok++;
      mk.textContent = good ? '✓' : '✗'; mk.className = 'mk ' + (good ? 'okc' : 'noc');
      why.hidden = false; why.textContent = good ? 'Right. ' + it.why : 'Not quite. ' + it.hint;
    });
    box.querySelector('.res').textContent = un ? 'Answer all ' + items.length + ' first: ' + un + ' left.' :
      ok + ' of ' + items.length + ' right.' + (ok === items.length ? '' : ' Change the ones marked ✗ and check again.');
    if (!un && ok === items.length && done) done();
  };
}
/* A typed number with a tolerance. */
function numQ(id, answer, tol, right, hint, done) {
  $(id + 'b').onclick = function () {
    var val = parseFloat($(id).value), fb = $(id + 'f');
    if (isNaN(val)) { fb.textContent = 'Type a number first.'; fb.className = 'cap'; return; }
    var good = Math.abs(val - answer) <= tol;
    fb.textContent = good ? 'Right. ' + right : 'Not quite. ' + hint;
    fb.className = 'cap ' + (good ? 'okc' : 'noc');
    if (good) done();
  };
}
/* Two typed numbers that together count as one activity. */
function numPair(a, b, level, key) {
  var got = {};
  function one(q) { return function () { got[q] = 1; if (got[a.id] && got[b.id]) mark(level, key); }; }
  numQ(a.id, a.ans, a.tol, a.right, a.hint, one(a.id));
  numQ(b.id, b.ans, b.tol, b.right, b.hint, one(b.id));
}
function initExplain() { $('bshow').onclick = function () { $('bmodel').hidden = false; }; }

/* ---------- charts ---------- */
/* Line chart on a 360 × 200 canvas.
   series: [{ name, col, pts: [[x, y], ...], w, dash, step }]
   o: { x0, x1, y0, y1, yt: [y ticks], yfmt, xt: [x ticks], xlab, ref: { y, label } } */
function lineChart(id, series, o) {
  var W = 360, H = 200, L = 40, R = 8, T = 10, B = 34, mu = cv('--mute'), ln = cv('--line'), h = '';
  function sx(x) { return L + (x - o.x0) / ((o.x1 - o.x0) || 1) * (W - L - R); }
  function sy(y) { return T + (o.y1 - Math.max(o.y0, Math.min(o.y1, y))) / (o.y1 - o.y0) * (H - T - B); }
  (o.yt || []).forEach(function (y) {
    h += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + sy(y) + '" y2="' + sy(y) + '" stroke="' + ln + '"/>' +
         '<text x="' + (L - 4) + '" y="' + (sy(y) + 4) + '" font-size="11" text-anchor="end" fill="' + mu + '">' + (o.yfmt ? o.yfmt(y) : y) + '</text>';
  });
  if (o.ref) h += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + sy(o.ref.y) + '" y2="' + sy(o.ref.y) + '" stroke="' + mu + '" stroke-dasharray="2 4"/>' +
                  '<text x="' + (W - R) + '" y="' + (sy(o.ref.y) - 3) + '" font-size="10" text-anchor="end" fill="' + mu + '">' + esc(o.ref.label) + '</text>';
  (o.xt || []).forEach(function (x, i, a) {
    h += '<text x="' + sx(x) + '" y="' + (H - 16) + '" font-size="11" text-anchor="' + (i === 0 ? 'start' : i === a.length - 1 ? 'end' : 'middle') + '" fill="' + mu + '">' + x + '</text>';
  });
  if (o.xlab) h += '<text x="' + ((L + W) / 2) + '" y="' + (H - 2) + '" font-size="11" text-anchor="middle" fill="' + mu + '">' + esc(o.xlab) + '</text>';
  series.forEach(function (s) {
    var p = s.pts, d = 'M' + sx(p[0][0]).toFixed(1) + ' ' + sy(p[0][1]).toFixed(1), i;
    for (i = 1; i < p.length; i++) {
      if (s.step) d += 'L' + sx(p[i][0]).toFixed(1) + ' ' + sy(p[i - 1][1]).toFixed(1);
      d += 'L' + sx(p[i][0]).toFixed(1) + ' ' + sy(p[i][1]).toFixed(1);
    }
    if (s.step && s.xend !== undefined) d += 'L' + sx(s.xend).toFixed(1) + ' ' + sy(p[p.length - 1][1]).toFixed(1);
    h += '<path d="' + d + '" fill="none" stroke="' + cv(s.col) + '" stroke-width="' + (s.w || 2.2) + '" stroke-linejoin="round"' + (s.dash ? ' stroke-dasharray="6 4"' : '') + '/>';
  });
  $(id).innerHTML = h;
}
/* Horizontal bars. bars: [{ name, col, val, text }]; o: { max, ref: { val, label } } */
function barChart(id, bars, o) {
  var W = 360, L = 118, R = 8, bh = 22, gap = 10, top = 8, H = top + bars.length * (bh + gap) + 16, mu = cv('--mute'), ink = cv('--ink'), h = '';
  function sx(v) { return L + Math.min(1, v / o.max) * (W - L - R); }
  bars.forEach(function (b, i) {
    var y = top + i * (bh + gap);
    h += '<text x="' + (L - 6) + '" y="' + (y + 15) + '" font-size="12" text-anchor="end" fill="' + ink + '">' + esc(b.name) + '</text>' +
         '<rect x="' + L + '" y="' + y + '" width="' + Math.max(2, sx(b.val) - L) + '" height="' + bh + '" fill="' + cv(b.col) + '"/>' +
         (sx(b.val) + 8 + 7 * b.text.length > W - R                      // label inside a long bar, after a short one
           ? '<text x="' + (sx(b.val) - 6) + '" y="' + (y + 15) + '" font-size="12" text-anchor="end" fill="#fff">' + esc(b.text) + '</text>'
           : '<text x="' + (sx(b.val) + 5) + '" y="' + (y + 15) + '" font-size="12" fill="' + ink + '">' + esc(b.text) + '</text>');
  });
  if (o.ref) {                                             // drawn first, so the bar labels sit on top of it
    var x = sx(o.ref.val);
    h = '<line x1="' + x + '" x2="' + x + '" y1="2" y2="' + (H - 14) + '" stroke="' + cv('--c0') + '" stroke-width="2" stroke-dasharray="5 3" opacity=".8"/>' +
        '<text x="' + x + '" y="' + (H - 2) + '" font-size="11" text-anchor="middle" fill="' + cv('--c0') + '">' + esc(o.ref.label) + '</text>' + h;
  }
  $(id).setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  $(id).innerHTML = h;
}
function legend(id, series) {
  $(id).innerHTML = series.map(function (s) { return '<span><i style="background:' + cv(s.col) + '"></i>' + esc(s.name) + '</span>'; }).join('');
}
function tableHTML(head, rows) {
  return '<tr>' + head.map(function (x) { return '<th>' + x + '</th>'; }).join('') + '</tr>' +
    rows.map(function (r) { return '<tr>' + r.map(function (x) { return '<td>' + x + '</td>'; }).join('') + '</tr>'; }).join('');
}
function dot(col) { return '<span class="dot" style="background:' + cv(col) + '"></span>'; }

/* ---------- developer view ---------- */
function srcOf() { return Array.prototype.map.call(arguments, function (f) { return f.toString(); }).join('\n\n'); }
function show(id, obj) { var e = $(id); if (e) { e.__raw = typeof obj === 'string' ? null : obj; e.textContent = typeof obj === 'string' ? obj : JSON.stringify(r3all(obj), null, 2); } }
function initDev(code) {                                   // code: { key: [functions shown for that panel] }
  var k; for (k in code) show('dv-' + k + '-code', srcOf.apply(null, code[k]));
  $('dev').onchange = function () { document.body.classList.toggle('dev', this.checked); };
}

/* ---------- Intermediate: predict, run, compare ----------
   exps: { key: { q, opts: [labels], run: function () -> { series, chart, head, rows, correct: [option indexes], verdict, why, live } } } */
var PRED = { cfg: null, res: null };
function predSetup() {
  var e = PRED.cfg.exps[$('labp').value];
  $('labq').textContent = e.q;
  $('labopts').innerHTML = e.opts.map(function (x, i) { return '<label><input type="radio" name="labpred" value="' + i + '"> ' + x + '</label>'; }).join('');
  $('labout').hidden = true; $('labmsg').textContent = ''; PRED.res = null;
}
function predDraw() {
  if (!PRED.res) return;
  var r = PRED.res;
  if (r.chart.kind === 'bar') barChart('labc', r.series, r.chart); else lineChart('labc', r.series, r.chart);
  legend('labl', r.series.filter(function (s) { return s.name; }));
}
function predRun() {
  var key = $('labp').value, e = PRED.cfg.exps[key], pick = document.querySelector('input[name=labpred]:checked');
  if (!pick) { $('labmsg').textContent = 'Make a prediction first, then run.'; return; }
  var r = e.run(), right = r.correct.indexOf(+pick.value) >= 0;
  PRED.res = r;
  $('labmsg').textContent = '';
  $('labtbl').innerHTML = tableHTML(r.head, r.rows);
  $('labver').textContent = (right ? 'Your prediction was right. ' : 'Your prediction did not match this run. ') + r.verdict;
  $('labver').className = right ? 'okc' : 'noc';
  $('labwhy').textContent = r.why;
  $('labout').hidden = false;
  predDraw(); mark(2, 'exp');
  show('dv-lab-state', { experiment: key, prediction: e.opts[+pick.value], result: r.live });
}
function initPredict(cfg) {
  PRED.cfg = cfg;
  $('labp').onchange = predSetup; $('labrun').onclick = predRun; predSetup();
  show('dv-lab-state', 'Run an experiment to see its values here.');
}

/* ---------- Advanced: design studio ----------
   cfg: { read() -> design, baseline: design, baseName, run(design, rule) -> result (may throw),
          rules: { key: { label, fn } }, codeArgs: [names], examples: { key: code }, diff(design, ruleKey),
          columns: [{ h, f(run) }], goals: { key: { label, met(run), cost(run) } }, notes(run, base) -> [strings],
          chart(runs), live(run) } */
var STU = { cfg: null, runs: [], n: 0, cols: ['--c0', '--c1', '--c2', '--c3', '--c4'] };
function stuRule() {
  var key = $('stRule').value, cfg = STU.cfg;
  if (key === 'custom') {
    var code = $('stCode').value;
    return { key: key, code: code, fn: new Function(cfg.codeArgs.join(','), code) };
  }
  return { key: key, code: null, fn: cfg.rules[key].fn };
}
function stuGoal() { return STU.cfg.goals[$('stGoal').value]; }
function stuDraw() {
  var cfg = STU.cfg, runs = STU.runs; if (!runs.length) return;
  cfg.chart(runs);
  var g = stuGoal(), met = runs.filter(g.met), best = null;
  met.forEach(function (r) { if (!best || g.cost(r) < g.cost(best)) best = r; });
  $('sttbl').innerHTML = tableHTML(['Run', 'What changed'].concat(cfg.columns.map(function (c) { return c.h; }), ['Goal']),
    runs.map(function (r) {
      return [dot(r.col) + esc(r.name), esc(r.diff)].concat(cfg.columns.map(function (c) { return c.f(r); }),
        [g.met(r) ? (r === best ? '✓ best so far' : '✓ met') : '✗ not met']);
    }));
  $('stbest').textContent = best ? 'Goal met by ' + met.length + ' of ' + runs.length + ' runs. Best so far: ' + best.name + ' (' + g.costText(best) + ').' : 'No run meets this goal yet.';
}
function stuRun() {
  var cfg = STU.cfg, msg = $('stmsg'), design, rule, res;
  msg.textContent = ''; msg.className = 'cap';
  try { design = cfg.read(); }
  catch (e) { msg.textContent = 'Check your settings: ' + e.message; msg.className = 'cap noc'; return; }
  try { rule = stuRule(); res = cfg.run(design, rule); }
  catch (e) { msg.textContent = (rule && rule.key !== 'custom' ? 'This design did not run: ' : 'Your code did not run: ') + e.message; msg.className = 'cap noc'; return; }
  STU.n++;
  var r = { name: $('stName').value.trim() || 'Design ' + STU.n, design: design, rule: rule.key, code: rule.code,
            diff: cfg.diff(design, rule.key), col: STU.cols[(STU.n - 1) % STU.cols.length] }, k;
  for (k in res) r[k] = res[k];
  STU.runs.push(r); if (STU.runs.length > 6) STU.runs.splice(1, 1);
  $('stName').value = '';
  $('stnotes').innerHTML = '<b>' + esc(r.name) + ', judged against the baseline</b><ul>' +
    cfg.notes(r, STU.runs[0]).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
  stuDraw(); mark(3, 'run'); if (rule.key !== cfg.baseRule || (cfg.isOwn && cfg.isOwn(r))) mark(3, 'own'); stuDev();
}
function stuDev() {
  var r = STU.runs[STU.runs.length - 1], cfg = STU.cfg;
  show('dv-st-state', cfg.live(r));
  show('dv-st-rule', r.rule === 'custom' ? 'function (' + cfg.codeArgs.join(', ') + ') {\n' + r.code + '\n}' : (cfg.rules[r.rule].src || cfg.rules[r.rule].fn.toString()));
}
function stuSummary() {
  var g = stuGoal(), t = 'Goal: ' + $('stGoal').options[$('stGoal').selectedIndex].text + '\n\n';
  STU.runs.forEach(function (r) {
    t += r.name + ' | changed: ' + r.diff + ' | ' + STU.cfg.columns.map(function (c) { return c.h + ': ' + c.f(r).replace(/<[^>]*>/g, ''); }).join(' | ') +
      ' | goal: ' + (g.met(r) ? 'met' : 'not met') + '\n';
  });
  t += '\nClaim: ' + $('stW1').value + '\nEvidence: ' + $('stW2').value + '\nReasoning: ' + $('stW3').value + '\n';
  $('stSumOut').value = t; $('stSumOut').hidden = false; $('stSumOut').select();
}
function initStudio(cfg) {
  STU.cfg = cfg;
  $('stRun').onclick = stuRun;
  $('stClear').onclick = function () { STU.runs.splice(1); STU.n = 0; $('stnotes').textContent = 'Run a design to see how it compares.'; stuDraw(); stuDev(); };
  $('stGoal').onchange = stuDraw;
  $('stSum').onclick = stuSummary;
  $('stRule').onchange = function () { if (this.value === 'custom') $('stCode').focus(); };
  $('stCode').value = cfg.examples[Object.keys(cfg.examples)[0]];
  each('[data-ex]', function (b) { b.onclick = function () { $('stCode').value = cfg.examples[b.getAttribute('data-ex')]; $('stRule').value = 'custom'; }; });
  ['stW1', 'stW2', 'stW3'].forEach(function (id) {
    $(id).oninput = function () { if ($('stW1').value.trim() && $('stW2').value.trim() && $('stW3').value.trim()) mark(3, 'why'); };
  });
  var base = cfg.run(cfg.baseline, { key: cfg.baseRule, fn: cfg.rules[cfg.baseRule].fn }),
      b = { name: cfg.baseName, design: cfg.baseline, rule: cfg.baseRule, code: null, diff: 'the starting point', col: '--mute', base: true }, k;
  for (k in base) b[k] = base[k];
  STU.runs.push(b); stuDraw(); stuDev();
}

/* ---------- Module 5 simulation: stale updates, asynchronous servers and scheduling ---------- */
function rng(a) {
  /* Seeded random numbers (mulberry32), so every visitor sees the same draws. */
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}
function gauss(r) {
  /* One standard normal draw from the uniform generator r (Box–Muller). */
  return Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(6.2832 * r());
}
/* The model of Modules 3 and 4: a linear softmax classifier, [wx, wy, b] for each of 4 classes. */
var C = 4, K = 12, P = 12, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0, NE = 20, LR = .5, GFREQ = 2, GMED = 6;
var ZS = new Float64Array(C);
function probs(w, q) {
  var m = -1e9, c, s = 0;
  for (c = 0; c < C; c++) { var v = w[c * 3] * q.x + w[c * 3 + 1] * q.y + w[c * 3 + 2]; ZS[c] = v; if (v > m) m = v; }
  for (c = 0; c < C; c++) { ZS[c] = Math.exp(ZS[c] - m); s += ZS[c]; }
  for (c = 0; c < C; c++) ZS[c] /= s;
  return ZS;                                               // class probabilities (reused buffer)
}
function predict(w, q) {
  /* The predicted class: the largest score w_c · (x, y, 1). */
  var b = 0, best = -Infinity;
  for (var c = 0; c < C; c++) { var v = w[c * 3] * q.x + w[c * 3 + 1] * q.y + w[c * 3 + 2]; if (v > best) { best = v; b = c; } }
  return b;
}
function acc(w, d) {
  var a = 0;
  for (var i = 0; i < d.length; i++) if (predict(w, d[i]) === d[i].c) a++;
  return a / d.length;
}
function classAcc(w, d) {
  var a = [0, 0, 0, 0], n = [0, 0, 0, 0];
  for (var i = 0; i < d.length; i++) { n[d[i].c]++; if (predict(w, d[i]) === d[i].c) a[d[i].c]++; }
  return a.map(function (v, i) { return n[i] ? v / n[i] : null; });
}
function train(w0, d, E, lr) {
  /* Local training: E passes of full-batch gradient descent on the cross-entropy loss (as in Modules 3 and 4). */
  var w = w0.slice(), gr = new Float64Array(P), e, i, c, k;
  for (e = 0; e < E; e++) {
    gr.fill(0);
    for (i = 0; i < d.length; i++) {
      var q = d[i], p = probs(w, q);
      for (c = 0; c < C; c++) {
        var r = p[c] - (q.c == c ? 1 : 0);                 // probability minus the one-hot label
        gr[c * 3] += r * q.x; gr[c * 3 + 1] += r * q.y; gr[c * 3 + 2] += r;
      }
    }
    for (k = 0; k < P; k++) w[k] -= lr * (gr[k] / d.length);
  }
  return w;
}
function pt(c, r) { return { x: CEN[c][0] + gauss(r) * SD, y: CEN[c][1] + gauss(r) * SD, c: c }; }
/* Satellites 1-6 are seen often, 7-9 sometimes, 10-12 rarely. */
function grp(k) { return k < 6 ? 0 : (k < 9 ? 1 : 2); }
/* With the switch on: often-seen satellites hold A or B, sometimes-seen hold C, rarely seen hold D. */
function satClass(k) { return k < 6 ? k % 2 : (k < 9 ? 2 : 3); }
function makeData(tied) {
  /* 50 images per satellite (the same draws as Module 4); tied = the class depends on the orbit group. */
  var r = rng(31), cl = [], k, i;
  for (k = 0; k < K; k++) {
    var d = [];
    for (i = 0; i < 50; i++) { var c = tied ? satClass(k) : Math.min(3, Math.floor(r() * 4)); d.push(pt(c, r)); }
    cl.push(d);
  }
  var rt = rng(777), test = [];                            // 1,000 test points, 250 per class
  for (i = 0; i < 1000; i++) test.push(pt(i % C, rt));
  return { cl: cl, test: test };
}
function makeContacts(grare, cs) {
  /* Contact pattern cs (as in Module 4): each gap g_k is its group's gap times 0.8 to 1.2, and its offset o_k is random. */
  var r = rng(cs), base = [GFREQ, GMED, grare], g = [], o = [], k;
  for (k = 0; k < K; k++) { var gk = base[grp(k)] * (0.8 + 0.4 * r()), ok = r() * gk; g.push(gk); o.push(ok); }
  return { g: g, o: o };
}
function contactList(c, H) {
  /* Every contact before H hours, in time order: { t, k }. */
  var ev = [], k;
  for (k = 0; k < K; k++) for (var j = 0; c.o[k] + j * c.g[k] < H; j++) ev.push({ t: c.o[k] + j * c.g[k], k: k });
  ev.sort(function (a, b) { return a.t - b.t || a.k - b.k; });
  return ev;
}

/* ---------- How the server uses an update that arrives ---------- */
function discount(s, f, a, b) {
  /* The staleness discount s(staleness) of FedAsync: constant, polynomial (s + 1)^-a, or hinge (1 up to b, then 1 / (a(s - b) + 1)). */
  if (f === 'poly') return Math.pow(s + 1, -a);
  if (f === 'hinge') return s <= b ? 1 : 1 / (a * (s - b) + 1);
  return 1;
}
function fedAsync(u, o) {
  /* FedAsync: mix the arriving model into the global one, W <- (1 - a) W + a w, with a = alpha * s(staleness). */
  var a = o.alpha * discount(u.staleness, o.sf, o.sa, o.sb), W = [];
  for (var j = 0; j < P; j++) W.push((1 - a) * u.W[j] + a * u.w[j]);
  return W;
}
function fedSat(u) {
  /* FedSat: the global model is the n_k / n average of the latest model from every satellite;
     an arriving model replaces that satellite's previous one: W <- W + (n_k / n)(w_new - w_previous). */
  var W = [];
  for (var j = 0; j < P; j++) W.push(u.W[j] + u.share * (u.w[j] - u.latest[u.k][j]));
  return W;
}
var RULES = { fedasync: fedAsync, fedsat: fedSat };

function runAsync(o) {
  /* ---------- Asynchronous run: the server updates whenever an update arrives ----------
     o: { rule: 'fedasync' | 'fedsat' | a function, alpha, sf, sa, sb, sched, tau (h), L (h), tied, grare, cs, H }
     At each contact a satellite hands in its finished update (if any), then takes the current model.
     Without scheduling it trains offline and hands in at a later contact. With scheduling, when training fits
     inside one pass (tau <= L), it takes the model at the start of the pass, trains while in view and hands in
     tau later in the same pass (the predictive scheduling of Razmi et al.). */
  var d = makeData(o.tied), c = makeContacts(o.grare, o.cs), ev = contactList(c, o.H), k, n = 0;
  d.cl.forEach(function (x) { n += x.length; });
  var W = new Array(P).fill(0), v = 0, latest = [], pend = [], log = [], pts = [[0, acc(W, d.test)]], memory = {},
      fn = typeof o.rule === 'function' ? o.rule : RULES[o.rule], inPass = o.sched && o.tau <= o.L;
  for (k = 0; k < K; k++) { latest.push(W.slice()); pend.push(null); }
  function hand(p, t) {                                    // the server receives satellite p.k's update at time t
    var u = { k: p.k, group: grp(p.k), staleness: v - p.v, ageHours: t - p.t, w: p.w.slice(), base: p.base.slice(), W: W.slice(),
              latest: latest.map(function (x) { return x.slice(); }), share: d.cl[p.k].length / n, visitsPerDay: 24 / c.g[p.k], visits: c.g.map(function (g) { return 24 / g; }), t: t, memory: memory },
        nw = fn(u, o);
    if (nw !== null && nw !== undefined) {
      if (!Array.isArray(nw) || nw.length !== P || !nw.every(function (x) { return typeof x === 'number' && isFinite(x); }))
        throw new Error('The rule must return the new global model as 12 finite numbers (or null to keep the model as it is).');
      W = nw.slice(); v++;
    }
    latest[p.k] = p.w;
    log.push({ t: t, k: p.k, staleness: u.staleness, age: u.ageHours, applied: nw !== null && nw !== undefined });
    pts.push([t, acc(W, d.test)]);
  }
  var queue = [];                                          // updates finished inside a pass, waiting for their moment
  for (var i = 0; i <= ev.length; i++) {
    var e = ev[i], tnow = e ? e.t : Infinity;
    while (queue.length && queue[0].ready <= tnow) { var q = queue.shift(); hand(q, q.ready); pend[q.k] = null; }
    if (!e) break;
    k = e.k;
    if (pend[k] && !pend[k].inPass && pend[k].ready <= e.t) { hand(pend[k], e.t); pend[k] = null; }
    if (!pend[k]) {
      var p = { k: k, w: train(W, d.cl[k], NE, LR), v: v, base: W.slice(), t: e.t, ready: e.t + o.tau, inPass: inPass };
      pend[k] = p;
      if (inPass) { var j = queue.length; while (j > 0 && queue[j - 1].ready > p.ready) j--; queue.splice(j, 0, p); }
    }
  }
  return { pts: pts, log: log, W: W, test: d.test, updates: log.length, versions: v, contacts: c };
}

/* ---------- Synchronous FedAvg (wait for all), as in Module 4 ----------
   Each round every satellite takes the model at its first contact after the round starts. It returns the update
   at the first contact after training, or, with scheduling and tau <= L, at the end of training in the same pass. */
function firstAt(g, o, x) { return x <= o ? o : o + Math.ceil((x - o) / g) * g; }
function runSync(o) {
  var d = makeData(o.tied), c = makeContacts(o.grare, o.cs), W = new Array(P).fill(0), t0 = 0, pts = [[0, acc(W, d.test)]], rounds = 0, log = [],
      inPass = o.sched && o.tau <= o.L, k, j, n = 0;
  d.cl.forEach(function (x) { n += x.length; });
  for (;;) {
    var recv = [], ret = [], end = 0;
    for (k = 0; k < K; k++) {
      recv.push(firstAt(c.g[k], c.o[k], t0));
      ret.push(inPass ? recv[k] + o.tau : firstAt(c.g[k], c.o[k], recv[k] + o.tau));
      end = Math.max(end, ret[k]);
    }
    if (end > o.H) break;
    var ng = new Array(P).fill(0);
    for (k = 0; k < K; k++) {
      var w = train(W, d.cl[k], NE, LR), f = d.cl[k].length / n;
      for (j = 0; j < P; j++) ng[j] += f * w[j];
      log.push({ t: ret[k], k: k, staleness: 0, age: ret[k] - recv[k], applied: true });
    }
    W = ng; rounds++; pts.push([end, acc(W, d.test)]); t0 = end;
  }
  return { pts: pts, log: log, W: W, test: d.test, updates: log.length, versions: rounds, rounds: rounds, contacts: c };
}
function runOne(o) { return o.rule === 'sync' ? runSync(o) : runAsync(o); }

/* ---------- Measures ---------- */
function hoursToStay(res, thr) {
  /* Hours until test accuracy reaches thr and stays there to the end of the run (null if it never settles). */
  var t = null;
  for (var i = 0; i < res.pts.length; i++) { if (res.pts[i][1] >= thr) { if (t === null) t = res.pts[i][0]; } else t = null; }
  return t;
}
function lateWindow(res, H, win) {
  /* Accuracy over the last `win` hours of an H-hour run: time-weighted mean, lowest and highest. */
  var a = H - win, s = 0, lo = 1, hi = 0, p = res.pts, i;
  for (i = 0; i < p.length; i++) {
    var t1 = Math.max(a, p[i][0]), t2 = i + 1 < p.length ? Math.min(H, p[i + 1][0]) : H;
    if (t2 > t1) { s += p[i][1] * (t2 - t1); lo = Math.min(lo, p[i][1]); hi = Math.max(hi, p[i][1]); }
  }
  return { mean: s / win, lo: lo, hi: hi };
}
function staleByGroup(res) {
  /* Mean staleness (server versions) and mean age (hours) of the updates from each orbit group. */
  var s = [0, 0, 0], a = [0, 0, 0], n = [0, 0, 0];
  res.log.forEach(function (x) { var g = grp(x.k); s[g] += x.staleness; a[g] += x.age; n[g]++; });
  return { staleness: s.map(function (v, g) { return n[g] ? v / n[g] : null; }), age: a.map(function (v, g) { return n[g] ? v / n[g] : null; }), count: n };
}
function median(a) { var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
function overPatterns(o, n, first) {
  /* One setting run on contact patterns first, first + 1, ...: medians and ranges. */
  var runs = [], i;
  for (i = 0; i < n; i++) { var oo = {}, k; for (k in o) oo[k] = o[k]; oo.cs = first + i; runs.push(runOne(oo)); }
  var late = runs.map(function (r) { return lateWindow(r, o.H, 48); }), t80 = runs.map(function (r) { return hoursToStay(r, .8); }),
      settled = t80.filter(function (t) { return t !== null; }), ca = runs.map(function (r) { return classAcc(r.W, r.test); }),
      sg = runs.map(staleByGroup);
  return {
    runs: runs, lateMeans: late.map(function (x) { return x.mean; }), lateMedian: median(late.map(function (x) { return x.mean; })),
    swingMedian: median(late.map(function (x) { return x.hi - x.lo; })),
    hours80: t80, hours80Median: settled.length * 2 > n ? median(t80.map(function (t) { return t === null ? Infinity : t; })) : null, settled80: settled.length,
    classMedians: [0, 1, 2, 3].map(function (c) { return median(ca.map(function (a) { return a[c]; })); }),
    staleMedians: [0, 1, 2].map(function (g) { var v = sg.map(function (s) { return s.staleness[g]; }).filter(function (x) { return x !== null; }); return v.length ? median(v) : null; }),
    ageMedians: [0, 1, 2].map(function (g) { var v = sg.map(function (s) { return s.age[g]; }).filter(function (x) { return x !== null; }); return v.length ? median(v) : null; }),
    updatesMedian: median(runs.map(function (r) { return r.updates; }))
  };
}

/* ---------- Module 5: figures, demos, activities, experiments, design studio, developer view ---------- */
var M5N = ['A', 'B', 'C', 'D'], M5G = ['often', 'sometimes', 'rarely'];
var S5 = { grare: 24, tau: 2, L: 5, sched: false, cs: 21, alpha: .5, sf: 'const', sa: .5, sb: 4, tied: true, view: 'all' };
var M5RES = null;
function m5Opts(x) {                                       // a full simulation setting from the page state (minutes to hours)
  var o = { rule: 'fedsat', alpha: S5.alpha, sf: S5.sf, sa: S5.sa, sb: S5.sb, sched: S5.sched, tau: S5.tau / 60, L: S5.L / 60, tied: S5.tied, grare: S5.grare, cs: S5.cs, H: 336 }, k;
  for (k in x) o[k] = x[k];
  return o;
}
function m5Hours(t) { return t === null ? 'never' : t < 1 ? Math.round(t * 60) + ' min' : t < 10 ? t.toFixed(1) + ' h' : Math.round(t) + ' h'; }
function svgT(x, y, s, o) {
  o = o || {};
  return '<text x="' + x + '" y="' + y + '" font-size="' + (o.s || 12) + '" fill="' + (o.c || cv('--mute')) + '" text-anchor="' + (o.a || 'start') + '"' +
    (o.b ? ' font-weight="700"' : '') + (o.h ? ' stroke="' + cv('--surf') + '" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' : '') + '>' + s + '</text>';
}
function staleCol(s) { return s < 3 ? cv('--c1') : s < 20 ? cv('--c3') : cv('--c0'); }

/* ----- Section 1: follow one rarely seen satellite (from the FedSat run on contact pattern 1) ----- */
var M5STEP = { i: 0, ev: null };
function m5StepData() {
  var r = runAsync(m5Opts({ rule: 'fedsat', sched: false, tau: 2 / 60, L: 5 / 60, tied: true, grare: 24, cs: 21, H: 96 })), v = 0, e = null, vers = [[0, 0]], seen = 0;
  r.log.forEach(function (x) {
    if (!e && grp(x.k) === 2 && ++seen === 4) e = { k: x.k, t: x.t, s: x.staleness, age: x.age, vNow: v, tTake: x.t - x.age };   // the second round of hand-ins
    if (x.applied) { v++; vers.push([x.t, v]); }
  });
  e.vTake = e.vNow - e.s;
  e.vers = vers; e.contacts = []; var c = r.contacts;
  for (var t = c.o[e.k]; t < e.t + 30; t += c.g[e.k]) e.contacts.push(t);
  return e;
}
var M5SAY = [
  function (e) { return '<b>Hour ' + e.tTake.toFixed(1) + '.</b> Satellite S' + (e.k + 1) + ', one of the rarely seen satellites, passes over the ground station and takes the newest model, version ' + e.vTake + '.'; },
  function (e) { return '<b>Training takes 2 minutes.</b> Then the satellite has to wait: it can hand in its update only at its next pass, about ' + Math.round(e.age) + ' hours away.'; },
  function (e) { return '<b>Meanwhile the server moves on.</b> The other 11 satellites keep handing in updates, and every one of them makes a new version. The gray line counts them.'; },
  function (e) { return '<b>Hour ' + e.t.toFixed(1) + '.</b> S' + (e.k + 1) + ' hands in. The server is at version ' + e.vNow + ', so the update is <b>' + e.s + ' versions stale</b> and about ' + Math.round(e.age) + ' hours old, although training took 2 minutes.'; }
];
function m5DrawStep() {
  var e = M5STEP.ev, i = M5STEP.i, W = 560, H = 210, L = 58, R = 14, x1 = Math.ceil((e.t + 4) / 12) * 12, h = '';
  function sx(t) { return L + t / x1 * (W - L - R); }
  var vmax = e.vers[e.vers.length - 1][1], top = 18, bot = 120;
  function sy(v) { return bot - v / Math.max(1, vmax) * (bot - top); }
  for (var t = 0; t <= x1; t += 12) h += '<line x1="' + sx(t) + '" x2="' + sx(t) + '" y1="' + top + '" y2="182" stroke="' + cv('--line') + '"/>' + svgT(sx(t), 198, t + ' h', { a: 'middle', s: 11 });
  h += svgT(4, top + 4, 'server', { s: 11 }) + svgT(4, top + 18, 'version', { s: 11 });
  var upto = i >= 2 ? x1 : e.tTake, d = '', last = 0;
  e.vers.forEach(function (p) { if (p[0] <= upto) { d += (d ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(last).toFixed(1) + 'L' + sx(p[0]).toFixed(1) + ' ' + sy(p[1]).toFixed(1); last = p[1]; } });
  d += 'L' + sx(upto).toFixed(1) + ' ' + sy(last).toFixed(1);
  h += '<path d="' + d + '" fill="none" stroke="' + cv('--mute') + '" stroke-width="2"/>';
  var yS = 158;
  h += svgT(4, yS + 4, 'S' + (e.k + 1), { s: 12, c: cv('--ink'), b: 1 });
  h += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + yS + '" y2="' + yS + '" stroke="' + cv('--line') + '" stroke-width="2"/>';
  e.contacts.forEach(function (t) { if (t <= x1) h += '<rect x="' + (sx(t) - 3) + '" y="' + (yS - 9) + '" width="6" height="18" rx="2" fill="' + cv('--mute') + '" opacity=".55"/>'; });
  h += '<circle cx="' + sx(e.tTake) + '" cy="' + yS + '" r="6" fill="' + cv('--acc') + '"/>' + '<line x1="' + sx(e.tTake) + '" x2="' + sx(e.tTake) + '" y1="' + yS + '" y2="' + sy(e.vTake) + '" stroke="' + cv('--acc') + '" stroke-dasharray="3 3"/>' +
       svgT(sx(e.tTake) - 6, sy(e.vTake) + 16, 'takes v' + e.vTake, { a: 'end', c: cv('--acc'), h: 1 });
  if (i >= 1) h += '<path d="M' + (sx(e.tTake) + 8) + ' ' + yS + 'L' + (sx(e.t) - 8) + ' ' + yS + '" stroke="' + cv('--c3') + '" stroke-width="3" stroke-dasharray="6 4"/>' +
                   svgT((sx(e.tTake) + sx(e.t)) / 2, yS - 14, i >= 3 ? 'about ' + Math.round(e.age) + ' h between take and hand-in' : 'waiting for the next pass', { a: 'middle', c: cv('--c3'), h: 1 });
  if (i >= 3) h += '<circle cx="' + sx(e.t) + '" cy="' + yS + '" r="6" fill="' + cv('--c0') + '"/>' + '<line x1="' + sx(e.t) + '" x2="' + sx(e.t) + '" y1="' + yS + '" y2="' + sy(e.vNow) + '" stroke="' + cv('--c0') + '" stroke-dasharray="3 3"/>' +
                   svgT(sx(e.t) - 6, sy(e.vNow) - 6, 'server at v' + e.vNow + ': ' + e.s + ' versions stale', { a: 'end', c: cv('--c0'), b: 1, h: 1 });
  $('stepfig').innerHTML = h;
  $('stepsay').innerHTML = M5SAY[i](e);
  each('#steps .st', function (b, j) { b.className = 'st' + (j === i ? ' on' : ''); });
  $('stepPrev').disabled = i === 0; $('stepNext').disabled = i === 3;
  show('dv-stale1-state', { satellite: 'S' + (e.k + 1), takesAtHour: e.tTake, versionTaken: e.vTake, handsInAtHour: e.t, versionThen: e.vNow, staleness: e.s, ageHours: e.age });
}
function m5Stepper() {
  M5STEP.ev = m5StepData();
  $('stepPrev').onclick = function () { M5STEP.i = Math.max(0, M5STEP.i - 1); m5DrawStep(); };
  $('stepNext').onclick = function () { M5STEP.i = Math.min(3, M5STEP.i + 1); m5DrawStep(); };
  each('#steps .st', function (b, j) { b.onclick = function () { M5STEP.i = j; m5DrawStep(); }; });
  m5DrawStep();
}

/* ----- Section 2: what the server does when one update arrives (three small panels, 240 x 150 each) ----- */
function m5DrawRules() {
  var cl = [cv('--c0'), cv('--c1'), cv('--c2'), cv('--c3')], ink = cv('--ink'), mu = cv('--mute'), acc_ = cv('--acc');
  function slots(x, y, mark, filled) {
    var h = '';
    for (var k = 0; k < 12; k++) {
      var xx = x + k * 18, c = cl[satClass(k)];
      h += '<rect x="' + xx + '" y="' + y + '" width="15" height="24" rx="3" fill="' + (filled[k] ? c : 'none') + '" stroke="' + c + '" stroke-width="1.5"' + (filled[k] ? '' : ' stroke-dasharray="3 2"') + '/>';
      if (k === mark) h += '<rect x="' + (xx - 2.5) + '" y="' + (y - 2.5) + '" width="20" height="29" rx="4" fill="none" stroke="' + ink + '" stroke-width="2"/>';
    }
    return h;
  }
  var all = [], i; for (i = 0; i < 12; i++) all.push(1);
  var some = all.slice(); some[9] = 0; some[10] = 0; some[11] = 0;
  var h1 = svgT(10, 20, 'Synchronous FedAvg', { c: ink, b: 1, s: 14 }) + slots(14, 38, -1, some) +
           svgT(14, 84, '9 of 12 back: the server still', { s: 12 }) + svgT(14, 100, 'waits for the 3 rarely seen', { s: 12 }) +
           svgT(14, 126, 'Staleness 0, but each round', { s: 12, c: ink }) + svgT(14, 142, 'waits for the slowest satellite.', { s: 12, c: ink });
  var h2 = svgT(10, 20, 'FedAsync', { c: ink, b: 1, s: 14 }) +
           '<circle cx="52" cy="58" r="22" fill="' + acc_ + '"/>' + svgT(52, 63, 'W', { a: 'middle', c: '#fff', b: 1, s: 14 }) +
           '<circle cx="186" cy="58" r="15" fill="' + cl[0] + '"/>' + svgT(186, 63, 'w', { a: 'middle', c: '#fff', b: 1, s: 13 }) +
           '<path d="M168 58 L80 58" stroke="' + mu + '" stroke-width="2" marker-end="url(#m5ar2)"/>' +
           svgT(124, 50, 'weight α·s', { a: 'middle', s: 12 }) +
           svgT(14, 104, 'new W = (1 − α·s)·W + α·s·w', { s: 12, c: ink }) +
           svgT(14, 126, 'Every arrival is mixed in, so the', { s: 12, c: ink }) + svgT(14, 142, 'satellites seen most pull most.', { s: 12, c: ink });
  var h3 = svgT(10, 20, 'FedSat', { c: ink, b: 1, s: 14 }) + slots(14, 38, 10, all) +
           '<path d="M' + (14 + 10 * 18 + 7.5) + ' 92 L' + (14 + 10 * 18 + 7.5) + ' 70" stroke="' + ink + '" stroke-width="2" marker-end="url(#m5ar)"/>' +
           svgT(14 + 10 * 18 - 4, 104, 'S11 swaps in its new model', { s: 12, a: 'end' }) +
           svgT(14, 126, 'One share per satellite: a rare one', { s: 12, c: ink }) + svgT(14, 142, 'keeps its n_k / n weight.', { s: 12, c: ink });
  function mk(id) { return '<marker id="' + id + '" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="' + (id === 'm5ar' ? ink : mu) + '"/></marker>'; }
  $('rf1').innerHTML = h1; $('rf2').innerHTML = '<defs>' + mk('m5ar2') + '</defs>' + h2; $('rf3').innerHTML = '<defs>' + mk('m5ar') + '</defs>' + h3;
  $('rfl').innerHTML = M5N.map(function (n, c) { return '<span><i style="background:' + cl[c] + '"></i>holds class ' + n + (c === 3 ? ' (rarely seen)' : '') + '</span>'; }).join('') +
    '<span><i style="background:none;border:1.5px dashed ' + mu + ';height:8px"></i>not back yet</span>';
}

/* ----- Section 2: scheduling, without and with ----- */
function m5DrawSched() {
  var W = 560, L = 118, R = 10, ink = cv('--ink'), mu = cv('--mute'), h = '', gap = 100;
  function sx(t) { return L + t / 125 * (W - L - R); }
  function pass(t, y) { return '<rect x="' + sx(t) + '" y="' + (y - 13) + '" width="' + (sx(t + 9) - sx(t)) + '" height="26" rx="3" fill="' + mu + '" opacity=".25"/>'; }
  function row(y, label, sched) {
    var s = svgT(4, y + 4, label, { c: ink, b: 1, s: 12 }) + '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y + '" y2="' + y + '" stroke="' + cv('--line') + '"/>' + pass(5, y) + pass(5 + gap, y);
    if (!sched) {
      s += '<circle cx="' + sx(12) + '" cy="' + y + '" r="5" fill="' + cv('--acc') + '"/>' + svgT(sx(12), y - 18, 'takes model', { a: 'middle', s: 11, c: cv('--acc') }) +
           '<rect x="' + sx(13) + '" y="' + (y - 4) + '" width="' + (sx(16) - sx(13)) + '" height="8" fill="' + cv('--c1') + '"/>' + svgT(sx(16) + 4, y + 20, 'trains offline', { s: 11, c: cv('--c1') }) +
           '<path d="M' + sx(17) + ' ' + y + 'L' + sx(5 + gap) + ' ' + y + '" stroke="' + cv('--c3') + '" stroke-width="3" stroke-dasharray="6 4"/>' +
           '<circle cx="' + sx(7 + gap) + '" cy="' + y + '" r="5" fill="' + cv('--c0') + '"/>' + svgT(sx(7 + gap), y - 18, 'hands in', { a: 'middle', s: 11, c: cv('--c0') }) +
           svgT(sx(60), y - 8, 'age ≈ one revisit gap', { a: 'middle', s: 11, c: cv('--c3'), h: 1 });
    } else {
      s += svgT(sx(14), y - 18, 'skips the model', { s: 11 }) + svgT(sx(60), y - 8, 'idle while offline', { a: 'middle', s: 11 }) +
           '<circle cx="' + sx(6 + gap) + '" cy="' + y + '" r="5" fill="' + cv('--acc') + '"/>' + svgT(sx(6 + gap) - 4, y - 18, 'takes the newest', { a: 'end', s: 11, c: cv('--acc') }) +
           '<rect x="' + sx(6.5 + gap) + '" y="' + (y - 4) + '" width="' + (sx(12.5 + gap) - sx(6.5 + gap)) + '" height="8" fill="' + cv('--c1') + '"/>' +
           '<circle cx="' + sx(13 + gap) + '" cy="' + y + '" r="5" fill="' + cv('--c0') + '"/>' + svgT(sx(13 + gap), y + 26, 'hands in, same pass', { a: 'end', s: 11, c: cv('--c0') });
    }
    return s;
  }
  h += row(44, 'Without', false) + row(124, 'With scheduling', true);
  h += svgT(sx(9.5), 168, 'pass', { a: 'middle', s: 11 }) + svgT(sx(9.5 + gap), 168, 'next pass', { a: 'middle', s: 11 });
  $('schedfig').innerHTML = h;
}

/* ----- Section 3: staleness on the timeline ----- */
function m5Timeline() {
  var o = m5Opts({ rule: 'fedsat', H: 48 }), r = runAsync(o), c = r.contacts, W = 560, L = 40, R = 10, top = 8, rh = 25, x1 = 48, h = '', k;
  function sx(t) { return L + t / x1 * (W - L - R); }
  var gy = [], y = top, gtxt = ['often seen', 'sometimes', 'rarely seen'];
  for (k = 0; k < K; k++) { if (k === 6 || k === 9) y += 10; gy.push(y + rh / 2); y += rh; }
  var Hh = y + 26;
  for (var t = 0; t <= x1; t += 6) h += '<line x1="' + sx(t) + '" x2="' + sx(t) + '" y1="' + top + '" y2="' + (y + 2) + '" stroke="' + cv('--line') + '"/>' + svgT(sx(t), y + 18, t + ' h', { a: 'middle', s: 11 });
  for (k = 0; k < K; k++) {
    h += svgT(4, gy[k] + 4, 'S' + (k + 1), { s: 11, c: cv('--ink') });
    for (var j = 0; c.o[k] + j * c.g[k] < x1; j++) { var tc = c.o[k] + j * c.g[k]; h += '<rect x="' + (sx(tc) - 2) + '" y="' + (gy[k] - 8) + '" width="4" height="16" rx="1" fill="' + cv('--mute') + '" opacity=".45"/>'; }
  }
  r.log.forEach(function (e) {
    var t0 = e.t - e.age, yy = gy[e.k], col = staleCol(e.staleness), x0 = sx(t0), xe = sx(e.t);
    if (xe - x0 < 3) h += '<circle cx="' + xe + '" cy="' + yy + '" r="3.5" fill="' + col + '"/>';
    else h += '<path d="M' + x0.toFixed(1) + ' ' + yy + ' Q' + ((x0 + xe) / 2).toFixed(1) + ' ' + (yy - 9) + ' ' + xe.toFixed(1) + ' ' + yy + '" fill="none" stroke="' + col + '" stroke-width="2"/>' +
              '<circle cx="' + xe.toFixed(1) + '" cy="' + yy + '" r="3" fill="' + col + '"/>';
  });
  [0, 6, 9].forEach(function (k0, g) { h += svgT(W - R, gy[k0] - rh / 2 + 1, gtxt[g], { a: 'end', s: 10, h: 1 }); });
  $('tl5').setAttribute('viewBox', '0 0 ' + W + ' ' + Hh); $('tl5').innerHTML = h;
  $('tl5l').innerHTML = '<span><i style="background:' + cv('--c1') + '"></i>0 to 2 versions stale</span><span><i style="background:' + cv('--c3') + '"></i>3 to 19</span><span><i style="background:' + cv('--c0') + '"></i>20 or more</span><span><i style="background:' + cv('--mute') + ';opacity:.5"></i>a pass</span>';
  var full = runAsync(m5Opts({ rule: 'fedsat' })), sg = staleByGroup(full), inPass = S5.sched && S5.tau <= S5.L;
  barChart('stb', [0, 1, 2].map(function (g) { var v = sg.staleness[g]; return { name: M5G[g] + ' seen', col: ['--c1', '--c3', '--c0'][g], val: v, text: v.toFixed(1) + ' versions' }; }),
    { max: Math.max(10, Math.ceil(Math.max.apply(null, sg.staleness) / 10) * 10) });
  barChart('agb', [0, 1, 2].map(function (g) { var v = sg.age[g]; return { name: M5G[g] + ' seen', col: ['--c1', '--c3', '--c0'][g], val: v, text: v < 1 ? (v * 60).toFixed(0) + ' min' : v.toFixed(1) + ' h' }; }),
    { max: Math.max(2, Math.ceil(Math.max.apply(null, sg.age) / 4) * 4) });
  $('tlnote').innerHTML = inPass ? '<b>Scheduling is on and training (' + S5.tau + ' min) fits inside a pass (' + S5.L + ' min),</b> so every satellite takes the newest model at the start of a pass and hands in a few minutes later. The lines shrink to dots.' :
    (S5.sched ? '<b>Scheduling is on, but training (' + S5.tau + ' min) does not fit inside a pass (' + S5.L + ' min),</b> so satellites still train between passes and nothing changes.' :
      '<b>Scheduling is off:</b> each satellite takes the model at one pass and hands in at its next, so an update is about one revisit gap old.');
  $('tlnote').innerHTML += ' Over 14 days the often-seen satellites handed in ' + sg.count[0] + ' updates, the sometimes-seen ' + sg.count[1] + ' and the rarely seen ' + sg.count[2] + '.';
  show('dv-stale-state', { settings: { rareGap: S5.grare, trainingMinutes: S5.tau, passMinutes: S5.L, scheduling: S5.sched, trainsInsidePass: inPass, contactPattern: S5.cs - 20 },
    first48h: r.log.map(function (e) { return { satellite: 'S' + (e.k + 1), tookAt: e.t - e.age, handedInAt: e.t, staleness: e.staleness }; }),
    over14days: { meanStalenessByGroup: sg.staleness, meanAgeHoursByGroup: sg.age, updatesByGroup: sg.count } });
}

/* ----- Section 4: train with late updates ----- */
var M5RN = { sync: 'Synchronous FedAvg', fedasync: 'FedAsync', fedsat: 'FedSat' }, M5RC = { sync: '--acc', fedasync: '--c0', fedsat: '--c1' };
function m5Compute() {
  M5RES = {};
  ['sync', 'fedasync', 'fedsat'].forEach(function (rule) { M5RES[rule] = runOne(m5Opts({ rule: rule })); });
}
function m5Curves() {
  var x1 = S5.view === 'all' ? 336 : 72, xt = S5.view === 'all' ? [0, 48, 96, 144, 192, 240, 288, 336] : [0, 12, 24, 36, 48, 60, 72];
  var ser = ['sync', 'fedasync', 'fedsat'].map(function (rule) { return { name: M5RN[rule], col: M5RC[rule], step: true, xend: x1, w: rule === 'fedasync' ? 1.6 : 2.4, pts: M5RES[rule].pts.filter(function (p) { return p[0] <= x1; }) }; });
  lineChart('cv5', ser, { x0: 0, x1: x1, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: xt, xlab: 'hours (contact pattern ' + (S5.cs - 20) + ')', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('cv5l', ser);
}
function m5ClassBars() {
  var W = 360, H = 190, L = 34, B = 28, T = 10, h = '', rules = ['sync', 'fedasync', 'fedsat'], gw = (W - L - 6) / 4, bw = gw / 4.2;
  function sy(v) { return T + (1 - v) * (H - T - B); }
  [0, .5, 1].forEach(function (v) { h += '<line x1="' + L + '" x2="' + W + '" y1="' + sy(v) + '" y2="' + sy(v) + '" stroke="' + cv('--line') + '"/>' + svgT(L - 4, sy(v) + 4, v * 100 + '%', { a: 'end', s: 11 }); });
  for (var c = 0; c < 4; c++) {
    var x0 = L + c * gw + gw * .1;
    rules.forEach(function (rule, i) {
      var v = classAcc(M5RES[rule].W, M5RES[rule].test)[c];
      h += '<rect x="' + (x0 + i * bw) + '" y="' + sy(v) + '" width="' + (bw - 2) + '" height="' + (sy(0) - sy(v)) + '" fill="' + cv(M5RC[rule]) + '"/>';
    });
    h += svgT(x0 + 1.5 * bw, H - 10, 'class ' + M5N[c], { a: 'middle', s: 12, c: cv('--ink') });
  }
  $('cb5').innerHTML = h;
}
function m5Table() {
  var rows = ['sync', 'fedasync', 'fedsat'].map(function (rule) {
    var r = M5RES[rule], lw = lateWindow(r, 336, 48), sg = staleByGroup(r), ca = classAcc(r.W, r.test);
    return [dot(M5RC[rule]) + M5RN[rule], pc(lw.mean) + ' (' + pc(lw.lo, 0) + '–' + pc(lw.hi, 0) + ')', m5Hours(hoursToStay(r, .8)), pc(ca[3], 0), String(r.updates), sg.staleness[2] === null ? '–' : sg.staleness[2].toFixed(1)];
  });
  $('tb5').innerHTML = tableHTML(['Server rule', 'Last 2 days: mean (low–high)', 'Stays ≥ 80% after', 'Class D', 'Updates used', 'Rarely seen staleness'], rows);
}
function m5At(r, t) { var a = r.pts[0][1]; for (var i = 0; i < r.pts.length && r.pts[i][0] <= t; i++) a = r.pts[i][1]; return a; }
function m5Early() {
  var rules = ['sync', 'fedasync', 'fedsat'], a24 = {}, a72 = {}, t = {}, f = {};
  rules.forEach(function (r) { a24[r] = m5At(M5RES[r], 24); a72[r] = m5At(M5RES[r], 72); t[r] = hoursToStay(M5RES[r], .8); f[r] = lateWindow(M5RES[r], 336, 48); });
  var s = 'In the first 3 days: at 24 h synchronous FedAvg was at ' + pc(a24.sync, 0) + ', FedAsync at ' + pc(a24.fedasync, 0) + ' and FedSat at ' + pc(a24.fedsat, 0) +
    '; at 72 h they were at ' + pc(a72.sync, 0) + ', ' + pc(a72.fedasync, 0) + ' and ' + pc(a72.fedsat, 0) + '.';
  var r1 = M5RES.sync.pts.length > 1 ? M5RES.sync.pts[1][0] : null;
  if (r1 !== null && r1 > 24) s += ' Synchronous FedAvg had not finished a round by 24 h: its first round ended after ' + m5Hours(r1) + ', because it waits for every satellite.';
  var nm = function (r, i) { return i ? M5RN[r].replace('Synchronous', 'synchronous') : M5RN[r]; };
  var done = rules.filter(function (r) { return t[r] !== null; }).sort(function (a, b) { return t[a] - t[b]; }), groups = [];
  done.forEach(function (r) { var g = groups[groups.length - 1]; if (g && t[r] - t[g[0]] < 1) g.push(r); else groups.push([r]); });
  groups.forEach(function (g) { var h = t[g[0]]; s += ' ' + g.map(nm).join(' and ') + (h <= 72 ? ' settled at 80% after ' + m5Hours(h) + ', inside this window.' : ' settled at 80% only after ' + m5Hours(h) + ', after this window.'); });
  var never = rules.filter(function (r) { return t[r] === null; });
  if (never.length) s += ' ' + never.map(nm).join(' and ') + ' never settled at 80%.';
  if (Math.abs(f.sync.mean - f.fedsat.mean) < .015) s += ' Over the last two days FedSat and synchronous FedAvg end within about a point of each other, so the first days show how fast a rule reaches that level and the last days where it ends up.';
  $('v5').textContent = s;
}
function m5Sentence() {
  if (S5.view === '72') { m5Early(); return; }
  var f = {}, t = {};
  ['sync', 'fedasync', 'fedsat'].forEach(function (rule) { f[rule] = lateWindow(M5RES[rule], 336, 48); t[rule] = hoursToStay(M5RES[rule], .8); });
  var s = 'Over the last two days synchronous FedAvg averaged ' + pc(f.sync.mean) + ', FedAsync ' + pc(f.fedasync.mean) + ' (swinging between ' + pc(f.fedasync.lo, 0) + ' and ' + pc(f.fedasync.hi, 0) + ') and FedSat ' + pc(f.fedsat.mean) + '. ';
  var best = ['sync', 'fedasync', 'fedsat'].filter(function (r) { return t[r] !== null; }).sort(function (a, b) { return t[a] - t[b]; });
  var tie = best.filter(function (r) { return t[r] - t[best[0]] < 1; });
  s += !best.length ? 'No rule reached 80% and stayed there.' : tie.length > 1 ? tie.map(function (r, i) { return i ? M5RN[r].replace('Synchronous', 'synchronous') : M5RN[r]; }).join(' and ') + ' reached 80% and stayed there at about the same time, after ' + m5Hours(t[best[0]]) + '.' :
       M5RN[best[0]] + ' was the first to reach 80% and stay there, after ' + m5Hours(t[best[0]]) + '.';
  var never = ['sync', 'fedasync', 'fedsat'].filter(function (r) { return t[r] === null; });
  if (never.length) s += ' ' + never.map(function (r, i) { return i ? M5RN[r].replace('Synchronous', 'synchronous') : M5RN[r]; }).join(' and ') + ' never settled at 80%.';
  if (S5.tied && f.fedasync.mean < f.fedsat.mean - .05) s += ' With the switch on, FedAsync keeps being pulled toward the often-seen satellites, which hold A and B; look at its class D bar.';
  if (!S5.tied) s += ' With the switch off, every update teaches the same kind of data, so the asynchronous rules no longer lose accuracy by listening mostly to the often-seen satellites.';
  s += ' Press First 3 days to see how fast each rule got there.';
  $('v5').textContent = s;
}
function m5Cur() { $('cur5').textContent = 'Contact settings from section 3: rarely seen gap ' + S5.grare + ' h, training ' + S5.tau + ' min, pass ' + S5.L + ' min, scheduling ' + (S5.sched ? 'on' : 'off') + ', contact pattern ' + (S5.cs - 20) + '. Change them above.'; }
function m5Dev4() {
  var out = { settings: { alpha: S5.alpha, discount: S5.sf, a: S5.sa, b: S5.sb, tied: S5.tied, rareGap: S5.grare, trainingMinutes: S5.tau, passMinutes: S5.L, scheduling: S5.sched, contactPattern: S5.cs - 20, days: 14 } };
  ['sync', 'fedasync', 'fedsat'].forEach(function (rule) {
    var r = M5RES[rule], lw = lateWindow(r, 336, 48);
    out[rule] = { updatesUsed: r.updates, versions: r.versions, last2days: lw, staysAt80After: hoursToStay(r, .8), classAccuracy: classAcc(r.W, r.test), staleness: staleByGroup(r),
                  curveEvery10thPoint: r.pts.filter(function (_, i) { return i % 10 === 0; }) };
  });
  show('dv-run-state', out);
}
function m5Full() { m5Timeline(); m5Compute(); m5Cur(); m5Curves(); m5ClassBars(); m5Table(); m5Sentence(); m5Dev4(); }
function m5Redraw() { m5DrawStep(); m5DrawRules(); m5DrawSched(); m5Timeline(); m5Curves(); m5ClassBars(); }
function m5Controls() {
  function sl(id, key, fmt, heavy) {
    var el = $(id), out = el.nextElementSibling;
    el.value = S5[key]; out.textContent = fmt(S5[key]);
    el.oninput = function () { out.textContent = fmt(+el.value); };
    el.onchange = function () { S5[key] = +el.value; heavy(); };
  }
  sl('g5', 'grare', function (x) { return x + ' h'; }, m5Full);
  sl('t5', 'tau', function (x) { return x + ' min'; }, m5Full);
  sl('p5', 'L', function (x) { return x + ' min'; }, m5Full);
  sl('a5', 'alpha', function (x) { return x.toFixed(2); }, function () { m5Compute(); m5Curves(); m5ClassBars(); m5Table(); m5Sentence(); m5Dev4(); });
  $('sch5').onchange = function () { S5.sched = this.checked; m5Full(); };
  $('tied5').onchange = function () { S5.tied = this.checked; m5Compute(); m5Curves(); m5ClassBars(); m5Table(); m5Sentence(); m5Dev4(); };
  $('sf5').onchange = function () { S5.sf = this.value; m5Compute(); m5Curves(); m5ClassBars(); m5Table(); m5Sentence(); m5Dev4(); };
  $('ncp5').onclick = function () { S5.cs++; m5Full(); };
  [['vAll', 'all'], ['v72', '72']].forEach(function (b) { $(b[0]).onclick = function () { S5.view = b[1]; $('vAll').className = b[1] === 'all' ? 'p' : ''; $('v72').className = b[1] === '72' ? 'p' : ''; m5Curves(); m5Sentence(); }; });
}

/* ----- Beginner: remember and understand ----- */
function m5Beginner() {
  var DEFS = ['How many versions the server has moved since the satellite took the model', 'The hours between taking the model and handing in the update',
              'A server that changes the global model whenever an update arrives', 'The share α·s(staleness) that an arriving model gets in FedAsync',
              'A function s that makes the mixing weight smaller for older updates', 'Taking the model at the start of the pass in which the update is handed in'];
  var h = 'Reread sections 1 and 2.';
  quizSel('bmatch', [
    { q: '<b>Staleness</b> of an update', opts: DEFS, a: 0, why: 'It counts versions, s = v_now − v_taken.', hint: h },
    { q: '<b>Age</b> of an update', opts: DEFS, a: 1, why: 'It counts hours; versions pile up faster when many satellites report.', hint: h },
    { q: '<b>Asynchronous</b> server', opts: DEFS, a: 2, why: 'It never waits for a round to close.', hint: h },
    { q: '<b>Mixing weight</b> α<sub>t</sub>', opts: DEFS, a: 3, why: 'New W = (1 − α_t)·W + α_t·w.', hint: h },
    { q: '<b>Staleness discount</b>', opts: DEFS, a: 4, why: 'Constant, polynomial or hinge in FedAsync.', hint: h },
    { q: '<b>Predictive scheduling</b>', opts: DEFS, a: 5, why: 'It needs training to fit inside the pass.', hint: h }
  ], function () { mark(1, 'match'); });
  var pos = ['First', 'Second', 'Third', 'Fourth', 'Fifth'], ho = 'Use the four steps of the figure in section 1 and the FedAsync box in section 2.';
  quizSel('border', [
    { q: 'Other satellites hand in updates and the server’s version grows', opts: pos, a: 2, why: 'Each update the server uses makes a new version.', hint: ho },
    { q: 'The server mixes it in with weight α·s(staleness)', opts: pos, a: 4, why: 'That is the FedAsync step.', hint: ho },
    { q: 'At a pass, the satellite takes the newest model, version v', opts: pos, a: 0, why: 'Staleness is counted from this version.', hint: ho },
    { q: 'At its next pass, the satellite hands in its update', opts: pos, a: 3, why: 'Without scheduling it can hand in only at a later pass.', hint: ho },
    { q: 'The satellite trains on board', opts: pos, a: 1, why: 'Here for about 2 minutes, then it waits for the next pass.', hint: ho }
  ], function () { mark(1, 'order'); });
  var R = ['Synchronous FedAvg', 'FedAsync', 'FedSat'], hr = 'Compare the three boxes in section 2.';
  quizSel('bclass', [
    { q: 'Every update the server uses has staleness 0.', opts: R, a: 0, why: 'All satellites start from the version the server just sent.', hint: hr },
    { q: 'The weight an update gets can depend on how stale it is.', opts: R, a: 1, why: 'Through the staleness function s.', hint: hr },
    { q: 'The server keeps the latest model from every satellite and swaps one when it arrives.', opts: R, a: 2, why: 'The global model is their n_k / n average.', hint: hr },
    { q: 'A satellite that reports 70 times a day is mixed in 70 times a day.', opts: R, a: 1, why: 'Every arrival is mixed in with the same α (before the discount).', hint: hr },
    { q: 'A rarely seen satellite holds up everyone.', opts: R, a: 0, why: 'The round closes only when the last update is back.', hint: hr },
    { q: 'A rarely seen satellite keeps its full n_k / n share between its passes.', opts: R, a: 2, why: 'Its share is older, but its weight does not shrink.', hint: hr }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
var M5BASE = { alpha: .5, sf: 'const', sa: .5, sb: 4, sched: false, tau: 2, L: 5, tied: true, grare: 24, days: 14 };
function m5Setting(rule, x) {
  var o = { rule: rule, alpha: M5BASE.alpha, sf: M5BASE.sf, sa: M5BASE.sa, sb: M5BASE.sb, sched: M5BASE.sched, tau: M5BASE.tau / 60, L: M5BASE.L / 60, tied: true, grare: 24, H: 336 }, k;
  for (k in x) o[k] = x[k];
  return o;
}
function m5Exp(names, list, pickCorrect, verdict, why) {
  var res = list.map(function (x) { return overPatterns(m5Setting(x[0], x[1]), 5, 21); }), cols = ['--c0', '--acc', '--c1'];
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], step: true, xend: 336, w: 1.8, pts: r.runs[0].pts }; }),
    chart: { x0: 0, x1: 336, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 48, 96, 144, 192, 240, 288, 336], xlab: 'hours (contact pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } },
    head: ['Setting', 'Last 2 days', 'Swing', 'Stays ≥ 80% after', 'Class D', 'Rarely seen staleness'],
    rows: res.map(function (r, i) { return [dot(cols[i]) + names[i], pc(r.lateMedian), (r.swingMedian * 100).toFixed(1) + ' pts', m5Hours(r.hours80Median), pc(r.classMedians[3], 0), (r.staleMedians[2] === null ? '–' : r.staleMedians[2].toFixed(1))]; }),
    correct: pickCorrect(res), verdict: verdict(res), why: why,
    live: res.map(function (r, i) { return { setting: names[i], last2daysMedian: r.lateMedian, last2daysByPattern: r.lateMeans, swingMedian: r.swingMedian, staysAt80After: r.hours80, classMedians: r.classMedians, stalenessByGroup: r.staleMedians, updatesMedian: r.updatesMedian }; })
  };
}
function m5Best(res, f) { var v = res.map(f), m = Math.max.apply(null, v); return v.indexOf(m); }
var M5EXP = {
  alpha: { q: 'FedAsync with data tied to the orbit: which α gives the highest accuracy over the last two days?', opts: ['α = 0.1', 'α = 0.5', 'α = 0.9', 'No difference'],
    run: function () {
      var names = ['α = 0.1', 'α = 0.5', 'α = 0.9'];
      return m5Exp(names, [0.1, 0.5, 0.9].map(function (a) { return ['fedasync', { alpha: a }]; }),
        function (res) { return [m5Best(res, function (r) { return r.lateMedian; })]; },
        function (res) { var i = m5Best(res, function (r) { return r.lateMedian; }); return names[i] + ' was highest over the last two days (' + pc(res[i].lateMedian) + ', median of 5 contact patterns).'; },
        'Every arriving model is mixed in with weight α, and most arrivals come from the often-seen satellites holding A and B. A large α lets each of those updates overwrite much of what the rarely seen satellites taught, so the model swings toward the last satellite heard. A small α forgets more slowly, so class D survives longer between its rare updates. That fits the FedAsync paper’s finding that a large α can make convergence unstable. None of the three reaches the synchronous 87%, because a smaller α only slows the forgetting.');
    } },
  discount: { q: 'FedAsync (α = 0.5) with data tied to the orbit: what does discounting stale updates (polynomial or hinge) do to the accuracy on class D?', opts: ['Raises it', 'Lowers it', 'Leaves it about the same'],
    run: function () {
      var names = ['Constant', 'Polynomial a = 0.5', 'Hinge a = 0.5, b = 4'];
      return m5Exp(names, [['fedasync', { sf: 'const' }], ['fedasync', { sf: 'poly' }], ['fedasync', { sf: 'hinge' }]],
        function (res) { var d0 = res[0].classMedians[3], lo = Math.max(res[1].classMedians[3], res[2].classMedians[3]), hi = Math.min(res[1].classMedians[3], res[2].classMedians[3]); return hi > d0 + .03 ? [0] : lo < d0 - .03 ? [1] : [2]; },
        function (res) { return 'Class D: ' + names.map(function (n, i) { return n.split(' ')[0].toLowerCase() + ' ' + pc(res[i].classMedians[3], 0); }).join(', ') + ' (medians of 5 contact patterns).'; },
        'A discount gives old updates less weight. Here the oldest updates are the ones from the rarely seen satellites (about 95 versions stale), which are the only ones holding class D. So the discount turns their already rare voice down even further. Staleness is not the same as bad data: in satellite FL the stalest updates are often the most unusual ones, which is why the FedSat paper uses a hinge that ignores the staleness no satellite can avoid, about one orbital period.');
    } },
  sched: { q: 'FedSat with scheduling on and a 5-minute pass. Training takes 2, 4 or 10 minutes. Which settle at 80% within a day?', opts: ['Only 2 minutes', '2 and 4 minutes', 'All three', 'None'],
    run: function () {
      var names = ['τ = 2 min', 'τ = 4 min', 'τ = 10 min'];
      return m5Exp(names, [2, 4, 10].map(function (m) { return ['fedsat', { sched: true, tau: m / 60 }]; }),
        function (res) { var ok = res.map(function (r) { return r.hours80Median !== null && r.hours80Median <= 24; }); return ok[0] && ok[1] && ok[2] ? [2] : ok[0] && ok[1] ? [1] : ok[0] ? [0] : [3]; },
        function (res) { return 'Stays at 80% after: ' + names.map(function (n, i) { return n + ' ' + m5Hours(res[i].hours80Median); }).join(', ') + ' (median of 5 contact patterns).'; },
        'Scheduling works only when training fits inside a pass. With 2 or 4 minutes it does: every satellite takes the newest model at the start of a pass and hands in a few minutes later, so staleness drops to almost 0 and the rarely seen satellites deliver class D at their first pass instead of their second. With 10 minutes the satellites must train between passes again, and FedSat is back to about 40 hours. That matches the scheduling paper: a large gain with 30 seconds of training and none with 30 minutes.');
    } }
};
function m5Intermediate() {
  numPair({ id: 'q1', ans: 0.125, tol: 0.002, right: 'α·s = 0.5 × (15 + 1)^−0.5 = 0.5 × 1/4 = 0.125. So the arriving model gets 12.5% of the new global model.',
            hint: 'Polynomial discount: s = (staleness + 1)^−a. Here (16)^−0.5 = 1/4; multiply by α.' },
          { id: 'q2', ans: 0.93, tol: 0.002, right: 'W + (n_k / n)(w_k,new − w_k,previous) = 0.90 + (1/12)(0.66 − 0.30) = 0.90 + 0.03 = 0.93.',
            hint: 'Only this satellite’s share changes: add (1/12) times the difference between its new and previous value.' }, 2, 'calc');
  initPredict({ exps: M5EXP });
  quizSel('bill', [
    { q: 'With data tied to the orbit and scheduling on, staleness is almost 0, yet FedAsync’s class D stays near 20%. Which cause is left?',
      opts: ['The often-seen satellites hand in most of the updates and each is mixed in with the same α', 'Class D is harder to learn', 'Scheduling makes the updates too fresh'],
      a: 0, why: 'About 83% of the updates come from the six often-seen satellites, which hold A and B.', hint: 'See “How often each satellite reports” in section 5.' },
    { q: 'Why does a staleness discount lower class D here?',
      opts: ['The stalest updates come from the rarely seen satellites, the only ones holding class D', 'The discount makes every update count less equally', 'Discounting removes the often-seen updates'],
      a: 0, why: 'Old is not the same as wrong; here old means rare.', hint: 'See “Discounting stale updates backfires” in section 5.' },
    { q: 'Why does FedSat end near synchronous FedAvg’s accuracy without waiting for anyone?',
      opts: ['Each satellite keeps one share of the average, n_k / n, however often it reports', 'It uses fresher updates than FedAvg', 'It drops the rarely seen satellites'],
      a: 0, why: 'Reporting more often refreshes a share; it does not enlarge it.', hint: 'See the FedSat box in section 2.' },
    { q: 'With data tied to the orbit, why does scheduling cut FedSat’s hours to 80% from about 40 to about 11?',
      opts: ['The rarely seen satellites deliver at their first pass instead of their second, and every update starts from a fresh model', 'Scheduling doubles the number of updates', 'Scheduling skips the rarely seen satellites'],
      a: 0, why: 'Class D enters the average one revisit gap sooner.', hint: 'Compare the timelines in section 3 with scheduling off and on.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
function m5Read() {
  var d = { alpha: +$('stA').value, sf: $('stSf').value, sa: +$('stSa').value, sb: +$('stSb').value, sched: $('stSch').checked, tau: +$('stT').value, L: +$('stP').value,
            tied: $('stTied').checked, grare: +$('stG').value, days: +$('stY').value };
  if (d.days < 3) throw new Error('the run needs at least 3 days, so that the last two days can be measured.');
  return d;
}
function m5RunDesign(d, rule) {
  return overPatterns({ rule: rule, alpha: d.alpha, sf: d.sf, sa: d.sa, sb: d.sb, sched: d.sched, tau: d.tau / 60, L: d.L / 60, tied: d.tied, grare: d.grare, H: d.days * 24 }, 5, 21);
}
function m5Diff(d, rule) {
  var x = [], B = M5BASE;
  x.push({ sync: 'synchronous FedAvg', fedasync: 'FedAsync α = ' + d.alpha + (d.sf === 'const' ? '' : ', ' + d.sf + ' discount'), fedsat: 'FedSat', custom: 'your own rule' }[rule]);
  if (d.sched) x.push('scheduling on');
  if (!d.tied) x.push('data not tied to orbit');
  if (d.grare !== B.grare) x.push('rare gap ' + d.grare + ' h');
  if (d.tau !== B.tau) x.push('training ' + d.tau + ' min');
  if (d.L !== B.L) x.push('pass ' + d.L + ' min');
  if (d.days !== B.days) x.push(d.days + ' days');
  return x.join('; ');
}
function m5Notes(r, b) {
  var d = r.design, n = [], inPass = d.sched && d.tau <= d.L;
  n.push('Accuracy: ' + pc(r.lateMedian) + ' over the last two days (median of 5 contact patterns), swinging by ' + (r.swingMedian * 100).toFixed(1) + ' points. The baseline averaged ' + pc(b.lateMedian) + '.');
  n.push('Speed: ' + (r.hours80Median === null ? 'it stayed at 80% or more in only ' + r.settled80 + ' of 5 contact patterns' : 'it reached 80% and stayed there after a median of ' + m5Hours(r.hours80Median)) + ' (baseline: ' + m5Hours(b.hours80Median) + ').');
  n.push('Class D: ' + pc(r.classMedians[3], 0) + (d.tied ? '. With the switch on, class D lives only on the rarely seen satellites, so it shows whether their updates still count.' : '. With the switch off every satellite holds every class.'));
  n.push(r.staleMedians[2] === null ? 'Staleness: the rarely seen satellites handed in no update in this run.' : 'Staleness: the rarely seen satellites’ updates were ' + r.staleMedians[2].toFixed(1) + ' versions stale on average' + (r.rule === 'sync' ? ' (always 0 when the server waits for everyone).' : '.'));
  if (d.sched && !inPass) n.push('Scheduling: training (' + d.tau + ' min) does not fit inside the pass (' + d.L + ' min), so scheduling changed nothing.');
  if (inPass) n.push('Scheduling: training fits inside the pass, so every update starts from the newest model and is handed in a few minutes later.');
  if (r.rule === 'fedasync' && d.tied) n.push('FedAsync: the often-seen satellites hand in about 83% of the updates, so with data tied to the orbit the model keeps drifting toward A and B.');
  if (r.rule === 'custom') n.push('Rule: your own code decided how each arriving update changed the global model.');
  return n;
}
function m5StudioChart(runs) {
  var H = Math.max.apply(null, runs.map(function (r) { return r.design.days * 24; })), step = H <= 72 ? 12 : H <= 168 ? 24 : H <= 336 ? 48 : 72, xt = [];
  for (var t = 0; t <= H; t += step) xt.push(t);
  var ser = runs.map(function (r) { return { name: r.name, col: r.col, step: true, xend: r.design.days * 24, w: r.base ? 2 : 1.8, dash: r.base ? 1 : 0, pts: r.runs[0].pts }; });
  lineChart('stc', ser, { x0: 0, x1: H, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: xt, xlab: 'hours (contact pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('stl', ser);
}
var M5EX = {
  fedasync: '// u: { k, group, staleness, ageHours, w, base, W, latest, share, visits, visitsPerDay, t, memory }\n//   w: the arriving model (12 numbers); W: the current global model\n//   base: the model the satellite started from; latest[j]: the last model from satellite j\n//   share: n_k / n; visits[j]: passes a day of satellite j; memory: an object kept between calls\n// return the new global model (12 numbers), or null to leave it as it is\nvar a = 0.5;                                  // FedAsync with alpha = 0.5 and no discount\nreturn u.W.map(function (x, j) { return (1 - a) * x + a * u.w[j]; });',
  fedsat: '// FedSat: replace this satellite\'s share of the average with its new model.\nreturn u.W.map(function (x, j) { return x + u.share * (u.w[j] - u.latest[u.k][j]); });',
  buffer: '// In the spirit of FedBuff: collect the changes of 3 updates, then add their average.\nvar buf = u.memory.buf || (u.memory.buf = []);\nbuf.push(u.w.map(function (x, j) { return x - u.base[j]; }));\nif (buf.length < 3) return null;              // keep the model as it is for now\nvar W = u.W.map(function (x, j) {\n  var s = 0; buf.forEach(function (d) { s += d[j]; });\n  return x + s / buf.length;\n});\nu.memory.buf = [];\nreturn W;',
  plus: '// FedSat+: as FedSat, but each satellite\'s share is n_k / (visits a day), normalized.\n// It gives rarely seen satellites a larger share.\nvar tot = 0;\nu.visits.forEach(function (v) { tot += (1 / 12) / v; });\nvar s = ((1 / 12) / u.visits[u.k]) / tot;\nreturn u.W.map(function (x, j) { return x + s * (u.w[j] - u.latest[u.k][j]); });'
};
function m5Studio() {
  [['stG', 'stGo', function (x) { return x + ' h'; }], ['stT', 'stTo', function (x) { return x + ' min'; }], ['stP', 'stPo', function (x) { return x + ' min'; }],
   ['stY', 'stYo', function (x) { return x + ' d'; }], ['stA', 'stAo', function (x) { return x.toFixed(2); }], ['stSa', 'stSao', function (x) { return x.toFixed(1); }], ['stSb', 'stSbo', function (x) { return x; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  initStudio({
    read: m5Read, baseline: M5BASE, baseName: 'Baseline (synchronous FedAvg)', baseRule: 'sync',
    run: function (d, rule) { return m5RunDesign(d, rule.key === 'custom' ? rule.fn : rule.key); },
    rules: { sync: { fn: 'sync', src: 'Built-in rule: see run_sync in the PyTorch file at the top of the page (wait for every satellite, then average).' },
             fedasync: { fn: 'fedasync', src: fedAsync.toString() + '\n\n' + discount.toString() }, fedsat: { fn: 'fedsat', src: fedSat.toString() } },
    codeArgs: ['u'], examples: M5EX, diff: m5Diff,
    columns: [{ h: 'Last 2 days', f: function (r) { return pc(r.lateMedian); } }, { h: 'Swing', f: function (r) { return (r.swingMedian * 100).toFixed(1) + ' pts'; } },
              { h: 'Stays ≥ 80% after', f: function (r) { return m5Hours(r.hours80Median); } }, { h: 'Class D', f: function (r) { return pc(r.classMedians[3], 0); } },
              { h: 'Rare staleness', f: function (r) { return r.staleMedians[2] === null ? '–' : r.staleMedians[2].toFixed(1); } }, { h: 'Updates', f: function (r) { return String(r.updatesMedian); } }],
    goals: {
      fast: { met: function (r) { var d = r.design; return d.tied && d.tau >= 2 && d.L <= 5 && r.hours80Median !== null && r.classMedians[3] >= .7; },
              cost: function (r) { return r.hours80Median; }, costText: function (r) { return m5Hours(r.hours80Median) + ' to stay at 80%'; } },
      long: { met: function (r) { var d = r.design; return d.tied && d.tau >= 10 && d.L <= 5 && r.hours80Median !== null && r.classMedians[3] >= .7; },
              cost: function (r) { return r.hours80Median; }, costText: function (r) { return m5Hours(r.hours80Median) + ' to stay at 80%'; } },
      steady: { met: function (r) { var d = r.design; return !d.tied && r.hours80Median !== null && r.swingMedian < .01; },
                cost: function (r) { return r.hours80Median; }, costText: function (r) { return m5Hours(r.hours80Median) + ' to stay at 80%'; } }
    },
    notes: m5Notes, chart: m5StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, last2daysMedian: r.lateMedian, last2daysByPattern: r.lateMeans, swingMedian: r.swingMedian, staysAt80After: r.hours80,
                                  staysAt80Median: r.hours80Median, classMedians: r.classMedians, stalenessByGroup: r.staleMedians, ageHoursByGroup: r.ageMedians, updatesMedian: r.updatesMedian }; }
  });
}

function initM5() {
  initLevels({
    navs: {
      1: [['#s1', '1 What makes an update stale'], ['#s2', '2 Three ways to use an update'], ['#s2b', 'Scheduling'], ['#bact', 'Recall and explain']],
      2: [['#s3', '3 Staleness on the timeline'], ['#s4', '4 Train with late updates'], ['#s5', '5 Fast is not fair here'], ['#lab', 'Guided experiments']],
      3: [['#s6', '6 What else helps'], ['#s7', '7 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz'], ['#sources', 'Sources']],
    need: { 1: ['match', 'order', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m5Stepper(); m5DrawRules(); m5DrawSched(); m5Controls(); m5Full();
  m5Beginner(); m5Intermediate(); m5Studio();
  initDev({ stale1: [m5StepData, runAsync], rules: [discount, fedAsync, fedSat], stale: [makeContacts, contactList, staleByGroup], run: [runAsync, runSync, hoursToStay, lateWindow],
            lab: [overPatterns, median, m5Exp], st: [m5RunDesign, overPatterns, runAsync] });
  show('dv-rules-state', { example: 'FedAsync with alpha = 0.5 and the polynomial discount (a = 0.5)', stalenessToWeight: [0, 1, 3, 15, 95].map(function (s) { return { staleness: s, mixingWeight: 0.5 * discount(s, 'poly', 0.5, 4) }; }) });
  if (window.matchMedia && matchMedia('(prefers-color-scheme:dark)').addEventListener)
    matchMedia('(prefers-color-scheme:dark)').addEventListener('change', function () { m5Redraw(); predDraw(); stuDraw(); });
}

(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
initM5();

(function(){
function el(i){return document.getElementById(i)}
function RAW(o){if(typeof o==='number')return isFinite(o)?o:String(o);if(Array.isArray(o)||(o&&o.buffer))return Array.prototype.map.call(o,RAW);if(o&&typeof o==='object'){var out={},k;for(k in o)out[k]=RAW(o[k]);return out}return o}
function J(i){var e=el(i);if(!e)return null;if(e.__raw){try{return JSON.parse(JSON.stringify(RAW(e.__raw)))}catch(x){}}try{return JSON.parse(e.textContent)}catch(x){return null}}
function LC(out,watch,fn){var o=el(out);if(!o)return;var last=null,pend=false;
function run(){pend=false;var h=null;try{h=fn()}catch(x){h=null}if(h!=null&&h!==last){last=h;o.innerHTML=h}}
function sch(){if(!pend){pend=true;setTimeout(run,0)}}
(watch||[]).forEach(function(w){var e=typeof w==='string'?el(w):w;if(e)new MutationObserver(sch).observe(e,{childList:true,characterData:true,subtree:true,attributes:true})});run();return run}
function pc(x,d){return x==null?'–':(x*100).toFixed(d||0)+'%'}
function h1(x){return x==null?'never':(x<10?x.toFixed(1):Math.round(x))+' h'}
window.LCK={el:el,J:J,LC:LC,pc:pc,h1:h1};
})();

(function(){var K=window.LCK,LC=K.LC,J=K.J,el=K.el,pc=K.pc,h1=K.h1;

function m5ShareChart() {
  var a = [], f = [], j;
  for (j = 0; j <= 12; j++) { a.push([j, 0.5 * Math.pow(0.5, j)]); f.push([j, 1 / 12]); }
  var ser = [{ name: 'FedAsync (α = 0.5)', col: '--c0', step: true, xend: 12, pts: a },
             { name: 'FedSat', col: '--c1', step: true, xend: 12, pts: f }];
  lineChart('fsw', ser, { x0: 0, x1: 12, y0: 0, y1: .5, yt: [0, .1, .2, .3, .4, .5], yfmt: function (y) { return Math.round(y * 100) + '%'; },
                          xt: [0, 2, 4, 6, 8, 10, 12], xlab: 'updates from other satellites since S10 reported' });
  legend('fswl', ser);
}
m5ShareChart();
if (window.matchMedia && matchMedia('(prefers-color-scheme:dark)').addEventListener) matchMedia('(prefers-color-scheme:dark)').addEventListener('change', m5ShareChart);

})();
</script>
</body>
</html>
'''
