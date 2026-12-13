"""Module 6: Resource heterogeneity

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 6: Resource heterogeneity'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 6: Resource heterogeneity</title>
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

.src li{margin-top:6px}
#gbtn{margin:0 0 8px}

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
.eqn{margin:10px 0;padding:9px 12px;border-radius:8px;background:color-mix(in srgb,var(--ink) 5%,var(--surf));font-family:"Cambria Math","STIX Two Math","Times New Roman",serif;font-size:16px;line-height:1.7;text-align:center;overflow-x:auto}
.eqn small{display:block;font-family:inherit;font-size:13px;color:var(--mute)}
</style>
</head>
<body>
<main>
<p style="margin:0 0 6px"><span class="tag">Module 6 of 8 · Live demo</span></p>
<h1>Resource heterogeneity: when satellites compute at different speeds</h1>
<p class="lede">Modules 4 and 5 gave every satellite the same training time. Real satellites differ: some carry faster processors, and all of them share a small, solar-charged power budget. A slow satellite either holds up a round, misses it, or hands in less work than the others. This module shows what each choice does to speed, to the energy spent and to which data the model learns, and why simply averaging uneven work quietly favors the fast satellites. Every number you can move is defined.</p>
<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module6_pytorch.py and run it</summary><pre>"""Module 6 (resource heterogeneity) in PyTorch: the same satellites, the same ways of handling slow
satellites and the same results as the visualizations on the Module 6 page.

Run it with:  python module6_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the page,
which computes in JavaScript double precision. Accuracies, steps and rounds come out identical;
weights agree to about 1e-14, because the browser and Python round cos, log and exp differently
in the last bit.
"""
import math
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C, K = 4, 12                                               # 4 classes, 12 satellites
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]
SD, LR = 1.0, 0.5                                          # class spread; local step size
FAST, MID = 40, 20                                         # local steps per hour of the fast and medium tiers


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


# --- satellites, data and computing speeds ---
def tier(k):
    """Satellites 1-6 have fast computers, 7-9 medium, 10-12 slow (0, 1, 2)."""
    return 0 if k &lt; 6 else (1 if k &lt; 9 else 2)

def sat_class(k):
    """With the switch on: fast satellites hold A or B, medium hold C, slow hold D."""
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

def make_speeds(rho, hp):
    """Hardware pattern hp: each satellite's local steps per hour is its tier's speed times 0.8 to 1.2.
    The slow tier runs at rho times the fast tier's speed."""
    r = rng(hp * 7717)
    base = [FAST, MID, FAST * rho]
    return [base[tier(k)] * (0.8 + 0.4 * r()) for k in range(K)]


# --- model and training (the classifier of Modules 3 to 5) ---
def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()

def class_accuracy(W, data):
    X, y = data
    right = torch.argmax(X @ W.T, dim=1) == y
    return [right[y == c].double().mean().item() for c in range(C)]

def train(W0, data, steps, lr=LR, mu=0.0):
    """`steps` passes of full-batch gradient descent on the cross-entropy loss. With mu &gt; 0 the loss also has
    FedProx's proximal term mu/2 ||W - W0||^2, which pulls the weights back toward the model received."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(steps):
        loss = F.cross_entropy(X @ W.T, y)
        if mu:
            loss = loss + mu / 2 * ((W - W0) ** 2).sum()
        grad, = torch.autograd.grad(loss, W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()


# --- one round ---
def round_steps(rule, speeds, E, T):
    """How many local steps each satellite finishes. "wait": the round lasts until the slowest has done E steps.
    Any other rule: the round lasts T hours and a satellite does what fits, at most E."""
    length = max(E / s for s in speeds) if rule == "wait" else T
    return length, [min(E, math.floor(s * length + 1e-9)) for s in speeds]

def fed_avg(r):
    """FedAvg: the n_k / n average of the models that are included."""
    m = sum(r["n"][k] for k in r["include"])
    return sum(r["n"][k] / m * r["models"][k] for k in r["include"])

def fed_nova(r):
    """FedNova: average each satellite's change per local step, then scale by tau_eff = the n_k / n average of the steps."""
    m = sum(r["n"][k] for k in r["include"])
    teff = sum(r["n"][k] / m * r["steps"][k] for k in r["include"])
    return r["W"] + teff * sum(r["n"][k] / m * (r["models"][k] - r["W"]) / r["steps"][k] for k in r["include"])

RULES = {                                                  # proximal term?, drop unfinished satellites?, aggregation
    "wait": (False, False, fed_avg),                       # wait for everyone to finish E steps
    "drop": (False, True, fed_avg),                        # deadline T, drop whoever has not finished E steps
    "partial": (False, False, fed_avg),                    # deadline T, keep partial work
    "prox": (True, False, fed_avg),                        # the same, with the proximal term (FedProx)
    "nova": (False, False, fed_nova),                      # the same, normalized averaging (FedNova)
}

def run_rounds(rule="wait", T=1.0, E=20, mu=0.1, rho=0.1, comm=0.25, tied=True, hp=1, H=24):
    """Train round after round until the clock passes H hours. Every round costs `comm` hours to send the model
    and collect the updates, on top of the computing. rule: a key of RULES, or your own function, which gets
    {W, models, steps, include, n, E, speeds, tier, round, memory} and returns the new global model."""
    d = make_data(tied)
    sp = make_speeds(rho, hp)
    use_mu, drop, agg = (True, False, rule) if callable(rule) else RULES[rule]
    nk = [len(y) for _, y in d["clients"]]
    W, t, rounds, work, thrown, busy, avail, memory, log = torch.zeros(C, 3), 0.0, 0, 0, 0, 0.0, 0.0, {}, []
    pts = [(0.0, accuracy(W, d["test"]))]
    while True:
        length, steps = round_steps("wait" if rule == "wait" else "deadline", sp, E, T)
        tend = t + length + comm
        if tend &gt; H or rounds &gt;= 2000:
            break
        models, include = [None] * K, []
        for k in range(K):
            work, busy, avail = work + steps[k], busy + steps[k] / sp[k], avail + length
            if steps[k] &lt; 1:
                continue
            if drop and steps[k] &lt; E:                      # the work is done, then thrown away
                thrown += steps[k]
                continue
            models[k] = train(W, d["clients"][k], steps[k], mu=mu if use_mu else 0.0)
            include.append(k)
        if include:
            W = agg({"W": W.clone(), "models": models, "steps": list(steps), "include": list(include), "n": list(nk), "E": E,
                     "speeds": list(sp), "tier": [tier(k) for k in range(K)], "round": rounds, "memory": memory}).clone()
        rounds, t = rounds + 1, tend
        pts.append((t, accuracy(W, d["test"])))
        log.append({"len": length, "steps": steps, "include": include})
    return {"pts": pts, "W": W, "test": d["test"], "rounds": rounds, "log": log, "speeds": sp,
            "thrown_share": thrown / work if work else 0, "busy_share": busy / avail if avail else 0}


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

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

def over_patterns(rule, n=5, first=1, **setting):
    """One setting run on hardware patterns first, first + 1, ...: medians and ranges."""
    runs = [run_rounds(rule, hp=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "thrown_median": median([r["thrown_share"] for r in runs]),
            "busy_median": median([r["busy_share"] for r in runs])}


# --- the tug of war: two satellites on a one-number problem (after Wang et al., 2020) ---
def tug_of_war(tau1, tau2, eta, mu, rounds):
    """Satellite i's loss is (x - e_i)^2 / 2 with e = -1 and +1, so the best shared x is 0. Each round both start
    from x and take tau_i gradient steps of size eta. Returns where FedAvg, FedProx and FedNova end up."""
    e, tau = [-1.0, 1.0], [tau1, tau2]
    def local(x0, i, m):
        y = torch.tensor(x0, requires_grad=True)
        for _ in range(tau[i]):
            loss = (y - e[i]) ** 2 / 2 + m / 2 * (y - x0) ** 2
            g, = torch.autograd.grad(loss, y)
            with torch.no_grad():
                y -= eta * g
        return y.item()
    x = {"avg": 0.8, "prox": 0.8, "nova": 0.8}
    for _ in range(rounds):
        x["avg"] = (local(x["avg"], 0, 0) + local(x["avg"], 1, 0)) / 2
        x["prox"] = (local(x["prox"], 0, mu) + local(x["prox"], 1, mu)) / 2
        b1, b2, teff = local(x["nova"], 0, 0), local(x["nova"], 1, 0), (tau1 + tau2) / 2
        x["nova"] = x["nova"] + teff * ((b1 - x["nova"]) / tau1 + (b2 - x["nova"]) / tau2) / 2
    return x


# --- Intermediate: the three guided experiments (median over hardware patterns 1 to 5) ---
EXPERIMENTS = {
    "deadline": [("drop", dict(T=T)) for T in (1, 3, 7)],
    "fixes": [("partial", {}), ("prox", dict(mu=1)), ("nova", {})],
    "slow": [("wait", dict(rho=r)) for r in (0.05, 0.1, 0.5)],
}

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]


# --- Advanced: the design studio ---
def run_design(design, rule):
    """design: T, E, mu, rho, comm, tied, hours. rule: a key of RULES or your own function."""
    return over_patterns(rule, T=design["T"], E=design["E"], mu=design["mu"], rho=design["rho"], comm=design["comm"],
                         tied=design["tied"], H=design["hours"])

def tier_shares(r):
    """An example of your own rule: give each hardware tier a third of the average, split among its included
    satellites, so that a tier's weight does not depend on how many steps its satellites managed."""
    count = [sum(1 for k in r["include"] if r["tier"][k] == g) for g in range(3)]
    tiers = sum(1 for c in count if c)
    return sum(1 / tiers / count[r["tier"][k]] * r["models"][k] for k in r["include"])


if __name__ == "__main__":
    pct = lambda a: f"{a * 100:.1f}%"
    length, steps = round_steps("deadline", make_speeds(0.1, 1), 20, 1.0)
    print("Section 2, a 1-hour deadline: local steps", steps)
    for rule in ("wait", "drop", "partial", "prox", "nova"):
        r = run_rounds(rule)
        t = hours_to_stay(r, .8)
        print(f"Section 3, {rule.ljust(7)} rounds {r['rounds']:2d} | final {pct(r['pts'][-1][1])} | stays at 80% after",
              "never" if t is None else f"{t:.2f} h", "| class D", pct(class_accuracy(r["W"], r["test"])[3]),
              "| busy", pct(r["busy_share"]), "| thrown away", pct(r["thrown_share"]))
    print("Section 4, tug of war (2 and 20 steps, eta 0.02, mu 1):", {k: round(v, 3) for k, v in tug_of_war(2, 20, 0.02, 1, 200).items()})
    for key in EXPERIMENTS:
        print("Experiment", key, [(pct(r["final_median"]), pct(r["class_medians"][3]), r["hours80_median"]) for r in experiment(key)])
    r = run_design(dict(T=1.0, E=20, mu=0.1, rho=0.1, comm=0.25, tied=True, hours=24), tier_shares)
    print("Studio, tier shares: final", pct(r["final_median"]), "| classes", [pct(c) for c in r["class_medians"]])
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 and 2 and “More steps, more pull”, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> local step, straggler, deadline, objective inconsistency, proximal term and normalized averaging, and <b>identify</b> why satellites compute at different speeds.</li>
<li><span class="bl">Understand</span><b>Explain</b> what waiting, dropping and keeping partial work each cost, and why averaging uneven work favors the satellites that took more steps.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured training demo and the tug of war in sections 3 and 4. Each guided experiment asks for a prediction first, then takes the median over five hardware patterns.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> how many steps a slow satellite finishes before a deadline and what FedNova makes of two uneven updates, and <b>predict</b> what the deadline, μ and the slowest speed change before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> a loss of accuracy into its causes: who was dropped, who took fewer steps, and what data they hold.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read what else helps and the limits of this demo, then design your own round. The studio takes the median over five hardware patterns and judges every run against waiting for all.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> a deadline, a proximal strength and a way of combining uneven work, and <b>write</b> your own aggregation rule in code.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> your designs on accuracy, balance across classes, hours to 80%, time spent computing and work thrown away, then <b>justify</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 Why satellites compute at different speeds</h2>
<p class="cap" style="margin:0 0 8px">Federated learning on phones already has to live with a fleet whose devices differ in hardware, software, connectivity, performance and the state they have stored (Kairouz et al., 2021). Satellites add their own reasons. Although the computing power of satellites has improved, it remains limited compared with a ground station, which allows only lightweight neural networks on board (Zhao et al., 2026, the OSGS paper, which models a satellite’s computer with an NVIDIA Jetson AGX Orin and a 5 W power limit).</p>
<div class="loop l3">
<div><b>Different hardware</b>Satellites carry different processors. The Age-Aware paper (Wang et al., 2026) describes each satellite’s computing by its CPU frequency and, in its simulation, draws those frequencies between 1 and 3 GHz.</div>
<div><b>Speed costs energy</b>In the same paper, a job of C cycles at frequency f takes C / f seconds and uses C·f²·ν joules. Running twice as fast halves the time but uses four times the energy per cycle.</div>
<div><b>Energy comes from sunlight</b>Satellites charge their batteries from solar panels only while in sunlight, and the same battery powers the radio links. Computing gets what is left, and a battery must not be drained below a safe level (the Age-Aware paper’s depth-of-discharge limit).</div>
</div>
<div class="f">local step:   one pass of gradient descent over the satellite's own images
speed s_k:    local steps satellite k can do per hour
E:            the local steps a full update needs (20 here, as in Modules 3 to 5)
time for E:   E / s_k hours</div>
<p class="key"><b>In this module.</b> The same 12 satellites and four-class problem as Modules 4 and 5, now in three hardware tiers: 6 <b>fast</b> satellites (40 steps an hour, so 30 minutes for E = 20), 3 <b>medium</b> (20 an hour, 1 hour) and 3 <b>slow</b> (10% of the fast speed by default: 4 steps an hour, 5 hours). Each satellite’s speed is its tier’s value times a random factor between 0.8 and 1.2, drawn by the <em>hardware pattern</em>. To isolate computing, every satellite can reach the server when its work is done, and each round adds 15 minutes to send the model and collect the updates. Modules 4 and 5 covered the contact windows.</p>
<p class="cap">A satellite that has not finished when the others have is a <b>straggler</b>. The question of this module is what the server should do about it.</p>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Three ways to handle a straggler</h2>
<div class="loop l3">
<div><b>Wait for all</b>Every satellite does all E steps and the server waits for the last one. The average is the same as in Module 3, but a round lasts as long as the slowest satellite needs, and the fast satellites sit idle in the meantime.</div>
<div><b>Deadline, drop</b>The server closes the round T hours after it starts and drops every satellite that has not finished its E local steps. In this module a step is one pass over a satellite’s 50 images, so E steps are also E epochs. Dropping is not part of FedAvg itself, but the FedProx paper calls it common practice and ran FedAvg this way in its experiments: devices given fewer than E epochs of work in a round were dropped when the round’s clock ran out (Li et al., 2020). Kairouz et al. describe dropping stragglers once enough devices have reported. Rounds are short, but work already done is thrown away, with the energy it cost.</div>
<div><b>Deadline, partial work</b>The server closes at T and every satellite hands in whatever it finished: E steps for the fast ones, fewer for the slow ones. FedProx calls this tolerating partial work: instead of dropping the slower devices, the server aggregates the partial solutions they send (Li et al., 2020). Rounds are short and no work is wasted, but the updates are uneven: a fast satellite hands in 20 steps of training and a slow one only a few, and averaging them as they are lets the fast satellites pull the model further. The next box, <em>More steps, more pull</em>, shows why that matters.</div>
</div>
<div class="ctl" id="gbtn" role="group" aria-label="Rule for a round"><button type="button" data-r="wait">Wait for all</button><button type="button" data-r="drop" class="p">Deadline, drop</button><button type="button" data-r="partial">Deadline, partial work</button></div>
<svg id="gantt" style="max-width:760px" viewBox="0 0 560 340" role="img" aria-label="One round: how long each satellite computes, and who is dropped or hands in partial work"></svg>
<div class="lg" id="gl"></div>
<div class="stats" id="gst" style="margin-top:8px"></div>
<div class="lc" id="lcbox-m6g">
<p><span class="lk">Try</span>Click <b>Wait for all</b>, <b>Deadline, drop</b> and <b>Deadline, partial work</b> in turn and compare the bars, the red crosses and the numbers above.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m6g"></span></p>
<p><span class="lk">Takeaway</span>Mixed hardware forces a choice. Waiting wastes the fast satellites’ time, dropping wastes the slow satellites’ work and loses whatever data only they hold, and partial work keeps everyone but makes the updates uneven.</p>
</div>

<p class="cap"><b>Reading the figure.</b> Each row is one satellite, colored by the class it holds when the data is tied to the hardware: the fast satellites hold A or B, the medium hold C and the slow hold D, as the orbit groups did in Modules 4 and 5. The dashed outline is the time all E = 20 steps would take; the filled bar is the computing actually done this round. Gray after a bar is waiting. A red cross is work that was done and then thrown away. The dashed line is the end of the round, and the blue band after it is the 15 minutes to send and collect. The Intermediate level lets you change the deadline and the slow tier’s speed.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The hardware pattern and how many steps each satellite finishes in one round.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def make_speeds(rho, hp):
    """Hardware pattern hp: each satellite's local steps per hour is its tier's speed times 0.8 to 1.2.
    The slow tier runs at rho times the fast tier's speed."""
    r = rng(hp * 7717)
    base = [FAST, MID, FAST * rho]
    return [base[tier(k)] * (0.8 + 0.4 * r()) for k in range(K)]

def round_steps(rule, speeds, E, T):
    """How many local steps each satellite finishes. "wait": the round lasts until the slowest has done E steps.
    Any other rule: the round lasts T hours and a satellite does what fits, at most E."""
    length = max(E / s for s in speeds) if rule == "wait" else T
    return length, [min(E, math.floor(s * length + 1e-9)) for s in speeds]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-round-state"></pre></details></div>
</section>

<section class="box sec" id="s2b" data-lv="1">
<h2>More steps, more pull</h2>
<p class="cap" style="margin:0 0 8px">Keeping partial work has a hidden cost. Picture two satellites tugging one shared number. Satellite S1’s data is best served by −1 and S2’s by +1, so the best shared value is the middle, 0. Each round both start from the shared value and walk toward their own target, one small step at a time. S1 manages 2 steps per round and S2 manages 20. Plain averaging (FedAvg) then settles where the two walks balance, and that is far from 0: S2 walked further each round, so it pulls harder.</p>
<svg id="rope1" style="max-width:760px" viewBox="0 0 560 118" role="img" aria-label="Two satellites pulling a shared value; FedAvg settles near S2, which takes more steps"></svg>
<p class="cap">This is <b>objective inconsistency</b> (Wang et al., 2020): with uneven numbers of local steps, FedAvg and many related methods converge to the best point of a different, mismatched objective, which weights each satellite by how many steps it took, and “the convergence point of FedAvg can be arbitrarily away” from the true one. This module compares plain FedAvg with two fixes, FedProx and FedNova. The rest of this box explains all three with the same symbols.</p>
<h3 class="sub">The symbols</h3>
<div class="scroll"><table class="wrap">
<tr><th>Symbol</th><th>What it is</th><th>In this module</th></tr>
<tr><td>W</td><td>The global model the server sends out at the start of a round</td><td>The 12 numbers of the four-class classifier</td></tr>
<tr><td>w<sub>k</sub></td><td>Satellite k’s model when it hands in its work</td><td>One for every satellite included</td></tr>
<tr><td>τ<sub>k</sub> (tau)</td><td>The local steps satellite k finished this round</td><td>20 for a fast satellite; 3 or 4 for a slow one with a 1-hour deadline</td></tr>
<tr><td>Δ<sub>k</sub> = w<sub>k</sub> − W</td><td>Satellite k’s change: how far, and in which direction, its training moved the model</td><td>Usually larger after more steps</td></tr>
<tr><td>Δ<sub>k</sub>/τ<sub>k</sub></td><td>Its change per step: how far one of its steps moved the model, on average</td><td></td></tr>
<tr><td>n<sub>k</sub> and n</td><td>The images satellite k holds, and the total over the satellites included</td><td>50 each, so n = 600 when all 12 are included</td></tr>
<tr><td>p<sub>k</sub> = n<sub>k</sub>/n</td><td>Satellite k’s share of the data: its weight in the average</td><td>1/12 each when all 12 are included</td></tr>
<tr><td>L<sub>k</sub>(w)</td><td>Satellite k’s loss: how wrong a model w is on k’s own images</td><td></td></tr>
<tr><td>η (eta)</td><td>The size of each local step</td><td>0.5 for the satellites’ training</td></tr>
<tr><td>μ (mu)</td><td>FedProx’s strength: how hard training is pulled back toward W</td><td>0.1 by default; 0 turns it off</td></tr>
<tr><td>τ<sub>eff</sub></td><td>FedNova’s effective number of steps: how many average steps the global model moves</td><td>About 15 with a 1-hour deadline</td></tr>
</table></div>
<h3 class="sub">FedAvg: average the models</h3>
<p class="eqn">W<sub>new</sub> = Σ<sub>k</sub> p<sub>k</sub>·w<sub>k</sub> = W + Σ<sub>k</sub> p<sub>k</sub>·Δ<sub>k</sub><small>both sums run over the satellites included this round</small></p>
<p class="cap">The new global model is the data-weighted average of the models handed in, which is the same as the old model plus the data-weighted average change. Nothing in the formula looks at τ<sub>k</sub>, and with uneven work that is the problem. Each local step moves a satellite further toward what its own images prefer, so a satellite that took more steps usually hands in a larger change. Writing each change as its steps times its change per step, Δ<sub>k</sub> = τ<sub>k</sub>·(Δ<sub>k</sub>/τ<sub>k</sub>), shows what FedAvg does with uneven work:</p>
<p class="eqn">W<sub>new</sub> = W + Σ<sub>k</sub> p<sub>k</sub>·τ<sub>k</sub>·(Δ<sub>k</sub>/τ<sub>k</sub>)<small>each satellite’s change per step counts by its data share times its steps</small></p>
<p class="cap"><b>An example.</b> Two satellites hold the same number of images, so p<sub>k</sub> = 1/2 for each. One takes 16 steps and moves a weight by +0.64, about +0.04 per step. The other takes 4 steps and moves it by −0.2, about −0.05 per step. Their steps are about the same size, yet FedAvg moves the weight by (0.64 − 0.2)/2 = +0.22, in the first satellite’s direction, because it took four times as many steps.</p>
<h3 class="sub">FedProx: keep each satellite near the model it received</h3>
<p class="cap">FedProx changes the training on each satellite and keeps FedAvg’s average on the server (Li et al., 2020). Each satellite minimizes its own loss plus a penalty for moving away from W:</p>
<p class="eqn">minimize L<sub>k</sub>(w) + μ/2·‖w − W‖²<small>‖w − W‖² is the squared distance between w and W: the sum of the squared differences of their numbers</small></p>
<p class="cap">Here w is the satellite’s model as it trains, and μ ≥ 0 sets how strong the penalty is. Each local step follows the gradient of both parts, w ← w − η·(∇L<sub>k</sub>(w) + μ·(w − W)). The first part moves w toward what the satellite’s images prefer. The second pulls it back toward W, and harder the further w has gone. It works like a leash: a satellite can only get so far from W before the pull back balances the pull of its own data, however many steps it takes. So a fast satellite’s extra steps add less, and its change comes out closer in size to a slow satellite’s. With μ = 0 there is no leash and FedProx is plain partial work. A larger μ shortens the leash: it evens things out more, but every satellite moves less, so each round moves the model less (Wang et al., 2020).</p>
<p class="cap"><b>Partial work, measured.</b> FedProx accepts whatever a satellite finished, and its theory measures how much that is with a number γ between 0 and 1. Write h<sub>k</sub>(w) = L<sub>k</sub>(w) + μ/2·‖w − W‖² for the satellite’s local problem. Its result w is <em>γ-inexact</em> if</p>
<p class="eqn">‖∇h<sub>k</sub>(w)‖ ≤ γ·‖∇h<sub>k</sub>(W)‖<small>how steep the local problem still is where the satellite stopped, compared with how steep it was at the start</small></p>
<p class="cap">γ = 0 means the satellite solved its local problem exactly, a smaller γ means more of the work was done, and γ = 1 allows no progress at all. A slow satellite that stops after a few steps usually has a larger γ than a fast one that ran all 20. Letting γ differ from satellite to satellite and from round to round is how FedProx’s theory covers stragglers. FedAvg is the special case with μ = 0, plain gradient steps and the same amount of work on every client (Li et al., 2020).</p>
<h3 class="sub">FedNova: average the change per step</h3>
<p class="cap">FedNova leaves the training alone and changes the server’s average (Wang et al., 2020). Each satellite reports its τ<sub>k</sub> along with its model, and the server works in three steps:</p>
<ol class="cap" style="margin:4px 0 0;padding-left:20px">
<li>It turns each change into a change per step, Δ<sub>k</sub>/τ<sub>k</sub>.</li>
<li>It averages those with the data shares alone, d = Σ<sub>k</sub> p<sub>k</sub>·(Δ<sub>k</sub>/τ<sub>k</sub>), so every satellite’s step counts by its share of the data, whatever its number of steps. d is the move of one typical step.</li>
<li>It moves the global model τ<sub>eff</sub> of these typical steps: W<sub>new</sub> = W + τ<sub>eff</sub>·d.</li>
</ol>
<p class="eqn">W<sub>new</sub> = W + τ<sub>eff</sub>·Σ<sub>k</sub> p<sub>k</sub>·(Δ<sub>k</sub>/τ<sub>k</sub>), &nbsp; τ<sub>eff</sub> = Σ<sub>k</sub> p<sub>k</sub>·τ<sub>k</sub></p>
<p class="cap"><b>What τ<sub>eff</sub> does.</b> The typical step d sets the direction, and τ<sub>eff</sub> sets how far the global model moves along it in one round. FedNova uses the data-weighted average of the steps the satellites took, about 15 here with a 1-hour deadline. In the FedAvg formula above the weights p<sub>k</sub>·τ<sub>k</sub> add up to that same number, so FedNova moves the model about as far each round as FedAvg would. Only the direction changes, because a fast and a slow satellite now count the same per step. A smaller τ<sub>eff</sub> would move the model less each round and a larger one further, always in the same direction.</p>
<p class="cap"><b>The example again.</b> The changes per step are +0.04 and −0.05, so their average is d = −0.005, and τ<sub>eff</sub> = (16 + 4)/2 = 10. FedNova moves the weight by 10 × (−0.005) = −0.05 instead of FedAvg’s +0.22. Neither satellite outweighs the other, because each counts by its typical step.</p>
<h3 class="sub">The three side by side</h3>
<div class="scroll"><table class="wrap">
<tr><th></th><th>FedAvg</th><th>FedProx</th><th>FedNova</th></tr>
<tr><td>What it changes</td><td>Nothing: it is the baseline</td><td>The training on each satellite</td><td>The server’s average</td></tr>
<tr><td>New global model</td><td>W + Σ<sub>k</sub> p<sub>k</sub>·Δ<sub>k</sub></td><td>The same FedAvg average, of models trained with the penalty μ/2·‖w − W‖²</td><td>W + τ<sub>eff</sub>·Σ<sub>k</sub> p<sub>k</sub>·(Δ<sub>k</sub>/τ<sub>k</sub>)</td></tr>
<tr><td>A satellite’s change per step counts by</td><td>p<sub>k</sub>·τ<sub>k</sub></td><td>p<sub>k</sub>·τ<sub>k</sub>, but the leash keeps the changes closer in size</td><td>p<sub>k</sub> alone</td></tr>
<tr><td>Setting to choose</td><td>None</td><td>μ</td><td>None: τ<sub>eff</sub> is set from the τ<sub>k</sub></td></tr>
<tr><td>What it costs</td><td>The tilt toward the satellites that took more steps</td><td>Each round moves the model less as μ grows</td><td>Each satellite must also report its τ<sub>k</sub></td></tr>
</table></div>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 and 2. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which way of handling stragglers does each statement describe?</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Why is computing on a satellite limited? Pick the reason each fact shows</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “If keeping partial work wastes nothing, why isn’t it simply the best choice?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> Keeping partial work avoids waiting and throws nothing away, but the updates it averages are uneven. A fast satellite that took 20 steps moved its model much further than a slow one that took 4, so a plain average leans toward the fast satellites’ data. If the slow satellites hold data nobody else has, the model learns it less well (class D in this demo). That is objective inconsistency; FedProx’s proximal term or FedNova’s per-step averaging reduce it.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said partial work avoids both waiting and wasted computing.</label>
<label><input type="checkbox"> I said satellites with more steps pull the average toward their own data.</label>
<label><input type="checkbox"> I named a fix: FedProx’s proximal term or FedNova’s normalized averaging.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec nw" id="s3" data-lv="2">
<h2>3 Train with mixed hardware</h2>
<p class="cap" style="margin:0 0 8px">Each of the five rules trains the same satellites for 24 hours from an untrained model. Each round adds 15 minutes to send and collect. Each satellite holds 50 images of Module 3’s classification problem and uses η = 0.5 for each step. The switch decides whether a satellite’s data depends on its hardware. <b>On:</b> the fast satellites hold A and B, the medium hold C and the slow hold D. <b>Off:</b> every satellite holds a random mix of all four classes.</p>
<div class="two">
<div>
<svg id="cv6" viewBox="0 0 360 200" role="img" aria-label="Test accuracy against hours for five ways of handling slow satellites"></svg>
<div class="lg" id="cv6l"></div>
</div>
<div>
<div class="sl v"><label for="T6">Deadline T</label><input id="T6" type="range" min="0.25" max="8" step="0.25" value="1"><output></output></div>
<div class="sl v"><label for="r6">Slow tier’s speed (share of fast)</label><input id="r6" type="range" min="0.05" max="1" step="0.05" value="0.1"><output></output></div>
<div class="sl v"><label for="m6">FedProx strength μ</label><input id="m6" type="range" min="0" max="2" step="0.1" value="0.1"><output></output></div>
<div class="sl v"><label for="c6">Time to send and collect</label><input id="c6" type="range" min="0" max="1" step="0.05" value="0.25"><output></output></div>
<div class="inl"><label><input type="checkbox" id="tied6" checked> Data depends on the hardware tier (class D only on the slow satellites)</label></div>
<div class="ctl"><button type="button" id="nhp6">New hardware pattern</button></div>
</div>
</div>
<p class="cap" style="margin:10px 0 2px"><b>Accuracy on each class</b> at the end of the run (same colors as the curves)</p>
<svg id="cb6" style="max-width:520px" viewBox="0 0 360 190" role="img" aria-label="Accuracy on each class for the five rules"></svg>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="tb6"></table></div>
<h3 class="sub">What each control does</h3>
<ul>
<li><b>Deadline T:</b> how long a round may last, for every rule except wait for all. In that time a satellite does as many steps as fit, up to E = 20. A longer T lets the slow satellites finish more steps, but fewer rounds fit into the 24 hours. With <b>Deadline, drop</b>, any satellite that has not reached E steps by T is dropped.</li>
<li><b>Slow tier’s speed:</b> how fast the three slow satellites, S10 to S12, compute, as a share of the fast tier’s 40 steps an hour; the medium tier always does about 20. At 0.1 a slow satellite does about 4 steps an hour, so a full update takes it about 5 hours. This sets how many steps the slow satellites fit inside T, and how long a wait-for-all round lasts, because that round ends only when the slowest satellite has done its E steps.</li>
<li><b>FedProx strength μ:</b> used only by FedProx. It sets how strongly each satellite’s training is pulled back toward the model it received. At μ = 0 FedProx is the same as plain partial work.</li>
<li><b>Time to send and collect:</b> added to every round on top of the computing, for sending the model up and collecting the updates. A longer time means fewer rounds in the 24 hours for every rule.</li>
<li><b>Data depends on the hardware tier:</b> on, the fast satellites hold A and B, the medium C and the slow D, so a rule that loses the slow satellites’ work loses class D. Off, every satellite holds a random mix of all four classes, so whose work is kept matters much less.</li>
<li><b>New hardware pattern:</b> draws each satellite’s speed again, between 0.8 and 1.2 times its tier’s speed. This changes which medium and slow satellites finish within T.</li>
</ul>
<div class="lc" id="lcbox-m6run">
<p><span class="lk">Try</span>Raise <b>Deadline T</b> until dropping keeps class D, then set it back to 1 and try <b>FedProx strength μ</b> at 0 and at 2. Turn off <b>Data depends on the hardware</b> to compare.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v6"></span></p>
<p><span class="lk">Takeaway</span>Speed is only half the story; what matters is whose data each rule keeps. Dropping is fast but loses the slow satellites’ classes, partial work keeps them but gives their small updates less pull, and FedNova rescales each update by the steps it took, so the slow satellites count fully again.</p>
</div>

<p class="cap"><b>Reading the results.</b> The deadline T is used by every rule except wait for all, and μ only by FedProx. <em>Stays ≥ 80% after</em> is the hour at which accuracy reaches 80% and never drops below it again. <em>Computing</em> is the share of satellite time spent training, and <em>thrown away</em> is the share of all local steps whose result was dropped. The best any rule can do on this problem is about 87%.</p>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: simulated on the lesson’s simple model, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Local training with the proximal term, the two ways of combining models, and the run.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def train(W0, data, steps, lr=LR, mu=0.0):
    """`steps` passes of full-batch gradient descent on the cross-entropy loss. With mu &gt; 0 the loss also has
    FedProx's proximal term mu/2 ||W - W0||^2, which pulls the weights back toward the model received."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(steps):
        loss = F.cross_entropy(X @ W.T, y)
        if mu:
            loss = loss + mu / 2 * ((W - W0) ** 2).sum()
        grad, = torch.autograd.grad(loss, W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def fed_avg(r):
    """FedAvg: the n_k / n average of the models that are included."""
    m = sum(r["n"][k] for k in r["include"])
    return sum(r["n"][k] / m * r["models"][k] for k in r["include"])

def fed_nova(r):
    """FedNova: average each satellite's change per local step, then scale by tau_eff = the n_k / n average of the steps."""
    m = sum(r["n"][k] for k in r["include"])
    teff = sum(r["n"][k] / m * r["steps"][k] for k in r["include"])
    return r["W"] + teff * sum(r["n"][k] / m * (r["models"][k] - r["W"]) / r["steps"][k] for k in r["include"])

def run_rounds(rule="wait", T=1.0, E=20, mu=0.1, rho=0.1, comm=0.25, tied=True, hp=1, H=24):
    """Train round after round until the clock passes H hours. Every round costs `comm` hours to send the model
    and collect the updates, on top of the computing. rule: a key of RULES, or your own function, which gets
    {W, models, steps, include, n, E, speeds, tier, round, memory} and returns the new global model."""
    d = make_data(tied)
    sp = make_speeds(rho, hp)
    use_mu, drop, agg = (True, False, rule) if callable(rule) else RULES[rule]
    nk = [len(y) for _, y in d["clients"]]
    W, t, rounds, work, thrown, busy, avail, memory, log = torch.zeros(C, 3), 0.0, 0, 0, 0, 0.0, 0.0, {}, []
    pts = [(0.0, accuracy(W, d["test"]))]
    while True:
        length, steps = round_steps("wait" if rule == "wait" else "deadline", sp, E, T)
        tend = t + length + comm
        if tend &gt; H or rounds &gt;= 2000:
            break
        models, include = [None] * K, []
        for k in range(K):
            work, busy, avail = work + steps[k], busy + steps[k] / sp[k], avail + length
            if steps[k] &lt; 1:
                continue
            if drop and steps[k] &lt; E:                      # the work is done, then thrown away
                thrown += steps[k]
                continue
            models[k] = train(W, d["clients"][k], steps[k], mu=mu if use_mu else 0.0)
            include.append(k)
        if include:
            W = agg({"W": W.clone(), "models": models, "steps": list(steps), "include": list(include), "n": list(nk), "E": E,
                     "speeds": list(sp), "tier": [tier(k) for k in range(K)], "round": rounds, "memory": memory}).clone()
        rounds, t = rounds + 1, tend
        pts.append((t, accuracy(W, d["test"])))
        log.append({"len": length, "steps": steps, "include": include})
    return {"pts": pts, "W": W, "test": d["test"], "rounds": rounds, "log": log, "speeds": sp,
            "thrown_share": thrown / work if work else 0, "busy_share": busy / avail if avail else 0}

def hours_to_stay(res, thr):
    """Hours until test accuracy reaches thr and stays there to the end of the run (None if it never settles)."""
    t = None
    for x, a in res["pts"]:
        if a &gt;= thr:
            t = x if t is None else t
        else:
            t = None
    return t</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-run-state"></pre></details></div>
</section>

<section class="box sec nw" id="s4" data-lv="2">
<h2>4 The tug of war, up close</h2>
<p class="cap" style="margin:0 0 8px">The two satellites of “More steps, more pull”, now with every setting free. S1 wants −1 and S2 wants +1, so the best shared value is 0. Each round both start from the shared value and take their steps of size η toward their own target; the chart follows the shared value round by round from 0.8.</p>
<svg id="rope2" style="max-width:760px" viewBox="0 0 560 150" role="img" aria-label="Where FedAvg, FedProx and FedNova settle between the two satellites"></svg>
<div class="two">
<div>
<svg id="tugc" viewBox="0 0 360 200" role="img" aria-label="The shared value round by round for FedAvg, FedProx and FedNova"></svg>
<div class="lg" id="tugl"></div>
</div>
<div>
<div class="sl v"><label for="tu1">S1’s steps per round</label><input id="tu1" type="range" min="1" max="20" step="1" value="2"><output></output></div>
<div class="sl v"><label for="tu2">S2’s steps per round</label><input id="tu2" type="range" min="1" max="20" step="1" value="20"><output></output></div>
<div class="sl v"><label for="tue">Step size η</label><input id="tue" type="range" min="0.01" max="0.1" step="0.01" value="0.02"><output></output></div>
<div class="sl v"><label for="tum">FedProx strength μ</label><input id="tum" type="range" min="0" max="10" step="0.5" value="1"><output></output></div>
<div class="lc" id="lcbox-m6tug">
<p><span class="lk">Try</span>Make the two step counts equal, then far apart, and compare where FedAvg, FedProx and FedNova settle with 0, the best shared value. Then raise <b>FedProx strength μ</b>. Only FedProx uses μ, so only its marker moves, creeping toward 0, while FedAvg and FedNova stay where they are.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="tugv"></span></p>
<p><span class="lk">Takeaway</span>With plain averaging, the satellite that takes more steps pulls harder, so the shared model drifts toward its data. FedProx shortens the long pull, and FedNova divides each update by its number of steps, so both satellites pull about equally as long as the steps are small.</p>
</div>

<p class="cap"><b>Things to try.</b> Give both satellites the same number of steps: every rule settles at 0. Make η smaller: FedAvg’s tilt stays but FedNova moves to almost exactly 0, because its correction assumes small steps; with larger η it over-corrects toward the satellite with fewer steps. Raise μ: FedProx creeps toward 0, but each round moves less, so it needs many more rounds.</p>
</div>
</div>
<div class="dv"><b>Developer view</b> <span class="cap">The two-satellite example, with each local step computed by autograd in PyTorch.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def tug_of_war(tau1, tau2, eta, mu, rounds):
    """Satellite i's loss is (x - e_i)^2 / 2 with e = -1 and +1, so the best shared x is 0. Each round both start
    from x and take tau_i gradient steps of size eta. Returns where FedAvg, FedProx and FedNova end up."""
    e, tau = [-1.0, 1.0], [tau1, tau2]
    def local(x0, i, m):
        y = torch.tensor(x0, requires_grad=True)
        for _ in range(tau[i]):
            loss = (y - e[i]) ** 2 / 2 + m / 2 * (y - x0) ** 2
            g, = torch.autograd.grad(loss, y)
            with torch.no_grad():
                y -= eta * g
        return y.item()
    x = {"avg": 0.8, "prox": 0.8, "nova": 0.8}
    for _ in range(rounds):
        x["avg"] = (local(x["avg"], 0, 0) + local(x["avg"], 1, 0)) / 2
        x["prox"] = (local(x["prox"], 0, mu) + local(x["prox"], 1, mu)) / 2
        b1, b2, teff = local(x["nova"], 0, 0), local(x["nova"], 1, 0), (tau1 + tau2) / 2
        x["nova"] = x["nova"] + teff * ((b1 - x["nova"]) / tau1 + (b2 - x["nova"]) / tau2) / 2
    return x</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-tug-state"></pre></details></div>
</section>

<section class="box sec" id="s5" data-lv="2">
<h2>5 What the results show</h2>
<p class="cap" style="margin:0 0 8px">Medians over hardware patterns 1 to 5 with the defaults: data tied to the hardware, slow tier at 10% of the fast speed, a 1-hour deadline, E = 20, 15 minutes to send and collect, 24 hours.</p>
<div class="loop l2">
<div><b>Waiting is accurate and slow</b>Wait for all ends near 87% with every class learned, but each round lasts about 5 to 6 hours, so it settles at 80% only after about 5.5 hours, and the satellites spend only about a third of the time computing. The fast ones finish in about 30 minutes and then wait.</div>
<div><b>Dropping is fast and blind</b>With a 1-hour deadline the slow satellites never finish, so they are dropped every round and class D, which only they hold, stays at 0%: about 65% overall, and a quarter of all computing is thrown away. In some hardware patterns a medium satellite also misses the deadline and class C suffers too.</div>
<div style="grid-column:1/-1"><b>Partial work is fast and tilted</b>Keeping partial work settles at 80% after about 1.25 hours, about 4 hours sooner than waiting, with nothing thrown away. But it is the tug of war of “More steps, more pull” at full size. The slow satellites take about 4 steps against the fast ones’ 20, so they hand in smaller changes. In the first round of hardware pattern 1, the fast satellites’ changes average about 2.1 against about 1.4 for the slow ones, measured as the length of the change in the model’s 12 numbers. FedAvg weights the models only by their data, so the larger changes pull the shared model further toward the fast satellites’ classes. Class D, which only the slow satellites hold, ends near 72% while B and C reach about 92%.</div>
<div style="grid-column:1/-1"><b>The fixes even it out, each in its own way</b>FedProx with μ = 0.1 lifts class D to about 78%, and with μ = 1 all four classes end within about 2 points of each other (85 to 87%). The leash is why. Its pull back toward W grows with distance, and the fast satellites go further, so it shortens their changes more than the slow ones’. In the first round of hardware pattern 1, μ = 0.1 cuts the fast satellites’ average change from about 2.1 to 1.5 but the slow ones’ only from 1.4 to 1.3, and at μ = 1 both come out at about 0.72, so every satellite pulls about equally. FedProx stays as fast as partial work, above 80% from the first round. FedNova lifts class D to about 96% but over-corrects: class B drops to about 80%. Its division by τ<sub>k</sub> assumes that every step moves the model about the same distance, and here they do not. A satellite’s first steps are large and its later ones small, as its model nears what its own images prefer. A slow satellite only takes the large early steps, so in that first round its change per step is about 0.43 against about 0.11 for a fast satellite. Counting every change per step equally then gives each slow satellite about four times the pull of a fast one. The over-correction is strongest at the start: after the first round of pattern 1, class D is at 99%, class B at 49% and the overall accuracy at 72%. In every pattern FedNova stays above 80% only after about 3.75 hours, three rounds.</div>
</div>
<p class="cap"><b>The effect depends on the data.</b> With the switch off, every satellite holds every class, so all five rules end near 86%: dropping or under-weighting the slow satellites loses nothing they alone could teach. Waiting is then pure delay. The same holds beyond this simulation: with IID data FedAvg tolerates dropped stragglers, and adding their partial work changes little (Li et al., 2020). With non-IID data the fixes pay off in larger studies too: in highly heterogeneous settings FedProx improved absolute test accuracy by 22% on average over FedAvg, which drops the stragglers (Li et al., 2020), and FedNova’s paper reports 6 to 9% higher test accuracy than FedAvg on a non-IID version of CIFAR-10 (Wang et al., 2020).</p>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one thing and runs it on hardware patterns 1 to 5; the table shows medians and the chart shows pattern 1. Everything else stays at the defaults: data tied to the hardware, slow tier at 10% of the fast speed, a 1-hour deadline, E = 20, μ = 0.1, 15 minutes to send and collect, 24 hours.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">A slow satellite does 4 local steps an hour. The deadline is T = 1.5 hours and a full update needs E = 20 steps. How many steps does it finish?</label><input id="q1" type="number" step="any" inputmode="decimal"> <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">FedNova with two satellites holding the same number of images. One took 20 steps and changed a weight by +0.8; the other took 5 steps and changed it by +0.5. By how much does FedNova change that weight?</label><input id="q2" type="number" step="any" inputmode="decimal"> <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="deadline">Dropping: a deadline of 1, 3 or 7 hours</option><option value="fixes">Partial work: plain FedAvg, FedProx μ = 1 or FedNova</option><option value="slow">Wait for all: slow tier at 5%, 10% or 50% of the fast speed</option></select></div>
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
<div class="dv"><b>Developer view</b> <span class="cap">The experiment runner: each setting on five hardware patterns, and the medians in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def over_patterns(rule, n=5, first=1, **setting):
    """One setting run on hardware patterns first, first + 1, ...: medians and ranges."""
    runs = [run_rounds(rule, hp=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "thrown_median": median([r["thrown_share"] for r in runs]),
            "busy_median": median([r["busy_share"] for r in runs])}

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

EXPERIMENTS = {
    "deadline": [("drop", dict(T=T)) for T in (1, 3, 7)],
    "fixes": [("partial", {}), ("prox", dict(mu=1)), ("nova", {})],
    "slow": [("wait", dict(rho=r)) for r in (0.05, 0.1, 0.5)],

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s6" data-lv="3">
<h2>6 What else helps</h2>
<div class="loop l2">
<div><b>Give each satellite the work it can do</b>The server can send training settings along with the model every round, such as how many local epochs to run, and each satellite trains that long. The settings can change from round to round: very large numbers of local epochs can make training stall or even diverge, so lowering the local work in later rounds can help, much as a learning rate is lowered (McMahan et al., 2017). The same channel lets a server ask slow satellites for fewer steps, or a satellite can set its own amount of work from the round’s deadline and its own limits (Li et al., 2020). Either way it is partial work chosen in advance, so it still needs one of the fixes against the tilt.</div>
<div><b>Ask more satellites than you need</b>Over-provisioning: invite more clients than needed and accept the first ones to report, rejecting stragglers (Bonawitz et al., as described by Kairouz et al., 2021). It is Module 4’s “first n” rule, with the same risk: the same slow satellites are left out every time.</div>
<div><b>Stop waiting altogether</b>Kairouz et al. describe fixing the number of local steps and letting clients update the model asynchronously, so a slow satellite never holds up the others. Its updates then arrive stale, which is Module 5.</div>
<div><b>Count the energy, not only the time</b>Dropping wastes the energy a straggler already spent, and Matthiesen et al. point out the same waste when a satellite’s update is ignored. Since speed costs energy (C·f²·ν in the Age-Aware model), doing the same work at a lower frequency over a longer time uses less energy, so a longer deadline can be the cheaper one.</div>
<div><b>Give slow satellites a smaller job</b>When a satellite cannot train the whole model, it can train part of it and leave the rest to the ground or to another satellite. Split federated learning does this, which is Module 8. Or it can train a slimmer copy of the model: each client trains a subnetwork with fewer channels, sized to its hardware, and the server averages every weight over the clients that hold it, so one full model still comes out (HeteroFL; Diao et al., 2021). Training a random smaller part of the model each round also cuts a client’s computation and the update it sends back (Federated Dropout; Caldas et al., 2018).</div>
<div><b>Choose how far FedNova moves</b>τ<sub>eff</sub> works like a step size for the server: it scales how far each round moves along the typical step d and leaves the direction alone. FedNova’s choice, the n<sub>k</sub>/n average of the steps (about 15 here), moves the model as far as FedAvg would (Wang et al., 2020). Other values trade speed for caution. In the studio with μ = 0 and the other defaults, changing the τ<sub>eff</sub> line of the FedNova example gives these medians over hardware patterns 1 to 5. With τ<sub>eff</sub> = 1 each round moves one typical step, and accuracy never stays above 80% within the 24 hours (76.8% at the end). With 5 it stays above 80% after 10 hours, with FedNova’s own choice after 3.75 hours, and with 20, the most steps any satellite takes, after 2.5 hours. On this easy problem moving further only helps, but like any step size, one that is too large can overshoot on a harder problem.</div>
</div>
<h3 class="sub">What the theory says</h3>
<p class="cap"><b>Where uneven work leads.</b> “More steps, more pull” showed that FedAvg counts each satellite’s change per step by p<sub>k</sub>·τ<sub>k</sub>, with p<sub>k</sub> = n<sub>k</sub>/n its data share and τ<sub>k</sub> its local steps. That has a precise consequence. With uneven steps and a small step size, FedAvg converges to a stationary point of the surrogate objective Σ<sub>k</sub> q<sub>k</sub>·L<sub>k</sub>(w), with weights q<sub>k</sub> = p<sub>k</sub>τ<sub>k</sub> / Σ<sub>j</sub> p<sub>j</sub>τ<sub>j</sub>, instead of the true objective Σ<sub>k</sub> p<sub>k</sub>·L<sub>k</sub>(w). FedProx moves the q<sub>k</sub> toward the p<sub>k</sub> as α = ημ grows, but it also shrinks τ<sub>eff</sub>, so the mismatch falls while each round moves less. At α = 1 the mismatch is gone, but every update is worth a single step. In the demo of section 3 η = 0.5, so α = 1 is μ = 2, the top of its slider. FedNova sets q<sub>k</sub> = p<sub>k</sub> directly, which removes the mismatch without that slowdown. Its normalization also works on top of FedProx’s proximal steps: on non-IID CIFAR-10 the combination reached about 10% higher test accuracy than FedProx (Wang et al., 2020; Wang et al., 2021).</p>
<p class="cap"><b>What FedProx’s guarantee assumes.</b> FedProx’s convergence proof assumes the satellites’ gradients are never too different (bounded local dissimilarity), and it needs μ to be large enough (Li et al., 2020; Wang et al., 2020). In the form the proof uses, that bound essentially requires every local objective to share the global objective’s stationary points. Yet if the local optima were the same, “there would be little point in distributing data” (Yuan and Li, 2022). Guarantees without that condition now exist, including for some non-smooth problems, but for smooth problems their rates are no faster than those of methods built on plain local SGD, even though FedProx’s local problem costs more to solve (Yuan and Li, 2022).</p>
</section>

<section class="box sec" id="s7" data-lv="3">
<h2>7 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>The model is the 12-number classifier of Module 3 on a four-class problem, and every local step uses all 50 images. A deep network trained with mini-batches reacts to uneven work less predictably, and FedNova’s correction is derived for small steps.</li>
<li>Speeds are fixed per satellite. Real speeds change with temperature, battery charge, sunlight and other jobs, and a satellite may skip a round to save energy.</li>
<li>Every satellite can reach the server when its work is done; contact windows (Module 4) and stale updates (Module 5) are left out to isolate computing.</li>
<li>Sending and collecting take the same 15 minutes every round, whatever the model size (Module 2 covers links).</li>
<li>Energy is not simulated; the time spent computing and the work thrown away stand in for it.</li>
<li>Every number in the text is a median over hardware patterns 1 to 5 with the default settings; another pattern moves them a little.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own round for mixed hardware</h2>
<p class="cap" style="margin:0 0 4px">Choose the hardware, the deadline, the proximal strength and the rule, then run it. Each run uses hardware patterns 1 to 5 and reports medians. It is judged against the same baseline: wait for all, data tied to the hardware, slow tier at 10% of the fast speed, E = 20, 15 minutes to send and collect, 24 hours.</p>
<div class="two">
<div>
<div class="sl w"><label for="stT">Deadline T</label><input id="stT" type="range" min="0.25" max="8" step="0.25" value="1"><output id="stTo">1 h</output></div>
<div class="sl w"><label for="stE">Full update E</label><input id="stE" type="range" min="5" max="50" step="5" value="20"><output id="stEo">20</output></div>
<div class="sl w"><label for="stR">Slow tier’s speed</label><input id="stR" type="range" min="0.05" max="1" step="0.05" value="0.1"><output id="stRo">10%</output></div>
<div class="sl w"><label for="stC">Send and collect</label><input id="stC" type="range" min="0" max="1" step="0.05" value="0.25"><output id="stCo">15 min</output></div>
<div class="sl w"><label for="stY">Run length</label><input id="stY" type="range" min="6" max="72" step="6" value="24"><output id="stYo">24 h</output></div>
<div class="inl"><label><input type="checkbox" id="stTied" checked> Data depends on the hardware tier (class D only on the slow satellites)</label></div>
</div>
<div>
<div class="inl"><label for="stRule">Rule</label><select id="stRule"><option value="wait">Wait for all</option><option value="drop">Deadline, drop</option><option value="partial">Deadline, partial work (FedAvg)</option><option value="prox">Deadline, partial work, FedProx</option><option value="nova">Deadline, partial work, FedNova</option><option value="custom">Your own code (below)</option></select></div>
<div class="sl w"><label for="stM">Proximal strength μ</label><input id="stM" type="range" min="0" max="2" step="0.1" value="0.1"><output id="stMo">0.1</output></div>
<p class="cap" style="margin:4px 0 0">μ is used by FedProx and by your own code (the local models it receives are trained with it); set it to 0 to switch the proximal term off. The deadline is used by every rule except wait for all.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: FedProx, μ = 1"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="even">Data tied to the hardware: settle at 80% with every class at 80% or more, in the fewest hours</option><option value="busy">Data tied, slow tier at 10% or slower: spend at least 60% of satellite time computing, throw nothing away, class D at 80% or more, fewest hours</option><option value="untied">Data not tied to the hardware: settle at 80% in the fewest hours, throwing away as little work as possible</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: <b>accuracy</b> at the end of the run, the hours until it <b>stays at 80%</b> or more, the accuracy on <b>class D</b> (the class only the slow satellites hold when the data is tied) and on the <b>worst class</b>, the share of satellite time spent <b>computing</b>, the share of computing <b>thrown away</b>, and the number of <b>rounds</b>. Every number is the median over 5 hardware patterns.</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: medians over 5 random hardware patterns on a simplified problem. The chart shows pattern 1.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your design have that effect, and would it still hold if speeds changed from round to round or the data were not tied to the hardware (section 7)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for combining uneven work</h2>
<p class="cap" style="margin:0">This is the body of the function the server calls at the end of every round. It gets each satellite’s local model, the steps it finished, its number of images and its hardware tier, and returns the new global model. Every satellite that did at least one step is included (partial work). Edit it, choose “Your own code” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="fedavg">Start from FedAvg</button><button type="button" data-ex="nova">Example: FedNova</button><button type="button" data-ex="tiers">Example: a third per tier</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (r) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code> (an example, <code>tier_shares</code>, is below).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_design(design, rule):
    """design: T, E, mu, rho, comm, tied, hours. rule: a key of RULES or your own function."""
    return over_patterns(rule, T=design["T"], E=design["E"], mu=design["mu"], rho=design["rho"], comm=design["comm"],
                         tied=design["tied"], H=design["hours"])

def over_patterns(rule, n=5, first=1, **setting):
    """One setting run on hardware patterns first, first + 1, ...: medians and ranges."""
    runs = [run_rounds(rule, hp=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to_stay(r, .8) for r in runs]
    settled = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(settled) * 2 &gt; n else None,
            "settled80": len(settled), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "thrown_median": median([r["thrown_share"] for r in runs]),
            "busy_median": median([r["busy_share"] for r in runs])}

def tier_shares(r):
    """An example of your own rule: give each hardware tier a third of the average, split among its included
    satellites, so that a tier's weight does not depend on how many steps its satellites managed."""
    count = [sum(1 for k in r["include"] if r["tier"][k] == g) for g in range(3)]
    tiers = sum(1 for c in count if c)
    return sum(1 / tiers / count[r["tier"][k]] * r["models"][k] for k in r["include"])</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>Satellites compute at different speeds: different processors, a small power budget, and energy that grows with speed.</li>
<li>Waiting for all keeps the average exact but makes every round as long as the slowest satellite, while the fast ones sit idle.</li>
<li>Dropping stragglers keeps rounds short but throws away work and energy, and the same slow satellites miss every round; if they hold unique data, the model never learns it.</li>
<li>Keeping partial work wastes nothing, but plain averaging favors the satellites that took more steps (objective inconsistency).</li>
<li>FedProx’s proximal term and FedNova’s per-step averaging reduce that tilt; FedNova can over-correct when local steps are large.</li>
<li>When every satellite holds similar data, who is slow matters far less; the risk comes from hardware and data being tied together.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Remember</span>What is a straggler?</div>
<button type="button" data-m="Not quite. A straggler is about time, not data, although the two can go together.">A satellite whose data is unusual</button>
<button type="button" data-m="Right. Stragglers may be dropped from a round once enough clients have reported (Kairouz et al., 2021).">A satellite that has not finished its work when the others have</button>
<button type="button" data-m="Not quite. That is Module 4’s problem; a straggler can be in contact and still computing.">A satellite that is out of contact</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Remember</span>In the Age-Aware paper’s model, what happens to the energy of a job when the processor runs twice as fast?</div>
<button type="button" data-m="Not quite. The time halves; the energy per cycle grows with the square of the frequency.">It halves</button>
<button type="button" data-m="Not quite. Energy is C·f²·ν, so it depends on the frequency f.">It stays the same</button>
<button type="button" data-m="Right. Energy = C·f²·ν: twice the frequency, four times the energy for the same C cycles, in half the time.">It quadruples</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Understand</span>Why can waiting for all leave the fast satellites idle for most of a round?</div>
<button type="button" data-m="Right. With the slow tier at 10% of the fast speed, the fast satellites finish in about 30 minutes of a 5-hour round.">The round lasts until the slowest satellite has done all E steps</button>
<button type="button" data-m="Not quite. Every satellite gets the same E steps under wait for all.">The server sends them less work</button>
<button type="button" data-m="Not quite. Nobody is dropped under wait for all.">They are dropped</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Understand</span>What is objective inconsistency?</div>
<button type="button" data-m="Not quite. That is a kind of non-IID data (Module 3).">Satellites disagree about the labels</button>
<button type="button" data-m="Right. Wang et al. (2020) showed FedAvg’s fixed point can be arbitrarily far from the true one.">With uneven local steps, plain averaging converges to the best point of a mismatched objective that favors the satellites with more steps</button>
<button type="button" data-m="Not quite. It is about how uneven work is weighted in the average.">The model forgets old rounds</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Apply</span>A slow satellite does 3.5 steps an hour, E = 20, and the deadline is 2 hours. Under partial work, how many steps does it hand in?</div>
<button type="button" data-m="Right. ⌊3.5 × 2⌋ = 7 steps, fewer than E = 20, so it hands in partial work.">7</button>
<button type="button" data-m="Not quite. It would need about 5.7 hours for 20 steps.">20</button>
<button type="button" data-m="Not quite. Under partial work nobody is dropped; under “deadline, drop” it would be.">0, because it is dropped</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Apply</span>FedNova with two equal satellites: 10 steps changed a weight by +0.6, and 2 steps changed it by +0.2. What is FedNova’s change?</div>
<button type="button" data-m="Not quite. That is FedAvg’s plain average.">+0.4</button>
<button type="button" data-m="Right. τ_eff = 6; per step 0.06 and 0.1 average to 0.08; 6 × 0.08 = 0.48.">+0.48</button>
<button type="button" data-m="Not quite. That is the average change per step; multiply it by τ_eff = 6.">+0.08</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>With a 1-hour deadline and dropping, class D was 0% but A and B were near 90%. What chain explains it?</div>
<button type="button" data-m="Right. Who is dropped is not random, and here it is tied to the data.">The slow satellites never finish 20 steps in an hour, they are dropped every round, and they are the only ones holding class D</button>
<button type="button" data-m="Not quite. Waiting for all learns class D to about 87%.">Class D is harder to learn</button>
<button type="button" data-m="Not quite. They finish E = 20 steps in about 30 minutes.">One hour is too short for the fast satellites</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Analyze</span>With the switch off (every satellite holds every class), dropping the slow satellites cost almost no accuracy. Why?</div>
<button type="button" data-m="Not quite. Their speed does not depend on the switch.">The slow satellites finish in time when the switch is off</button>
<button type="button" data-m="Right. Leaving satellites out matters when they hold something the others lack.">The satellites that finish already hold every class, so nothing unique is lost</button>
<button type="button" data-m="Not quite. Dropped satellites are left out either way.">FedAvg ignores dropped satellites only when the switch is on</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Remember</span>In the FedProx paper, what does FedAvg do with devices that cannot finish E epochs by the deadline?</div>
<button type="button" data-m="Not quite. The paper’s FedAvg drops them upon reaching the global clock cycle.">Waits for them</button>
<button type="button" data-m="Right. FedProx instead incorporates their partial updates.">Drops them</button>
<button type="button" data-m="Not quite. No method in the paper does that.">Gives them double weight</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>10.</b> <span class="bl">Evaluate</span>Slow satellites hold data nobody else has, and the team wants rounds of about an hour without wasting energy. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. The slow satellites are dropped every round, so their data never reaches the model (class D at 0% here), and their energy is wasted.">A 1-hour deadline that drops unfinished satellites</button>
<button type="button" data-m="Not quite. It is accurate, but every round lasts about 5 hours and the fast satellites sit idle.">Wait for all</button>
<button type="button" data-m="Right. Nothing is thrown away, rounds stay short, and the proximal term evens out the uneven work: in this demo all four classes ended within about 2 points, settling at 80% after about 1.25 hours. It still assumes speeds are known and steady.">A 1-hour deadline with partial work and FedProx (μ around 1)</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<section class="box sec src" id="sources" style="margin-top:16px">
<h2>Sources for this module</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>T. Li, A. K. Sahu, M. Zaheer, M. Sanjabi, A. Talwalkar and V. Smith, “Federated Optimization in Heterogeneous Networks,” <i>MLSys</i>, 2020. <a href="https://arxiv.org/abs/1812.06127">arXiv:1812.06127</a>. FedProx, the proximal term, and dropping versus incorporating stragglers’ partial work.</li>
<li>J. Wang, Q. Liu, H. Liang, G. Joshi and H. V. Poor, “Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization,” <i>NeurIPS</i>, 2020. <a href="https://arxiv.org/abs/2007.07481">arXiv:2007.07481</a>. Objective inconsistency and FedNova.</li>
<li>J. Wang, Q. Liu, H. Liang, G. Joshi and H. V. Poor, “A Novel Framework for the Analysis and Design of Heterogeneous Federated Learning,” <i>IEEE Transactions on Signal Processing</i>, vol. 69, pp. 5234–5249, 2021. <a href="https://doi.org/10.1109/TSP.2021.3106104">doi:10.1109/TSP.2021.3106104</a>. The journal version of FedNova, adding strongly convex and partial-participation analysis.</li>
<li>P. Kairouz, H. B. McMahan et al., “Advances and Open Problems in Federated Learning,” 2021. <a href="https://arxiv.org/abs/1912.04977">arXiv:1912.04977</a>. Stragglers, over-provisioning, fixed time windows with uneven local steps, and asynchronous alternatives.</li>
<li>J. Wang, T. Ouyang, S. Yu, F. Zhang, L. Cao and X. Chen, “Age-Aware and Energy-Constrained Optimization for Routing and Computation Offloading in LEO Satellite Networks,” <i>IEEE Transactions on Mobile Computing</i>, 2026. Satellites’ CPU frequencies, the energy of computing, solar charging and battery limits.</li>
<li>K. Zhao et al., “OSGS: A Framework for Online Scheduling of Satellite-Ground Collaborative Inference With Space Edge Computing,” <i>IEEE Transactions on Services Computing</i>, vol. 19, no. 4, 2026. Limited computing on satellites compared with ground stations.</li>
<li>B. Matthiesen et al., “Federated Learning in Satellite Constellations,” <i>IEEE Network</i>, vol. 38, no. 2, 2024. <a href="https://arxiv.org/abs/2206.00307">arXiv:2206.00307</a>. Systems heterogeneity in satellite FL and wasted computing.</li>
<li>E. Diao, J. Ding and V. Tarokh, “HeteroFL: Computation and Communication Efficient Federated Learning for Heterogeneous Clients,” <i>ICLR</i>, 2021. <a href="https://arxiv.org/abs/2010.01264">arXiv:2010.01264</a>. Narrower subnetworks of one global model for slower clients.</li>
<li>S. Caldas, J. Konečný, H. B. McMahan and A. Talwalkar, “Expanding the Reach of Federated Learning by Reducing Client Resource Requirements,” 2018. <a href="https://arxiv.org/abs/1812.07210">arXiv:1812.07210</a>. Federated Dropout.</li>
<li>H. B. McMahan, E. Moore, D. Ramage, S. Hampson and B. Agüera y Arcas, “Communication-Efficient Learning of Deep Networks from Decentralized Data,” <i>AISTATS</i>, 2017. <a href="https://arxiv.org/abs/1602.05629">arXiv:1602.05629</a>. Why very large amounts of local work can stall training, and lowering it in later rounds.</li>
<li>X.-T. Yuan and P. Li, “On Convergence of FedProx: Local Dissimilarity Invariant Bounds, Non-smoothness and Beyond,” <i>NeurIPS</i>, 2022. <a href="https://arxiv.org/abs/2206.05187">arXiv:2206.05187</a>. What FedProx’s original convergence guarantee assumes, and guarantees without that assumption.</li>
</ul>
</section>
<p class="key" style="margin-top:16px">Next in the series: Module 7, inter-satellite links, where satellites pass updates to each other before they reach the ground.</p>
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

/* ---------- Module 6 simulation: satellites with different computing power ---------- */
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
/* The model of Modules 3 to 5: a linear softmax classifier, [wx, wy, b] for each of 4 classes. */
var C = 4, K = 12, P = 12, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0, LR = .5;
var FAST = 40, MID = 20;                                   // steps per hour of the fast and medium tiers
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
function train(w0, d, steps, lr, mu) {
  /* Local training: `steps` passes of full-batch gradient descent on the cross-entropy loss. With mu > 0 each step
     also pulls the weights back toward the model the satellite received, the proximal term of FedProx. */
  var w = w0.slice(), gr = new Float64Array(P), e, i, c, k;
  for (e = 0; e < steps; e++) {
    gr.fill(0);
    for (i = 0; i < d.length; i++) {
      var q = d[i], p = probs(w, q);
      for (c = 0; c < C; c++) {
        var r = p[c] - (q.c == c ? 1 : 0);                 // probability minus the one-hot label
        gr[c * 3] += r * q.x; gr[c * 3 + 1] += r * q.y; gr[c * 3 + 2] += r;
      }
    }
    for (k = 0; k < P; k++) { var g = gr[k] / d.length; if (mu) g += mu * (w[k] - w0[k]); w[k] -= lr * g; }
  }
  return w;
}
function pt(c, r) { return { x: CEN[c][0] + gauss(r) * SD, y: CEN[c][1] + gauss(r) * SD, c: c }; }
/* Satellites 1-6 have fast computers, 7-9 medium, 10-12 slow. */
function tier(k) { return k < 6 ? 0 : (k < 9 ? 1 : 2); }
/* With the switch on: fast satellites hold A or B, medium hold C, slow hold D. */
function satClass(k) { return k < 6 ? k % 2 : (k < 9 ? 2 : 3); }
function makeData(tied) {
  /* 50 images per satellite (the same draws as Modules 4 and 5); tied = the class depends on the hardware tier. */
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
function makeSpeeds(rho, hp) {
  /* Hardware pattern hp: each satellite's speed (local steps per hour) is its tier's speed times 0.8 to 1.2.
     The slow tier runs at rho times the fast tier's speed. */
  var r = rng(hp * 7717), base = [FAST, MID, FAST * rho], s = [];
  for (var k = 0; k < K; k++) s.push(base[tier(k)] * (0.8 + 0.4 * r()));
  return s;
}

/* ---------- One round ---------- */
function roundSteps(rule, speeds, E, T) {
  /* How many local steps each satellite finishes. 'wait': the round lasts until the slowest has done E steps.
     Any other rule: the round lasts T hours and a satellite does what fits, at most E. */
  var len = T, k, steps = [];
  if (rule === 'wait') { len = 0; for (k = 0; k < K; k++) len = Math.max(len, E / speeds[k]); }
  for (k = 0; k < K; k++) steps.push(Math.min(E, Math.floor(speeds[k] * len + 1e-9)));
  return { len: len, steps: steps };
}
function fedAvg(r) {
  /* FedAvg: the n_k / n average of the models that are included. */
  var m = 0, W = new Array(P).fill(0);
  r.include.forEach(function (k) { m += r.n[k]; });
  r.include.forEach(function (k) { var f = r.n[k] / m; for (var j = 0; j < P; j++) W[j] += f * r.models[k][j]; });
  return W;
}
function fedNova(r) {
  /* FedNova: average each satellite's change per local step, then scale by tau_eff = the n_k / n average of the steps. */
  var m = 0, teff = 0, W = [], j;
  r.include.forEach(function (k) { m += r.n[k]; });
  r.include.forEach(function (k) { teff += r.n[k] / m * r.steps[k]; });
  for (j = 0; j < P; j++) {
    var s = 0;
    r.include.forEach(function (k) { s += r.n[k] / m * (r.models[k][j] - r.W[j]) / r.steps[k]; });
    W.push(r.W[j] + teff * s);
  }
  return W;
}
/* The built-in rules: who is included, the proximal strength, and how the server combines the models. */
var RULES = {
  wait:    { mu: false, drop: false, agg: fedAvg },        // wait for everyone to finish E steps
  drop:    { mu: false, drop: true,  agg: fedAvg },        // deadline T, drop whoever has not finished E steps
  partial: { mu: false, drop: false, agg: fedAvg },        // deadline T, keep partial work
  prox:    { mu: true,  drop: false, agg: fedAvg },        // the same, with the proximal term (FedProx)
  nova:    { mu: false, drop: false, agg: fedNova }        // the same, normalized averaging (FedNova)
};
function runRounds(o) {
  /* Train round after round until the clock passes H hours. o: { rule (a key of RULES, or a function), T, E, mu, rho, comm, tied, hp, H }.
     Every round costs `comm` hours to send the model and collect the updates, on top of the computing. */
  var d = makeData(o.tied), sp = makeSpeeds(o.rho, o.hp), W = new Array(P).fill(0), t = 0, pts = [[0, acc(W, d.test)]], rounds = 0,
      R = typeof o.rule === 'function' ? { mu: true, drop: false, agg: o.rule, own: true } : RULES[o.rule],
      nk = d.cl.map(function (x) { return x.length; }), work = 0, thrown = 0, busy = 0, avail = 0, memory = {}, log = [];
  for (;;) {
    var rs = roundSteps(o.rule === 'wait' ? 'wait' : 'deadline', sp, o.E, o.T), tend = t + rs.len + o.comm, k;
    if (tend > o.H || rounds >= 2000) break;
    var models = [], include = [];
    for (k = 0; k < K; k++) {
      var st = rs.steps[k], full = st >= o.E;
      work += st; busy += st / sp[k]; avail += rs.len;
      models.push(null);
      if (st < 1) continue;
      if (R.drop && !full) { thrown += st; continue; }      // the work is done, then thrown away
      models[k] = train(W, d.cl[k], st, LR, R.mu ? o.mu : 0); include.push(k);
    }
    if (include.length) {
      var nw = R.agg({ W: W.slice(), models: models, steps: rs.steps.slice(), include: include.slice(), n: nk.slice(), E: o.E, speeds: sp.slice(),
                       tier: nk.map(function (_, i) { return tier(i); }), round: rounds, memory: memory });
      if (!Array.isArray(nw) || nw.length !== P || !nw.every(function (x) { return typeof x === 'number' && isFinite(x); }))
        throw new Error('The rule must return the new global model as 12 finite numbers.');
      W = nw.slice();
    }
    rounds++; t = tend; pts.push([t, acc(W, d.test)]); log.push({ len: rs.len, steps: rs.steps, include: include });
  }
  return { pts: pts, W: W, test: d.test, rounds: rounds, log: log, speeds: sp, thrownShare: work ? thrown / work : 0, busyShare: avail ? busy / avail : 0 };
}

/* ---------- Measures ---------- */
function hoursToStay(res, thr) {
  /* Hours until test accuracy reaches thr and stays there to the end of the run (null if it never settles). */
  var t = null;
  for (var i = 0; i < res.pts.length; i++) { if (res.pts[i][1] >= thr) { if (t === null) t = res.pts[i][0]; } else t = null; }
  return t;
}
function median(a) { var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
function overPatterns(o, n, first) {
  /* One setting run on hardware patterns first, first + 1, ...: medians and ranges. */
  var runs = [], i;
  for (i = 0; i < n; i++) { var oo = {}, k; for (k in o) oo[k] = o[k]; oo.hp = first + i; runs.push(runRounds(oo)); }
  var fin = runs.map(function (r) { return r.pts[r.pts.length - 1][1]; }), t80 = runs.map(function (r) { return hoursToStay(r, .8); }),
      settled = t80.filter(function (t) { return t !== null; }), ca = runs.map(function (r) { return classAcc(r.W, r.test); });
  return {
    runs: runs, finals: fin, finalMedian: median(fin), finalLo: Math.min.apply(null, fin), finalHi: Math.max.apply(null, fin),
    hours80: t80, hours80Median: settled.length * 2 > n ? median(t80.map(function (t) { return t === null ? Infinity : t; })) : null, settled80: settled.length,
    classMedians: [0, 1, 2, 3].map(function (c) { return median(ca.map(function (a) { return a[c]; })); }),
    rounds: median(runs.map(function (r) { return r.rounds; })),
    thrownMedian: median(runs.map(function (r) { return r.thrownShare; })), busyMedian: median(runs.map(function (r) { return r.busyShare; }))
  };
}

function tugOfWar(tau1, tau2, eta, mu, rounds) {
  /* ---------- The tug of war: two satellites on a one-number problem (after Wang et al., 2020) ----------
     Satellite i's loss is (x - e_i)^2 / 2 with e_1 = -1 and e_2 = +1, so the best shared x is their average, 0.
     Each round both start from x and take tau_i gradient steps of size eta (FedProx adds mu (y - x) to each step).
     Returns where FedAvg, FedProx and FedNova settle, and the first rounds of each. */
  var e = [-1, 1], tau = [tau1, tau2], x = { avg: 0.8, prox: 0.8, nova: 0.8 }, path = { avg: [0.8], prox: [0.8], nova: [0.8] };
  function local(x0, i, m) { var y = x0; for (var s = 0; s < tau[i]; s++) y -= eta * ((y - e[i]) + m * (y - x0)); return y; }
  for (var r = 0; r < rounds; r++) {
    x.avg = (local(x.avg, 0, 0) + local(x.avg, 1, 0)) / 2;                          // FedAvg: average the two models
    x.prox = (local(x.prox, 0, mu) + local(x.prox, 1, mu)) / 2;                     // FedProx: the same, with the proximal term
    var b1 = local(x.nova, 0, 0), b2 = local(x.nova, 1, 0), teff = (tau1 + tau2) / 2;
    x.nova = x.nova + teff * ((b1 - x.nova) / tau1 + (b2 - x.nova) / tau2) / 2;      // FedNova: average the change per step
    path.avg.push(x.avg); path.prox.push(x.prox); path.nova.push(x.nova);
  }
  function fixed(a1, a2) { return (a2 - a1) / (a1 + a2); }                          // where (a1 (e1 - x) + a2 (e2 - x)) = 0
  var q = 1 - eta, qp = 1 - eta * (1 + mu);
  return { avg: x.avg, prox: x.prox, nova: x.nova, path: path,
           avgFixed: fixed(1 - Math.pow(q, tau1), 1 - Math.pow(q, tau2)),
           proxFixed: fixed(1 - Math.pow(qp, tau1), 1 - Math.pow(qp, tau2)),
           novaFixed: fixed((1 - Math.pow(q, tau1)) / tau1, (1 - Math.pow(q, tau2)) / tau2) };
}

/* ---------- Module 6: figures, demos, activities, experiments, design studio, developer view ---------- */
var M6N = ['A', 'B', 'C', 'D'], M6T = ['fast', 'medium', 'slow'];
var S6 = { T: 1, rho: .1, mu: .1, comm: .25, E: 20, tied: true, hp: 1, g: 'drop', H: 24 };
var M6R = ['wait', 'drop', 'partial', 'prox', 'nova'];
var M6RN = { wait: 'Wait for all', drop: 'Deadline, drop', partial: 'Deadline, partial work', prox: 'FedProx', nova: 'FedNova' };
var M6RC = { wait: '--acc', drop: '--c0', partial: '--c3', prox: '--c2', nova: '--c1' };
var M6RES = null;
function m6Hours(t) { return t === null ? 'never' : t < 10 ? t.toFixed(2).replace(/0$/, '') + ' h' : Math.round(t) + ' h'; }
function svgT(x, y, s, o) {
  o = o || {};
  return '<text x="' + x + '" y="' + y + '" font-size="' + (o.s || 12) + '" fill="' + (o.c || cv('--mute')) + '" text-anchor="' + (o.a || 'start') + '"' +
    (o.b ? ' font-weight="700"' : '') + (o.h ? ' stroke="' + cv('--surf') + '" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' : '') + '>' + s + '</text>';
}
function m6ClassCol(k) { return cv(['--c0', '--c1', '--c2', '--c3'][satClass(k)]); }

/* ----- Section 2: one round with mixed hardware (a Gantt chart) ----- */
function m6Gantt() {
  var sp = makeSpeeds(S6.rho, S6.hp), rule = S6.g, rs = roundSteps(rule === 'wait' ? 'wait' : 'deadline', sp, S6.E, S6.T),
      full = S6.E / Math.min.apply(null, sp), x1 = Math.max(full, rs.len) * 1.08 + S6.comm, W = 560, L = 44, R = 12, top = 6, rh = 24, h = '', k, y = top, ys = [];
  function sx(t) { return L + t / x1 * (W - L - R); }
  for (k = 0; k < K; k++) { if (k === 6 || k === 9) y += 8; ys.push(y + rh / 2); y += rh; }
  var step = x1 > 12 ? 2 : x1 > 6 ? 1 : .5;
  for (var t = 0; t <= x1 + 1e-9; t += step) h += '<line x1="' + sx(t) + '" x2="' + sx(t) + '" y1="' + top + '" y2="' + (y + 2) + '" stroke="' + cv('--line') + '"/>' + svgT(sx(t), y + 18, t + ' h', { a: 'middle', s: 11 });
  var thrown = 0, work = 0, busy = 0, inc = 0;
  for (k = 0; k < K; k++) {
    var need = S6.E / sp[k], done = rs.steps[k] / sp[k], col = m6ClassCol(k), yy = ys[k];
    h += svgT(4, yy + 4, 'S' + (k + 1), { s: 11, c: cv('--ink') });
    if (need > done + 1e-9) h += '<rect x="' + sx(0) + '" y="' + (yy - 7) + '" width="' + (sx(need) - sx(0)) + '" height="14" rx="2" fill="none" stroke="' + col + '" stroke-dasharray="3 2" opacity=".7"/>';
    h += '<rect x="' + sx(0) + '" y="' + (yy - 7) + '" width="' + Math.max(1, sx(done) - sx(0)) + '" height="14" rx="2" fill="' + col + '" opacity=".9"/>';
    if (rule === 'wait' && rs.len - done > .01) h += '<rect x="' + sx(done) + '" y="' + (yy - 3) + '" width="' + (sx(rs.len) - sx(done)) + '" height="6" fill="' + cv('--mute') + '" opacity=".25"/>';
    var dropped = rule === 'drop' && rs.steps[k] < S6.E;
    if (dropped) { h += '<path d="M' + (sx(done) - 7) + ' ' + (yy - 7) + 'l14 14M' + (sx(done) + 7) + ' ' + (yy - 7) + 'l-14 14" stroke="' + cv('--c0') + '" stroke-width="2.5"/>'; thrown += rs.steps[k]; }
    else if (rs.steps[k] >= 1) inc++;
    if (rs.steps[k] < S6.E) {
      var lab = rs.steps[k] + ' of ' + S6.E + ' steps' + (dropped ? ', thrown away' : ''), lx = Math.max(sx(done), sx(need)) + 4, fits = lx + lab.length * 6.2 < W - R;
      h += svgT(fits ? lx : W - R, yy + 4, lab, { s: 11, a: fits ? 'start' : 'end', c: dropped ? cv('--c0') : cv('--ink'), h: 1 });
    }
    work += rs.steps[k]; busy += done;
  }
  h += '<line x1="' + sx(rs.len) + '" x2="' + sx(rs.len) + '" y1="' + top + '" y2="' + (y + 2) + '" stroke="' + cv('--ink') + '" stroke-width="2" stroke-dasharray="6 4"/>' +
       '<rect x="' + sx(rs.len) + '" y="' + top + '" width="' + (sx(rs.len + S6.comm) - sx(rs.len)) + '" height="' + (y - top) + '" fill="' + cv('--acc') + '" opacity=".1"/>' +
       svgT(sx(rs.len) + 4, top + 12, rule === 'wait' ? 'round ends' : 'deadline', { s: 11, c: cv('--ink'), h: 1 });
  $('gantt').setAttribute('viewBox', '0 0 ' + W + ' ' + (y + 26)); $('gantt').innerHTML = h;
  $('gl').innerHTML = M6N.map(function (n, c) { return '<span><i style="background:' + cv(['--c0', '--c1', '--c2', '--c3'][c]) + '"></i>holds class ' + n + '</span>'; }).join('') +
    '<span><i style="background:none;border:1.5px dashed ' + cv('--mute') + ';height:8px"></i>all E steps</span><span><i style="background:' + cv('--acc') + ';opacity:.25;height:10px"></i>sending and collecting</span>';
  $('gst').innerHTML = '<div><b>' + m6Hours(rs.len + S6.comm) + '</b><span>one round, with ' + m6Hours(S6.comm) + ' to send and collect</span></div><div><b>' + inc + ' of 12</b><span>satellites in the average</span></div>' +
    '<div><b>' + pc(busy / (K * rs.len), 0) + '</b><span>of satellite time spent computing</span></div><div><b>' + pc(work ? thrown / work : 0, 0) + '</b><span>of the computing thrown away</span></div>';
  each('#gbtn button', function (b) { b.className = b.getAttribute('data-r') === rule ? 'p' : ''; });
  show('dv-round-state', { rule: rule, deadlineHours: S6.T, E: S6.E, slowTierSpeedShare: S6.rho, hardwarePattern: S6.hp, roundHours: rs.len, commHours: S6.comm,
    satellites: sp.map(function (s, k) { return { satellite: 'S' + (k + 1), tier: M6T[tier(k)], stepsPerHour: s, hoursForE: S6.E / s, stepsDone: rs.steps[k], included: !(rule === 'drop' && rs.steps[k] < S6.E) && rs.steps[k] >= 1 }; }) });
}

/* ----- Sections 2 and 4: the tug of war ----- */
var TUG = { t1: 2, t2: 20, eta: .02, mu: 1 };
function m6Rope(id, r, showAll) {
  var W = 560, L = 40, R = 40, h = '', y = 64;
  function sx(x) { return L + (x + 1) / 2 * (W - L - R); }
  h += '<line x1="' + sx(-1) + '" x2="' + sx(1) + '" y1="' + y + '" y2="' + y + '" stroke="' + cv('--mute') + '" stroke-width="3"/>';
  [-1, -.5, 0, .5, 1].forEach(function (v) { h += '<line x1="' + sx(v) + '" x2="' + sx(v) + '" y1="' + (y - 5) + '" y2="' + (y + 5) + '" stroke="' + cv('--mute') + '"/>' + svgT(sx(v), y + 22, v, { a: 'middle', s: 11 }); });
  h += '<circle cx="' + sx(-1) + '" cy="' + y + '" r="13" fill="' + cv('--c3') + '"/>' + svgT(sx(-1), y + 4, 'S1', { a: 'middle', s: 11, c: '#fff', b: 1 }) +
       '<circle cx="' + sx(1) + '" cy="' + y + '" r="13" fill="' + cv('--c4') + '"/>' + svgT(sx(1), y + 4, 'S2', { a: 'middle', s: 11, c: '#fff', b: 1 }) +
       svgT(sx(-1), y - 22, TUG_T(r, 1) + ' steps', { a: 'middle', s: 11, c: cv('--ink') }) + svgT(sx(1), y - 22, TUG_T(r, 2) + ' steps', { a: 'middle', s: 11, c: cv('--ink') });
  h += '<line x1="' + sx(0) + '" x2="' + sx(0) + '" y1="' + (y - 32) + '" y2="' + (y + 8) + '" stroke="' + cv('--ink') + '" stroke-dasharray="3 3"/>' + svgT(sx(0), y - 36, 'best shared value', { a: 'middle', s: 11, c: cv('--ink') });
  var marks = [['FedAvg', r.avgFixed, '--c0']];
  if (showAll) marks.push(['FedProx', r.proxFixed, '--c2'], ['FedNova', r.novaFixed, '--c1']);
  marks.forEach(function (m, i) {
    var x = sx(m[1]), yy = y + 38 + i * 16;
    h += '<path d="M' + x + ' ' + (y + 6) + 'L' + x + ' ' + (yy - 10) + '" stroke="' + cv(m[2]) + '" stroke-width="1.5"/>' + '<circle cx="' + x + '" cy="' + y + '" r="6" fill="' + cv(m[2]) + '"/>' +
         svgT(x + (m[1] > .5 ? -4 : 4), yy, m[0] + ' settles at ' + m[1].toFixed(2), { a: m[1] > .5 ? 'end' : 'start', s: 11, c: cv(m[2]), b: 1, h: 1 });
  });
  $(id).setAttribute('viewBox', '0 0 560 ' + (showAll ? 150 : 118)); $(id).innerHTML = h;
}
function TUG_T(r, i) { return r.taus[i - 1]; }
function m6TugBeginner() {
  var r = tugOfWar(2, 20, .02, 0, 1); r.taus = [2, 20];
  m6Rope('rope1', r, false);
}
function m6Tug() {
  var r = tugOfWar(TUG.t1, TUG.t2, TUG.eta, TUG.mu, 40); r.taus = [TUG.t1, TUG.t2];
  m6Rope('rope2', r, true);
  var ser = [['avg', 'FedAvg', '--c0'], ['prox', 'FedProx μ = ' + TUG.mu, '--c2'], ['nova', 'FedNova', '--c1']].map(function (s) {
    return { name: s[1], col: s[2], pts: r.path[s[0]].map(function (v, i) { return [i, v]; }) };
  });
  lineChart('tugc', ser, { x0: 0, x1: 40, y0: -1, y1: 1, yt: [-1, -.5, 0, .5, 1], xt: [0, 10, 20, 30, 40], xlab: 'rounds', ref: { y: 0, label: 'best shared value 0' } });
  legend('tugl', ser);
  $('tugv').textContent = 'With ' + TUG.t1 + ' and ' + TUG.t2 + ' steps, FedAvg settles at ' + r.avgFixed.toFixed(2) +
    (TUG.t1 === TUG.t2 ? ': with equal steps neither satellite pulls harder' : ', pulled toward the satellite that takes more steps') + '. FedProx with μ = ' + TUG.mu + ' settles at ' + r.proxFixed.toFixed(2) +
    ' and FedNova at ' + r.novaFixed.toFixed(2) + '. The best shared value is 0.';
  show('dv-tug-state', { tau1: TUG.t1, tau2: TUG.t2, eta: TUG.eta, mu: TUG.mu, settlesAt: { fedAvg: r.avgFixed, fedProx: r.proxFixed, fedNova: r.novaFixed },
    after10rounds: { fedAvg: r.path.avg[10], fedProx: r.path.prox[10], fedNova: r.path.nova[10] } });
}

/* ----- Section 3: train with mixed hardware ----- */
function m6Opts(rule, x) { var o = { rule: rule, T: S6.T, E: S6.E, mu: S6.mu, rho: S6.rho, comm: S6.comm, tied: S6.tied, hp: S6.hp, H: S6.H }, k; for (k in x) o[k] = x[k]; return o; }
function m6Compute() { M6RES = {}; M6R.forEach(function (r) { M6RES[r] = runRounds(m6Opts(r)); }); }
function m6Curves() {
  var ser = M6R.map(function (r) { return { name: M6RN[r], col: M6RC[r], step: true, xend: S6.H, w: 2.2, dash: r === 'wait' ? 1 : 0, pts: M6RES[r].pts }; });
  lineChart('cv6', ser, { x0: 0, x1: S6.H, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 4, 8, 12, 16, 20, 24], xlab: 'hours (hardware pattern ' + S6.hp + ')', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('cv6l', ser);
}
function m6ClassBars() {
  var W = 360, H = 190, L = 34, B = 28, T = 10, h = '', gw = (W - L - 6) / 4, bw = gw / 6;
  function sy(v) { return T + (1 - v) * (H - T - B); }
  [0, .5, 1].forEach(function (v) { h += '<line x1="' + L + '" x2="' + W + '" y1="' + sy(v) + '" y2="' + sy(v) + '" stroke="' + cv('--line') + '"/>' + svgT(L - 4, sy(v) + 4, v * 100 + '%', { a: 'end', s: 11 }); });
  for (var c = 0; c < 4; c++) {
    var x0 = L + c * gw + gw * .05;
    M6R.forEach(function (rule, i) {
      var v = classAcc(M6RES[rule].W, M6RES[rule].test)[c];
      h += '<rect x="' + (x0 + i * bw) + '" y="' + sy(v) + '" width="' + (bw - 1.5) + '" height="' + Math.max(0, sy(0) - sy(v)) + '" fill="' + cv(M6RC[rule]) + '"/>';
    });
    h += svgT(x0 + 2.5 * bw, H - 10, 'class ' + M6N[c], { a: 'middle', s: 12, c: cv('--ink') });
  }
  $('cb6').innerHTML = h;
}
function m6Table() {
  $('tb6').innerHTML = tableHTML(['Rule', 'Final accuracy', 'Stays ≥ 80% after', 'Class D', 'Worst class', 'Rounds', 'Computing', 'Thrown away'], M6R.map(function (rule) {
    var r = M6RES[rule], ca = classAcc(r.W, r.test);
    return [dot(M6RC[rule]) + M6RN[rule], pc(r.pts[r.pts.length - 1][1]), m6Hours(hoursToStay(r, .8)), pc(ca[3], 0), pc(Math.min.apply(null, ca), 0), String(r.rounds), pc(r.busyShare, 0), pc(r.thrownShare, 0)];
  }));
}
function m6Sentence() {
  var f = {}, d = {}, t = {};
  M6R.forEach(function (r) { f[r] = M6RES[r].pts[M6RES[r].pts.length - 1][1]; d[r] = classAcc(M6RES[r].W, M6RES[r].test)[3]; t[r] = hoursToStay(M6RES[r], .8); });
  var s = 'Waiting for all ended at ' + pc(f.wait) + ' after ' + M6RES.wait.rounds + ' rounds, ' + (t.wait === null ? 'never settling at 80%' : 'settling at 80% after ' + m6Hours(t.wait)) + '. ';
  var cC = classAcc(M6RES.drop.W, M6RES.drop.test)[2];
  s += 'Dropping unfinished satellites ended at ' + pc(f.drop) + (S6.tied && d.drop < .3 ? ', with class D at ' + pc(d.drop, 0) + ', because the slow satellites that hold it never finish in time' : '') +
       (S6.tied && cC < .3 ? '; in this hardware pattern the medium satellites miss the deadline too, so class C is lost as well (' + pc(cC, 0) + ')' : '') + '. ';
  s += 'Keeping partial work ended at ' + pc(f.partial) + ' with class D at ' + pc(d.partial, 0) + '; FedProx (μ = ' + S6.mu + ') ' + pc(d.prox, 0) + ' and FedNova ' + pc(d.nova, 0) + ' on class D.';
  if (!S6.tied) s += ' With the switch off every satellite holds every class, so dropping or under-weighting the slow ones costs little.';
  $('v6').textContent = s;
}
function m6Dev3() {
  var out = { settings: { T: S6.T, E: S6.E, mu: S6.mu, slowTierSpeedShare: S6.rho, commHours: S6.comm, tied: S6.tied, hardwarePattern: S6.hp, hours: S6.H } };
  M6R.forEach(function (r) { var x = M6RES[r]; out[r] = { rounds: x.rounds, final: x.pts[x.pts.length - 1][1], staysAt80After: hoursToStay(x, .8), classAccuracy: classAcc(x.W, x.test), busyShare: x.busyShare, thrownShare: x.thrownShare, curve: x.pts }; });
  show('dv-run-state', out);
}
function m6Full() { m6Gantt(); m6Compute(); m6Curves(); m6ClassBars(); m6Table(); m6Sentence(); m6Dev3(); }
function m6Redraw() { m6Gantt(); m6TugBeginner(); m6Tug(); m6Curves(); m6ClassBars(); }
function m6Controls() {
  function sl(id, key, fmt, heavy, st) {
    var el = $(id), out = el.nextElementSibling, o = st || S6;
    el.value = o[key]; out.textContent = fmt(o[key]);
    el.oninput = function () { out.textContent = fmt(+el.value); if (!heavy) { o[key] = +el.value; m6Tug(); } };
    if (heavy) el.onchange = function () { o[key] = +el.value; heavy(); };
  }
  sl('T6', 'T', function (x) { return x + ' h'; }, m6Full);
  sl('r6', 'rho', function (x) { return Math.round(x * 100) + '%'; }, m6Full);
  sl('m6', 'mu', function (x) { return x; }, m6Full);
  sl('c6', 'comm', function (x) { return Math.round(x * 60) + ' min'; }, m6Full);
  sl('tu1', 't1', function (x) { return x; }, null, TUG); sl('tu2', 't2', function (x) { return x; }, null, TUG);
  sl('tue', 'eta', function (x) { return x.toFixed(2); }, null, TUG); sl('tum', 'mu', function (x) { return x; }, null, TUG);
  $('tied6').onchange = function () { S6.tied = this.checked; m6Full(); };
  $('nhp6').onclick = function () { S6.hp++; m6Full(); };
  each('#gbtn button', function (b) { b.onclick = function () { S6.g = b.getAttribute('data-r'); m6Gantt(); }; });
}

/* ----- Beginner: remember and understand ----- */
function m6Beginner() {
  var DEFS = ['One pass of gradient descent over the satellite’s own images', 'A satellite that has not finished its work when the others have',
              'The hours the server allows for computing in a round', 'Training on the shared model ends up favoring the satellites that took more steps',
              'Adding μ/2·‖w − w_received‖² to the local loss, so local training stays near the model received', 'Averaging each satellite’s change per local step instead of its whole change'];
  var h = 'Reread sections 1 and 2 and the tug of war.';
  quizSel('bmatch', [
    { q: '<b>Local step</b>', opts: DEFS, a: 0, why: 'E = 20 local steps is a full round of work here.', hint: h },
    { q: '<b>Straggler</b>', opts: DEFS, a: 1, why: 'Stragglers may be dropped from a round for speed (Kairouz et al., 2021).', hint: h },
    { q: '<b>Deadline T</b>', opts: DEFS, a: 2, why: 'A satellite does as many steps as fit, up to E.', hint: h },
    { q: '<b>Objective inconsistency</b>', opts: DEFS, a: 3, why: 'The name comes from Wang et al., 2020.', hint: h },
    { q: '<b>Proximal term</b> (FedProx)', opts: DEFS, a: 4, why: 'It limits how far uneven local work can pull.', hint: h },
    { q: '<b>Normalized averaging</b> (FedNova)', opts: DEFS, a: 5, why: 'Then multiplied by the average number of steps.', hint: h }
  ], function () { mark(1, 'match'); });
  var R = ['Wait for all', 'Deadline, drop', 'Deadline, partial work'], hr = 'Compare the three boxes in section 2.';
  quizSel('border', [
    { q: 'The fast satellites sit idle for most of the round.', opts: R, a: 0, why: 'The round lasts until the slowest has done all E steps.', hint: hr },
    { q: 'Work that a satellite has already done can be thrown away.', opts: R, a: 1, why: 'Unfinished updates are not used, though the energy is spent.', hint: hr },
    { q: 'Every satellite that did at least one step is in the average.', opts: R, a: 2, why: 'FedProx’s idea: tolerate partial work instead of dropping it.', hint: hr },
    { q: 'If the slow satellites hold data nobody else has, that data never reaches the model.', opts: R, a: 1, why: 'The same satellites miss the deadline every round.', hint: hr },
    { q: 'Satellites that took more steps pull the average toward their own data.', opts: R, a: 2, why: 'That is objective inconsistency.', hint: hr }
  ], function () { mark(1, 'order'); });
  var R2 = ['Running faster costs more energy', 'Different hardware', 'Power is shared with other jobs'], h2 = 'Reread section 1.';
  quizSel('bclass', [
    { q: 'In the Age-Aware paper’s model, a job of C cycles at frequency f uses C·f²·ν joules.', opts: R2, a: 0, why: 'Halving the time needs twice the frequency and four times the energy per cycle.', hint: h2 },
    { q: 'Different satellites carry different processors; the Age-Aware paper’s simulation draws CPU speeds between 1 and 3 GHz.', opts: R2, a: 1, why: 'Its model describes each satellite’s computing by its CPU frequency.', hint: h2 },
    { q: 'The same solar-charged battery also powers the satellite’s radio links.', opts: R2, a: 2, why: 'Computing gets only part of the energy, and only what sunlight recharges.', hint: h2 }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
var M6BASE = { T: 1, E: 20, mu: .1, rho: .1, comm: .25, tied: true, hours: 24 };
function m6Setting(rule, x) { var o = { rule: rule, T: 1, E: 20, mu: .1, rho: .1, comm: .25, tied: true, H: 24 }, k; for (k in x) o[k] = x[k]; return o; }
function m6Exp(names, list, pickCorrect, verdict, why) {
  var res = list.map(function (x) { return overPatterns(m6Setting(x[0], x[1]), 5, 1); }), cols = ['--c0', '--acc', '--c1'];
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], step: true, xend: 24, pts: r.runs[0].pts }; }),
    chart: { x0: 0, x1: 24, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 4, 8, 12, 16, 20, 24], xlab: 'hours (hardware pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } },
    head: ['Setting', 'Final accuracy', 'Stays ≥ 80% after', 'Class D', 'Worst class', 'Rounds', 'Thrown away'],
    rows: res.map(function (r, i) { return [dot(cols[i]) + names[i], pc(r.finalMedian), m6Hours(r.hours80Median), pc(r.classMedians[3], 0), pc(Math.min.apply(null, r.classMedians), 0), String(r.rounds), pc(r.thrownMedian, 0)]; }),
    correct: pickCorrect(res), verdict: verdict(res), why: why,
    live: res.map(function (r, i) { return { setting: names[i], finalMedian: r.finalMedian, finals: r.finals, staysAt80After: r.hours80, classMedians: r.classMedians, roundsMedian: r.rounds, thrownMedian: r.thrownMedian, busyMedian: r.busyMedian }; })
  };
}
var M6EXP = {
  deadline: { q: 'Deadline rule that drops unfinished satellites, data tied to the hardware: which deadline lets the model learn class D?', opts: ['1 hour', '3 hours', '7 hours', 'None of them'],
    run: function () {
      var names = ['T = 1 h', 'T = 3 h', 'T = 7 h'];
      return m6Exp(names, [1, 3, 7].map(function (T) { return ['drop', { T: T }]; }),
        function (res) { var w = []; res.forEach(function (r, i) { if (r.classMedians[3] > .5) w.push(i); }); return w.length ? w : [3]; },
        function (res) { return 'Class D: ' + names.map(function (n, i) { return n + ' ' + pc(res[i].classMedians[3], 0); }).join(', ') + ' (medians of 5 hardware patterns).'; },
        'A slow satellite needs E / speed hours for all 20 steps: about 5 hours at 4 steps an hour, and up to about 6 when its speed is drawn at 0.8 of that. With a 1- or 3-hour deadline it never finishes, so it is dropped every round and class D, which only the slow satellites hold, never reaches the model. Only a 7-hour deadline lets them finish, and then every round is as long as waiting for all. Dropping trades the slow satellites’ data for speed, and here it also threw away 17 to 25% of all the computing.');
    } },
  fixes: { q: 'Deadline of 1 hour, data tied to the hardware. Which gives the most even accuracy across the four classes (smallest gap between the best and the worst class)?', opts: ['Partial work with plain FedAvg', 'FedProx with μ = 1', 'FedNova', 'No difference'],
    run: function () {
      var names = ['Partial, FedAvg', 'FedProx μ = 1', 'FedNova'];
      return m6Exp(names, [['partial', {}], ['prox', { mu: 1 }], ['nova', {}]],
        function (res) { var g = res.map(function (r) { return Math.max.apply(null, r.classMedians) - Math.min.apply(null, r.classMedians); }), m = Math.min.apply(null, g); return [g.indexOf(m)]; },
        function (res) { return 'Gap between the best and the worst class: ' + names.map(function (n, i) { return n + ' ' + Math.round((Math.max.apply(null, res[i].classMedians) - Math.min.apply(null, res[i].classMedians)) * 100) + ' points'; }).join(', ') + '.'; },
        'With partial work, the fast satellites take 20 steps and the slow ones about 4, so the fast satellites’ models move much further and the average leans toward A, B and C: class D ends near 72%. FedProx’s proximal term keeps every local model near the one it received, so the extra steps of the fast satellites count for less, and with μ = 1 the four classes end within about 2 points. FedNova divides each change by the number of steps, which here over-corrects: class D rises to about 96% while B falls to about 80%, the same overshoot as in the tug of war with larger step sizes.');
    } },
  slow: { q: 'Wait for all. The slow tier runs at 50% of the fast tier’s speed, then at 5% (ten times slower). How much longer does it take to settle at 80%?', opts: ['Less than twice as long', 'About 5 to 8 times as long', 'About 10 times as long or more'],
    run: function () {
      var names = ['slow at 5%', 'slow at 10%', 'slow at 50%'];
      return m6Exp(names, [0.05, 0.1, 0.5].map(function (r) { return ['wait', { rho: r }]; }),
        function (res) { var q = res[0].hours80Median / res[2].hours80Median; return [q < 2 ? 0 : q < 9 ? 1 : 2]; },
        function (res) { return 'Settled at 80% after ' + names.map(function (n, i) { return m6Hours(res[i].hours80Median) + ' (' + n + ')'; }).join(', ') + ': ' + (res[0].hours80Median / res[2].hours80Median).toFixed(1) + ' times as long.'; },
        'Under wait for all a round lasts as long as the slowest satellite needs, so the round grows almost in step with the slow tier’s slowness. It does not grow a full ten times here, because at 50% the medium tier is just as slow as the slow one and every round also spends 15 minutes sending and collecting. The model itself needs only one or two full rounds; all the extra time is waiting.');
    } }
};
function m6Intermediate() {
  numPair({ id: 'q1', ans: 6, tol: 0.01, right: 'It manages ⌊4 × 1.5⌋ = 6 steps. With E = 20 it is a straggler: dropped under “deadline, drop”, or counted with 6 steps under partial work.',
            hint: 'Steps per hour times hours, rounded down, and never more than E.' },
          { id: 'q2', ans: 0.875, tol: 0.002, right: 'τ_eff = (20 + 5) / 2 = 12.5. The changes per step are 0.8 / 20 = 0.04 and 0.5 / 5 = 0.1, their average is 0.07, and 12.5 × 0.07 = 0.875. FedAvg would give (0.8 + 0.5) / 2 = 0.65.',
            hint: 'Divide each change by its number of steps, average, then multiply by the average number of steps.' }, 2, 'calc');
  initPredict({ exps: M6EXP });
  quizSel('bill', [
    { q: 'With a 1-hour deadline and dropping, why is class D at 0%?',
      opts: ['The slow satellites hold all of class D and never finish 20 steps within an hour, so they are dropped every round', 'Class D is harder to learn', 'The deadline is too long'],
      a: 0, why: 'Who is dropped is not random: the same slow satellites miss every deadline.', hint: 'Look at the section 2 chart under “Deadline, drop”.' },
    { q: 'Partial work keeps the slow satellites, yet class D ends near 72% instead of 87%. Why?',
      opts: ['Their models move less in 4 steps than the fast ones in 20, so the n_k / n average leans toward the fast satellites’ data', 'Partial work drops them every other round', 'Their data is noisier'],
      a: 0, why: 'Objective inconsistency: more steps, more pull.', hint: 'Compare with the tug of war in section 4.' },
    { q: 'Wait for all ends as accurate as the best rule. What is its cost?',
      opts: ['Each round lasts as long as the slowest satellite, so overall the satellites compute only about a third of the time', 'It throws away work', 'It never learns class D'],
      a: 0, why: 'About 33% of satellite time is spent computing; the fast satellites wait for most of each round.', hint: 'See the Computing column of the table in section 3.' },
    { q: 'With the switch off, dropping costs almost no accuracy. Why?',
      opts: ['Every satellite holds every class, so the satellites that finish already teach everything', 'The slow satellites finish in time with the switch off', 'Dropping is turned off'],
      a: 0, why: 'Leaving satellites out matters only when they hold something the others lack.', hint: 'Turn the switch off in section 3 and compare class D.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
function m6Read() {
  return { T: +$('stT').value, E: +$('stE').value, mu: +$('stM').value, rho: +$('stR').value, comm: +$('stC').value, tied: $('stTied').checked, hours: +$('stY').value };
}
function m6RunDesign(d, rule) {
  return overPatterns({ rule: rule, T: d.T, E: d.E, mu: d.mu, rho: d.rho, comm: d.comm, tied: d.tied, H: d.hours }, 5, 1);
}
function m6Diff(d, rule) {
  var x = [], B = M6BASE;
  x.push({ wait: 'wait for all', drop: 'deadline ' + d.T + ' h, drop', partial: 'deadline ' + d.T + ' h, partial work', prox: 'FedProx μ = ' + d.mu + ', deadline ' + d.T + ' h',
           nova: 'FedNova, deadline ' + d.T + ' h', custom: 'your own rule, deadline ' + d.T + ' h' }[rule]);
  if (!d.tied) x.push('data not tied to hardware');
  if (d.rho !== B.rho) x.push('slow tier at ' + Math.round(d.rho * 100) + '%');
  if (d.E !== B.E) x.push('E = ' + d.E);
  if (d.comm !== B.comm) x.push(Math.round(d.comm * 60) + ' min to send and collect');
  if (d.hours !== B.hours) x.push(d.hours + ' hours');
  return x.join('; ');
}
function m6Notes(r, b) {
  var d = r.design, n = [], worst = Math.min.apply(null, r.classMedians);
  n.push('Accuracy: ' + pc(r.finalMedian) + ' at the end (median of 5 hardware patterns, ' + pc(r.finalLo) + ' to ' + pc(r.finalHi) + '). The baseline ended at ' + pc(b.finalMedian) + '.');
  n.push('Speed: ' + (r.hours80Median === null ? 'it settled at 80% in only ' + r.settled80 + ' of 5 hardware patterns' : 'it settled at 80% after a median of ' + m6Hours(r.hours80Median)) + ' (baseline: ' + m6Hours(b.hours80Median) + ').');
  n.push('Balance: class D ' + pc(r.classMedians[3], 0) + ', worst class ' + pc(worst, 0) + '.' + (d.tied ? ' With the switch on, class D lives only on the slow satellites.' : ''));
  n.push('Use of the hardware: satellites spent ' + pc(r.busyMedian, 0) + ' of the time computing, and ' + pc(r.thrownMedian, 0) + ' of all computing was thrown away.');
  if (r.rule === 'wait') n.push('Wait for all: every round lasts as long as the slowest satellite needs for E steps, so the fast ones wait.');
  if (r.rule === 'drop' && r.thrownMedian > 0) n.push('Dropping: work done by satellites that missed the deadline was thrown away, and with it the energy spent on it.');
  if (r.rule === 'nova') n.push('FedNova: each change is divided by its number of steps; with large steps this can over-correct toward the slow satellites.');
  if (r.rule === 'custom') n.push('Rule: your own code combined the local models (trained with μ = ' + d.mu + ').');
  return n;
}
function m6StudioChart(runs) {
  var H = Math.max.apply(null, runs.map(function (r) { return r.design.hours; })), step = H <= 24 ? 4 : H <= 48 ? 8 : 12, xt = [];
  for (var t = 0; t <= H; t += step) xt.push(t);
  var ser = runs.map(function (r) { return { name: r.name, col: r.col, step: true, xend: r.design.hours, w: r.base ? 2 : 2.3, dash: r.base ? 1 : 0, pts: r.runs[0].pts }; });
  lineChart('stc', ser, { x0: 0, x1: H, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: xt, xlab: 'hours (hardware pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('stl', ser);
}
var M6EX = {
  fedavg: '// r: { W, models, steps, include, n, E, speeds, tier, round, memory }\n//   models[k]: satellite k\'s local model (12 numbers), or null if it did no step\n//   steps[k]: the local steps it finished; include: the satellites with a model\n//   n[k]: its images; tier[k]: 0 fast, 1 medium, 2 slow; memory: an object kept between rounds\n// return the new global model (12 numbers)\nvar m = 0;                                     // FedAvg over the partial work: n_k / n weights\nr.include.forEach(function (k) { m += r.n[k]; });\nvar W = r.W.map(function () { return 0; });\nr.include.forEach(function (k) {\n  for (var j = 0; j < 12; j++) W[j] += r.n[k] / m * r.models[k][j];\n});\nreturn W;',
  nova: '// FedNova: average the change per local step, then scale by the average number of steps.\nvar m = 0, teff = 0;\nr.include.forEach(function (k) { m += r.n[k]; });\nr.include.forEach(function (k) { teff += r.n[k] / m * r.steps[k]; });\nreturn r.W.map(function (x, j) {\n  var s = 0;\n  r.include.forEach(function (k) { s += r.n[k] / m * (r.models[k][j] - x) / r.steps[k]; });\n  return x + teff * s;\n});',
  tiers: '// Give each hardware tier a third of the average, split among its included satellites,\n// so a tier\'s weight does not depend on how many steps it managed.\nvar count = [0, 0, 0];\nr.include.forEach(function (k) { count[r.tier[k]]++; });\nvar tiers = count.filter(function (c) { return c > 0; }).length;\nvar W = r.W.map(function () { return 0; });\nr.include.forEach(function (k) {\n  var f = 1 / tiers / count[r.tier[k]];\n  for (var j = 0; j < 12; j++) W[j] += f * r.models[k][j];\n});\nreturn W;'
};
function m6Studio() {
  [['stT', 'stTo', function (x) { return x + ' h'; }], ['stE', 'stEo', function (x) { return x; }], ['stM', 'stMo', function (x) { return x; }], ['stR', 'stRo', function (x) { return Math.round(x * 100) + '%'; }],
   ['stC', 'stCo', function (x) { return Math.round(x * 60) + ' min'; }], ['stY', 'stYo', function (x) { return x + ' h'; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  var bi = 'Built-in rule: see RULES and run_rounds in the PyTorch file at the top of the page. ';
  initStudio({
    read: m6Read, baseline: M6BASE, baseName: 'Baseline (wait for all)', baseRule: 'wait',
    run: function (d, rule) { return m6RunDesign(d, rule.key === 'custom' ? rule.fn : rule.key); },
    rules: { wait: { fn: 'wait', src: bi + '"wait": each round lasts until every satellite has done E steps, then FedAvg.' },
             drop: { fn: 'drop', src: bi + '"drop": a round lasts T hours, satellites that have not done E steps are left out, then FedAvg.' },
             partial: { fn: 'partial', src: bi + '"partial": a round lasts T hours, every satellite counts with the steps it did, then FedAvg.\n\n' + fedAvg.toString() },
             prox: { fn: 'prox', src: bi + '"prox": as partial, with the proximal term mu in train().\n\n' + train.toString() },
             nova: { fn: 'nova', src: bi + '"nova": as partial, then normalized averaging.\n\n' + fedNova.toString() } },
    codeArgs: ['r'], examples: M6EX, diff: m6Diff,
    columns: [{ h: 'Final accuracy', f: function (r) { return pc(r.finalMedian); } }, { h: 'Stays ≥ 80% after', f: function (r) { return m6Hours(r.hours80Median); } },
              { h: 'Class D', f: function (r) { return pc(r.classMedians[3], 0); } }, { h: 'Worst class', f: function (r) { return pc(Math.min.apply(null, r.classMedians), 0); } },
              { h: 'Computing', f: function (r) { return pc(r.busyMedian, 0); } }, { h: 'Thrown away', f: function (r) { return pc(r.thrownMedian, 0); } }, { h: 'Rounds', f: function (r) { return String(r.rounds); } }],
    goals: {
      even: { met: function (r) { return r.design.tied && r.hours80Median !== null && Math.min.apply(null, r.classMedians) >= .8; },
              cost: function (r) { return r.hours80Median; }, costText: function (r) { return m6Hours(r.hours80Median) + ' to settle at 80%'; } },
      busy: { met: function (r) { return r.design.tied && r.design.rho <= .1 && r.busyMedian >= .6 && r.thrownMedian === 0 && r.classMedians[3] >= .8; },
              cost: function (r) { return r.hours80Median === null ? 1e9 : r.hours80Median; }, costText: function (r) { return pc(r.busyMedian, 0) + ' computing, ' + m6Hours(r.hours80Median) + ' to settle at 80%'; } },
      untied: { met: function (r) { return !r.design.tied && r.hours80Median !== null; },
                cost: function (r) { return r.hours80Median + r.thrownMedian; }, costText: function (r) { return m6Hours(r.hours80Median) + ' to settle at 80%, ' + pc(r.thrownMedian, 0) + ' thrown away'; } }
    },
    notes: m6Notes, chart: m6StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, finalMedian: r.finalMedian, finals: r.finals, staysAt80After: r.hours80, staysAt80Median: r.hours80Median,
                                  classMedians: r.classMedians, roundsMedian: r.rounds, busyMedian: r.busyMedian, thrownMedian: r.thrownMedian }; }
  });
}

function initM6() {
  initLevels({
    navs: {
      1: [['#s1', '1 Why satellites compute at different speeds'], ['#s2', '2 Three ways to handle a straggler'], ['#s2b', 'More steps, more pull'], ['#bact', 'Recall and explain']],
      2: [['#s3', '3 Train with mixed hardware'], ['#s4', '4 The tug of war'], ['#s5', '5 What the results show'], ['#lab', 'Guided experiments']],
      3: [['#s6', '6 What else helps'], ['#s7', '7 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz'], ['#sources', 'Sources']],
    need: { 1: ['match', 'order', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m6Controls(); m6TugBeginner(); m6Tug(); m6Full();
  m6Beginner(); m6Intermediate(); m6Studio();
  initDev({ round: [makeSpeeds, roundSteps], tug: [tugOfWar], run: [train, fedAvg, fedNova, runRounds, hoursToStay], lab: [overPatterns, median, m6Exp], st: [m6RunDesign, overPatterns, runRounds] });
  if (window.matchMedia && matchMedia('(prefers-color-scheme:dark)').addEventListener)
    matchMedia('(prefers-color-scheme:dark)').addEventListener('change', function () { m6Redraw(); predDraw(); stuDraw(); });
}

(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
initM6();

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

var TC={fast:'A and B',medium:'C',slow:'D'};
LC('lc-m6g',['dv-round-state'],function(){var s=J('dv-round-state');if(!s)return null;var S=s.satellites,b=el('gst').querySelectorAll('b'),v=[].map.call(b,function(x){return x.textContent});
 var slow=S[0];S.forEach(function(x){if(x.hoursForE>slow.hoursForE)slow=x});
 if(s.rule==='wait')return 'Wait for all: every satellite does all '+s.E+' steps, so the round lasts '+v[0]+', set by '+slow.satellite+' ('+slow.tier+' tier, '+slow.hoursForE.toFixed(1)+' h for its steps). The fast satellites finish in about half an hour and then wait, so only '+v[2]+' of satellite time is spent computing.';
 if(s.rule==='drop'){var out={};S.forEach(function(x){if(!x.included)out[x.tier]=(out[x.tier]||0)+1});var ks=Object.keys(out);
  if(!ks.length)return 'Deadline, drop: with T = '+s.deadlineHours+' h every satellite finishes its '+s.E+' steps in time, so nobody is dropped. The round lasts '+v[0]+(s.deadlineHours>slow.hoursForE+0.01?', longer than waiting for all would ('+(slow.hoursForE+s.commHours).toFixed(2)+' h)':'')+'.';
  var lost=ks.filter(function(k){return out[k]===S.filter(function(x){return x.tier===k}).length}).map(function(k){return TC[k]});
  return 'Deadline, drop: the round closes after T = '+s.deadlineHours+' h. Only '+v[1]+' satellites finished their '+s.E+' steps; '+ks.map(function(k){return out[k]+' '+k}).join(' and ')+' satellites are dropped, and '+v[3]+' of the computing done this round is thrown away.'+(lost.length?' Class '+lost.join(' and class ')+' '+(lost.length>1?'are':'is')+' missing from this round’s average, because only the dropped satellites hold '+(lost.length>1?'them':'it')+'.':'');}
 var mn=function(t){var a=S.filter(function(x){return x.tier===t}).map(function(x){return x.stepsDone});return Math.min.apply(null,a)===Math.max.apply(null,a)?String(a[0]):Math.min.apply(null,a)+' to '+Math.max.apply(null,a)};
 return 'Deadline, partial work: the round closes after T = '+s.deadlineHours+' h and all 12 hand in what they finished: '+mn('fast')+' steps on the fast satellites, '+mn('medium')+' on the medium and '+mn('slow')+' on the slow. Nothing is thrown away, but the slow satellites’ updates are much smaller, which the next box explains.';});

})();
</script>
</body>
</html>
'''
