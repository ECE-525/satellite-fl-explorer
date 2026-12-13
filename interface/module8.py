"""Module 8: Split federated learning

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 8: Split federated learning'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 8: Split federated learning</title>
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
.src li{margin-top:6px}
.stats.five{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
@media(max-width:760px){.stats.five{grid-template-columns:repeat(2,minmax(0,1fr))}}
.stats.five b{font-size:22px}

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
<p style="margin:0 0 6px"><span class="tag">Module 8 of 8 · Live demo</span></p>
<h1>Split federated learning: when a satellite cannot train the whole model</h1>
<p class="lede">Module 6 gave slow satellites less work. Split learning goes further: it cuts the network in two, so the satellite runs only the first layers and the ground runs the rest. The images still never leave the satellite, but now something else crosses the link at every training step. This module shows what a cut saves and what it costs, using a real network (VGG-16 on EuroSAT images) for the costs and Module 3’s classification problem for the learning. Every number you can move is defined.</p>
<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module8_pytorch.py and run it</summary><pre>"""Module 8 (split federated learning) in PyTorch: the same small network, the same ways of training it
with a cut, and the same cost figures for VGG-16 on EuroSAT as the visualizations on the Module 8 page.

Run it with:  python module8_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the page,
which computes in JavaScript double precision. The VGG-16 sizes are measured from a real PyTorch
model with the same layers; the small network's accuracies come out identical, and its weights agree to
about 1e-13, because the browser and Python round tanh, exp and log differently in the last bit.
"""
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C, K = 4, 12                                               # 4 classes, 12 satellites
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]
SD, LR, HID = 1.0, 0.5, 8                                  # class spread, step size, width of the cut layer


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

def sat_class(k):
    """With the switch on: satellites 1-6 hold A or B, 7-9 hold C and 10-12 hold D, as in Modules 4 to 6."""
    return k % 2 if k &lt; 6 else (2 if k &lt; 9 else 3)

def as_xy(pts):
    return (torch.tensor([[p[0], p[1], 1.0] for p in pts]), torch.tensor([p[2] for p in pts], dtype=torch.long))

def make_data(tied):
    """50 images per satellite (tied = each holds one class) and 1,000 test points."""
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


# --- the small network, cut between its two layers ---
def init_net(seed=5):
    """A: the satellite's layer (HID x 3); B: the ground's layer (4 x (HID + 1)), drawn as on the page."""
    r = rng(seed)
    A = torch.tensor([gauss(r) * 0.5 for _ in range(HID * 3)]).reshape(HID, 3)
    B = torch.tensor([gauss(r) * 0.5 for _ in range(C * (HID + 1))]).reshape(C, HID + 1)
    return {"A": A, "B": B}

def client_forward(A, X):
    """Satellite: the smashed data h = tanh(A · (x, y, 1)), one row per image."""
    return torch.tanh(X @ A.T)

def server_step(B, H, y, lr=LR):
    """Ground: finish the forward pass, take the loss, update B, and return the gradient at the cut."""
    H = H.detach().requires_grad_(True)
    B = B.clone().requires_grad_(True)
    logits = torch.cat([H, torch.ones(len(H), 1)], dim=1) @ B.T
    gB, gH = torch.autograd.grad(F.cross_entropy(logits, y), (B, H))
    return (B - lr * gB).detach(), gH

def client_backward(A, X, gH, lr=LR):
    """Satellite: back-propagate the gradient at the cut through its own layer, and update A."""
    A = A.clone().requires_grad_(True)
    gA, = torch.autograd.grad(client_forward(A, X), A, grad_outputs=gH)
    return (A - lr * gA).detach()

def split_step(net, data, lr=LR):
    """One step on one satellite's images: forward to the cut, smashed data down, gradient up, backward."""
    X, y = data
    H = client_forward(net["A"], X)
    B, gH = server_step(net["B"], H, y, lr)
    return {"A": client_backward(net["A"], X, gH, lr), "B": B}

def accuracy(net, data):
    X, y = data
    H = client_forward(net["A"], X)
    return (torch.argmax(torch.cat([H, torch.ones(len(H), 1)], dim=1) @ net["B"].T, dim=1) == y).double().mean().item()

def class_accuracy(net, data):
    X, y = data
    H = client_forward(net["A"], X)
    right = torch.argmax(torch.cat([H, torch.ones(len(H), 1)], dim=1) @ net["B"].T, dim=1) == y
    return [right[y == c].double().mean().item() for c in range(C)]

def turn_order(r):
    """The order in which satellites take their turn this round (a seeded shuffle)."""
    o = list(range(K))
    for k in range(K - 1, 0, -1):
        j = math.floor(r() * (k + 1))
        o[k], o[j] = o[j], o[k]
    return o

def run_split(method="fl", tied=True, R=20, E=20):
    """method: "fl" (FedAvg) and "sfl1" (SplitFed V1, the same computation split at the cut), "sfl2" (SplitFed V2:
    the ground part trained satellite after satellite) or "sl" (split learning: satellites take turns)."""
    d = make_data(tied)
    net, order_rng = init_net(5), rng(99)
    pts = [(0, accuracy(net, d["test"]))]
    allpts = [pts[0]]
    for r in range(1, R + 1):
        order = turn_order(order_rng)
        if method in ("fl", "sfl1"):
            loc = []
            for k in order:
                x = {"A": net["A"].clone(), "B": net["B"].clone()}
                for _ in range(E):
                    x = split_step(x, d["clients"][k])
                loc.append(x)
            net = {"A": sum(x["A"] for x in loc) / len(loc), "B": sum(x["B"] for x in loc) / len(loc)}
        elif method == "sl":
            for i, k in enumerate(order):
                for _ in range(E):
                    net = split_step(net, d["clients"][k])
                allpts.append((r - 1 + (i + 1) / K, accuracy(net, d["test"])))
        else:
            B, As = net["B"].clone(), []
            for k in order:
                A = net["A"].clone()
                X, y = d["clients"][k]
                for _ in range(E):
                    H = client_forward(A, X)
                    B, gH = server_step(B, H, y)
                    A = client_backward(A, X, gH)
                As.append(A)
            net = {"A": sum(As) / len(As), "B": B}
        pts.append((r, accuracy(net, d["test"])))
        if method != "sl":
            allpts.append(pts[-1])
    last = [a for _, a in pts[-5:]]
    low = min(a for t, a in allpts if t &gt; R - 5)
    return {"pts": pts, "all": allpts, "net": net, "final": pts[R][1], "late": sum(last) / len(last), "low": low, "classes": class_accuracy(net, d["test"])}


# --- what a cut costs on VGG-16 for 64 x 64 EuroSAT images ---
VGG = [64, 64, "M", 128, 128, "M", 256, 256, 256, "M", 512, 512, 512, "M", 512, 512, 512, "M"]

def vgg16_eurosat():
    """VGG-16's 13 convolution layers (3 x 3, padding 1) and five max-pools, with the classifier resized for
    64 x 64 inputs and 10 classes: 2048 -&gt; 4096 -&gt; 4096 -&gt; 10."""
    layers, ch = [], 3
    for v in VGG:
        if v == "M":
            layers.append(nn.MaxPool2d(2, 2))
        else:
            layers += [nn.Conv2d(ch, v, 3, padding=1), nn.ReLU()]
            ch = v
    layers += [nn.Flatten(), nn.Linear(2048, 4096), nn.ReLU(), nn.Linear(4096, 4096), nn.ReLU(), nn.Linear(4096, 10)]
    return nn.Sequential(*layers)

def vgg_cuts():
    """Measure the model: at each cut, the values per image, the parameters before it and the forward FLOPs before it
    (2 per multiply-add, convolutions and linear layers). Cut 0 is the raw image, 8 the whole network."""
    model = vgg16_eurosat()
    x = torch.zeros(1, 3, 64, 64)
    params, flops, cuts, block, fc = 0, 0, [{"name": "raw images", "out": 64 * 64 * 3, "params": 0, "flops": 0}], 0, 0
    for layer in model:
        y = layer(x)
        if isinstance(layer, nn.Conv2d):
            params += sum(p.numel() for p in layer.parameters())
            flops += 2 * layer.in_channels * layer.out_channels * 9 * y.shape[2] * y.shape[3]
        if isinstance(layer, nn.Linear):
            params += sum(p.numel() for p in layer.parameters())
            flops += 2 * layer.in_features * layer.out_features
            fc += 1
            cuts.append({"name": "after FC%d" % fc if fc &lt; 3 else "whole network", "out": y.numel(), "params": params, "flops": flops})
        if isinstance(layer, nn.MaxPool2d):
            block += 1
            cuts.append({"name": "after block %d" % block, "out": y.numel(), "params": params, "flops": flops})
        x = y
    return cuts

def cut_cost(c, n, U=15, R=111, cuts=None):
    """Bytes and link minutes for one epoch of one satellite with n images, cut at index c (Mbps links).
    c = 8: FedAvg, the whole model up and back. c = 0: the raw images down once (8 bits per value).
    Otherwise (SplitFed's cost table): smashed data down and its gradient up for every image at 32 bits,
    and the satellite's part of the model both ways once per epoch."""
    cuts = cuts or vgg_cuts()
    cut, full = cuts[c], cuts[8]
    W = full["params"] * 4
    if c == 8:
        to_sat, to_ground = W, W
    elif c == 0:
        to_sat, to_ground = 0, n * cut["out"]
    else:
        act, part = n * cut["out"] * 4, cut["params"] * 4
        to_ground, to_sat = act + part, act + part
    return {"cut": cut["name"], "sat_share": cut["flops"] / full["flops"], "sat_params_MB": cut["params"] * 4 / 1e6,
            "total_MB": (to_ground + to_sat) / 1e6, "link_minutes": (to_ground * 8 / (R * 1e6) + to_sat * 8 / (U * 1e6)) / 60,
            "break_even_images": (full["params"] - cut["params"]) / cut["out"] if 0 &lt; c &lt; 8 else None}


# --- Advanced: an example of your own cut rule for the studio ---
def deepest_affordable(sat, cuts):
    """The deepest cut this satellite's computer can afford (budget = share of the whole network's computation)."""
    total, best = cuts[8]["flops"], 1
    for c in range(1, 9):
        if cuts[c]["flops"] / total &lt;= sat["budget"] + 1e-9:
            best = c
    return best


if __name__ == "__main__":
    cuts = vgg_cuts()
    print("VGG-16 for EuroSAT: %d parameters (%.1f MB at 32 bits), %.2f GFLOPs forward per image" % (cuts[8]["params"], cuts[8]["params"] * 4 / 1e6, cuts[8]["flops"] / 1e9))
    for c in range(9):
        k = cut_cost(c, 2250, cuts=cuts)
        print("  %-14s satellite %5.1f%% | %7.1f MB per epoch | %5.2f min of link | break-even %s images" % (k["cut"], k["sat_share"] * 100, k["total_MB"], k["link_minutes"],
              "-" if k["break_even_images"] is None else round(k["break_even_images"])))
    for tied in (True, False):
        for m in ("fl", "sfl1", "sfl2", "sl"):
            r = run_split(m, tied)
            print("Section 4, tied=%s, %-4s final %.1f%% | last 5 rounds %.1f%% | lowest %.1f%%" % (tied, m, r["final"] * 100, r["late"] * 100, r["low"] * 100))
    print("Studio example, budgets 1 / 0.65 / 0.35:", [deepest_affordable({"budget": b}, cuts) for b in (1, 0.65, 0.35)])
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 and 2 and “Why satellites might want this”, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> cut layer, smashed data, split learning, SplitFed V1 and V2 and U-shaped split learning, and <b>recall</b> the steps of one split training step.</li>
<li><span class="bl">Understand</span><b>Explain</b> what moves the computation off the satellite and what then has to cross the link, and <b>contrast</b> split learning with federated learning.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the cost calculator and the training demo in sections 3 and 4. Each guided experiment asks for a prediction first.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> the smashed data per epoch and the number of images at which a cut sends as much as FedAvg, and <b>predict</b> what the method, the data and the cut change before you <b>use</b> the demos to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> the cost of a cut into computing on board, smashed data and model, and a loss of accuracy into the order in which satellites train.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read what else helps and the limits of this demo, then design a training plan for satellites with weak computers. The studio judges every design against FedAvg.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> a method and a cut for a constellation, and <b>write</b> your own rule that picks each satellite’s cut from its computing budget.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> designs on accuracy, computing on board and link traffic, then <b>justify</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 Cutting the network in two</h2>
<p class="cap" style="margin:0 0 8px">In <b>split learning</b>, introduced by Gupta and Raskar and by Vepakomma et al. in 2018, the network is divided at a <b>cut layer</b>. In the words of Kairouz et al.’s survey, each client computes the forward pass up to the cut layer, and the outputs there, the <b>smashed data</b>, are sent to the server, which completes the computation; the gradients at the cut layer, and only these, are sent back. The raw data never leaves the client. Here the client is a satellite and the server is on the ground.</p>
<div class="steps" id="splitsteps" role="group" aria-label="Steps"><button type="button" class="st on">1 Forward</button><button type="button" class="st">2 Smashed data down</button><button type="button" class="st">3 Ground finishes</button><button type="button" class="st">4 Gradient up</button><button type="button" class="st">5 Backward</button></div>
<div class="lc-say"><span class="lk">What you’re seeing</span><p class="say" id="splitsay" role="status"></p></div>
<svg id="splitfig" style="max-width:720px" viewBox="0 0 560 230" role="img" aria-label="A network split between a satellite and the ground, with smashed data going down and gradients coming up"></svg>
<div class="ctl"><button type="button" id="splitPrev">Back</button><button type="button" class="p" id="splitNext">Next</button></div>
<div class="lc" id="lcbox-m8split">
<p><span class="lk">Try</span>Press <b>Next</b> through the five steps of one training step with a cut.</p>
<p><span class="lk">Takeaway</span>In a training step the satellite sends neither its images nor its weights: only the activations at the cut go down, and their gradients come back up. The price is that every training step needs the link.</p>
</div>
<p class="cap">Two consequences follow at once. The satellite stores and trains only its layers, which can be a small share of the work. But every training step needs an exchange with the ground, so the satellite trains only while the link is up, and the amount sent grows with the number of images. In the simplest form the labels go to the ground too; in <b>U-shaped</b> split learning the last layers and the labels also stay on the client. Smashed data is not the raw image, but it can still reveal information about it, and how much is an open question (Kairouz et al., 2021).</p>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Three ways to train with a cut</h2>
<p class="cap" style="margin:0 0 8px">With many satellites, the satellites’ parts and the ground’s part have to be combined somehow. Thapa et al. (SplitFed, 2022) compare these:</p>
<div class="loop l3">
<div><b>Split learning (taking turns)</b>One satellite at a time trains with the ground; when it is done, it hands its part of the network to the next satellite. Only one client works with the server at any moment, so a round takes about as long as all the satellites’ turns put together.</div>
<div><b>SplitFed V1</b>All satellites train at once. The ground keeps a separate copy of its part for each satellite; at the end of the round a fed server averages the satellites’ parts and the ground averages its copies, as FedAvg would. When each step uses all of a satellite’s images, as here, it computes exactly what FedAvg computes.</div>
<div><b>SplitFed V2</b>The satellites train their parts at once and those are averaged, but the ground trains a single copy of its part, satellite after satellite, updating it after each one. It sits between the two others.</div>
</div>
<p class="cap">SplitFed’s cost table puts numbers on the trade: per round, federated learning sends the whole model twice (down and back up); split learning sends, for every image, the smashed data down and its gradient up, plus the satellite’s part of the model twice. Section 3 works this out for a real network.</p>
</section>

<section class="box sec" id="s2b" data-lv="1">
<h2>Why satellites might want this</h2>
<div class="loop l2">
<div><b>Some satellites cannot hold the whole model</b>FedSN (Lin et al., 2023) points out that satellites differ in computing and memory, which can change while they run other tasks, and that under FedAvg a satellite that cannot train the full model simply drops out. Its VGG-16 is about 528 MB, and sending it over a measured Starlink uplink of about 12 Mbps took about 5.9 minutes.</div>
<div><b>The ground has power to spare</b>The OSGS paper notes that satellites’ computing is limited compared with a ground station’s, which allows only lightweight networks on board. A cut lets the ground do the heavy layers while the images stay in orbit.</div>
</div>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 and 2. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Put one split training step in order</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Federated learning, split learning, or both?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “If split learning moves most of the work to the ground, why not always use it on satellites?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> Split learning does take computing and memory off the satellite, and the images stay on board. But every training step needs an exchange with the ground: the smashed data goes down and its gradient comes back up. So the satellite can train only while it is in contact, and the traffic grows with the number of images; early cuts can even send more than the images themselves. When satellites take turns, the shared model also forgets what earlier satellites taught it if their data differs. Whether it pays depends on the cut, the data and the links.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said it saves computing and memory on board.</label>
<label><input type="checkbox"> I said it needs the link at every step, and traffic grows with the number of images.</label>
<label><input type="checkbox"> I mentioned forgetting when satellites take turns on different data.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec nw" id="s3" data-lv="2">
<h2>3 What a cut costs</h2>
<p class="cap" style="margin:0 0 8px">The network is VGG-16 (Simonyan and Zisserman, 2015): 13 convolution layers of 3 × 3 filters in five blocks, each block ending in a 2 × 2 max-pool. The images are EuroSAT’s 64 × 64 RGB images of Sentinel-2 scenes in 10 land-cover classes (27,000 images in all; Helber et al., 2019), so the classifier is resized to 2048 → 4096 → 4096 → 10. That gives about 39.9 million parameters, 160 MB at 32 bits, and about 2.6 billion operations for one image’s forward pass. The defaults split EuroSAT over 12 satellites (2,250 images each) and use Module 2’s links: 15 Mbps up to the satellite, 111 Mbps down.</p>
<svg id="netfig" style="max-width:760px" viewBox="0 0 560 120" role="img" aria-label="The parts of VGG-16 and where the cut is"></svg>
<p style="font-size:14px;margin:4px 0 8px"><b id="cutname"></b></p>
<div class="stats five" id="calcst"></div>
<div class="two" style="margin-top:10px">
<div>
<div class="sl v"><label for="cut8">Cut</label><input id="cut8" type="range" min="1" max="8" step="1" value="3"><output></output></div>
<div class="sl v"><label for="n8">Images per satellite</label><input id="n8" type="range" min="250" max="10000" step="250" value="2250"><output></output></div>
<div class="sl v"><label for="u8">Uplink (to the satellite)</label><input id="u8" type="range" min="1" max="200" step="1" value="15"><output></output></div>
<div class="sl v"><label for="r8">Downlink (to the ground)</label><input id="r8" type="range" min="11" max="2001" step="10" value="111"><output></output></div>
<p class="cap" style="margin:6px 0 2px"><b>One epoch for one satellite</b></p>
<svg id="calcb" viewBox="0 0 360 110" role="img" aria-label="Data over the link per epoch for FedAvg, the chosen cut, and the raw images"></svg>
</div>
<div>
<svg id="calcl" viewBox="0 0 360 200" role="img" aria-label="Data per epoch against images per satellite"></svg><div class="lg" id="calcll"></div>
<div class="lc" id="lcbox-m8cost">
<p><span class="lk">Try</span>Move the <b>Cut</b> from block 1 all the way to the right (no cut, which is FedAvg), then drag <b>Images per satellite</b> above and below the break-even point.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="calcv"></span></p>
<p><span class="lk">Takeaway</span>A cut trades computation for traffic. An early cut leaves little work on the satellite but sends large smashed data for every image, while FedAvg’s traffic depends only on the size of the model. So split learning saves traffic only for satellites with few images.</p>
</div>

</div>
</div>
<p class="cap"><b>How it is counted.</b> Operations are forward-pass multiply-adds counted twice, for the convolution and fully connected layers; the backward pass costs roughly in proportion, so the shares hold for training. Smashed data and gradients are 32-bit numbers; the satellite’s part of the model also goes down and back up once per epoch, as in SplitFed’s table. FedAvg sends the whole model down and up once per epoch. “Images, once” is the raw 8-bit images sent down a single time. These are the same sizes a PyTorch model with these layers reports (developer view).</p>
<p class="cap"><b>A fair comparison.</b> For this small labeled set, sending the images down once is cheap. Federated and split learning pay off when the raw data is far larger, as Module 2 showed for the terabytes a satellite collects, or when it has to stay on board.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The VGG-16 model, measured layer by layer, and the cost of one epoch at a cut.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def vgg16_eurosat():
    """VGG-16's 13 convolution layers (3 x 3, padding 1) and five max-pools, with the classifier resized for
    64 x 64 inputs and 10 classes: 2048 -&gt; 4096 -&gt; 4096 -&gt; 10."""
    layers, ch = [], 3
    for v in VGG:
        if v == "M":
            layers.append(nn.MaxPool2d(2, 2))
        else:
            layers += [nn.Conv2d(ch, v, 3, padding=1), nn.ReLU()]
            ch = v
    layers += [nn.Flatten(), nn.Linear(2048, 4096), nn.ReLU(), nn.Linear(4096, 4096), nn.ReLU(), nn.Linear(4096, 10)]
    return nn.Sequential(*layers)

def vgg_cuts():
    """Measure the model: at each cut, the values per image, the parameters before it and the forward FLOPs before it
    (2 per multiply-add, convolutions and linear layers). Cut 0 is the raw image, 8 the whole network."""
    model = vgg16_eurosat()
    x = torch.zeros(1, 3, 64, 64)
    params, flops, cuts, block, fc = 0, 0, [{"name": "raw images", "out": 64 * 64 * 3, "params": 0, "flops": 0}], 0, 0
    for layer in model:
        y = layer(x)
        if isinstance(layer, nn.Conv2d):
            params += sum(p.numel() for p in layer.parameters())
            flops += 2 * layer.in_channels * layer.out_channels * 9 * y.shape[2] * y.shape[3]
        if isinstance(layer, nn.Linear):
            params += sum(p.numel() for p in layer.parameters())
            flops += 2 * layer.in_features * layer.out_features
            fc += 1
            cuts.append({"name": "after FC%d" % fc if fc &lt; 3 else "whole network", "out": y.numel(), "params": params, "flops": flops})
        if isinstance(layer, nn.MaxPool2d):
            block += 1
            cuts.append({"name": "after block %d" % block, "out": y.numel(), "params": params, "flops": flops})
        x = y
    return cuts

def cut_cost(c, n, U=15, R=111, cuts=None):
    """Bytes and link minutes for one epoch of one satellite with n images, cut at index c (Mbps links).
    c = 8: FedAvg, the whole model up and back. c = 0: the raw images down once (8 bits per value).
    Otherwise (SplitFed's cost table): smashed data down and its gradient up for every image at 32 bits,
    and the satellite's part of the model both ways once per epoch."""
    cuts = cuts or vgg_cuts()
    cut, full = cuts[c], cuts[8]
    W = full["params"] * 4
    if c == 8:
        to_sat, to_ground = W, W
    elif c == 0:
        to_sat, to_ground = 0, n * cut["out"]
    else:
        act, part = n * cut["out"] * 4, cut["params"] * 4
        to_ground, to_sat = act + part, act + part
    return {"cut": cut["name"], "sat_share": cut["flops"] / full["flops"], "sat_params_MB": cut["params"] * 4 / 1e6,
            "total_MB": (to_ground + to_sat) / 1e6, "link_minutes": (to_ground * 8 / (R * 1e6) + to_sat * 8 / (U * 1e6)) / 60,
            "break_even_images": (full["params"] - cut["params"]) / cut["out"] if 0 &lt; c &lt; 8 else None}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-cost-state"></pre></details></div>
</section>

<section class="box sec nw" id="s4" data-lv="2">
<h2>4 Train with a cut</h2>
<p class="cap" style="margin:0 0 8px">Now the learning. A real VGG-16 is too slow for a browser, so this uses a two-layer version of Module 3’s classifier: the satellite holds the first layer (8 tanh units, 24 weights), the ground holds the second (36 weights), and the cut is between them. Twelve satellites hold 50 images each; every round, each trains E = 20 full-batch steps with η = 0.5. With the switch on each satellite holds one class, as in Modules 4 to 6. Split learning is measured after every satellite’s turn, the others after every round.</p>
<div class="two">
<div><svg id="cv8" viewBox="0 0 360 200" role="img" aria-label="Test accuracy over rounds for FedAvg, SplitFed V2 and split learning"></svg><div class="lg" id="cv8l"></div>
<div class="inl"><label><input type="checkbox" id="tied8" checked> Each satellite holds one class (off: a random mix)</label></div></div>
<div><p class="cap" style="margin:0 0 2px"><b>Accuracy on each class</b> after the last round</p><svg id="cb8" viewBox="0 0 360 190" role="img" aria-label="Accuracy on each class for the three methods"></svg></div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="tb8"></table></div>
<div class="lc" id="lcbox-m8run">
<p><span class="lk">Try</span>Compare the curves and the class bars, then turn off <b>Each satellite holds one class</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v8"></span></p>
<p><span class="lk">Takeaway</span>Methods that average copies trained in parallel (FedAvg and SplitFed V1) behave alike. Methods where satellites take turns on one shared model (split learning), or share one ground part (SplitFed V2), are pulled toward whichever satellite trained last, which hurts when each satellite holds different data.</p>
</div>

<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: a tiny network on a simplified problem, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">One split training step, and the three ways of training with the cut.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def client_forward(A, X):
    """Satellite: the smashed data h = tanh(A · (x, y, 1)), one row per image."""
    return torch.tanh(X @ A.T)

def server_step(B, H, y, lr=LR):
    """Ground: finish the forward pass, take the loss, update B, and return the gradient at the cut."""
    H = H.detach().requires_grad_(True)
    B = B.clone().requires_grad_(True)
    logits = torch.cat([H, torch.ones(len(H), 1)], dim=1) @ B.T
    gB, gH = torch.autograd.grad(F.cross_entropy(logits, y), (B, H))
    return (B - lr * gB).detach(), gH

def client_backward(A, X, gH, lr=LR):
    """Satellite: back-propagate the gradient at the cut through its own layer, and update A."""
    A = A.clone().requires_grad_(True)
    gA, = torch.autograd.grad(client_forward(A, X), A, grad_outputs=gH)
    return (A - lr * gA).detach()

def split_step(net, data, lr=LR):
    """One step on one satellite's images: forward to the cut, smashed data down, gradient up, backward."""
    X, y = data
    H = client_forward(net["A"], X)
    B, gH = server_step(net["B"], H, y, lr)
    return {"A": client_backward(net["A"], X, gH, lr), "B": B}

def run_split(method="fl", tied=True, R=20, E=20):
    """method: "fl" (FedAvg) and "sfl1" (SplitFed V1, the same computation split at the cut), "sfl2" (SplitFed V2:
    the ground part trained satellite after satellite) or "sl" (split learning: satellites take turns)."""
    d = make_data(tied)
    net, order_rng = init_net(5), rng(99)
    pts = [(0, accuracy(net, d["test"]))]
    allpts = [pts[0]]
    for r in range(1, R + 1):
        order = turn_order(order_rng)
        if method in ("fl", "sfl1"):
            loc = []
            for k in order:
                x = {"A": net["A"].clone(), "B": net["B"].clone()}
                for _ in range(E):
                    x = split_step(x, d["clients"][k])
                loc.append(x)
            net = {"A": sum(x["A"] for x in loc) / len(loc), "B": sum(x["B"] for x in loc) / len(loc)}
        elif method == "sl":
            for i, k in enumerate(order):
                for _ in range(E):
                    net = split_step(net, d["clients"][k])
                allpts.append((r - 1 + (i + 1) / K, accuracy(net, d["test"])))
        else:
            B, As = net["B"].clone(), []
            for k in order:
                A = net["A"].clone()
                X, y = d["clients"][k]
                for _ in range(E):
                    H = client_forward(A, X)
                    B, gH = server_step(B, H, y)
                    A = client_backward(A, X, gH)
                As.append(A)
            net = {"A": sum(As) / len(As), "B": B}
        pts.append((r, accuracy(net, d["test"])))
        if method != "sl":
            allpts.append(pts[-1])
    last = [a for _, a in pts[-5:]]
    low = min(a for t, a in allpts if t &gt; R - 5)
    return {"pts": pts, "all": allpts, "net": net, "final": pts[R][1], "late": sum(last) / len(last), "low": low, "classes": class_accuracy(net, d["test"])}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-run-state"></pre></details></div>
</section>

<section class="box sec" id="s5" data-lv="2">
<h2>5 What the results show</h2>
<div class="loop l2">
<div><b>Early cuts send more than the images</b>After block 1 each 64 × 64 image becomes 64 feature maps of 32 × 32, about 262 KB at 32 bits, twenty times the 12 KB raw image. For 2,250 images that is about 1.2 GB per epoch, against 319 MB for FedAvg, and the satellite still does 12% of the work.</div>
<div><b>Deeper cuts send less, but compute more on board</b>After block 3 the satellite does 60% of the work and sends 309 MB; after block 5, 98% and 155 MB. Each cut has a break-even number of images: above it, split learning sends more than FedAvg (about 2,300 images for block 3, about 600 for block 1).</div>
<div><b>Taking turns forgets</b>With each satellite holding one class, split learning averaged about 70% over the last 5 rounds and dropped to about 55% within a round, against 86% for FedAvg. Gao et al. (2020) found split learning “very sensitive to non-IID data” and saw it forget part of what it had learned.</div>
<div><b>Averaging protects</b>SplitFed V1 computes FedAvg’s result with the same cut, so it keeps 86%. SplitFed V2 averaged about 80%, dipping to about 77%, because its ground part is still trained in turns. With mixed data all three end within about 3 points.</div>
</div>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Two experiments train the small network (20 rounds, E = 20); one uses the VGG-16 cost model with 2,250 images per satellite and Module 2’s links.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">VGG-16 on 64 × 64 images, cut after block 3 (256 channels of 8 × 8, 32-bit values). How many megabytes of smashed data and gradients cross the link per epoch for 1,000 images? Ignore the model part.</label><input id="q1" type="number" step="any" inputmode="decimal"> MB <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">FedAvg sends the 160 MB model down and back up each epoch (320 MB). Ignoring the satellite’s part of the model, above how many images does a cut after block 3 send more than FedAvg?</label><input id="q2" type="number" step="any" inputmode="decimal"> images <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="methods">Each satellite holds one class: FedAvg, SplitFed V2, split learning</option><option value="mix">Mixed data: the same three methods</option><option value="cuts">VGG-16: cut after block 1, 3 or 5</option></select></div>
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
<div class="dv"><b>Developer view</b> <span class="cap">The experiment runner for the small network (the cost experiment calls cutCost directly).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_split(method="fl", tied=True, R=20, E=20):
    """method: "fl" (FedAvg) and "sfl1" (SplitFed V1, the same computation split at the cut), "sfl2" (SplitFed V2:
    the ground part trained satellite after satellite) or "sl" (split learning: satellites take turns)."""
    d = make_data(tied)
    net, order_rng = init_net(5), rng(99)
    pts = [(0, accuracy(net, d["test"]))]
    allpts = [pts[0]]
    for r in range(1, R + 1):
        order = turn_order(order_rng)
        if method in ("fl", "sfl1"):
            loc = []
            for k in order:
                x = {"A": net["A"].clone(), "B": net["B"].clone()}
                for _ in range(E):
                    x = split_step(x, d["clients"][k])
                loc.append(x)
            net = {"A": sum(x["A"] for x in loc) / len(loc), "B": sum(x["B"] for x in loc) / len(loc)}
        elif method == "sl":
            for i, k in enumerate(order):
                for _ in range(E):
                    net = split_step(net, d["clients"][k])
                allpts.append((r - 1 + (i + 1) / K, accuracy(net, d["test"])))
        else:
            B, As = net["B"].clone(), []
            for k in order:
                A = net["A"].clone()
                X, y = d["clients"][k]
                for _ in range(E):
                    H = client_forward(A, X)
                    B, gH = server_step(B, H, y)
                    A = client_backward(A, X, gH)
                As.append(A)
            net = {"A": sum(As) / len(As), "B": B}
        pts.append((r, accuracy(net, d["test"])))
        if method != "sl":
            allpts.append(pts[-1])
    last = [a for _, a in pts[-5:]]
    low = min(a for t, a in allpts if t &gt; R - 5)
    return {"pts": pts, "all": allpts, "net": net, "final": pts[R][1], "late": sum(last) / len(last), "low": low, "classes": class_accuracy(net, d["test"])}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s6" data-lv="3">
<h2>6 What else helps</h2>
<div class="loop l2">
<div><b>Train while out of contact</b>SFL-LEO (Wu et al., 2025) gives each satellite a small auxiliary layer that computes a local loss, so it can keep training between passes and send its smashed data and part of the model when it is next in view; the ground aggregates asynchronously, with staleness-based weights (Module 5). In their CIFAR-10 tests split learning fell below 30% with non-IID data, while SFL-LEO degraded less.</div>
<div><b>Give weaker satellites less of the network</b>SFL-LEO keeps one cut layer for every satellite but lets weaker satellites run fewer layers before it, and aligns the layers before aggregating. The studio goes a step further: you can write a rule that picks each satellite’s cut from its computing budget.</div>
<div><b>Train part of the model, not part of the network</b>FedSN cuts the model channel-wise into sub-structures sized to each satellite’s budget, so every satellite trains a piece of every layer. On EuroSAT with VGG-16 it came within about 0.8 points of the ideal accuracy and cut computing and communication by about 38%.</div>
<div><b>Send less at the cut</b>Pruning the channels at the cut is one way to shrink the smashed data (Kairouz et al., 2021), and the compression ideas of Module 2 apply to it as well.</div>
<div><b>Leak less at the cut</b>NoPeek split learning trains the client layers so the smashed data is less correlated with the raw input, which also lets the cut be placed earlier (Kairouz et al., 2021). U-shaped split learning keeps the labels on the client.</div>
<div><b>Split inference, too</b>The same idea works for using a model, not only training it. OSGS decides whether a satellite should process its images with a lightweight model on board or send them, compressed, to a ground station with more computing.</div>
</div>
</section>

<section class="box sec" id="s7" data-lv="3">
<h2>7 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>The costs come from VGG-16 on EuroSAT and the learning from a 60-weight small network. The small network shows how the methods behave, not how accurate VGG-16 would be.</li>
<li>Costs are for one epoch with every image sent at 32 bits, without compression, protocol overhead or lost packets, and the backward pass is assumed to scale like the forward pass.</li>
<li>Contact windows are not simulated: split learning needs the link during training, so in practice it would be limited to passes (Module 4) or need SFL-LEO’s offline technique.</li>
<li>Each training step uses all of a satellite’s images; with mini-batches, SplitFed V1 and FedAvg would still match, but split learning’s forgetting would happen within an epoch too.</li>
<li>Smashed data can leak information about the images; this demo does not measure privacy.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: plan training for satellites with weak computers</h2>
<p class="cap" style="margin:0 0 4px">Choose the satellites’ computers, the method and the cut, then run it. Accuracy comes from the small network (20 rounds); computing and traffic come from VGG-16 on EuroSAT. Every design is judged against FedAvg with all computers able to run the whole network, 2,250 images each and Module 2’s links.</p>
<div class="two">
<div>
<div class="inl"><label for="stB">Satellites’ computers</label><select id="stB"><option value="full">all can run the whole network</option><option value="mixed">mixed: 4 full, 4 at 65%, 4 at 35%</option><option value="weak">all at 35% of the network</option></select></div>
<div class="sl w"><label for="stC">Cut</label><input id="stC" type="range" min="1" max="8" value="8"><output id="stCo">none</output></div>
<div class="sl w"><label for="stN">Images per satellite</label><input id="stN" type="range" min="250" max="10000" step="250" value="2250"><output id="stNo">2,250</output></div>
<div class="inl"><label><input type="checkbox" id="stTied" checked> Each satellite holds one class</label></div>
</div>
<div>
<div class="inl"><label for="stRule">Method</label><select id="stRule"><option value="fl">FedAvg (whole network on board)</option><option value="sfl1">SplitFed V1</option><option value="sfl2">SplitFed V2</option><option value="sl">Split learning (taking turns)</option><option value="custom">SplitFed V1 with your own cut for each satellite (below)</option></select></div>
<div class="sl w"><label for="stU">Uplink</label><input id="stU" type="range" min="1" max="200" value="15"><output id="stUo">15 Mbps</output></div>
<div class="sl w"><label for="stR">Downlink</label><input id="stR" type="range" min="11" max="2001" step="10" value="111"><output id="stRo">111 Mbps</output></div>
<p class="cap" style="margin:4px 0 0">A satellite’s budget is the share of the whole network’s computation its computer can run. The cut applies to the split methods; FedAvg always puts the whole network on board.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: SplitFed, cut 2"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="weak">All computers at 35%, one class per satellite: every satellite within budget, accuracy never below 80% in the last 5 rounds, the least traffic</option><option value="mixed">Mixed computers, one class per satellite: every satellite within budget, accuracy never below 80%, the least traffic</option><option value="link">Full computers, Module 2’s links or slower: accuracy never below 80%, the shortest link time for the busiest satellite</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: accuracy over the <b>last 5 rounds</b> and the <b>lowest</b> it fell (small network), the largest share of the network on <b>one satellite</b>, how many satellites are <b>over budget</b>, the data over the link per epoch for <b>all 12</b> satellites, and the <b>longest link time</b> any one satellite needs per epoch (VGG-16).</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: the accuracy comes from a small network; the costs are arithmetic on VGG-16 without compression or overhead.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your design have that effect, and would it still hold with contact windows, compression, or mini-batches (section 7)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for choosing each satellite’s cut</h2>
<p class="cap" style="margin:0">This is the body of the function called once for each satellite. It sees the satellite’s computing budget, its number of images, the links and the sizes at every possible cut, and returns where to cut: 1 to 5 after a convolution block, 6 or 7 after a fully connected layer, 8 for the whole network on board. Edit it, choose “your own cut” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="same">Start from one cut for all</button><button type="button" data-ex="budget">Example: the deepest affordable cut</button><button type="button" data-ex="traffic">Example: the least traffic within budget</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (sat) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio judges a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch the same idea is a function of the satellite (an example, <code>deepest_affordable</code>, is below).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def cut_cost(c, n, U=15, R=111, cuts=None):
    """Bytes and link minutes for one epoch of one satellite with n images, cut at index c (Mbps links).
    c = 8: FedAvg, the whole model up and back. c = 0: the raw images down once (8 bits per value).
    Otherwise (SplitFed's cost table): smashed data down and its gradient up for every image at 32 bits,
    and the satellite's part of the model both ways once per epoch."""
    cuts = cuts or vgg_cuts()
    cut, full = cuts[c], cuts[8]
    W = full["params"] * 4
    if c == 8:
        to_sat, to_ground = W, W
    elif c == 0:
        to_sat, to_ground = 0, n * cut["out"]
    else:
        act, part = n * cut["out"] * 4, cut["params"] * 4
        to_ground, to_sat = act + part, act + part
    return {"cut": cut["name"], "sat_share": cut["flops"] / full["flops"], "sat_params_MB": cut["params"] * 4 / 1e6,
            "total_MB": (to_ground + to_sat) / 1e6, "link_minutes": (to_ground * 8 / (R * 1e6) + to_sat * 8 / (U * 1e6)) / 60,
            "break_even_images": (full["params"] - cut["params"]) / cut["out"] if 0 &lt; c &lt; 8 else None}

def deepest_affordable(sat, cuts):
    """The deepest cut this satellite's computer can afford (budget = share of the whole network's computation)."""
    total, best = cuts[8]["flops"], 1
    for c in range(1, 9):
        if cuts[c]["flops"] / total &lt;= sat["budget"] + 1e-9:
            best = c
    return best</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>Split learning cuts the network: the satellite runs the first layers and sends the smashed data; the ground runs the rest and sends back only the gradient at the cut.</li>
<li>It takes computing and memory off the satellite while the images stay on board, but it needs the link at every training step.</li>
<li>Traffic grows with the number of images. Early cuts produce large feature maps and can send more than the images themselves; deeper cuts send less but leave more work on board.</li>
<li>When satellites take turns on different data, the shared model forgets; averaging (SplitFed V1, like FedAvg) avoids that.</li>
<li>Satellite designs such as SFL-LEO and FedSN adapt the idea: offline training with a local loss, fewer layers on weaker satellites, or sub-models sized to each computer.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Remember</span>In split learning, what is sent from the ground back to the satellite?</div>
<button type="button" data-m="Not quite. That is federated learning.">The whole model</button>
<button type="button" data-m="Right. The satellite finishes back-propagation from it (Kairouz et al., 2021).">Only the gradient at the cut layer</button>
<button type="button" data-m="Not quite. In vanilla split learning labels go to the ground, not back.">The labels</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Understand</span>Why can’t a satellite doing split learning train while out of contact?</div>
<button type="button" data-m="Right. Unless it adds something like SFL-LEO’s local loss.">Every step needs the ground to finish the forward pass and send the gradient back</button>
<button type="button" data-m="Not quite. The images are on board all the time.">It has no images when out of contact</button>
<button type="button" data-m="Not quite. Its part is smaller than the whole model.">The model is too big</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Understand</span>Why does SplitFed V1 reach the same accuracy as FedAvg in this demo?</div>
<button type="button" data-m="Right. With full-batch steps the two compute the same result.">It averages the same updates of the same network; the cut only moves where layers are computed</button>
<button type="button" data-m="Not quite. It is the same network, split in two.">It uses a smaller model</button>
<button type="button" data-m="Not quite. Both train for the same 20 rounds.">It trains for more rounds</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Apply</span>A cut sends 32 KB of smashed data per image (and as much gradient back). How much crosses the link per epoch for 2,000 images, ignoring the model part?</div>
<button type="button" data-m="Not quite. That counts only one direction.">About 64 MB</button>
<button type="button" data-m="Right. 2 × 2,000 × 32 KB = 128 MB.">About 128 MB</button>
<button type="button" data-m="Not quite. Multiply by the 2,000 images and by 2 directions.">About 32 MB</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Apply</span>VGG-16 here has 39.9 million parameters. How big is the model FedAvg sends, at 32 bits?</div>
<button type="button" data-m="Not quite. Each parameter takes 4 bytes at 32 bits.">About 40 MB</button>
<button type="button" data-m="Right. 39.9 million × 4 bytes ≈ 160 MB, sent down and back up each epoch.">About 160 MB</button>
<button type="button" data-m="Not quite. That is FedSN’s figure for the original VGG-16 with its large ImageNet classifier.">About 528 MB</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>Why does cutting after block 1 send more data than the raw images?</div>
<button type="button" data-m="Right. About 262 KB per image against 12 KB.">Block 1 turns 3 color channels into 64 feature maps, at 32 bits instead of 8</button>
<button type="button" data-m="Not quite. It is only about 0.2 MB.">The satellite part of the model is large</button>
<button type="button" data-m="Not quite. They are the same size.">Gradients are larger than activations</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>With one class per satellite, split learning’s accuracy rose and fell within each round. Why?</div>
<button type="button" data-m="Right. That is forgetting; averaging prevents it.">Each turn trains the single shared model on one class, pulling it away from the others</button>
<button type="button" data-m="Not quite. The cut is fixed.">The cut changes every round</button>
<button type="button" data-m="Not quite. Every satellite takes its turn.">The ground drops some satellites</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Remember</span>Which satellite design trains a channel-wise piece of every layer on each satellite, sized to its budget?</div>
<button type="button" data-m="Right. Its sub-structure scheme cut computing and communication by about 38% at similar accuracy.">FedSN</button>
<button type="button" data-m="Not quite. FedSat is the asynchronous method of Module 5.">FedSat</button>
<button type="button" data-m="Not quite. FedLEO is about links and sinks (Module 7).">FedLEO</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Understand</span>What does U-shaped split learning keep on the satellite that the simplest form sends to the ground?</div>
<button type="button" data-m="Right. Then neither raw data nor labels leave the client.">The labels and the last layers</button>
<button type="button" data-m="Not quite. Gradients at the cut still go to the satellite.">The gradients</button>
<button type="button" data-m="Not quite. That is its whole point.">Nothing</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>10.</b> <span class="bl">Evaluate</span>Every satellite can run only about a third of VGG-16, and each holds data of its own kind. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. The satellites cannot run the whole network.">FedAvg</button>
<button type="button" data-m="Not quite. It fits the computers, but with data that differs between satellites it forgets: about 70% here, dipping to 55%.">Split learning with satellites taking turns</button>
<button type="button" data-m="Right. Each satellite runs 30% of the network, averaging keeps the accuracy (86% in the small network), and the link carries about 590 MB per satellite per epoch. Its cost grows with the number of images, and it needs the link while training.">SplitFed V1 with a cut after block 2</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<section class="box sec src" id="sources" style="margin-top:16px">
<h2>Sources for this module</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>P. Kairouz, H. B. McMahan et al., “Advances and Open Problems in Federated Learning,” 2021, section 2.3. <a href="https://arxiv.org/abs/1912.04977">arXiv:1912.04977</a>. Split learning, smashed data, U-shaped split learning, NoPeek and leakage at the cut.</li>
<li>O. Gupta and R. Raskar, “Distributed learning of deep neural network over multiple agents,” <i>Journal of Network and Computer Applications</i>, 116, 2018; P. Vepakomma, O. Gupta, T. Swedish and R. Raskar, “Split learning for health,” 2018, <a href="https://arxiv.org/abs/1812.00564">arXiv:1812.00564</a>. The original split learning papers.</li>
<li>C. Thapa, M. A. P. Chamikara, S. Camtepe and L. Sun, “SplitFed: When Federated Learning Meets Split Learning,” <i>AAAI</i>, 2022. <a href="https://arxiv.org/abs/2004.12088">arXiv:2004.12088</a>. SplitFed V1 and V2 and the communication cost table.</li>
<li>Y. Gao et al., “End-to-End Evaluation of Federated Learning and Split Learning for Internet of Things,” 2020. <a href="https://arxiv.org/abs/2003.13376">arXiv:2003.13376</a>. Split learning under non-IID data.</li>
<li>J. Wu, J. Zhang, Z. Lin, Z. Chen, X. Wang, W. Zhu and Y. Gao, “SFL-LEO: Asynchronous Split-Federated Learning Design for LEO Satellite-Ground Network Framework,” 2025. <a href="https://arxiv.org/abs/2504.13479">arXiv:2504.13479</a>.</li>
<li>Z. Lin, Z. Chen, Z. Fang, X. Chen, X. Wang and Y. Gao, “FedSN: A Federated Learning Framework over Heterogeneous LEO Satellite Networks,” IEEE Transactions on Mobile Computing, vol. 24, no. 3, pp. 1293–1307, 2025. <a href="https://arxiv.org/abs/2311.01483">arXiv:2311.01483</a>.</li>
<li>P. Helber, B. Bischke, A. Dengel and D. Borth, “EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification.” <a href="https://arxiv.org/abs/1709.00029">arXiv:1709.00029</a>.</li>
<li>K. Simonyan and A. Zisserman, “Very Deep Convolutional Networks for Large-Scale Image Recognition,” <i>ICLR</i>, 2015. <a href="https://arxiv.org/abs/1409.1556">arXiv:1409.1556</a>. VGG-16.</li>
<li>K. Zhao et al., “OSGS: A Framework for Online Scheduling of Satellite-Ground Collaborative Inference With Space Edge Computing,” <i>IEEE Transactions on Services Computing</i>, vol. 19, no. 4, 2026.</li>
</ul>
</section>
<p class="key" style="margin-top:16px">This is the last module of the series. The quiz above covers this module; Modules 1 to 7 each have their own.</p>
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

/* ---------- Module 8 simulation: split learning, SplitFed and what a cut costs ---------- */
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
var C = 4, K = 12, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0;
function pt(c, r) { return { x: CEN[c][0] + gauss(r) * SD, y: CEN[c][1] + gauss(r) * SD, c: c }; }
/* With the switch on: satellites 1-6 hold A or B, 7-9 hold C and 10-12 hold D, as in Modules 4 to 6. */
function satClass(k) { return k < 6 ? k % 2 : (k < 9 ? 2 : 3); }
function makeData(tied) {
  /* 50 images per satellite (the same draws as Modules 4 to 6); tied = each satellite holds one class. */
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

/* ---------- The small network: two layers, cut between them ----------
   Satellite side (client): A, HID x 3 weights, h = tanh(A · (x, y, 1)), the "smashed data" sent at the cut.
   Ground side (server): B, 4 x (HID + 1) weights, class scores = B · (h, 1). */
var HID = 8, LR = .5;
function initNet(seed) {
  var r = rng(seed), A = [], B = [], i;
  for (i = 0; i < HID * 3; i++) A.push(gauss(r) * .5);
  for (i = 0; i < C * (HID + 1); i++) B.push(gauss(r) * .5);
  return { A: A, B: B };
}
function clientForward(A, d) {
  /* Satellite: the forward pass up to the cut, one row of HID numbers per image. */
  return d.map(function (q) { var h = []; for (var u = 0; u < HID; u++) h.push(Math.tanh(A[u * 3] * q.x + A[u * 3 + 1] * q.y + A[u * 3 + 2])); return h; });
}
function serverStep(B, Hs, d, lr) {
  /* Ground: finish the forward pass, compute the loss's gradient, update B, and return the gradient at the cut. */
  var gB = new Array(B.length).fill(0), G = [], n = d.length, i, c, u;
  for (i = 0; i < n; i++) {
    var h = Hs[i], z = [], m = -1e9, s = 0;
    for (c = 0; c < C; c++) { var v = B[c * (HID + 1) + HID]; for (u = 0; u < HID; u++) v += B[c * (HID + 1) + u] * h[u]; z.push(v); if (v > m) m = v; }
    for (c = 0; c < C; c++) { z[c] = Math.exp(z[c] - m); s += z[c]; }
    var g = new Array(HID).fill(0);
    for (c = 0; c < C; c++) {
      var r = z[c] / s - (d[i].c === c ? 1 : 0);          // probability minus the one-hot label
      for (u = 0; u < HID; u++) { gB[c * (HID + 1) + u] += r * h[u] / n; g[u] += r * B[c * (HID + 1) + u] / n; }
      gB[c * (HID + 1) + HID] += r / n;
    }
    G.push(g);
  }
  return { B: B.map(function (b, j) { return b - lr * gB[j]; }), G: G };
}
function clientBackward(A, Hs, G, d, lr) {
  /* Satellite: finish the backward pass from the gradient at the cut, and update A. */
  var gA = new Array(A.length).fill(0);
  for (var i = 0; i < d.length; i++) for (var u = 0; u < HID; u++) {
    var dz = G[i][u] * (1 - Hs[i][u] * Hs[i][u]);
    gA[u * 3] += dz * d[i].x; gA[u * 3 + 1] += dz * d[i].y; gA[u * 3 + 2] += dz;
  }
  return A.map(function (a, j) { return a - lr * gA[j]; });
}
function splitStep(net, d, lr) {
  /* One split training step on one satellite's images: forward to the cut, send h, server step, send G back, backward. */
  var Hs = clientForward(net.A, d), s = serverStep(net.B, Hs, d, lr);
  return { A: clientBackward(net.A, Hs, s.G, d, lr), B: s.B };
}
function accNet(net, d) {
  var Hs = clientForward(net.A, d), a = 0;
  for (var i = 0; i < d.length; i++) {
    var b = 0, bv = -Infinity;
    for (var c = 0; c < C; c++) { var v = net.B[c * (HID + 1) + HID]; for (var u = 0; u < HID; u++) v += net.B[c * (HID + 1) + u] * Hs[i][u]; if (v > bv) { bv = v; b = c; } }
    if (b === d[i].c) a++;
  }
  return a / d.length;
}
function classAccNet(net, d) {
  var Hs = clientForward(net.A, d), a = [0, 0, 0, 0], n = [0, 0, 0, 0];
  for (var i = 0; i < d.length; i++) {
    var b = 0, bv = -Infinity;
    for (var c = 0; c < C; c++) { var v = net.B[c * (HID + 1) + HID]; for (var u = 0; u < HID; u++) v += net.B[c * (HID + 1) + u] * Hs[i][u]; if (v > bv) { bv = v; b = c; } }
    n[d[i].c]++; if (b === d[i].c) a[d[i].c]++;
  }
  return a.map(function (v, i) { return v / n[i]; });
}
function mean(list) { var out = new Array(list[0].length).fill(0); list.forEach(function (x) { for (var j = 0; j < out.length; j++) out[j] += x[j] / list.length; }); return out; }
function turnOrder(r) {
  /* The order in which satellites take their turn in round r (a seeded shuffle, the same on every visit). */
  var o = [], k; for (k = 0; k < K; k++) o.push(k);
  for (k = K - 1; k > 0; k--) { var j = Math.floor(r() * (k + 1)), t = o[k]; o[k] = o[j]; o[j] = t; }
  return o;
}
function runSplit(o) {
  /* Train for R rounds. method:
     'fl'   FedAvg: each satellite trains the whole network for E steps, the server averages both parts.
     'sfl1' SplitFed V1: the same steps, split at the cut; the ground keeps one copy of B per satellite, both parts are
            averaged. With every step using all of a satellite's images this computes exactly what FedAvg computes.
     'sfl2' SplitFed V2: the ground trains one B, satellite after satellite; the A copies are trained in parallel and averaged.
     'sl'   Split learning: satellites take turns; A is handed from one satellite to the next, B stays on the ground.
     Accuracy is measured after every round, and for split learning also after every satellite's turn. */
  var d = makeData(o.tied), net = initNet(5), ord = rng(99), pts = [[0, accNet(net, d.test)]], all = [[0, pts[0][1]]], r, e;
  for (r = 1; r <= o.R; r++) {
    var order = turnOrder(ord);
    if (o.method === 'fl' || o.method === 'sfl1') {
      var loc = order.map(function (k) { var x = { A: net.A.slice(), B: net.B.slice() }; for (e = 0; e < o.E; e++) x = splitStep(x, d.cl[k], LR); return x; });
      net = { A: mean(loc.map(function (x) { return x.A; })), B: mean(loc.map(function (x) { return x.B; })) };
    } else if (o.method === 'sl') {
      order.forEach(function (k, i) { for (e = 0; e < o.E; e++) net = splitStep(net, d.cl[k], LR); all.push([r - 1 + (i + 1) / K, accNet(net, d.test)]); });
    } else {
      var B = net.B.slice(), As = [];
      order.forEach(function (k) {
        var A = net.A.slice();
        for (e = 0; e < o.E; e++) { var Hs = clientForward(A, d.cl[k]), s = serverStep(B, Hs, d.cl[k], LR); A = clientBackward(A, Hs, s.G, d.cl[k], LR); B = s.B; }
        As.push(A);
      });
      net = { A: mean(As), B: B };
    }
    pts.push([r, accNet(net, d.test)]);
    if (o.method !== 'sl') all.push([r, pts[r][1]]);
  }
  var last = pts.slice(-5).map(function (p) { return p[1]; }), lowAll = all.filter(function (p) { return p[0] > o.R - 5; }).map(function (p) { return p[1]; }), s5 = 0;
  last.forEach(function (v) { s5 += v; });
  return { pts: pts, all: all, net: net, test: d.test, final: pts[o.R][1], late: s5 / last.length, low: Math.min.apply(null, lowAll), classes: classAccNet(net, d.test) };
}

/* ---------- What a cut costs on a real network ----------
   VGG-16's 13 convolution layers (3 x 3, stride 1, padding 1; five 2 x 2 max-pools) on 64 x 64 x 3 EuroSAT images,
   with the classifier resized for 64 x 64 inputs and 10 classes: 2048 -> 4096 -> 4096 -> 10. Forward FLOPs count
   2 per multiply-add (convolutions and fully connected layers only). */
var VGG = [64, 64, 'M', 128, 128, 'M', 256, 256, 256, 'M', 512, 512, 512, 'M', 512, 512, 512, 'M'], FCS = [4096, 4096, 10];
function vggCuts() {
  var h = 64, ch = 3, params = 0, flops = 0, cuts = [{ name: 'raw images', out: 64 * 64 * 3, params: 0, flops: 0 }], block = 0;
  VGG.forEach(function (v) {
    if (v === 'M') { h /= 2; block++; cuts.push({ name: 'after block ' + block, out: ch * h * h, params: params, flops: flops }); return; }
    params += 9 * ch * v + v; flops += 2 * 9 * ch * v * h * h; ch = v;
  });
  var inn = ch * h * h;
  FCS.forEach(function (out, i) { params += inn * out + out; flops += 2 * inn * out; inn = out; cuts.push({ name: i < 2 ? 'after FC' + (i + 1) : 'whole network', out: out, params: params, flops: flops }); });
  return cuts;                                             // 0 raw images, 1-5 after each block, 6-7 after FC1 and FC2, 8 whole network
}
function cutCost(c, n, U, R) {
  /* Bytes and link time for one epoch of one satellite with n images, cut at index c. Uplink U and downlink R in Mbps.
     c = 8 is FedAvg (the whole model goes up and comes back); c = 0 sends the raw images down once (8 bits per value).
     Otherwise, following SplitFed's cost table: the smashed data goes down and its gradient comes up for every image
     (32-bit values), and the satellite's part of the model goes both ways once per epoch. */
  var cuts = vggCuts(), cut = cuts[c], all = cuts[8], W = all.params * 4, toGround, toSat;
  if (c === 8) { toSat = W; toGround = W; }
  else if (c === 0) { toSat = 0; toGround = n * cut.out; }
  else { var act = n * cut.out * 4, part = cut.params * 4; toGround = act + part; toSat = act + part; }
  return { cut: cut.name, satShare: cut.flops / all.flops, satParamsMB: cut.params * 4 / 1e6, perImageKB: c === 0 ? cut.out / 1e3 : c === 8 ? 0 : cut.out * 4 / 1e3,
           toGroundMB: toGround / 1e6, toSatMB: toSat / 1e6, totalMB: (toGround + toSat) / 1e6,
           linkMinutes: (toGround * 8 / (R * 1e6) + toSat * 8 / (U * 1e6)) / 60, breakEvenImages: c > 0 && c < 8 ? (all.params - cut.params) / cut.out : null };
}

/* ---------- Module 8: figures, demos, activities, experiments, design studio, developer view ---------- */
var S8 = { cut: 3, n: 2250, U: 15, R: 111, tied: true, E: 20, Rn: 20 };
var M8M = ['fl', 'sfl2', 'sl'], M8MN = { fl: 'FedAvg = SplitFed V1', sfl2: 'SplitFed V2', sl: 'Split learning (turns)' }, M8MC = { fl: '--c1', sfl2: '--acc', sl: '--c0' };
var M8RES = null, CUTS = null;
function svgT(x, y, s, o) {
  o = o || {};
  return '<text x="' + x + '" y="' + y + '" font-size="' + (o.s || 12) + '" fill="' + (o.c || cv('--mute')) + '" text-anchor="' + (o.a || 'start') + '"' +
    (o.b ? ' font-weight="700"' : '') + (o.h ? ' stroke="' + cv('--surf') + '" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' : '') + '>' + s + '</text>';
}
function mb(x) { return x >= 1000 ? (x / 1000).toFixed(2) + ' GB' : x >= 10 ? Math.round(x) + ' MB' : x.toFixed(1) + ' MB'; }
function mins(x) { return x < 1 ? Math.round(x * 60) + ' s' : x.toFixed(1) + ' min'; }
function arrowDef(id, col) { return '<marker id="' + id + '" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="' + col + '"/></marker>'; }

/* ----- Section 1: one split training step ----- */
var SPL = { i: 0 };
var M8SAY = [
  '<b>Forward on the satellite.</b> The satellite runs its images through its part of the network, up to the <b>cut layer</b>. The raw images never leave it.',
  '<b>Smashed data goes down.</b> The outputs at the cut, the <em>smashed data</em>, are sent to the ground: one block of numbers per image.',
  '<b>The ground finishes the job.</b> The server runs the rest of the network, compares the answers with the labels, and back-propagates the error down to the cut, updating its layers on the way.',
  '<b>The gradient goes up.</b> Only the gradient at the cut layer is sent back to the satellite.',
  '<b>Backward on the satellite.</b> The satellite finishes back-propagation through its own layers and updates them. One training step needed one exchange in each direction, so the link must be up while it trains.'
];
function m8Step() {
  var W = 560, H = 230, i = SPL.i, h = '', ink = cv('--ink'), mu = cv('--mute'), sat = cv('--c3'), gnd = cv('--acc'), cut = 250;
  h += '<defs>' + arrowDef('m8a', ink) + arrowDef('m8d', cv('--c0')) + arrowDef('m8u', cv('--c1')) + '</defs>';
  h += '<rect x="8" y="24" width="' + (cut - 16) + '" height="150" rx="10" fill="' + sat + '" opacity=".08" stroke="' + sat + '"/>' + svgT(16, 42, 'On the satellite', { c: sat, b: 1, s: 13 });
  h += '<rect x="' + (cut + 8) + '" y="24" width="' + (W - cut - 16) + '" height="150" rx="10" fill="' + gnd + '" opacity=".08" stroke="' + gnd + '"/>' + svgT(cut + 16, 42, 'On the ground', { c: gnd, b: 1, s: 13 });
  var xs = [30, 92, 152, 206, 300, 360, 420, 480], hs = [56, 64, 52, 40, 30, 22, 18, 12], lab = ['image', 'layer 1', 'layer 2', 'layer 3', 'layer 4', 'layer 5', 'layer 6', 'output'];
  xs.forEach(function (x, j) {
    var y = 104 - hs[j] / 2, onSat = x < cut;
    var lit = (i === 0 && onSat) || (i === 2 && !onSat) || (i === 4 && onSat && j > 0);
    h += '<rect x="' + x + '" y="' + y + '" width="34" height="' + hs[j] + '" rx="4" fill="' + (onSat ? sat : gnd) + '" opacity="' + (lit ? .95 : .35) + '"/>' + svgT(x + 17, 150, lab[j], { a: 'middle', s: 10 });
    if (j < xs.length - 1 && !(x < cut && xs[j + 1] > cut)) h += '<path d="M' + (x + 36) + ' 104 L' + (xs[j + 1] - 3) + ' 104" stroke="' + mu + '" stroke-width="1.5" marker-end="url(#m8a)"/>';
  });
  h += '<line x1="' + cut + '" x2="' + cut + '" y1="16" y2="186" stroke="' + cv('--c0') + '" stroke-width="2.5" stroke-dasharray="7 4"/>' + svgT(cut, 12, 'cut layer', { a: 'middle', s: 12, c: cv('--c0'), b: 1 });
  if (i === 1) h += '<path d="M242 92 L296 92" stroke="' + cv('--c0') + '" stroke-width="4" marker-end="url(#m8d)"/>' + svgT(cut, 206, 'smashed data down: one block per image', { a: 'middle', s: 12, c: cv('--c0'), b: 1 });
  if (i === 3) h += '<path d="M296 118 L242 118" stroke="' + cv('--c1') + '" stroke-width="4" marker-end="url(#m8u)"/>' + svgT(cut, 206, 'gradient at the cut goes up', { a: 'middle', s: 12, c: cv('--c1'), b: 1 });
  if (i === 2) h += svgT(400, 196, 'loss from the labels, then back-propagate', { a: 'middle', s: 12, c: gnd });
  if (i === 0) h += svgT(125, 196, 'forward pass up to the cut', { a: 'middle', s: 12, c: sat });
  if (i === 4) h += svgT(125, 196, 'back-propagate, update its layers', { a: 'middle', s: 12, c: sat });
  $('splitfig').innerHTML = h; $('splitsay').innerHTML = M8SAY[i];
  each('#splitsteps .st', function (b, j) { b.className = 'st' + (j === i ? ' on' : ''); });
  $('splitPrev').disabled = i === 0; $('splitNext').disabled = i === 4;
}
function m8StepInit() {
  $('splitPrev').onclick = function () { SPL.i = Math.max(0, SPL.i - 1); m8Step(); };
  $('splitNext').onclick = function () { SPL.i = Math.min(4, SPL.i + 1); m8Step(); };
  each('#splitsteps .st', function (b, j) { b.onclick = function () { SPL.i = j; m8Step(); }; });
  m8Step();
}

/* ----- Section 3: the cost of a cut on VGG-16 for EuroSAT ----- */
function m8Net() {
  var W = 560, H = 120, L = 10, R = 10, h = '', all = CUTS[8], x = L, k, boxes = [];
  for (k = 1; k <= 8; k++) {
    var share = (CUTS[k].flops - CUTS[k - 1].flops) / all.flops, w = Math.max(30, share * (W - L - R - 8 * 6));
    boxes.push({ k: k, x: x, w: w, share: share }); x += w + 6;
  }
  var scale = (W - L - R) / (x - 6 - L);
  boxes.forEach(function (b) {
    var bx = L + (b.x - L) * scale, bw = b.w * scale, onSat = b.k <= S8.cut;
    h += '<rect x="' + bx + '" y="30" width="' + bw + '" height="44" rx="5" fill="' + cv(onSat ? '--c3' : '--acc') + '" opacity=".85"/>' +
         svgT(bx + bw / 2, 56, b.k <= 5 ? (bw > 46 ? 'block ' : 'b') + b.k : b.k === 6 ? 'FC1' : b.k === 7 ? 'FC2' : 'out', { a: 'middle', s: bw > 46 ? 11 : 10, c: '#fff', b: 1 }) +
         svgT(bx + bw / 2, 90, b.share >= .005 ? Math.round(b.share * 100) + '%' : '<1%', { a: 'middle', s: 11 });
    if (b.k === S8.cut && S8.cut < 8) h += '<line x1="' + (bx + bw + 3 * scale) + '" x2="' + (bx + bw + 3 * scale) + '" y1="18" y2="82" stroke="' + cv('--c0') + '" stroke-width="3" stroke-dasharray="6 3"/>' + svgT(bx + bw + 3 * scale, 13, 'cut', { a: 'middle', s: 12, c: cv('--c0'), b: 1 });
  });
  h += svgT(L, 112, 'Share of the forward computation in each part (orange on the satellite, blue on the ground)', { s: 11 });
  $('netfig').innerHTML = h;
}
function m8Calc() {
  var c = cutCost(S8.cut, S8.n, S8.U, S8.R), f = cutCost(8, S8.n, S8.U, S8.R), raw = cutCost(0, S8.n, S8.U, S8.R);
  m8Net();
  $('cutname').textContent = S8.cut === 8 ? 'no cut: the whole network on the satellite (FedAvg)' : 'cut ' + c.cut;
  $('calcst').innerHTML = '<div><b>' + pc(c.satShare, 1) + '</b><span>of the computation on the satellite</span></div><div><b>' + mb(c.satParamsMB) + '</b><span>of the model stored and trained on board</span></div>' +
    '<div><b>' + (S8.cut === 8 ? '–' : c.perImageKB.toFixed(1) + ' KB') + '</b><span>smashed data per image</span></div><div><b>' + mb(c.totalMB) + '</b><span>over the link per epoch</span></div><div><b>' + mins(c.linkMinutes) + '</b><span>of link time per epoch</span></div>';
  barChart('calcb', [{ name: 'FedAvg', col: '--c1', val: f.totalMB, text: mb(f.totalMB) + ', ' + mins(f.linkMinutes) },
                     { name: S8.cut === 8 ? 'FedAvg (no cut)' : 'Split ' + c.cut.replace('after ', 'at '), col: '--c3', val: c.totalMB, text: mb(c.totalMB) + ', ' + mins(c.linkMinutes) },
                     { name: 'Images, once', col: '--mute', val: raw.totalMB, text: mb(raw.totalMB) + ', ' + mins(raw.linkMinutes) }],
           { max: Math.max(f.totalMB, c.totalMB, raw.totalMB) * 1.05 });
  var xs = [], fl = [], sp = [], nmax = 10000;
  for (var n = 0; n <= nmax; n += 250) { xs.push(n); fl.push([n, f.totalMB]); sp.push([n, cutCost(S8.cut, n, S8.U, S8.R).totalMB]); }
  var top = Math.max(f.totalMB * 1.6, cutCost(S8.cut, nmax, S8.U, S8.R).totalMB);
  top = top > 2000 ? Math.ceil(top / 1000) * 1000 : Math.ceil(top / 200) * 200;
  var ser = [{ name: 'FedAvg (whole model)', col: '--c1', pts: fl }];
  if (S8.cut < 8) ser.push({ name: 'split ' + c.cut.replace('after ', 'at '), col: '--c3', pts: sp });
  lineChart('calcl', ser, { x0: 0, x1: nmax, y0: 0, y1: top, yt: [0, top / 4, top / 2, 3 * top / 4, top], yfmt: function (y) { return String(+(y / 1000).toFixed(2)); },
                             xt: [0, 2500, 5000, 7500, 10000], xlab: 'images per satellite  (vertical: GB per epoch)', ref: { y: f.totalMB, label: '' } });
  legend('calcll', ser);
  $('calcv').textContent = S8.cut === 8 ? 'With no cut the satellite trains the whole network and the link carries only the model: ' + mb(f.totalMB) + ' an epoch, whatever the number of images.' :
    'Cut ' + c.cut + ': the satellite does ' + pc(c.satShare, 0) + ' of the computation and keeps ' + mb(c.satParamsMB) + ' of the model. Each image sends ' + c.perImageKB.toFixed(1) + ' KB of smashed data down and the same amount of gradient up. ' +
    'Split learning sends less than FedAvg below about ' + Math.round(c.breakEvenImages).toLocaleString('en-US') + ' images per satellite and more above it; with ' + S8.n.toLocaleString('en-US') + ' images it sends ' + mb(c.totalMB) + ' against ' + mb(f.totalMB) + '.';
  show('dv-cost-state', { cut: c.cut, imagesPerSatellite: S8.n, uplinkMbps: S8.U, downlinkMbps: S8.R, split: c, fedAvg: f, rawImagesOnce: raw,
    layers: CUTS.map(function (x) { return { at: x.name, valuesAtCut: x.out, paramsSoFar: x.params, forwardFlopsSoFar: x.flops }; }) });
}

/* ----- Section 4: train with a cut ----- */
function m8Compute() { M8RES = {}; M8M.forEach(function (m) { M8RES[m] = runSplit({ method: m, tied: S8.tied, R: S8.Rn, E: S8.E }); }); }
function m8Curves() {
  var ser = M8M.map(function (m) { return { name: M8MN[m], col: M8MC[m], w: m === 'sl' ? 1.6 : 2.4, pts: M8RES[m].all }; });
  lineChart('cv8', ser, { x0: 0, x1: S8.Rn, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 5, 10, 15, 20], xlab: 'rounds (every satellite trains once per round)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('cv8l', ser);
  var W = 360, H = 190, L = 34, B = 28, T = 10, h = '', gw = (W - L - 6) / 4, bw = gw / 4.2;
  function sy(v) { return T + (1 - v) * (H - T - B); }
  [0, .5, 1].forEach(function (v) { h += '<line x1="' + L + '" x2="' + W + '" y1="' + sy(v) + '" y2="' + sy(v) + '" stroke="' + cv('--line') + '"/>' + svgT(L - 4, sy(v) + 4, v * 100 + '%', { a: 'end', s: 11 }); });
  for (var c = 0; c < 4; c++) {
    var x0 = L + c * gw + gw * .1;
    M8M.forEach(function (m, i) { var v = M8RES[m].classes[c]; h += '<rect x="' + (x0 + i * bw) + '" y="' + sy(v) + '" width="' + (bw - 2) + '" height="' + (sy(0) - sy(v)) + '" fill="' + cv(M8MC[m]) + '"/>'; });
    h += svgT(x0 + 1.5 * bw, H - 10, 'class ' + 'ABCD'[c], { a: 'middle', s: 12, c: cv('--ink') });
  }
  $('cb8').innerHTML = h;
}
function m8Table() {
  $('tb8').innerHTML = tableHTML(['Method', 'Final accuracy', 'Mean of last 5 rounds', 'Lowest in last 5 rounds', 'Worst class', 'Who trains when'], M8M.map(function (m) {
    var r = M8RES[m];
    return [dot(M8MC[m]) + M8MN[m], pc(r.final), pc(r.late), pc(r.low), pc(Math.min.apply(null, r.classes), 0),
            { fl: 'all 12 in parallel', sfl2: 'satellites in parallel, ground in turn', sl: 'one satellite at a time' }[m]];
  }));
  var f = M8RES.fl, s = M8RES.sl, v = M8RES.sfl2;
  $('v8').textContent = 'FedAvg and SplitFed V1 ended at ' + pc(f.final) + '; SplitFed V2 averaged ' + pc(v.late) + ' over the last 5 rounds and split learning ' + pc(s.late) +
    ', dropping as low as ' + pc(s.low) + ' within a round. ' + (S8.tied ? 'With the switch on each satellite holds one class, so every turn in split learning pulls the shared model toward that class and away from the others.' :
    'With the switch off every satellite holds a mix of classes, so taking turns costs much less.');
  show('dv-run-state', { tied: S8.tied, localSteps: S8.E, rounds: S8.Rn, fl: { final: f.final, late: f.late, low: f.low, classes: f.classes, curve: f.pts }, sfl2: { final: v.final, late: v.late, low: v.low, classes: v.classes }, sl: { final: s.final, late: s.late, low: s.low, classes: s.classes, everyTurn: s.all } });
}
function m8Train() { m8Compute(); m8Curves(); m8Table(); }
function m8Controls() {
  function sl(id, key, fmt, fn) { var el = $(id), out = el.nextElementSibling; el.value = S8[key]; out.textContent = fmt(S8[key]); el.oninput = function () { S8[key] = +el.value; out.textContent = fmt(S8[key]); fn(); }; }
  sl('cut8', 'cut', function (x) { return x === 8 ? 'none' : CUTS[x].name.replace('after ', ''); }, m8Calc);
  sl('n8', 'n', function (x) { return x.toLocaleString('en-US'); }, m8Calc);
  sl('u8', 'U', function (x) { return x + ' Mbps'; }, m8Calc);
  sl('r8', 'R', function (x) { return x + ' Mbps'; }, m8Calc);
  $('tied8').onchange = function () { S8.tied = this.checked; m8Train(); };
}

/* ----- Beginner: remember and understand ----- */
function m8Beginner() {
  var DEFS = ['The layer where the network is divided between satellite and ground', 'The outputs at the cut layer, sent to the ground', 'Satellites take turns training with the ground, handing the satellite part on',
              'Satellites train in parallel; the ground keeps a copy of its part for each, and both parts are averaged', 'Satellites train in parallel; the ground trains one copy of its part, satellite after satellite',
              'The labels and the last layers also stay on the satellite'];
  var h = 'Reread sections 1 and 2.';
  quizSel('bmatch', [
    { q: '<b>Cut layer</b>', opts: DEFS, a: 0, why: 'Everything before it runs on the satellite.', hint: h },
    { q: '<b>Smashed data</b>', opts: DEFS, a: 1, why: 'Its gradient comes back up.', hint: h },
    { q: '<b>Split learning</b> (vanilla)', opts: DEFS, a: 2, why: 'Only one satellite works with the server at a time.', hint: h },
    { q: '<b>SplitFed V1</b>', opts: DEFS, a: 3, why: 'With full batches it computes what FedAvg computes.', hint: h },
    { q: '<b>SplitFed V2</b>', opts: DEFS, a: 4, why: 'The ground part is updated after each satellite.', hint: h },
    { q: '<b>U-shaped</b> split learning', opts: DEFS, a: 5, why: 'Then labels need not be shared either (Kairouz et al., 2021).', hint: h }
  ], function () { mark(1, 'match'); });
  var pos = ['First', 'Second', 'Third', 'Fourth', 'Fifth'], ho = 'Use the five steps of the figure in section 1.';
  quizSel('border', [
    { q: 'The ground runs the rest of the network and back-propagates to the cut', opts: pos, a: 2, why: 'It needs the labels for the loss.', hint: ho },
    { q: 'The satellite finishes back-propagation and updates its layers', opts: pos, a: 4, why: 'That ends one step.', hint: ho },
    { q: 'The satellite runs its images up to the cut', opts: pos, a: 0, why: 'The raw images stay on board.', hint: ho },
    { q: 'The gradient at the cut goes up to the satellite', opts: pos, a: 3, why: 'Only that gradient is sent.', hint: ho },
    { q: 'The smashed data goes down to the ground', opts: pos, a: 1, why: 'One block of numbers per image.', hint: ho }
  ], function () { mark(1, 'order'); });
  var R = ['Federated learning (FedAvg)', 'Split learning', 'Both'], hr = 'Compare the boxes in section 2.';
  quizSel('bclass', [
    { q: 'The satellite must hold and train the whole model.', opts: R, a: 0, why: 'That is what a weak satellite cannot do.', hint: hr },
    { q: 'Traffic grows with the number of images on the satellite.', opts: R, a: 1, why: 'Every image sends smashed data and receives a gradient.', hint: hr },
    { q: 'Raw images never leave the satellite.', opts: R, a: 2, why: 'Though smashed data can still reveal something about them.', hint: hr },
    { q: 'The satellite can train while out of contact.', opts: R, a: 0, why: 'Split learning needs an exchange with the ground at every step.', hint: hr },
    { q: 'The link carries the whole model twice per round.', opts: R, a: 0, why: 'Split learning carries only the satellite’s part, plus the smashed data.', hint: hr }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
function m8TrainExp(names, list, pickCorrect, verdict, why) {
  var res = list.map(function (x) { return runSplit({ method: x.method, tied: x.tied, R: 20, E: 20 }); }), cols = ['--c1', '--acc', '--c0'];
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], w: 2, pts: r.all }; }),
    chart: { x0: 0, x1: 20, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 5, 10, 15, 20], xlab: 'rounds', ref: { y: .871, label: 'best possible ≈ 87%' } },
    head: ['Setting', 'Final accuracy', 'Mean of last 5 rounds', 'Lowest in last 5 rounds', 'Worst class'],
    rows: res.map(function (r, i) { return [dot(cols[i]) + names[i], pc(r.final), pc(r.late), pc(r.low), pc(Math.min.apply(null, r.classes), 0)]; }),
    correct: pickCorrect(res), verdict: verdict(res), why: why,
    live: res.map(function (r, i) { return { setting: names[i], final: r.final, late: r.late, low: r.low, classes: r.classes }; })
  };
}
var M8EXP = {
  methods: { q: 'Each satellite holds one class. Which method keeps the accuracy at 80% or more through the last 5 rounds?', opts: ['FedAvg = SplitFed V1 only', 'FedAvg and SplitFed V2', 'All three', 'Split learning only'],
    run: function () {
      var names = ['FedAvg = SplitFed V1', 'SplitFed V2', 'split learning'];
      return m8TrainExp(names, [{ method: 'fl', tied: true }, { method: 'sfl2', tied: true }, { method: 'sl', tied: true }],
        function (res) { var ok = res.map(function (r) { return r.low >= .8; }); return ok[0] && !ok[1] && !ok[2] ? [0] : ok[0] && ok[1] && !ok[2] ? [1] : ok[0] && ok[1] && ok[2] ? [2] : [3]; },
        function (res) { return 'Lowest in the last 5 rounds: ' + names.map(function (n, i) { return n + ' ' + pc(res[i].low); }).join(', ') + '.'; },
        'FedAvg and SplitFed V1 average the twelve updates, so no single satellite’s class wins. Split learning trains one shared model satellite after satellite: each turn pulls it toward that satellite’s one class, and the next turn pulls it elsewhere, so the model forgets as it goes, the behavior Gao et al. report for split learning on non-IID data. SplitFed V2 averages the satellite parts but trains the ground part in turns, so it is in between: about 80% on average, dipping to about 77%.');
    } },
  mix: { q: 'Now every satellite holds a random mix of classes. How much does split learning lose against FedAvg?', opts: ['Almost nothing (under 5 points on average)', 'About 15 points', 'More than 25 points'],
    run: function () {
      var names = ['FedAvg = SplitFed V1', 'SplitFed V2', 'split learning'];
      return m8TrainExp(names, [{ method: 'fl', tied: false }, { method: 'sfl2', tied: false }, { method: 'sl', tied: false }],
        function (res) { var g = res[0].late - res[2].late; return [g < .05 ? 0 : g < .2 ? 1 : 2]; },
        function (res) { return 'Mean of the last 5 rounds: FedAvg ' + pc(res[0].late) + ', split learning ' + pc(res[2].late) + ' (' + ((res[0].late - res[2].late) * 100).toFixed(1) + ' points).'; },
        'When every satellite holds a mix of all classes, each turn teaches the model roughly the same thing, so taking turns costs only a few points and some wobble. Split learning’s trouble comes from data that differs between satellites, not from the cut itself.');
    } },
  cuts: { q: 'VGG-16 on EuroSAT, 2,250 images per satellite. Cutting after block 1, block 3 or block 5: which sends the least over the link per epoch?', opts: ['After block 1', 'After block 3', 'After block 5', 'They send the same'],
    run: function () {
      var names = ['cut after block 1', 'cut after block 3', 'cut after block 5'], res = [1, 3, 5].map(function (c) { return cutCost(c, 2250, 15, 111); }), f = cutCost(8, 2250, 15, 111), cols = ['--c0', '--acc', '--c1'];
      var min = Math.min.apply(null, res.map(function (r) { return r.totalMB; }));
      return {
        series: res.map(function (r, i) { return { name: names[i], col: cols[i], val: r.totalMB, text: mb(r.totalMB) }; }).concat([{ name: 'FedAvg', col: '--mute', val: f.totalMB, text: mb(f.totalMB) }]),
        chart: { kind: 'bar', max: Math.max.apply(null, res.map(function (r) { return r.totalMB; })) * 1.05 },
        head: ['Setting', 'On the satellite', 'Model on board', 'Smashed data per image', 'Per epoch', 'Link time'],
        rows: res.map(function (r, i) { return [dot(cols[i]) + names[i], pc(r.satShare, 0), mb(r.satParamsMB), r.perImageKB.toFixed(1) + ' KB', mb(r.totalMB), mins(r.linkMinutes)]; }),
        correct: [res.map(function (r) { return r.totalMB; }).indexOf(min)], verdict: 'Least traffic: cut after block 5 (' + mb(res[2].totalMB) + '), then block 3 (' + mb(res[1].totalMB) + ') and block 1 (' + mb(res[0].totalMB) + '); FedAvg sends ' + mb(f.totalMB) + '.',
        why: 'Early layers produce the biggest outputs: after block 1 each 64 × 64 image becomes 64 channels of 32 × 32, about 262 KB at 32 bits, twenty times the raw image. Each pooling halves the width and height, so the smashed data shrinks as the cut moves deeper. But the satellite then does more of the work: 12% after block 1, 60% after block 3, 98% after block 5. Less traffic and less computing on board pull in opposite directions.',
        live: res.map(function (r, i) { return { setting: names[i], cost: r }; })
      };
    } }
};
function m8Intermediate() {
  numPair({ id: 'q1', ans: 131, tol: 1.5, right: 'After block 3 each image becomes 256 × 8 × 8 = 16,384 values, 65,536 bytes at 32 bits. Down and back up for 1,000 images: 2 × 1,000 × 65,536 ≈ 131 MB.',
            hint: '256 channels of 8 × 8, 4 bytes each, times 1,000 images, times 2 (smashed data down, gradient up).' },
          { id: 'q2', ans: 2441, tol: 25, right: 'FedAvg sends 2 × 160 MB = 320 MB per epoch. Split after block 3 sends 2 × 65,536 bytes per image, so it matches at 320,000,000 / 131,072 ≈ 2,441 images. Counting the satellite’s 6.9 MB part of the model too, the break-even is about 2,331, the number the calculator shows.',
            hint: 'Divide FedAvg’s 320 MB by the 131,072 bytes each image costs both ways.' }, 2, 'calc');
  initPredict({ exps: M8EXP });
  quizSel('bill', [
    { q: 'With each satellite holding one class, split learning’s accuracy swings within a round. Why?',
      opts: ['Each turn trains the one shared model on a single class, pulling it away from the classes before', 'The cut layer is in the wrong place', 'The ground part is averaged too often'],
      a: 0, why: 'Sequential training forgets; averaging does not.', hint: 'See the curve of split learning in section 4, which is measured after every turn.' },
    { q: 'Why do FedAvg and SplitFed V1 give exactly the same accuracy here?',
      opts: ['Both average the twelve satellites’ updates of the same network; the cut only changes where each layer is computed', 'SplitFed V1 sends more data', 'They use different data'],
      a: 0, why: 'Splitting changes who computes, not what is computed.', hint: 'See the SplitFed V1 box in section 2.' },
    { q: 'Cutting after block 1 sends about 1.2 GB per epoch for 2,250 images, far more than FedAvg. What causes it?',
      opts: ['Early layers output many large feature maps, so the smashed data per image is bigger than the image itself', 'The model part sent is large', 'The uplink is slow'],
      a: 0, why: 'About 262 KB per image against 12 KB for the raw image.', hint: 'Compare the smashed data per image at each cut in section 3.' },
    { q: 'Split learning needs the link at every step, FedAvg only between rounds. What does that mean for a satellite with 5-minute passes?',
      opts: ['Its training has to fit inside its passes, or be paused and resumed pass by pass', 'Nothing changes', 'It can train only on the ground'],
      a: 0, why: 'One reason SFL-LEO adds a small local loss so satellites can keep training offline.', hint: 'See “Train while out of contact” in section 6.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
var M8BASE = { cut: 8, n: 2250, U: 15, R: 111, tied: true, budget: 'full' };
var BUDGETS = { full: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], mixed: [1, 1, 1, 1, .65, .65, .65, .65, .35, .35, .35, .35], weak: [.35, .35, .35, .35, .35, .35, .35, .35, .35, .35, .35, .35] };
function m8Read() { return { cut: +$('stC').value, n: +$('stN').value, U: +$('stU').value, R: +$('stR').value, tied: $('stTied').checked, budget: $('stB').value }; }
/* A design: a training method for the accuracy, and a cut for each satellite for the costs on VGG-16. */
function m8RunDesign(d, method, cutRule) {
  var budget = BUDGETS[d.budget], cuts = [], k;
  for (k = 0; k < K; k++) {
    var c = method === 'fl' ? 8 : cutRule ? cutRule({ satellite: k, budget: budget[k], images: d.n, uplink: d.U, downlink: d.R, cuts: vggCuts() }) : d.cut;
    if (!(c >= 1 && c <= 8 && c === Math.floor(c))) throw new Error('The rule must return a cut from 1 to 8 (8 = the whole network on the satellite).');
    cuts.push(c);
  }
  var costs = cuts.map(function (c) { return cutCost(c, d.n, d.U, d.R); }), over = 0, tot = 0, maxMin = 0, maxShare = 0;
  costs.forEach(function (c, k) { if (c.satShare > budget[k] + 1e-9) over++; tot += c.totalMB; maxMin = Math.max(maxMin, c.linkMinutes); maxShare = Math.max(maxShare, c.satShare); });
  var train = runSplit({ method: method === 'custom' ? 'sfl1' : method, tied: d.tied, R: 20, E: 20 });
  return { cuts: cuts, overBudget: over, totalMB: tot, maxLinkMinutes: maxMin, maxShare: maxShare, final: train.final, late: train.late, low: train.low, classes: train.classes, train: train };
}
function m8Diff(d, rule) {
  var x = [{ fl: 'FedAvg', sfl1: 'SplitFed V1', sfl2: 'SplitFed V2', sl: 'split learning', custom: 'SplitFed V1, your own cuts' }[rule]];
  if (rule !== 'fl' && rule !== 'custom') x.push('cut ' + vggCuts()[d.cut].name.replace('after ', 'at '));
  if (d.budget !== 'full') x.push(d.budget === 'mixed' ? 'mixed computers' : 'weak computers');
  if (d.n !== M8BASE.n) x.push(d.n.toLocaleString('en-US') + ' images each');
  if (d.U !== M8BASE.U || d.R !== M8BASE.R) x.push('links ' + d.U + '/' + d.R + ' Mbps');
  if (!d.tied) x.push('data mixed');
  return x.join('; ');
}
function m8Notes(r, b) {
  var n = [];
  n.push('Accuracy (small network): ' + pc(r.late) + ' over the last 5 rounds, never below ' + pc(r.low) + '. The baseline averaged ' + pc(b.late) + '.');
  n.push('Computing on board (VGG-16): up to ' + pc(r.maxShare, 0) + ' of the network on one satellite; ' + (r.overBudget ? r.overBudget + ' satellite' + (r.overBudget > 1 ? 's are' : ' is') + ' asked for more than its computer can do.' : 'every satellite stays within its computer’s budget.'));
  n.push('Link: ' + mb(r.totalMB) + ' per epoch for all 12 satellites together, and up to ' + mins(r.maxLinkMinutes) + ' of link time for one satellite (baseline: ' + mb(b.totalMB) + ').');
  var cuts = {}; r.cuts.forEach(function (c) { cuts[c] = (cuts[c] || 0) + 1; });
  n.push('Cuts used: ' + Object.keys(cuts).map(function (c) { return cuts[c] + ' × ' + vggCuts()[+c].name; }).join(', ') + '.');
  if (r.rule === 'sl') n.push('Split learning: satellites take turns, so a round takes about 12 times as long as one satellite’s training.');
  return n;
}
function m8StudioChart(runs) {
  var ser = runs.map(function (r) { return { name: r.name, col: r.col, w: r.base ? 2 : 2.2, dash: r.base ? 1 : 0, pts: r.train.all }; });
  lineChart('stc', ser, { x0: 0, x1: 20, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 5, 10, 15, 20], xlab: 'rounds (small network)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('stl', ser);
}
var M8EX = {
  same: '// sat: { satellite, budget, images, uplink, downlink, cuts }\n//   budget: the share of the whole network\'s computation this satellite can afford (0 to 1)\n//   cuts[c]: { name, out, params, flops } for c = 0 (raw images) to 8 (whole network)\n// return the cut for this satellite: 1 to 5 after a convolution block, 6 or 7 after FC1 or FC2, 8 = no cut\nreturn 3;                                     // the same cut for everyone',
  budget: '// The deepest cut this satellite\'s computer can afford.\nvar total = sat.cuts[8].flops, best = 1;\nfor (var c = 1; c <= 8; c++) if (sat.cuts[c].flops / total <= sat.budget + 1e-9) best = c;\nreturn best;',
  traffic: '// Within the budget, the cut that sends the least over the link per epoch.\nvar total = sat.cuts[8].flops, best = 1, bestMB = Infinity;\nfor (var c = 1; c <= 8; c++) {\n  if (sat.cuts[c].flops / total > sat.budget + 1e-9) continue;\n  var all = sat.cuts[8].params * 4;\n  var mb = c === 8 ? 2 * all : 2 * (sat.images * sat.cuts[c].out * 4 + sat.cuts[c].params * 4);\n  if (mb < bestMB) { bestMB = mb; best = c; }\n}\nreturn best;'
};
function m8Studio() {
  [['stC', 'stCo', function (x) { return x === 8 ? 'none' : vggCuts()[x].name.replace('after ', ''); }], ['stN', 'stNo', function (x) { return x.toLocaleString('en-US'); }],
   ['stU', 'stUo', function (x) { return x + ' Mbps'; }], ['stR', 'stRo', function (x) { return x + ' Mbps'; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  initStudio({
    read: m8Read, baseline: M8BASE, baseName: 'Baseline (FedAvg)', baseRule: 'fl',
    run: function (d, rule) { return rule.key === 'custom' ? m8RunDesign(d, 'custom', rule.fn) : m8RunDesign(d, rule.key); },
    rules: { fl: { fn: 'fl', src: 'Built-in: run_split with method "fl" (see the PyTorch file at the top of the page); every satellite holds the whole network.' },
             sfl1: { fn: 'sfl1', src: 'Built-in: run_split with method "sfl1", one cut for every satellite.' }, sfl2: { fn: 'sfl2', src: 'Built-in: run_split with method "sfl2", one cut for every satellite.' },
             sl: { fn: 'sl', src: 'Built-in: run_split with method "sl", one cut for every satellite.' } },
    codeArgs: ['sat'], examples: M8EX, diff: m8Diff,
    columns: [{ h: 'Last 5 rounds', f: function (r) { return pc(r.late); } }, { h: 'Lowest', f: function (r) { return pc(r.low); } },
              { h: 'Most on one satellite', f: function (r) { return pc(r.maxShare, 0); } }, { h: 'Over budget', f: function (r) { return String(r.overBudget); } },
              { h: 'Link per epoch, all', f: function (r) { return mb(r.totalMB); } }, { h: 'Longest link time', f: function (r) { return mins(r.maxLinkMinutes); } }],
    goals: {
      weak: { met: function (r) { return r.design.budget === 'weak' && r.design.tied && r.overBudget === 0 && r.low >= .8; },
              cost: function (r) { return r.totalMB; }, costText: function (r) { return mb(r.totalMB) + ' per epoch'; } },
      mixed: { met: function (r) { return r.design.budget === 'mixed' && r.design.tied && r.overBudget === 0 && r.low >= .8; },
               cost: function (r) { return r.totalMB; }, costText: function (r) { return mb(r.totalMB) + ' per epoch'; } },
      link: { met: function (r) { return r.design.budget === 'full' && r.design.tied && r.low >= .8 && r.design.U <= 15 && r.design.R <= 111; },
              cost: function (r) { return r.maxLinkMinutes; }, costText: function (r) { return mins(r.maxLinkMinutes) + ' of link time'; } }
    },
    notes: m8Notes, chart: m8StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, cuts: r.cuts, overBudget: r.overBudget, totalMBPerEpoch: r.totalMB, longestLinkMinutes: r.maxLinkMinutes, accuracy: { final: r.final, last5: r.late, lowest: r.low, classes: r.classes } }; }
  });
}

function initM8() {
  CUTS = vggCuts();
  initLevels({
    navs: {
      1: [['#s1', '1 Cutting the network'], ['#s2', '2 Three ways to train with a cut'], ['#s2b', 'Why satellites might want this'], ['#bact', 'Recall and explain']],
      2: [['#s3', '3 What a cut costs'], ['#s4', '4 Train with a cut'], ['#s5', '5 What the results show'], ['#lab', 'Guided experiments']],
      3: [['#s6', '6 What else helps'], ['#s7', '7 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own cut rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz'], ['#sources', 'Sources']],
    need: { 1: ['match', 'order', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m8StepInit(); m8Controls(); m8Calc(); m8Train();
  m8Beginner(); m8Intermediate(); m8Studio();
  initDev({ cost: [vggCuts, cutCost], run: [clientForward, serverStep, clientBackward, splitStep, runSplit], lab: [m8TrainExp], st: [m8RunDesign, cutCost] });
  if (window.matchMedia && matchMedia('(prefers-color-scheme:dark)').addEventListener)
    matchMedia('(prefers-color-scheme:dark)').addEventListener('change', function () { m8Step(); m8Calc(); m8Curves(); predDraw(); stuDraw(); });
}

(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
initM8();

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

})();
</script>
</body>
</html>
'''
