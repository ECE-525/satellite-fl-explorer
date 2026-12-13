"""Module 4: Intermittent contact

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 4: Intermittent contact'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 4: Intermittent contact</title>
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
<p style="margin:0 0 6px"><span class="tag">Module 4 of 8 · Live demo</span></p>
<h1>Intermittent contact: who gets to join a round</h1>
<p class="lede">Module 2 showed that a satellite can talk to a ground station for only a few minutes at a time. Here that fact becomes a rule for federated learning: a satellite can join a round only if it has one contact to receive the model and a later one to send its update back. You choose how a round ends and watch what that does to speed and to accuracy. Every number you can move is defined.</p>

<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module4_pytorch.py and run it</summary><pre>"""Module 4 (intermittent contact) in PyTorch: the same contact patterns, the same round rules
and the same results as the visualizations on the Module 4 page.

Run it with:  python module4_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the
page, which computes in JavaScript double precision. Accuracies, rounds, hours and
inclusion counts come out identical; weights agree to about 1e-15 (the last digit),
because the browser and Python round cos and log differently in the last bit.
"""
import math
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C, K = 4, 12                                               # 4 classes, 12 satellites
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]
SD, NE, LR = 1.0, 20, 0.5                                  # class spread; local steps and step size per round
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


# --- satellites, data and contacts ---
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

def make_contacts(grare, cs, stations=1):
    """Contact pattern cs: each gap is the group's gap times 0.8 to 1.2 (divided by the number of
    ground stations), and each offset is random within one gap."""
    r = rng(cs)
    base = [GFREQ, GMED, grare]
    g, o = [], []
    for k in range(K):
        gk = base[group(k)] * (0.8 + 0.4 * r()) / stations
        ok = r() * gk
        g.append(gk)
        o.append(ok)
    return {"g": g, "o": o}

def first_at(g, o, x):
    """The first contact at or after time x of a satellite with gap g and offset o."""
    return o if x &lt;= o else o + math.ceil((x - o) / g) * g


# --- one round: who receives, who returns, who is included, when it ends ---
def round_plan(rule, c, t0, D, nf, tau):
    """rule: "all", "dl" (deadline D) or "first" (first nf updates), or your own function, which gets
    {t0, recv, ret, group, D, n, tau} and returns {"include": [...], "end": time, "weights": optional 12 numbers}."""
    recv = [first_at(c["g"][k], c["o"][k], t0) for k in range(K)]
    ret = [first_at(c["g"][k], c["o"][k], recv[k] + tau) for k in range(K)]
    wt = None
    if callable(rule):
        dec = rule({"t0": t0, "recv": list(recv), "ret": list(ret), "group": [group(k) for k in range(K)], "D": D, "n": nf, "tau": tau})
        end = dec["end"]
        P = [k for k in range(K) if k in dec["include"] and ret[k] &lt;= end]   # an update counts only if it is back by the end
        wt = dec.get("weights")
    elif rule == "all":
        end = max(ret)
        P = list(range(K))
    elif rule == "dl":
        end = t0 + D
        P = [k for k in range(K) if ret[k] &lt;= end]
    else:
        order = sorted(range(K), key=lambda k: (ret[k], k))
        P = order[:nf]
        end = ret[order[nf - 1]]
    return {"recv": recv, "ret": ret, "P": P, "end": end, "wt": wt}


# --- model and training (the classifier of Module 3) ---
def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()

def class_accuracy(W, data):
    X, y = data
    right = torch.argmax(X @ W.T, dim=1) == y
    return [right[y == c].double().mean().item() for c in range(C)]

def train(W0, data, E=NE, lr=LR):
    """E passes of full-batch gradient descent on the cross-entropy loss, starting from the global weights."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        grad, = torch.autograd.grad(F.cross_entropy(X @ W.T, y), W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def run_policy(rule, tied=True, grare=24, tau=1.0, D=12, nf=9, H=14 * 24, cs=21, stations=1):
    """Train round after round until the clock passes H hours. Each round averages the included
    satellites, weighted by their share of the included images (or by the rule's own weights)."""
    d = make_data(tied)
    c = make_contacts(grare, cs, stations)
    W = torch.zeros(C, 3)
    t0, pts, parts, lens = 0.0, [(0.0, accuracy(W, d["test"]))], [], []
    while True:
        p = round_plan(rule, c, t0, D, nf, tau)
        if p["end"] &gt; H or len(parts) &gt;= 5000:
            break
        size = (lambda k: p["wt"][k]) if p["wt"] else (lambda k: len(d["clients"][k][1]))
        n = 0.0
        for k in p["P"]:
            n += size(k)
        if p["P"] and n &gt; 0:
            W = sum(size(k) / n * train(W, d["clients"][k]) for k in p["P"])
        parts.append(p["P"])
        lens.append(p["end"] - t0)
        pts.append((p["end"], accuracy(W, d["test"])))
        t0 = p["end"]
    return {"pts": pts, "parts": parts, "lens": lens, "W": W, "rounds": len(parts), "test": d["test"]}

def hours_to(res, thr):
    """Hours until test accuracy first reaches thr (None if never)."""
    return next((t for t, a in res["pts"] if a &gt;= thr), None)

def share(res):
    """For each orbit group, the average share of finished rounds that included one of its satellites."""
    g, n = [0.0, 0.0, 0.0], [0, 0, 0]
    for k in range(K):
        cnt = sum(1 for P in res["parts"] if k in P)
        g[group(k)] += cnt / res["rounds"] if res["rounds"] else 0
        n[group(k)] += 1
    return [v / m for v, m in zip(g, n)]

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

def over_patterns(rule, n=5, first=21, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians and ranges."""
    runs = [run_policy(rule, cs=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to(r, .8) for r in runs]
    reached = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sh = [share(r) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(reached) * 2 &gt; n else None,
            "reached80": len(reached), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "share_medians": [median([s[g] for s in sh]) for g in range(3)]}


# --- Intermediate: the three guided experiments (median over contact patterns 1 to 5) ---
EXPERIMENTS = {
    "firstn": [("first", dict(nf=n)) for n in (6, 9, 12)],
    "untied": [(rule, dict(tied=False, nf=6)) for rule in ("all", "dl", "first")],
    "stations": [("dl", dict(stations=s)) for s in (1, 2, 3)],
}

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]


# --- Advanced: the design studio ---
def run_design(design, rule):
    """design: tied, grare, tau, D, nf, days, stations. rule: "all", "dl", "first" or your own function."""
    return over_patterns(rule, tied=design["tied"], grare=design["grare"], tau=design["tau"], D=design["D"],
                         nf=design["nf"], H=design["days"] * 24, stations=design["stations"])

def cover_balanced(r):
    """An example of your own rule: close the round when every orbit group has an update back,
    then give the groups fixed shares of the average (often 1/2, sometimes 1/4, rarely 1/4)."""
    order = sorted(range(K), key=lambda i: (r["ret"][i], i))
    seen, end = set(), r["t0"]
    for i in order:
        seen.add(r["group"][i])
        end = r["ret"][i]
        if len(seen) == 3:
            break
    shares = [0.5, 0.25, 0.25]
    count = [sum(1 for i in range(K) if r["ret"][i] &lt;= end and r["group"][i] == g) for g in range(3)]
    weights = [shares[r["group"][i]] / count[r["group"][i]] if r["ret"][i] &lt;= end else 0.0 for i in range(K)]
    return {"include": list(range(K)), "end": end, "weights": weights}


if __name__ == "__main__":
    pct = lambda a: f"{a * 100:.1f}%"
    c = make_contacts(24, 21)
    p = round_plan("dl", c, 0.0, 12, 9, 1.0)
    print("Section 2, deadline 12 h: included", [k + 1 for k in p["P"]], "| round ends at", round(p["end"], 1), "h")
    for rule in ("all", "dl", "first"):
        res = run_policy(rule)
        t = hours_to(res, .8)
        print("Section 3,", rule.ljust(5), "rounds", res["rounds"], "| final", pct(res["pts"][-1][1]),
              "| hours to 80%:", "not reached" if t is None else round(t), "| rounds joined by group", [pct(s) for s in share(res)])
    for key in EXPERIMENTS:
        print("Experiment", key, [(pct(r["final_median"]), r["hours80_median"]) for r in experiment(key)])
    base = dict(tied=True, grare=24, tau=1.0, D=12, nf=9, days=14, stations=1)
    for name, rule in (("wait for all", "all"), ("cover, balanced", cover_balanced)):
        r = run_design(base, rule)
        print("Studio,", name, "| hours to 80%:", r["hours80_median"], "| class D", pct(r["class_medians"][3]))
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read section 1 and the three rules for ending a round, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> contact window, revisit gap, offset and training time, and <b>recall</b> the order of events in one round for one satellite.</li>
<li><span class="bl">Understand</span><b>Explain</b> why a satellite needs two contacts to take part in a round, and <b>contrast</b> the three rules for ending a round.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured timeline and training demo in sections 2 to 4. Each guided experiment asks for a prediction first, then takes the median over five contact patterns.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> when a satellite receives the model and when its update comes back, and <b>predict</b> which rule or setting reaches 80% first before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> a loss of accuracy into its chain of causes: gap, rule, who is left out, and what data they hold.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read the fixes and the limits of this demo, then build your own constellation and round rule. The studio takes the median over five contact patterns and judges every run against waiting for all.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> a constellation and a rule for ending rounds, and <b>write</b> your own rule in code, including its own weights for the average.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> your designs on accuracy, hours to 80%, the weakest class and the number of ground stations, then <b>justify</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 What a round needs from the orbit</h2>
<p class="cap" style="margin:0 0 8px">In Module 1 a round has three steps: the server sends the model, each satellite trains on its own images, and each satellite sends back its update. A phone does all three over Wi-Fi within minutes. A satellite can send or receive only during a <b>contact window</b>, the few minutes when it is high enough above the ground station’s horizon to hold a link (Module 2, section 2). Between windows it cannot hear the server or answer it, although it can keep training on board.</p>
<p class="cap" style="margin:0 0 8px">That turns one round into a schedule. A satellite takes part in a round only if it has one contact to <em>receive</em> the model and a later contact to <em>return</em> the update. The first contact starts its training and the second ends it. In this module each satellite’s contacts come at regular intervals. Real passes are uneven, but they can be computed from the orbit ahead of time, which is the main difference from phones, whose availability is random (Module 2, section 5).</p>
<div class="f">contacts of satellite k:        o_k,  o_k + g_k,  o_k + 2·g_k,  …
receive time (model arrives):   r_k = first contact at or after t₀
return time (update leaves):    u_k = first contact at or after r_k + τ
averaging (who is included):    w_global ← Σ over included k of (n_k / n) · w_k</div>
<p class="key"><b>Symbols.</b> <b>t₀</b>: the moment a round starts, which is when the server has finished the previous round and has a new model to send. Time is counted in hours from the start of the run. <b>g_k</b>: the <em>revisit gap</em>, the hours between satellite k’s contacts. <b>o_k</b>: the <em>offset</em>, the time of its first contact after the run starts. <b>τ</b>: <em>training time</em>, the hours satellite k needs on board to train after receiving the model. <b>n_k</b>: the number of images satellite k holds. <b>n</b>: the total number of images held by the satellites that are included. <b>Included</b>: the satellites whose update arrives in time under the rule that ends the round (section 2).</p>
<p class="cap"><b>Why a gap sets a floor.</b> A round starts at t₀. The model reaches satellite k at its next contact, somewhere between 0 and g_k hours later. If τ is shorter than the gap, the update leaves at the contact after that, one gap later. So even when the server waits as long as needed, a satellite with a 24-hour gap needs between 24 and 48 hours to take part in one round, and a satellite with a 2-hour gap needs between 2 and 4. The two contacts are separate because the model and the update both have to fit inside a window, and the algorithm sends first and receives later (Module 1, section 2). Whether a model fits inside one window is the question of Module 2, Lab 4, and here it is assumed to fit.</p>
</section>

<section class="box sec" id="rules" data-lv="1">
<h2>Three ways to end a round</h2>
<p class="cap" style="margin:0 0 8px">The server has to decide when a round is over. The choice is a rule, and it decides which satellites count. These are the three rules this module compares; the Intermediate level lets you try each one on a constellation of 12 satellites.</p>
<div class="loop l3">
<div><b>Wait for all</b>The server closes the round when the last update has arrived, so every satellite is included every round. The model sees all the data. A round lasts as long as the slowest satellite needs, which is between one and two of that satellite’s gaps when its training fits inside one gap, so a few rarely seen satellites set the pace for everyone.</div>
<div><b>Deadline D</b>The server closes the round D hours after it starts and averages the updates that have arrived by then. Rounds have a fixed, short length. A satellite whose receive and return contacts cannot both fit inside D is left out of every round, however many rounds are run, because its gap does not change.</div>
<div><b>First n</b>The server closes the round when the n-th update arrives and drops the rest (the extra clients that Module 1, section 2, mentions). Rounds are as quick as the n-th quickest satellite. The same quick satellites win round after round, so the same ones tend to be left out each time.</div>
</div>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on section 1 and the three rules. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Put one satellite’s part in a round in order</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which rule does each statement describe?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “Why can’t a satellite with a 24-hour revisit gap join a round that closes 12 hours after it starts?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> To take part, a satellite needs two contacts inside the round: one to receive the model and a later one to send its update back. With a 24-hour gap, the contact after the one that delivers the model comes 24 hours later, so its update always arrives after a 12-hour round has closed. Because its gap does not change, it is left out of every round, not just some.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said it needs one contact to receive the model and a later one to return the update.</label>
<label><input type="checkbox"> I compared the gap (24 hours) with the length of the round (12 hours).</label>
<label><input type="checkbox"> I said it is left out of every round, not just sometimes.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec" id="s2" data-lv="2">
<h2>2 One round, three ways to end it</h2>
<p class="cap" style="margin:0 0 8px">The server has to decide when a round is over, and the rule it picks decides which satellites count: <b>wait for all</b> closes when the last update arrives, a <b>deadline D</b> closes D hours after the start, and <b>first n</b> closes when the n-th update arrives (the Beginner level describes each). Pick a rule and move the sliders.</p>
<div class="ctl" role="group" aria-label="Rule for ending a round" style="margin:0 0 8px"><button type="button" id="pa" class="p">Wait for all</button><button type="button" id="pd">Deadline D</button><button type="button" id="pf">First n</button></div>
<svg id="tl" style="max-width:720px" viewBox="0 0 560 402" role="img" aria-label="Contact times of 12 satellites and how one round plays out"></svg>
<div class="lg" id="tll"></div>
<div class="two" style="margin-top:8px">
<div>
<div class="sl v"><label for="g2">Revisit gap of the rarely seen group</label><input id="g2" type="range" min="6" max="48" step="1" value="24" data-k="grare"><output></output></div>
<div class="sl v"><label for="t2">Training time τ</label><input id="t2" type="range" min="0.5" max="6" step="0.5" value="1" data-k="tau"><output></output></div>
<div class="sl v"><label for="d2">Deadline D</label><input id="d2" type="range" min="4" max="48" step="1" value="12" data-k="D"><output></output></div>
<div class="sl v"><label for="n2">First n of 12</label><input id="n2" type="range" min="3" max="12" step="1" value="9" data-k="nf"><output></output></div>
</div>
<div>
<div class="stats"><div><b id="inc">–</b><span>satellites included, of 12</span></div><div><b id="rl">–</b><span>round length</span></div></div>
<div class="lc" id="lcbox-m4tl">
<p><span class="lk">Try</span>Switch between <b>Wait for all</b>, <b>Deadline D</b> and <b>First n</b>. With the deadline, drag <b>D</b> from 4 to 48 hours. Then raise the <b>Revisit gap of the rarely seen group</b> and press <b>New contact pattern</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lcw-m4tl"><span id="lc-m4tl"></span> <span id="left"></span></span></p>
<p><span class="lk">Takeaway</span>The rule decides who counts. Waiting for all is slow because the round lasts as long as the slowest satellite’s gap. A deadline or first n is fast because it closes before the rarely seen satellites can report, and it leaves out the same satellites in every round.</p>
</div>

</div>
</div>
<p class="cap" style="margin-top:8px"><b>Reading the figure.</b> Each row is one satellite, in three groups by how often it passes the station: <em>often</em> (6 satellites, gaps near 2 hours), <em>sometimes</em> (3 satellites, gaps near 6 hours) and <em>rarely</em> (3 satellites, with the gap you set). Each satellite’s own gap is its group’s value times a random factor between 0.8 and 1.2, and its offset is random. Gray dots are contacts. The round starts at hour 0. The blue dot is when the model arrives at a satellite, and the green dot is when its update comes back. A red ring means the update would come back after the round has already ended, so that satellite is left out. The dashed line is when the server closes the round. <b>New contact pattern</b> draws new gaps and offsets. Training time τ only matters when it takes up a large part of the time the round allows. With the default 12-hour deadline, τ anywhere from 0.5 to 6 hours changes nothing, because every update still gets a contact in time. Shorten the deadline to about 4 to 6 hours and a τ of 2 to 4 hours starts to push even the often-seen satellites out of the round.</p>
<div class="ctl"><button type="button" id="ncp">New contact pattern</button></div>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The contact pattern and how one round is planned under each rule.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def make_contacts(grare, cs, stations=1):
    """Contact pattern cs: each gap is the group's gap times 0.8 to 1.2 (divided by the number of
    ground stations), and each offset is random within one gap."""
    r = rng(cs)
    base = [GFREQ, GMED, grare]
    g, o = [], []
    for k in range(K):
        gk = base[group(k)] * (0.8 + 0.4 * r()) / stations
        ok = r() * gk
        g.append(gk)
        o.append(ok)
    return {"g": g, "o": o}

def first_at(g, o, x):
    """The first contact at or after time x of a satellite with gap g and offset o."""
    return o if x &lt;= o else o + math.ceil((x - o) / g) * g

def round_plan(rule, c, t0, D, nf, tau):
    """rule: "all", "dl" (deadline D) or "first" (first nf updates), or your own function, which gets
    {t0, recv, ret, group, D, n, tau} and returns {"include": [...], "end": time, "weights": optional 12 numbers}."""
    recv = [first_at(c["g"][k], c["o"][k], t0) for k in range(K)]
    ret = [first_at(c["g"][k], c["o"][k], recv[k] + tau) for k in range(K)]
    wt = None
    if callable(rule):
        dec = rule({"t0": t0, "recv": list(recv), "ret": list(ret), "group": [group(k) for k in range(K)], "D": D, "n": nf, "tau": tau})
        end = dec["end"]
        P = [k for k in range(K) if k in dec["include"] and ret[k] &lt;= end]   # an update counts only if it is back by the end
        wt = dec.get("weights")
    elif rule == "all":
        end = max(ret)
        P = list(range(K))
    elif rule == "dl":
        end = t0 + D
        P = [k for k in range(K) if ret[k] &lt;= end]
    else:
        order = sorted(range(K), key=lambda k: (ret[k], k))
        P = order[:nf]
        end = ret[order[nf - 1]]
    return {"recv": recv, "ret": ret, "P": P, "end": end, "wt": wt}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-plan-state"></pre></details></div>
</section>

<section class="box sec" id="s3" data-lv="2">
<h2>3 Train through the contacts</h2>
<p class="cap" style="margin:0 0 8px" id="cur"></p>
<p class="cap" style="margin:0 0 8px">The same 12 satellites and contacts as section 2, now trained round after round from an untrained model, once with each rule. The curves are drawn against hours rather than rounds, because the clock is what contact windows change. Each satellite holds 50 images from the four classes of Module 3’s classification problem, and trains for E = 20 local steps with η = 0.5 each round, as in Module 3. The switch below decides whether a satellite’s data depends on how often it is seen. <b>On:</b> the six often-seen satellites hold classes A and B, the three sometimes-seen satellites hold class C, and the three rarely seen satellites hold class D. <b>Off:</b> every satellite holds a random mix of all four classes.</p>
<div class="two">
<div>
<svg id="cv" viewBox="0 0 380 230" role="img" aria-label="Test accuracy against hours for three ways of ending a round"></svg>
<div class="lg"><span><i style="background:var(--acc)"></i>Wait for all</span><span><i style="background:var(--c0)"></i>Deadline D</span><span><i style="background:var(--c3)"></i>First n</span></div>
</div>
<div>
<div class="sl v"><label for="d3">Deadline D</label><input id="d3" type="range" min="4" max="48" step="1" value="12" data-k="D"><output></output></div>
<div class="sl v"><label for="n3">First n of 12</label><input id="n3" type="range" min="3" max="12" step="1" value="9" data-k="nf"><output></output></div>
<div class="sl v"><label for="y3">Run length (days)</label><input id="y3" type="range" min="2" max="21" step="1" value="14" data-k="days"><output></output></div>
<div class="ctl" style="margin:10px 0 0"><label style="display:flex;gap:8px;align-items:center;font-size:14px;cursor:pointer"><input type="checkbox" id="tied" checked> Data depends on the orbit group</label></div>
</div>
</div>
<div class="scroll"><table class="wrap" id="tb" style="margin-top:10px"></table></div>
<div class="lc" id="lcbox-m4run">
<p><span class="lk">Try</span>Compare the three curves and the table. With the switch on, drag <b>Deadline D</b> up to 36 and then 48 hours and watch class D. Then turn off <b>Data depends on the orbit group</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v3"></span></p>
<p><span class="lk">Takeaway</span>Finishing more rounds is not the same as learning more. When the rarely seen satellites hold data nobody else has, a rule that leaves them out never learns it, however many rounds it completes. When the data does not depend on the orbit, the faster rules lose almost nothing.</p>
</div>

<p class="cap" style="margin-top:10px"><b>Accuracy of the final model on each class.</b> Same colors as the curves, one bar per rule.</p>
<svg id="pc" style="max-width:480px" viewBox="0 0 380 130" role="img" aria-label="Per-class accuracy of the final global model for each rule"></svg>
<div class="f">each included satellite k:   w_k ← train(w_global, own images)     (E = 20 steps, η = 0.5)
average:                     w_global ← Σ (n_k / n) · w_k                (over included k)
the round ends at:           all → the last u_k
                             deadline → t₀ + D
                             first n → the n-th smallest u_k
the next round starts where this one ended.</div>
<p class="key"><b>Symbols.</b> <b>D</b>: the deadline, in hours after a round starts. <b>n</b> (in “first n”): how many updates the server waits for, out of 12. <b>Run length</b>: how many days the clock runs; a round that would end after that is not counted. <b>Rounds finished</b>: rounds that closed before the run ended. This counts rounds, not learning: two rules can finish the same number of rounds and end at different accuracy, because each round averages only the satellites that were included (section 4). <b>Mean round length</b>: run time spent per finished round. <b>Hours to reach 80%</b>: the end time of the first round after which test accuracy is at least 80%. <b>Rounds joined</b>: for each group of satellites (often, sometimes or rarely seen), the average share of finished rounds in which one of its satellites was included. Test accuracy is measured on 1,000 fresh points, 250 per class, as in Module 3, where the best any classifier can do is about 87%.</p>
<p class="cap"><b>Reading the numbers.</b> Every curve is computed live by the code on this page. With the default sliders (rarely seen gap 24 hours, τ = 1 hour, D = 12 hours, n = 9, 14 days) and the switch on, waiting for all reached 80% after a median of 45 hours across ten different contact patterns (36 to 53 hours) and ended at about 87%. The deadline rule ended at about 67 to 68% and never reached 80%, and neither did first n with n = 9 (about 67%). With n = 6 the model ended near 47%. With the switch off, every rule ended near 86%, and the early-closing rules got there much sooner, with medians of 12 hours for the deadline rule, 10 for n = 9 and 4 for n = 6, against 45 for waiting for all. With 1,000 test points an accuracy carries about ±1 point of sampling noise.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Training round after round through the contacts, and the measures in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def make_data(tied):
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

def train(W0, data, E=NE, lr=LR):
    """E passes of full-batch gradient descent on the cross-entropy loss, starting from the global weights."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        grad, = torch.autograd.grad(F.cross_entropy(X @ W.T, y), W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def run_policy(rule, tied=True, grare=24, tau=1.0, D=12, nf=9, H=14 * 24, cs=21, stations=1):
    """Train round after round until the clock passes H hours. Each round averages the included
    satellites, weighted by their share of the included images (or by the rule's own weights)."""
    d = make_data(tied)
    c = make_contacts(grare, cs, stations)
    W = torch.zeros(C, 3)
    t0, pts, parts, lens = 0.0, [(0.0, accuracy(W, d["test"]))], [], []
    while True:
        p = round_plan(rule, c, t0, D, nf, tau)
        if p["end"] &gt; H or len(parts) &gt;= 5000:
            break
        size = (lambda k: p["wt"][k]) if p["wt"] else (lambda k: len(d["clients"][k][1]))
        n = 0.0
        for k in p["P"]:
            n += size(k)
        if p["P"] and n &gt; 0:
            W = sum(size(k) / n * train(W, d["clients"][k]) for k in p["P"])
        parts.append(p["P"])
        lens.append(p["end"] - t0)
        pts.append((p["end"], accuracy(W, d["test"])))
        t0 = p["end"]
    return {"pts": pts, "parts": parts, "lens": lens, "W": W, "rounds": len(parts), "test": d["test"]}

def hours_to(res, thr):
    """Hours until test accuracy first reaches thr (None if never)."""
    return next((t for t, a in res["pts"] if a &gt;= thr), None)

def share(res):
    """For each orbit group, the average share of finished rounds that included one of its satellites."""
    g, n = [0.0, 0.0, 0.0], [0, 0, 0]
    for k in range(K):
        cnt = sum(1 for P in res["parts"] if k in P)
        g[group(k)] += cnt / res["rounds"] if res["rounds"] else 0
        n[group(k)] += 1
    return [v / m for v, m in zip(g, n)]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-run-state"></pre></details></div>
</section>

<section class="box sec" id="s4" data-lv="2">
<h2>4 Why a fast round can be a biased round</h2>
<p class="cap" style="margin:0 0 8px">Closing a round early looks like a pure win: rounds are shorter, so the clock moves faster. Section 3 shows the catch. After each round the server averages only the satellites that were included, weighted by their share of the included images. The new model is therefore built from the included satellites’ data and nothing else.</p>
<div class="loop l3">
<div><b>Who is left out is not random</b>The satellites with the longest gaps are the ones that cannot finish inside a short deadline, and the same ones are slow in every round. So they are missing from every average, not from a few. A rarely seen satellite with a 24-hour gap never fits inside a 12-hour deadline. Phones are different. A server that samples clients at random leaves out a different set each round, and with suitable weights the sampled average equals the full average in expectation, so leaving clients out adds noise but no bias (X. Li et al., 2020). Leaving out the same satellites every round is not a sample: its bias never averages out.</div>
<div><b>The effect depends on the data</b>With the switch off, every satellite holds the same kind of images, so any included group teaches the model the same thing and leaving some out costs very little. With the switch on, class D lives only on the rarely seen satellites. If they never join, the model never sees class D, and its accuracy on that class falls to near zero in the bars above.</div>
<div><b>Speed, coverage, accuracy</b>Waiting for all gives coverage at the cost of time. A deadline or a small n gives time at the cost of coverage. Whether the cost shows up as lost accuracy depends on whether orbit and data are linked, which is the same question as Module 3 asked of label skew.</div>
</div>
<p class="cap" style="margin-top:8px"><b>Rounds are not the same as learning.</b> Two rules can finish the same number of rounds and still end at different accuracy, because each round teaches only what the included satellites hold. A deadline that lets some of the rarely seen satellites in on some rounds and not others teaches class D strongly in one round and weakly in the next, so the final accuracy depends on which kind of round came last. A round with none of them can also undo earlier teaching. In a separate test where all 12 satellites joined the first three rounds and the rarely seen ones were left out afterward, accuracy on class D fell from about 87% to 49%, 20%, 6% and then 0% over the next four rounds. The satellites that did join never held a D image, so each round of training pushed the model’s score for D down.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<p class="cap" style="margin-top:8px"><b>What the switch does and does not claim.</b> It shows both possible worlds side by side. In a real constellation, how strongly data depends on contact frequency is not known from this demo. A satellite that rarely passes one station may fly over very different ground, or it may not. The point is the mechanism: if the two are linked, early rounds will be biased, and if they are not, they will not.</p>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one thing and runs it on five contact patterns (1 to 5); the table shows medians and the chart shows pattern 1. Everything else stays at the defaults: rarely seen gap 24 hours, τ = 1 hour, 14 days, one ground station.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">A satellite has a 6-hour revisit gap and its first contact is at hour 1.5. A round starts at hour 4 and training takes τ = 1 hour. At what hour does its update leave (u<sub>k</sub>)?</label><input id="q1" type="number" step="any" inputmode="decimal"> h <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">The same satellite, in a round that starts at hour 0 with a deadline of D = 12 hours. How many hours after the start does its update arrive?</label><input id="q2" type="number" step="any" inputmode="decimal"> h <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="firstn">First n with data tied to the orbit: n = 6, 9 or 12</option><option value="untied">The three rules with the switch off</option><option value="stations">Deadline D = 12 h with 1, 2 or 3 ground stations</option></select></div>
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
    runs = [run_policy(rule, cs=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to(r, .8) for r in runs]
    reached = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sh = [share(r) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(reached) * 2 &gt; n else None,
            "reached80": len(reached), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "share_medians": [median([s[g] for s in sh]) for g in range(3)]}

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2

EXPERIMENTS = {
    "firstn": [("first", dict(nf=n)) for n in (6, 9, 12)],
    "untied": [(rule, dict(tied=False, nf=6)) for rule in ("all", "dl", "first")],
    "stations": [("dl", dict(stations=s)) for s in (1, 2, 3)],

def experiment(key):
    return [over_patterns(rule, **setting) for rule, setting in EXPERIMENTS[key]]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s5" data-lv="3">
<h2>5 What helps</h2>
<p class="cap" style="margin:0 0 8px">A constellation’s contacts can be computed from its orbits, so a server can plan around them instead of being surprised by them (Matthiesen et al., 2024). These are the common ideas. Each one is judged here by the question section 4 raised: does it keep the rarely seen satellites’ data in the model, and how long does that take? Unless a box says otherwise, the numbers are medians over contact patterns 1 to 5 with the studio’s defaults (rarely seen gap 24 hours, τ = 1 hour, data tied to the orbit, one ground station, 14 days). Waiting for all, the yardstick, reaches 80% after about 44 hours.</p>
<div class="loop l2">
<div><b>Plan the round from the orbit</b>The server can compute every satellite’s receive and return times before a round starts, so it can set the deadline from the orbit instead of guessing. A guess can look generous and still fail: a 24-hour deadline, equal to the rarely seen gap, never lets them in (class D 0%), because they need one to two gaps. At 36 hours they join some rounds (class D about 54%); at 48 hours almost every round (about 85%), which is no faster than waiting for all. Matthiesen et al. describe the same dilemma for a scheduler: include a satellite that may not finish and risk wasting its work, or wait for it and leave the others idle.</div>
<div><b>Select for coverage, not just speed</b>Close the round as soon as every orbit group has an update back, so the round is short but no class is missing. Coverage alone is not enough: with the usual n<sub>k</sub>/n weights one rarely seen satellite is a small share of the average, class D ends near 52% and 80% was reached within 14 days in only 3 of 5 patterns. Giving each group a fixed share of the average fixes that: 80% after about 32 hours, with class D near 86%. Both are example rules in the studio. The server must know what each satellite roughly holds, which is itself information about its data. Phone FL faces the same trade-off when it picks clients. Oort scores each client by how useful its data is, judged from its recent training loss, and by how fast it is, and reported reaching the target accuracy 1.2 to 14.1 times sooner than random selection (Lai et al., 2021).</div>
<div><b>Overlap the two contacts</b>Hand in the update and take the next model at the same pass, so a satellite never spends a whole gap just waiting for a model. The update then comes from an older model, which is staleness. Module 5 measures this on these same 12 satellites: FedSat, which works this way, settles at 80% after about 40 hours with class D near 87%, and after about 11 hours when each satellite also times its training to fit inside a pass (Razmi et al., 2022).</div>
<div><b>Let satellites relay for each other</b>With links between satellites in the same orbit, the satellite in view can carry the updates of its whole orbit, so a satellite no longer needs its own second pass. Links cannot reach an orbit that is out of view, so rounds still wait for each orbit’s window. In Module 7’s constellation, links cut the time to its training target from about 71 to about 41 hours with one ground station; Razmi et al. (2024) report up to about 50%.</div>
<div><b>Add ground stations</b>Each extra station adds contacts and shrinks every gap (in the studio, two stations halve them). Waiting for all then reaches 80% after about 22 hours with two stations, 15 with three and 11 with four. A 12-hour deadline gains nothing from a second station, because the rarely seen gap is still near 12 hours and their two contacts did not fit inside a round in any pattern; it first learns some of class D with three (about 58%) and with four reaches 80% after about 12 hours. It is the most direct fix and the most expensive; FedSpace, for example, assumes a network of 12 ground stations (So et al., 2022).</div>
<div><b>Stop waiting altogether</b>An asynchronous server applies each update when it arrives, so nobody delays anyone. How it combines them decides who is heard. Module 5 shows that mixing in every arrival with the same weight (FedAsync) lets the often-seen satellites dominate: it never settles at 80% and class D ends near 7%. Keeping one share per satellite (FedSat) keeps class D near 87%. With data not tied to the orbit both reach 80% after about 2 hours.</div>
</div>
<p class="cap" style="margin:8px 0 0">The common thread: a fix helps only if the rarely seen satellites’ data still reaches the average with enough weight. Speed bought by leaving them out shows up as a missing class when the data is tied to the orbit.</p>
</section>

<section class="box sec" id="s6" data-lv="3">
<h2>6 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>Contacts here are single moments that repeat at a fixed gap. Real contacts last minutes, differ in length, and are uneven, so the exact times will be off even though the logic (receive, train, return) holds.</li>
<li>The model and the update are assumed to fit inside one contact window each. Module 2, Lab 4, shows when that fails.</li>
<li>There is one ground station and no link failures. Packet loss would delay some updates (Module 2, Lab 3), and more stations would shorten the gaps.</li>
<li>The group gaps (about 2, 6 and a gap you set) and the group sizes are illustrative. They are not measurements of any constellation.</li>
<li>Training time τ is the same for every satellite. Satellites that train at different speeds are Module 6.</li>
<li>The learning problem is the small linear classifier of Module 3. The size of the accuracy loss in section 3 comes from that classifier and from the way classes are assigned to groups; the direction (speed against coverage) does not.</li>
<li>The averaging is plain FedAvg. Updates that arrive late and are still used are Module 5.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own constellation and round rule</h2>
<p class="cap" style="margin:0 0 4px">Choose the constellation, the data and the rule that ends each round, then run it. Each run uses contact patterns 1 to 5 and reports medians. It is judged against the same baseline: wait for all, one ground station, data tied to the orbit, rarely seen gap 24 hours, τ = 1 hour, 14 days.</p>
<div class="two">
<div>
<div class="sl w"><label for="stG">Rarely seen gap</label><input id="stG" type="range" min="6" max="48" value="24"><output id="stGo">24 h</output></div>
<div class="sl w"><label for="stT">Training time τ</label><input id="stT" type="range" min="0.5" max="6" step="0.5" value="1"><output id="stTo">1.0 h</output></div>
<div class="sl w"><label for="stSt">Ground stations</label><input id="stSt" type="range" min="1" max="4" value="1"><output id="stSto">1</output></div>
<div class="sl w"><label for="stY">Run length</label><input id="stY" type="range" min="2" max="21" value="14"><output id="stYo">14 d</output></div>
<div class="inl"><label><input type="checkbox" id="stTied" checked> Data depends on the orbit group (class D only on the rarely seen satellites)</label></div>
<p class="cap" style="margin:4px 0 0">Each extra ground station divides every revisit gap: two stations halve them.</p>
</div>
<div>
<div class="inl"><label for="stRule">Rule for ending a round</label><select id="stRule"><option value="all">Wait for all</option><option value="dl">Deadline D</option><option value="first">First n</option><option value="custom">Your own code (below)</option></select></div>
<div class="sl w"><label for="stD">Deadline D</label><input id="stD" type="range" min="4" max="48" value="12"><output id="stDo">12 h</output></div>
<div class="sl w"><label for="stN">First n of 12</label><input id="stN" type="range" min="3" max="12" value="9"><output id="stNo">9</output></div>
<p class="cap" style="margin:4px 0 0">D is used by the deadline rule and n by first n; your own code receives both.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: two stations"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="fair">One ground station, data tied to the orbit: reach 80% with class D at least 70%, in the fewest hours</option><option value="day">Data tied to the orbit: reach 80% within 24 hours with class D at least 70%, with the fewest ground stations</option><option value="untied">One ground station, data not tied to the orbit: reach 80% in the fewest hours</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: <b>accuracy</b> at the end of the run, <b>hours to 80%</b>, the accuracy on <b>class D</b> (the class only the rarely seen satellites hold when the data is tied), how often the <b>rarely seen</b> satellites joined, the number of <b>rounds</b>, and the number of <b>ground stations</b>. Every number is the median over 5 contact patterns.</p>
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
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your design have that effect, and would it still hold if contacts were uneven or the data were not tied to the orbit (section 6)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for ending a round</h2>
<p class="cap" style="margin:0">This is the body of the function the server calls at the start of every round. It sees when each satellite will receive the model and return its update, and decides who to wait for and when to close. It may also set its own weights for the average. Edit it, choose “Your own code” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="all">Start from wait for all</button><button type="button" data-ex="cover">Example: close when every group is back</button><button type="button" data-ex="coverw">Example: the same, with group weights</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (round) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code> (an example, <code>cover_balanced</code>, is below).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_design(design, rule):
    """design: tied, grare, tau, D, nf, days, stations. rule: "all", "dl", "first" or your own function."""
    return over_patterns(rule, tied=design["tied"], grare=design["grare"], tau=design["tau"], D=design["D"],
                         nf=design["nf"], H=design["days"] * 24, stations=design["stations"])

def over_patterns(rule, n=5, first=21, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians and ranges."""
    runs = [run_policy(rule, cs=first + i, **setting) for i in range(n)]
    fin = [r["pts"][-1][1] for r in runs]
    t80 = [hours_to(r, .8) for r in runs]
    reached = [t for t in t80 if t is not None]
    ca = [class_accuracy(r["W"], r["test"]) for r in runs]
    sh = [share(r) for r in runs]
    return {"finals": fin, "final_median": median(fin), "final_lo": min(fin), "final_hi": max(fin), "hours80": t80,
            "hours80_median": median([math.inf if t is None else t for t in t80]) if len(reached) * 2 &gt; n else None,
            "reached80": len(reached), "class_medians": [median([a[c] for a in ca]) for c in range(C)],
            "rounds": median([r["rounds"] for r in runs]), "share_medians": [median([s[g] for s in sh]) for g in range(3)]}

def cover_balanced(r):
    """An example of your own rule: close the round when every orbit group has an update back,
    then give the groups fixed shares of the average (often 1/2, sometimes 1/4, rarely 1/4)."""
    order = sorted(range(K), key=lambda i: (r["ret"][i], i))
    seen, end = set(), r["t0"]
    for i in order:
        seen.add(r["group"][i])
        end = r["ret"][i]
        if len(seen) == 3:
            break
    shares = [0.5, 0.25, 0.25]
    count = [sum(1 for i in range(K) if r["ret"][i] &lt;= end and r["group"][i] == g) for g in range(3)]
    weights = [shares[r["group"][i]] / count[r["group"][i]] if r["ret"][i] &lt;= end else 0.0 for i in range(K)]
    return {"include": list(range(K)), "end": end, "weights": weights}</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>A satellite joins a round only if it has a contact to receive the model and a later one to return the update. With a revisit gap g and training that fits inside one gap, that takes between one and two gaps.</li>
<li>The server must pick a rule for ending a round: wait for all, close at a deadline, or close after the first n updates. The rule decides which satellites count.</li>
<li>Rules that close early make rounds quicker but leave out the satellites with long gaps, the same ones every time.</li>
<li>Leaving satellites out costs accuracy only when they hold data the others lack. Then the model never learns it, as class D in the demo.</li>
<li>Contacts can be computed from orbits, so servers can plan, select for coverage, overlap contacts, relay through neighbors, or add stations. Each has a cost.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Apply</span>A satellite’s revisit gap is 24 hours and its training takes 1 hour. About how long does it need to take part in one round, counted from the moment the round starts?</div>
<button type="button" data-m="Not quite. The model first has to reach the satellite, which happens at its next contact, and the update can only leave at a contact after training.">About 1 hour</button>
<button type="button" data-m="Right. The model arrives between 0 and 24 hours after the start, and the update leaves one gap after that, so the total is between 24 and 48 hours.">Between 24 and 48 hours</button>
<button type="button" data-m="Not quite. It depends on when its first contact falls after the round starts, so it can be anywhere from one gap to two gaps.">Always exactly 24 hours</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Apply</span>A server closes every round 12 hours after it starts. A satellite has a 24-hour gap. What happens to it?</div>
<button type="button" data-m="Not quite. One contact could receive the model, but the update cannot leave until the next one, a full gap later. Two contacts never fit inside 12 hours.">It joins every second round</button>
<button type="button" data-m="Right. Receiving takes one contact and returning takes the next, at least a gap later, so its update always arrives after the 12-hour round has closed. It is left out of every round.">It is left out of every round</button>
<button type="button" data-m="Not quite. A contact inside the round is enough to receive the model, but not to return the update, which needs a second one.">It joins whenever one contact falls inside the round</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Analyze</span>In section 3, when did leaving the rarely seen satellites out of the rounds cost accuracy?</div>
<button type="button" data-m="Not quite. With the switch off, every rule ended near the same accuracy, because every satellite held the same kind of data.">Always</button>
<button type="button" data-m="Right. When class D lived only on those satellites, the model never saw it. When all satellites held a mix, the others taught the same thing and little was lost.">Only when they held data the others did not</button>
<button type="button" data-m="Not quite. Round length changes how quickly accuracy arrives, not whether a missing class can be learned.">Only when rounds were long</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Understand</span>With the “wait for all” rule, what decides how long a round lasts?</div>
<button type="button" data-m="Not quite. The server waits for every update, so one satellite’s gap matters more than the average.">The average gap of all the satellites</button>
<button type="button" data-m="Not quite. Deadline D belongs to the deadline rule. “Wait for all” has no clock; it ends when the last update arrives.">The deadline D, which the rule sets</button>
<button type="button" data-m="Right. The round ends when the last update arrives, so a few rarely seen satellites set the pace for everyone.">The slowest satellite: between one and two of its gaps</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Understand</span>With the “first n” rule, which satellites tend to be left out?</div>
<button type="button" data-m="Right. The same quick satellites win round after round, so the same ones tend to be left out each time. That is how a fast rule becomes a biased one.">The same slow satellites, round after round</button>
<button type="button" data-m="Not quite. The contact pattern does not change from round to round, so the quickest n are mostly the same ones every time.">A different random set each round</button>
<button type="button" data-m="Not quite. That is “wait for all.” First n closes at the n-th update and drops the rest.">None, because the server waits until everyone has reported</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>With the default 12-hour deadline, you change the training time τ from 0.5 hours to 6 hours. What happens to who is included?</div>
<button type="button" data-m="Not quite. That needs a much shorter deadline, about 4 to 6 hours, with τ of 2 to 4 hours. At D = 12 hours they still get a contact in time.">The often-seen satellites start to be left out</button>
<button type="button" data-m="Not quite. The rarely seen satellites are out because of their gap, not their training time, so a different τ does not bring them in.">Every satellite is included, even the rarely seen ones</button>
<button type="button" data-m="Right. At the default deadline every update that could make it still gets a contact in time. τ matters only when it takes up a large part of the time the round allows.">Nothing changes</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Remember</span>With the switch on and the default sliders (n = 9, 14 days), which rule reached 80% accuracy?</div>
<button type="button" data-m="Not quite. It ended at about 67 to 68% and never reached 80%, because class D never reached the model.">The deadline rule, because its rounds are short</button>
<button type="button" data-m="Not quite. It ended at about 67% and also never reached 80%. It drops the same slow satellites.">First n with n = 9, which is the fastest to close</button>
<button type="button" data-m="Right. It is the only rule that includes the rarely seen satellites that hold class D, so it was the only one to reach 80%, ending near 87%.">Only wait for all, after a median of about 45 hours</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Understand</span>Section 3 draws the accuracy curves against hours instead of rounds. Why?</div>
<button type="button" data-m="Right. A rule with short rounds finishes many more of them, so comparing at equal rounds would hide the very thing the orbit changes.">Because the clock is what contact windows change, and rounds can differ greatly in length</button>
<button type="button" data-m="Not quite. They do not. Rounds closed early are much shorter than rounds that wait for the slowest satellite.">Because the rules all finish the same number of rounds</button>
<button type="button" data-m="Not quite. The reason is not readability. Rounds are not comparable between rules: a round under “wait for all” is much longer.">Because hours are easier to read than rounds</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Evaluate</span>With one ground station and data tied to the orbit, a team needs a model that knows every class, sooner than waiting for all. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. The rarely seen satellites never fit two contacts inside 12 hours, so class D is never learned (about 0% in section 3).">A 12-hour deadline</button>
<button type="button" data-m="Not quite. One rarely seen satellite then carries only a small share of the average, so in the design studio class D stayed near 50% and the model needed about two weeks to reach 80%.">Close when every orbit group has an update back, and keep the usual n_k / n weights</button>
<button type="button" data-m="Right. In the design studio this reached 80% after a median of about 32 hours, against about 44 for waiting for all, with class D near 86%. It needs the server to know each satellite’s group and roughly what it holds, which section 5 notes can itself leak information.">Close when every orbit group has an update back, and give the groups fixed shares of the average</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<p class="key" style="margin-top:16px">Next in the series: Module 5, staleness and scheduling, where updates that arrive late are still used.</p>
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

/* ---------- Module 4 simulation: contacts, round rules, training through the contacts ---------- */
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
function logits(w, q) {
  /* The model of Module 3: a linear softmax classifier, [wx, wy, b] for each of 4 classes. */
  var z = [], m = -1e9, c;
  for (c = 0; c < C; c++) { var v = w[c * 3] * q.x + w[c * 3 + 1] * q.y + w[c * 3 + 2]; z.push(v); if (v > m) m = v; }
  var s = 0;
  for (c = 0; c < C; c++) { z[c] = Math.exp(z[c] - m); s += z[c]; }
  for (c = 0; c < C; c++) z[c] /= s;
  return z;                                                // class probabilities
}
function acc(w, d) {
  var a = 0;
  d.forEach(function (q) { var p = logits(w, q), b = 0; for (var c = 1; c < C; c++) if (p[c] > p[b]) b = c; if (b == q.c) a++; });
  return a / d.length;
}
function classAcc(w, d) {
  var a = [0, 0, 0, 0], n = [0, 0, 0, 0];
  d.forEach(function (q) { var p = logits(w, q), b = 0; for (var c = 1; c < C; c++) if (p[c] > p[b]) b = c; n[q.c]++; if (b == q.c) a[q.c]++; });
  return a.map(function (v, i) { return n[i] ? v / n[i] : null; });
}
function train(w0, d, E, lr, mu, g) {
  /* Local training: E passes of full-batch gradient descent on the cross-entropy loss (as in Module 3). */
  var w = w0.slice();
  for (var e = 0; e < E; e++) {
    var gr = new Array(C * 3).fill(0);
    d.forEach(function (q) {
      var p = logits(w, q);
      for (var c = 0; c < C; c++) {
        var r = p[c] - (q.c == c ? 1 : 0);                 // probability minus the one-hot label
        gr[c * 3] += r * q.x; gr[c * 3 + 1] += r * q.y; gr[c * 3 + 2] += r;
      }
    });
    for (var k = 0; k < C * 3; k++) {
      var gg = gr[k] / d.length;
      if (mu) gg += mu * (w[k] - g[k]);
      w[k] -= lr * gg;
    }
  }
  return w;
}
var C = 4, K = 12, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0, NE = 20, LR = .5, GMED = 6, GFREQ = 2;
function pt(c, r) { return { x: CEN[c][0] + gauss(r) * SD, y: CEN[c][1] + gauss(r) * SD, c: c }; }
/* Satellites 1-6 are seen often, 7-9 sometimes, 10-12 rarely. */
function grp(k) { return k < 6 ? 0 : (k < 9 ? 1 : 2); }
/* With the switch on: often-seen satellites hold A or B, sometimes-seen hold C, rarely seen hold D. */
function satClass(k) { return k < 6 ? k % 2 : (k < 9 ? 2 : 3); }
function makeData(tied) {
  /* 50 images per satellite; tied = the class depends on the orbit group, otherwise a random mix. */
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
function makeContacts(grare, cs, stations) {
  /* Contact pattern cs: each satellite's gap g_k is its group's gap times 0.8 to 1.2, and its offset o_k is random.
     stations > 1 divides every gap (more ground stations, more contacts). */
  var r = rng(cs), base = [GFREQ, GMED, grare], g = [], o = [], k, f = stations || 1;
  for (k = 0; k < K; k++) { var gk = base[grp(k)] * (0.8 + 0.4 * r()) / f, ok = r() * gk; g.push(gk); o.push(ok); }
  return { g: g, o: o };
}
/* The first contact at or after time x of a satellite with gap g and offset o. */
function firstAt(g, o, x) { return x <= o ? o : o + Math.ceil((x - o) / g) * g; }
function roundPlan(pol, c, t0, D, nf, tau) {
  /* One round that starts at t0: when each satellite receives the model and returns its update,
     who is included and when the round ends. pol: 'all' | 'dl' | 'first', or a function (your own rule). */
  var recv = [], ret = [], k;
  for (k = 0; k < K; k++) { recv.push(firstAt(c.g[k], c.o[k], t0)); ret.push(firstAt(c.g[k], c.o[k], recv[k] + tau)); }
  var P = [], end;
  if (typeof pol == 'function') {                          // your own rule decides who is in and when the round closes
    var dec = pol({ t0: t0, recv: recv.slice(), ret: ret.slice(), group: recv.map(function (_, i) { return grp(i); }), D: D, n: nf, tau: tau });
    if (!dec || !Array.isArray(dec.include) || typeof dec.end != 'number' || !isFinite(dec.end) || dec.end <= t0)
      throw new Error('The rule must return { include: [satellite numbers 0 to 11], end: a time after t0 }.');
    dec.include.forEach(function (i) { if (!(i >= 0 && i < K && i === Math.floor(i))) throw new Error('Satellite numbers run from 0 to 11.'); });
    end = dec.end;
    for (k = 0; k < K; k++) if (dec.include.indexOf(k) >= 0 && ret[k] <= end) P.push(k);   // an update counts only if it is back by the end
    if (dec.weights) {                                     // optional: your own weights instead of n_k / n
      if (dec.weights.length !== K || !dec.weights.every(function (x) { return typeof x === 'number' && x >= 0 && isFinite(x); }))
        throw new Error('weights must be 12 numbers, 0 or more, one per satellite.');
      var wt = dec.weights.slice();
    }
  } else if (pol == 'all') { end = Math.max.apply(null, ret); for (k = 0; k < K; k++) P.push(k); }
  else if (pol == 'dl') { end = t0 + D; for (k = 0; k < K; k++) if (ret[k] <= end) P.push(k); }
  else {
    var ord = [];
    for (k = 0; k < K; k++) ord.push(k);
    ord.sort(function (a, b) { return ret[a] - ret[b] || a - b; });
    P = ord.slice(0, nf); end = ret[ord[nf - 1]];
  }
  return { recv: recv, ret: ret, P: P, end: end, wt: wt || null };
}
function runPolicy(pol, o) {
  /* Train round after round until the clock passes o.H hours. Each round averages the included satellites,
     weighted by their share of the included images. */
  var d = makeData(o.tied), c = makeContacts(o.grare, o.cs, o.stations), W = new Array(C * 3).fill(0), t0 = 0,
      pts = [[0, acc(W, d.test)]], parts = [], lens = [], guard = 0;
  for (;;) {
    var p = roundPlan(pol, c, t0, o.D, o.nf, o.tau);
    if (p.end > o.H || ++guard > 5000) break;
    if (p.P.length) {
      var n = 0, j, size = function (k) { return p.wt ? p.wt[k] : d.cl[k].length; };   // weight: n_k, or your own
      p.P.forEach(function (k) { n += size(k); });
      if (n > 0) {
        var ng = new Array(C * 3).fill(0);
        p.P.forEach(function (k) { var w = train(W, d.cl[k], NE, LR, 0, W), f = size(k) / n; for (j = 0; j < C * 3; j++) ng[j] += f * w[j]; });
        W = ng;
      }
    }
    parts.push(p.P); lens.push(p.end - t0); pts.push([p.end, acc(W, d.test)]); t0 = p.end;
  }
  return { pts: pts, parts: parts, lens: lens, W: W, rounds: parts.length, test: d.test };
}
/* Hours until test accuracy first reaches thr (null if never). */
function hoursTo(res, thr) { for (var i = 0; i < res.pts.length; i++) if (res.pts[i][1] >= thr) return res.pts[i][0]; return null; }
function share(res) {
  /* For each orbit group, the average share of finished rounds that included one of its satellites. */
  var g = [0, 0, 0], n = [0, 0, 0], k;
  for (k = 0; k < K; k++) {
    var cnt = 0;
    res.parts.forEach(function (P) { if (P.indexOf(k) >= 0) cnt++; });
    g[grp(k)] += res.rounds ? cnt / res.rounds : 0; n[grp(k)]++;
  }
  return g.map(function (v, i) { return v / n[i]; });
}
/* A run summarized over several contact patterns (cs = first, first + 1, ...): medians and ranges. */
function median(a) { var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
function overPatterns(pol, o, n, first) {
  var runs = [];
  for (var i = 0; i < n; i++) { var oo = {}, k; for (k in o) oo[k] = o[k]; oo.cs = first + i; runs.push(runPolicy(pol, oo)); }
  var fin = runs.map(function (r) { return r.pts[r.pts.length - 1][1]; }), t80 = runs.map(function (r) { return hoursTo(r, .8); }),
      reached = t80.filter(function (t) { return t !== null; }),
      ca = runs.map(function (r) { return classAcc(r.W, r.test); }),
      sh = runs.map(share);
  return {
    runs: runs, finals: fin, finalMedian: median(fin), finalLo: Math.min.apply(null, fin), finalHi: Math.max.apply(null, fin),
    hours80: t80, hours80Median: reached.length * 2 > n ? median(t80.map(function (t) { return t === null ? Infinity : t; })) : null, reached80: reached.length,
    classMedians: [0, 1, 2, 3].map(function (c) { return median(ca.map(function (a) { return a[c]; })); }),
    rounds: median(runs.map(function (r) { return r.rounds; })),
    shareMedians: [0, 1, 2].map(function (g) { return median(sh.map(function (s) { return s[g]; })); })
  };
}

/* ---------- Module 4: levels, activities, experiments, design studio, developer view ---------- */
var M4N = ['A', 'B', 'C', 'D'], M4G = ['often', 'sometimes', 'rarely'];

/* ----- Beginner: remember and understand ----- */
function m4Beginner() {
  var DEFS = ['The few minutes when a satellite can send or receive through the ground station',
              'The hours between one satellite’s contacts', 'When a satellite’s first contact happens after the run starts',
              'The hours a satellite needs on board to train after receiving the model', 'The moment the server has a new model to send',
              'A satellite whose update arrives in time under the rule that ends the round'];
  var h = 'Reread the Symbols paragraph in section 1.';
  quizSel('bmatch', [
    { q: '<b>Contact window</b>', opts: DEFS, a: 0, why: 'Between windows the satellite cannot hear the server or answer it.', hint: h },
    { q: '<b>Revisit gap g<sub>k</sub></b>', opts: DEFS, a: 1, why: 'It sets a floor on how long a satellite needs to take part in a round.', hint: h },
    { q: '<b>Offset o<sub>k</sub></b>', opts: DEFS, a: 2, why: 'Its contacts then come at o_k, o_k + g_k, o_k + 2·g_k and so on.', hint: h },
    { q: '<b>Training time τ</b>', opts: DEFS, a: 3, why: 'The update can leave only at a contact after training ends.', hint: h },
    { q: '<b>Round start t₀</b>', opts: DEFS, a: 4, why: 'It is when the previous round has closed.', hint: h },
    { q: '<b>Included</b> satellite', opts: DEFS, a: 5, why: 'Only included satellites count in the average.', hint: h }
  ], function () { mark(1, 'match'); });
  var pos = ['First', 'Second', 'Third', 'Fourth', 'Fifth'], ho = 'Use the four formula lines in section 1 and the averaging step.';
  quizSel('border', [
    { q: 'The satellite trains on board for τ hours', opts: pos, a: 2, why: 'It can train between contacts.', hint: ho },
    { q: 'The server averages the included updates', opts: pos, a: 4, why: 'That ends the round.', hint: ho },
    { q: 'The server has a new model, and the round starts at t₀', opts: pos, a: 0, why: 'Time is counted from here.', hint: ho },
    { q: 'At the first contact at or after r<sub>k</sub> + τ, the update leaves (u<sub>k</sub>)', opts: pos, a: 3, why: 'A second, later contact is needed to return the update.', hint: ho },
    { q: 'At the satellite’s next contact, the model arrives (r<sub>k</sub>)', opts: pos, a: 1, why: 'Anywhere from 0 to one gap after the start.', hint: ho }
  ], function () { mark(1, 'order'); });
  var R = ['Wait for all', 'Deadline D', 'First n'], hr = 'Compare the three boxes under “Three ways to end a round”.';
  quizSel('bclass', [
    { q: 'Every satellite is included in every round.', opts: R, a: 0, why: 'The server waits for the last update.', hint: hr },
    { q: 'Every round lasts the same number of hours.', opts: R, a: 1, why: 'The server closes D hours after the start.', hint: hr },
    { q: 'The round closes when a set number of updates has arrived.', opts: R, a: 2, why: 'The rest are dropped.', hint: hr },
    { q: 'A few rarely seen satellites set the pace for everyone.', opts: R, a: 0, why: 'The slowest satellite decides when the round ends.', hint: hr },
    { q: 'A satellite whose two contacts never fit inside the round is left out of every round.', opts: R, a: 1, why: 'Its gap does not change from round to round.', hint: hr },
    { q: 'The same quick satellites win round after round.', opts: R, a: 2, why: 'The contact pattern repeats, so the quickest n are mostly the same.', hint: hr }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
var M4BASE = { tied: true, grare: 24, tau: 1, D: 12, nf: 9, days: 14, stations: 1 };
function m4Setting(x) { var o = {}, k; for (k in M4BASE) o[k] = M4BASE[k]; for (k in x) o[k] = x[k]; o.H = o.days * 24; return o; }
function m4Hours(t) { return t === null ? 'not reached' : Math.round(t) + ' h'; }
function m4Exp(names, list, pickCorrect, verdict, why) {
  var res = list.map(function (x) { return overPatterns(x[0], m4Setting(x[1]), 5, 21); }), cols = ['--c0', '--acc', '--c1'], H = 14 * 24;
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], step: true, xend: H, pts: r.runs[0].pts }; }),
    chart: { x0: 0, x1: H, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, 48, 96, 144, 192, 240, 288, 336], xlab: 'hours (contact pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } },
    head: ['Setting', 'Final accuracy', 'Hours to 80%', 'Rounds finished', 'Rarely seen joined', 'Class D'],
    rows: res.map(function (r, i) {
      return [dot(cols[i]) + names[i], pc(r.finalMedian), m4Hours(r.hours80Median), String(r.rounds), pc(r.shareMedians[2], 0), pc(r.classMedians[3], 0)];
    }),
    correct: pickCorrect(res), verdict: verdict(res), why: why,
    live: res.map(function (r, i) { return { setting: names[i], finalMedian: r.finalMedian, hoursTo80: r.hours80, roundsMedian: r.rounds, roundsJoinedByGroup: r.shareMedians, classMedians: r.classMedians }; })
  };
}
var M4EXP = {
  firstn: { q: 'With data tied to the orbit, which n reaches 80% accuracy within 14 days?', opts: ['n = 6', 'n = 9', 'n = 12 (the same as waiting for all)', 'None of them'],
    run: function () {
      var names = ['n = 6', 'n = 9', 'n = 12'];
      return m4Exp(names, [6, 9, 12].map(function (n) { return ['first', { nf: n }]; }),
        function (res) { var w = []; res.forEach(function (r, i) { if (r.hours80Median !== null) w.push(i); }); return w.length ? w : [3]; },
        function (res) { var w = names.filter(function (_, i) { return res[i].hours80Median !== null; }); return w.length ? w.join(' and ') + ' reached 80% (median of 5 contact patterns).' : 'No setting reached 80%.'; },
        'Under first n the same quick satellites win every round. With n = 6 or 9 the server closes before any rarely seen satellite returns, so class D, which only they hold, never reaches the model and accuracy stalls near 47% or 67%. Only n = 12, which is waiting for all, includes them, so it is the only setting to reach 80%. Closing early buys speed by giving up coverage.');
    } },
  untied: { q: 'With the switch off (every satellite holds a random mix of classes), which rule reaches 80% soonest?', opts: ['Wait for all', 'Deadline D = 12 h', 'First n = 6', 'No difference'],
    run: function () {
      var names = ['Wait for all', 'Deadline D = 12 h', 'First n = 6'];
      return m4Exp(names, [['all', { tied: false, nf: 6 }], ['dl', { tied: false, nf: 6 }], ['first', { tied: false, nf: 6 }]],
        function (res) {
          var t = res.map(function (r) { return r.hours80Median === null ? Infinity : r.hours80Median; }), m = Math.min.apply(null, t),
              w = []; t.forEach(function (v, i) { if (v - m <= 1) w.push(i); });
          return w.length === 3 ? [3] : w;
        },
        function (res) { var t = res.map(function (r) { return r.hours80Median === null ? Infinity : r.hours80Median; }), i = t.indexOf(Math.min.apply(null, t)); return names[i] + ' got there first (median of 5 contact patterns).'; },
        'With the switch off every satellite holds a random mix of all four classes, so any group of satellites teaches the model the same thing. Leaving the rarely seen satellites out costs almost no accuracy, and the rule that closes soonest gets there first: first n = 6 in about 4 hours, against about 12 for the deadline and about 44 for waiting for all (medians over five contact patterns).');
    } },
  stations: { q: 'With a 12-hour deadline and data tied to the orbit, how many ground stations does it take before class D is learned (above 50%)?', opts: ['1', '2', '3', 'More than 3'],
    run: function () {
      var names = ['1 station', '2 stations', '3 stations'];
      return m4Exp(names, [1, 2, 3].map(function (s) { return ['dl', { stations: s }]; }),
        function (res) { for (var i = 0; i < 3; i++) if (res[i].classMedians[3] > .5) return [i]; return [3]; },
        function (res) { for (var i = 0; i < 3; i++) if (res[i].classMedians[3] > .5) return 'Class D was first learned with ' + names[i] + '.'; return 'Class D was not learned with 1 to 3 stations.'; },
        'Each ground station adds contacts, which divides every revisit gap. A rarely seen satellite needs two contacts inside the 12-hour round, one to receive and one to return. With one station its gap is about 24 hours and with two about 12, so its update arrives after the round has closed. With three stations the gap is about 8 hours, some rounds include it, and class D is finally learned. A deadline helps only a satellite whose two contacts fit inside it, so the fix is more contacts or a deadline of up to two of its gaps (section 5).');
    } }
};
function m4Intermediate() {
  numPair({ id: 'q1', ans: 13.5, tol: 0.05, right: 'Its contacts are at 1.5, 7.5, 13.5 and so on. The model arrives at the first contact at or after hour 4, which is 7.5. Training ends at 8.5, and the next contact is 13.5.',
            hint: 'List its contacts (1.5, 7.5, 13.5, …), find the first at or after the start, add τ, then find the next contact.' },
          { id: 'q2', ans: 7.5, tol: 0.05, right: 'The model arrives at 1.5, training ends at 2.5, and the update leaves at the next contact, 7.5. That is inside the 12-hour deadline, so the satellite is included.',
            hint: 'The first contact at or after hour 0 is 1.5; add τ = 1, then find the next contact.' }, 2, 'calc');
  initPredict({ exps: M4EXP });
  quizSel('bill', [
    { q: 'Section 3, switch on: the deadline rule’s accuracy on class D is near 0%. Which chain explains it?',
      opts: ['The rarely seen satellites never return in time, they hold all of class D, so no average ever includes class D', 'Class D is harder to learn than the others', 'Short rounds leave too little training time'],
      a: 0, why: 'Who is left out is not random: the same slow satellites miss every round.', hint: 'See “Who is left out is not random” in section 4.' },
    { q: 'Two rules finish about the same number of rounds but end at different accuracy. Why?',
      opts: ['Each round teaches only what the included satellites hold', 'One rule uses more local epochs', 'The test set changes between rules'],
      a: 0, why: 'Rounds are not the same as learning.', hint: 'See “Rounds are not the same as learning” in section 4.' },
    { q: 'Under wait for all, why does a round last between one and two of the slowest satellite’s gaps?',
      opts: ['The model reaches it 0 to one gap after the start, and the update leaves one gap later', 'Training takes a full gap', 'The server waits two gaps on purpose'],
      a: 0, why: 'Receiving and returning need two separate contacts.', hint: 'See “Why a gap sets a floor” in section 1.' },
    { q: 'With the switch off, the early-closing rules reach 80% much sooner. Why does leaving satellites out cost so little there?',
      opts: ['Every satellite holds the same kind of data, so any included group teaches the same thing', 'The rarely seen satellites hold no data', 'First n includes every satellite anyway'],
      a: 0, why: 'Coverage matters only when the left-out satellites hold something the others lack.', hint: 'See “The effect depends on the data” in section 4.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
function m4Read() {
  return { tied: $('stTied').checked, grare: +$('stG').value, tau: +$('stT').value, D: +$('stD').value, nf: +$('stN').value,
           days: +$('stY').value, stations: +$('stSt').value };
}
/* One design, run on contact patterns 1 to 5: the studio's measure of a run. */
function m4RunDesign(d, rule) {
  var o = { tied: d.tied, grare: d.grare, tau: d.tau, D: d.D, nf: d.nf, H: d.days * 24, stations: d.stations };
  return overPatterns(rule, o, 5, 21);
}
function m4Diff(d, rule) {
  var x = [], B = M4BASE;
  x.push({ all: 'wait for all', dl: 'deadline ' + d.D + ' h', first: 'first ' + d.nf + ' of 12', custom: 'your own rule' }[rule]);
  if (!d.tied) x.push('data not tied to orbit');
  if (d.grare !== B.grare) x.push('rare gap ' + d.grare + ' h');
  if (d.tau !== B.tau) x.push('τ = ' + d.tau.toFixed(1) + ' h');
  if (d.stations !== 1) x.push(d.stations + ' ground stations');
  if (d.days !== B.days) x.push(d.days + ' days');
  return x.join('; ');
}
function m4Notes(r, b) {
  var d = r.design, n = [], gap = d.grare / d.stations;
  n.push('Accuracy: ' + pc(r.finalMedian) + ' at the end, the median of 5 contact patterns (' + pc(r.finalLo) + ' to ' + pc(r.finalHi) + '). The baseline ended at ' + pc(b.finalMedian) + '.');
  n.push('Speed: ' + (r.hours80Median === null ? 'it reached 80% in only ' + r.reached80 + ' of 5 contact patterns' : 'it reached 80% after a median of ' + Math.round(r.hours80Median) + ' hours') +
    ' (baseline: ' + m4Hours(b.hours80Median) + ').');
  n.push('Coverage: the rarely seen satellites joined ' + pc(r.shareMedians[2], 0) + ' of rounds, and class D ended at ' + pc(r.classMedians[3], 0) + '.' +
    (d.tied ? ' With the switch on, class D lives only on those satellites, so the two numbers move together.' : ' With the switch off every satellite holds every class, so leaving some out costs little.'));
  n.push('Rounds: a median of ' + r.rounds + ' rounds finished in ' + d.days + ' days. More rounds do not mean more learning if each round leaves out the same data.');
  if (d.stations > 1) n.push('Ground stations: ' + d.stations + ' stations divide every gap by ' + d.stations + ', so the rarely seen gap is about ' + gap.toFixed(0) + ' hours. More stations are the direct fix and the expensive one.');
  if (r.rule === 'dl') n.push('Deadline: a rarely seen satellite needs two contacts, about ' + gap.toFixed(0) + ' hours apart, inside ' + d.D + ' hours, which ' + (gap < d.D ? 'happens in some rounds.' : 'cannot happen, so it is left out every round.'));
  if (r.rule === 'first') n.push('First n: the same quick satellites win round after round' + (d.nf < 12 ? ', so the ' + (12 - d.nf) + ' slowest are usually the ones left out.' : '; with n = 12 this is waiting for all.'));
  if (r.rule === 'dl' && d.tau >= d.D / 3) n.push('Training time: τ = ' + d.tau.toFixed(1) + ' h takes up a large part of the ' + d.D + '-hour round, which pushes even often-seen satellites out.');
  if (r.rule === 'custom') n.push('Rule: your own code decided who was included and when each round closed' + (r.code && /weights/.test(r.code) ? ', and set the weights of the average.' : '; the average used each satellite’s share of the images.'));
  return n;
}
function m4StudioChart(runs) {
  var H = Math.max.apply(null, runs.map(function (r) { return r.design.days * 24; })), step = H <= 72 ? 12 : H <= 168 ? 24 : H <= 336 ? 48 : 72, xt = [];
  for (var t = 0; t <= H; t += step) xt.push(t);
  var ser = runs.map(function (r) { return { name: r.name, col: r.col, step: true, xend: r.design.days * 24, w: r.base ? 2 : 2.5, dash: r.base ? 1 : 0, pts: r.runs[0].pts }; });
  lineChart('stc', ser, { x0: 0, x1: H, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: xt, xlab: 'hours (contact pattern 1)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('stl', ser);
}
var M4EX = {
  all: '// round: { t0, recv[12], ret[12], group[12], D, n, tau }\n//   recv[k]: when satellite k receives the model; ret[k]: when its update is back\n//   group[k]: 0 often seen, 1 sometimes, 2 rarely\n// return { include: [satellite numbers 0 to 11], end: the time the round closes }\n// (optional) weights: 12 numbers to use instead of each satellite\'s share of the images\nvar all = round.ret.map(function (t, k) { return k; });\nreturn { include: all, end: Math.max.apply(null, round.ret) };',
  cover: '// Close as soon as every orbit group has at least one update back.\nvar order = round.ret.map(function (t, k) { return k; })\n  .sort(function (a, b) { return round.ret[a] - round.ret[b] || a - b; });\nvar seen = [false, false, false], end = round.t0;\nfor (var j = 0; j < order.length; j++) {\n  var k = order[j];\n  seen[round.group[k]] = true;\n  end = round.ret[k];\n  if (seen[0] && seen[1] && seen[2]) break;\n}\nreturn { include: order, end: end };',
  coverw: '// As "cover", then give the orbit groups fixed shares of the average\n// (often 1/2, sometimes 1/4, rarely 1/4), split among their included satellites.\nvar order = round.ret.map(function (t, k) { return k; })\n  .sort(function (a, b) { return round.ret[a] - round.ret[b] || a - b; });\nvar seen = [false, false, false], end = round.t0;\nfor (var j = 0; j < order.length; j++) {\n  var k = order[j];\n  seen[round.group[k]] = true;\n  end = round.ret[k];\n  if (seen[0] && seen[1] && seen[2]) break;\n}\nvar share = [0.5, 0.25, 0.25], count = [0, 0, 0];\nround.ret.forEach(function (t, k) { if (t <= end) count[round.group[k]]++; });\nvar weights = round.ret.map(function (t, k) {\n  return t <= end ? share[round.group[k]] / count[round.group[k]] : 0;\n});\nreturn { include: order, end: end, weights: weights };'
};
function m4Studio() {
  [['stG', 'stGo', function (x) { return x + ' h'; }], ['stT', 'stTo', function (x) { return x.toFixed(1) + ' h'; }], ['stSt', 'stSto', function (x) { return x; }],
   ['stY', 'stYo', function (x) { return x + ' d'; }], ['stD', 'stDo', function (x) { return x + ' h'; }], ['stN', 'stNo', function (x) { return x; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  var bi = 'Built-in rule: see round_plan in the PyTorch file at the top of the page, branch ';
  initStudio({
    read: m4Read, baseline: M4BASE, baseName: 'Baseline (wait for all)', baseRule: 'all',
    run: function (d, rule) { return m4RunDesign(d, rule.fn); },
    rules: { all: { fn: 'all', src: bi + '"all": the round ends when the last update is back.' }, dl: { fn: 'dl', src: bi + '"dl": the round ends at t0 + D.' },
             first: { fn: 'first', src: bi + '"first": the round ends when the n-th update is back.' } },
    codeArgs: ['round'], examples: M4EX, diff: m4Diff,
    columns: [{ h: 'Final accuracy', f: function (r) { return pc(r.finalMedian); } }, { h: 'Hours to 80%', f: function (r) { return m4Hours(r.hours80Median); } },
              { h: 'Class D', f: function (r) { return pc(r.classMedians[3], 0); } }, { h: 'Rarely seen joined', f: function (r) { return pc(r.shareMedians[2], 0); } },
              { h: 'Rounds', f: function (r) { return String(r.rounds); } }, { h: 'Stations', f: function (r) { return String(r.design.stations); } }],
    goals: {
      fair: { met: function (r) { var d = r.design; return d.stations === 1 && d.tied && r.hours80Median !== null && r.classMedians[3] >= .7; },
              cost: function (r) { return r.hours80Median; }, costText: function (r) { return Math.round(r.hours80Median) + ' hours to 80%'; } },
      day: { met: function (r) { var d = r.design; return d.tied && r.hours80Median !== null && r.hours80Median <= 24 && r.classMedians[3] >= .7; },
             cost: function (r) { return r.design.stations + r.hours80Median / 1000; }, costText: function (r) { return r.design.stations + ' station' + (r.design.stations > 1 ? 's' : '') + ', ' + Math.round(r.hours80Median) + ' hours'; } },
      untied: { met: function (r) { var d = r.design; return !d.tied && d.stations === 1 && r.hours80Median !== null; },
                cost: function (r) { return r.hours80Median; }, costText: function (r) { return Math.round(r.hours80Median) + ' hours to 80%'; } }
    },
    notes: m4Notes, chart: m4StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, finalMedian: r.finalMedian, finals: r.finals, hoursTo80: r.hours80, hoursTo80Median: r.hours80Median,
                                  classMedians: r.classMedians, roundsJoinedByGroup: r.shareMedians, roundsMedian: r.rounds }; }
  });
}

/* ----- developer view: live values of the existing visualizations ----- */
function devM4Plan(c, p, S) {
  show('dv-plan-state', { rule: S.pol, rareGap: S.grare, tau: S.tau, D: S.D, n: S.nf, contactPattern: S.cs - 20,
    satellites: c.g.map(function (g, k) { return { satellite: 'S' + (k + 1), group: M4G[grp(k)], gap: g, offset: c.o[k], modelArrives: p.recv[k], updateBack: p.ret[k], included: p.P.indexOf(k) >= 0 }; }),
    roundEnds: p.end });
}
function devM4Run(RES, S) {
  var out = { settings: { tied: S.tied, rareGap: S.grare, tau: S.tau, D: S.D, n: S.nf, days: S.days, contactPattern: S.cs - 20 } };
  ['all', 'dl', 'first'].forEach(function (p) {
    var r = RES[p];
    out[p] = { roundsFinished: r.rounds, finalAccuracy: r.pts[r.pts.length - 1][1], hoursTo80: hoursTo(r, .8), roundsJoinedByGroup: share(r), classAccuracy: classAcc(r.W, r.test),
               curve: r.pts.map(function (q) { return [q[0], q[1]]; }) };
  });
  show('dv-run-state', out);
}

function initM4() {
  initLevels({
    navs: {
      1: [['#s1', '1 What a round needs'], ['#rules', 'Three ways to end a round'], ['#bact', 'Recall and explain']],
      2: [['#s2', '2 One round, three endings'], ['#s3', '3 Train through the contacts'], ['#s4', '4 Fast rounds can be biased'], ['#lab', 'Guided experiments']],
      3: [['#s5', '5 What helps'], ['#s6', '6 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz']],
    need: { 1: ['match', 'order', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m4Beginner(); m4Intermediate(); m4Studio();
  initDev({ plan: [makeContacts, firstAt, roundPlan], run: [makeData, train, runPolicy, hoursTo, share], lab: [overPatterns, median, m4Exp], st: [m4RunDesign, overPatterns, roundPlan] });
}

(function(){
var $=function(i){return document.getElementById(i)};
function css(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()}
var NAMES=['A','B','C','D'],GN=['Often','Sometimes','Rarely'];
var S={pol:'all',tied:true,grare:24,tau:1,D:12,nf:9,days:14,cs:21};
var POLS=['all','dl','first'],PN={all:'Wait for all',dl:'Deadline D',first:'First n'},PC={all:'--acc',dl:'--c0',first:'--c3'};
function cols(){return [css('--c0'),css('--c1'),css('--c2'),css('--c3')]}
function pct(v){return (v*100).toFixed(0)+'%'}
function fmtK(k,v){return k=='grare'||k=='D'?v+' h':k=='tau'?v.toFixed(1)+' h':k=='nf'?v:v+' d'}
function sync(){Array.prototype.forEach.call(document.querySelectorAll('input[data-k]'),function(el){var k=el.getAttribute('data-k');el.value=S[k];el.nextElementSibling.textContent=fmtK(k,S[k])})}
function T(x,y,s,o){o=o||{};return '<text x="'+x+'" y="'+y+'" font-size="'+(o.s||17)+'" fill="'+(o.c||css('--mute'))+'" text-anchor="'+(o.a||'start')+'"'+(o.b?' font-weight="700"':'')+(o.h?' stroke="'+css('--surf')+'" stroke-width="5" stroke-linejoin="round" paint-order="stroke"':'')+'>'+s+'</text>'}
function drawTL(){
 var c=makeContacts(S.grare,S.cs),p=roundPlan(S.pol,c,0,S.D,S.nf,S.tau),xm=Math.max(48,Math.ceil((p.end+6)/12)*12);
 var W=560,L=62,R=12,rh=24,hh=24,top=6,x=function(t){return L+t/xm*(W-L-R)},h='',lab='',k,t,cl=cols(),y=top,ys=[];
 var gcol=[css('--c1'),css('--c3'),css('--c0')],gtxt=['Often (gap near 2 h)','Sometimes (gap near 6 h)','Rarely (gap near '+S.grare+' h)'];
 for(k=0;k<K;k++){
  if(k==0||grp(k)!=grp(k-1)){lab+=T(0,y+17,gtxt[grp(k)],{b:1,c:css('--ink'),h:1});y+=hh}
  ys.push(y);y+=rh}
 var axisY=y+4;
 for(t=0;t<=xm;t+=(xm>96?24:12))h+='<line x1="'+x(t)+'" x2="'+x(t)+'" y1="'+top+'" y2="'+axisY+'" stroke="'+css('--line')+'"/>'+T(x(t),axisY+22,t+' h',{a:t==0?'start':(t+(xm>96?24:12)>xm?'end':'middle')});
 for(k=0;k<K;k++){var yy=ys[k]+rh/2-1;
  h+=T(L-6,yy+6,'S'+(k+1)+(S.tied?' '+NAMES[satClass(k)]:''),{a:'end',s:15});
  h+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+yy+'" y2="'+yy+'" stroke="'+css('--line')+'" stroke-dasharray="2 4"/>';
  for(t=c.o[k];t<=xm;t+=c.g[k])h+='<circle cx="'+x(t)+'" cy="'+yy+'" r="2.8" fill="'+css('--mute')+'" opacity=".75"/>';
  h+='<circle cx="'+x(p.recv[k])+'" cy="'+yy+'" r="6.5" fill="'+css('--c4')+'" stroke="'+css('--surf')+'" stroke-width="1.5"/>';
  var inc=p.P.indexOf(k)>=0;
  if(p.ret[k]<=xm){h+=inc?'<circle cx="'+x(p.ret[k])+'" cy="'+yy+'" r="6.5" fill="'+css('--c1')+'" stroke="'+css('--surf')+'" stroke-width="1.5"/>':'<circle cx="'+x(p.ret[k])+'" cy="'+yy+'" r="6" fill="'+css('--surf')+'" stroke="'+css('--c0')+'" stroke-width="2.5"/>'}
  else h+=T(W-R,yy+6,'›',{a:'end',c:css('--c0'),s:20,b:1})}
 h+='<line x1="'+x(p.end)+'" x2="'+x(p.end)+'" y1="'+top+'" y2="'+axisY+'" stroke="'+css('--c0')+'" stroke-width="2" stroke-dasharray="6 4"/>';
 h+=lab;
 $('tl').setAttribute('viewBox','0 0 560 '+(axisY+34));
 $('tl').innerHTML=h;
 $('tll').innerHTML='<span><i style="background:var(--c4)"></i>model arrives</span><span><i style="background:var(--c1)"></i>update returns in time</span><span><i style="background:transparent;border:2px solid var(--c0);height:8px;width:12px;border-radius:50%"></i>update too late, left out</span><span><i style="background:var(--mute)"></i>other contacts</span><span><i style="background:var(--c0)"></i>round ends (dashed)</span>';
 $('inc').textContent=p.P.length;$('rl').textContent=p.end.toFixed(1)+' h';
 var out=[];for(k=0;k<K;k++)if(p.P.indexOf(k)<0)out.push('S'+(k+1));
 devM4Plan(c,p,S);
 $('left').textContent=out.length?'Left out: '+out.join(', ')+'. Their updates would arrive at or after hour '+p.end.toFixed(1)+'.':'No satellite is left out.';
 [['pa','all'],['pd','dl'],['pf','first']].forEach(function(b){$(b[0]).className=S.pol==b[1]?'p':''})
}
function stepPath(pts,Hh,sx,sy){var d='M'+sx(0).toFixed(1)+' '+sy(pts[0][1]).toFixed(1),i;
 for(i=1;i<pts.length;i++){d+='L'+sx(pts[i][0]).toFixed(1)+' '+sy(pts[i-1][1]).toFixed(1)+'L'+sx(pts[i][0]).toFixed(1)+' '+sy(pts[i][1]).toFixed(1)}
 d+='L'+sx(Hh).toFixed(1)+' '+sy(pts[pts.length-1][1]).toFixed(1);return d}
var RES;
function compute(){
 var o={tied:S.tied,grare:S.grare,tau:S.tau,D:S.D,nf:S.nf,H:S.days*24,cs:S.cs};RES={};
 POLS.forEach(function(p){RES[p]=runPolicy(p,o)});
}
function drawCurves(){
 var W=380,H=230,L=36,R=8,Tp=10,Bt=34,Hh=S.days*24,lo=.2,hi=1,sx=function(t){return L+t/Hh*(W-L-R)},sy=function(v){return Tp+(hi-v)/(hi-lo)*(H-Tp-Bt)},h='',t;
 [.25,.5,.75,1].forEach(function(v){h+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+sy(v)+'" y2="'+sy(v)+'" stroke="'+css('--line')+'"/><text x="'+(L-4)+'" y="'+(sy(v)+4)+'" font-size="11" text-anchor="end" fill="'+css('--mute')+'">'+(v*100)+'%</text>'});
 h+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+sy(.871)+'" y2="'+sy(.871)+'" stroke="'+css('--mute')+'" stroke-dasharray="2 4"/><text x="'+(W-R)+'" y="'+(sy(.871)-3)+'" font-size="10" text-anchor="end" fill="'+css('--mute')+'">best possible ≈ 87%</text>';
 var step=Hh<=72?12:Hh<=168?24:Hh<=336?48:72;
 for(t=0;t<=Hh;t+=step)h+='<text x="'+sx(t)+'" y="'+(H-16)+'" font-size="11" text-anchor="'+(t==0?'start':(t+step>Hh?'end':'middle'))+'" fill="'+css('--mute')+'">'+t+'</text>';
 h+='<text x="'+((L+W)/2)+'" y="'+(H-3)+'" font-size="11" text-anchor="middle" fill="'+css('--mute')+'">hours</text>';
 POLS.slice().reverse().forEach(function(p){h+='<path d="'+stepPath(RES[p].pts,Hh,sx,sy)+'" fill="none" stroke="'+css(PC[p])+'" stroke-width="2.2" stroke-linejoin="round"/>'});
 $('cv').innerHTML=h;
}
function drawTable(){
 var info={},rows;POLS.forEach(function(p){var r=RES[p],t=hoursTo(r,.8),fa=r.pts[r.pts.length-1][1],ml=r.rounds?r.lens.reduce(function(a,b){return a+b},0)/r.rounds:null;
  info[p]={rounds:r.rounds,ml:ml==null?'–':ml.toFixed(1)+' h',fa:(fa*100).toFixed(1)+'%',t:t==null?'not reached':(t==0?'0 h':t.toFixed(0)+' h'),s:share(r)}});
 rows='<tr><th></th>'+POLS.map(function(p){return '<th><span class="dot" style="background:'+css(PC[p])+'"></span>'+PN[p]+'</th>'}).join('')+'</tr>';
 function row(lab,f){return '<tr><td>'+lab+'</td>'+POLS.map(function(p){return '<td>'+f(info[p])+'</td>'}).join('')+'</tr>'}
 rows+=row('Rounds finished',function(x){return x.rounds})+row('Mean round length',function(x){return x.ml})+row('Final accuracy',function(x){return x.fa})+row('Hours to reach 80%',function(x){return x.t})
  +row('Rounds joined: often seen',function(x){return pct(x.s[0])})+row('Rounds joined: sometimes seen',function(x){return pct(x.s[1])})+row('Rounds joined: rarely seen',function(x){return pct(x.s[2])});
 $('tb').innerHTML=rows;
}
function drawClass(){
 var h='',cl=cols(),j,pi;
 for(j=0;j<4;j++){var x0=40+j*84;
  POLS.forEach(function(p,pi){var a=classAcc(RES[p].W,RES[p].test)[j],x=x0+pi*24;
   h+='<rect x="'+x+'" y="'+(90-a*80)+'" width="20" height="'+(a*80)+'" fill="'+css(PC[p])+'"/><text x="'+(x+10)+'" y="'+(90-a*80-3)+'" font-size="9" text-anchor="middle" fill="'+css('--mute')+'">'+pct(a)+'</text>'});
  h+='<text x="'+(x0+35)+'" y="108" font-size="11" text-anchor="middle" fill="'+css('--mute')+'">Class '+NAMES[j]+'</text>'}
 h+='<line x1="30" x2="376" y1="90" y2="90" stroke="'+css('--line')+'"/>';
 $('pc').innerHTML=h;
}
function sentence(){
 var f={},m=0;POLS.forEach(function(p){f[p]=RES[p].pts[RES[p].pts.length-1][1];if(f[p]>m)m=f[p]});
 var days=S.days,s='After '+days+' days: waiting for all finished '+RES.all.rounds+' round'+(RES.all.rounds==1?'':'s')+' and ended at '+(f.all*100).toFixed(0)+'%; the deadline rule finished '+RES.dl.rounds+' and ended at '+(f.dl*100).toFixed(0)+'%; first n finished '+RES.first.rounds+' and ended at '+(f.first*100).toFixed(0)+'%. ';
 var rare=[share(RES.dl)[2],share(RES.first)[2]];
 if(S.tied){var low=POLS.filter(function(p){return f[p]<m-.03});
  s+=low.length?(low.map(function(p){return PN[p]}).join(' and ')+' ended at least 3 points below the best. Check the “rarely seen” row of the table: the rarely seen satellites joined '+pct(rare[0])+' of the deadline rule’s rounds and '+pct(rare[1])+' of first n’s, and class D lives only on them.'):'Every rule ended within 3 points of the best here, so all of them heard from the rarely seen satellites often enough.'}
 else{s+=(m-Math.min(f.all,f.dl,f.first)<.03)?'The data is the same kind everywhere, so leaving satellites out costs little accuracy and the early-closing rules mainly get there sooner.':'Even with the same kind of data everywhere, a rule ended at least 3 points lower; with few satellites included the average is noisier.'}
 $('v3').textContent=s;
}
function cur(){$('cur').textContent='Contact settings from section 2: rarely seen gap '+S.grare+' h, training time τ = '+S.tau.toFixed(1)+' h, contact pattern '+(S.cs-20)+'. Change them above.'}
function full(){sync();drawTL();compute();cur();drawCurves();drawTable();drawClass();sentence();devM4Run(RES,S)}
Array.prototype.forEach.call(document.querySelectorAll('input[data-k]'),function(el){el.oninput=function(){S[el.getAttribute('data-k')]=+el.value;full()}});
$('tied').onchange=function(){S.tied=this.checked;full()};
[['pa','all'],['pd','dl'],['pf','first']].forEach(function(b){$(b[0]).onclick=function(){S.pol=b[1];drawTL()}});
$('ncp').onclick=function(){S.cs++;full()};
(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
full();
if(window.matchMedia)matchMedia('(prefers-color-scheme:dark)').addEventListener&&matchMedia('(prefers-color-scheme:dark)').addEventListener('change',function(){full();predDraw();stuDraw()});
})();
initM4();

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

var GN={often:'often seen',sometimes:'sometimes seen',rarely:'rarely seen'};
LC('lc-m4tl',['dv-plan-state'],function(){var s=J('dv-plan-state');if(!s)return null;var S=s.satellites,last=S[0],oft=0,i,t,out=[],inc=0,rl=+(el('rl').textContent)||null;
 S.forEach(function(x){if(x.updateBack>last.updateBack)last=x;if(x.group==='often')oft=Math.max(oft,x.updateBack);if(x.included)inc++;else out.push(x)});
 var rlt=el('rl').textContent;
 if(s.rule==='all'){t='Wait for all: the round lasts '+rlt+'. It ends when '+last.satellite+' ('+GN[last.group]+', gap '+last.gap.toFixed(1)+' h) hands in at hour '+last.updateBack.toFixed(1)+'. The often-seen satellites had their updates back by hour '+oft.toFixed(1)+' and then sit idle.';}
 else{t=(s.rule==='dl'?'Deadline D = '+s.D+' h: the round closes after '+rlt:'First n = '+s.n+': the round closes after '+rlt+', when the '+s.n+'th update arrives')+', with '+inc+' of 12 satellites. ';
  if(!out.length)t+='Every update is back by then (the last at hour '+last.updateBack.toFixed(1)+'), so the round is '+(parseFloat(rlt)>last.updateBack+0.05?'longer than waiting for all would be':'no shorter than waiting for all')+'.';
  else{var g={};out.forEach(function(x){g[x.group]=(g[x.group]||0)+1});var ks=Object.keys(g).map(function(k){return g[k]+' '+GN[k]});var gs=(ks.length>1?ks.slice(0,-1).join(', ')+' and '+ks[ks.length-1]:ks[0])+' satellite'+(out.length>1?'s':'');
   t+='Missing: '+gs+'. An update comes back only at the satellite’s next pass after training, so a satellite whose next pass comes late, as it always does for a long gap, cannot report in time.';}}
 if(s.tau>2)t+=' Training takes τ = '+s.tau+' h, longer than the often-seen gaps, so even they hand in only at their first pass after training ends.';
 return t;});

})();
</script>
</body>
</html>
'''
