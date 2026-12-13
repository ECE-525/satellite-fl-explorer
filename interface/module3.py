"""Module 3: IID vs non-IID data

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 3: IID vs non-IID data'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 3: IID vs non-IID data</title>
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
#s2 .wrap td:last-child,#s2 .wrap th:last-child{min-width:250px}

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
<p style="margin:0 0 6px"><span class="tag">Module 3 of 8 · Live demo</span></p>
<h1>IID vs non-IID: what happens when satellites see different data</h1>
<p class="lede">In Module 1 three clients each missed three digits and the federated model still reached about 96%. Here you control <em>how</em> the data differs between satellites and watch federated averaging cope. Every number you can move is defined.</p>

<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module3_pytorch.py and run it</summary><pre>"""Module 3 (IID vs non-IID) in PyTorch: the same data, the same partitions and the same
results as the visualizations on the Module 3 page.

Run it with:  python module3_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the
page, which computes in JavaScript double precision.
"""
import math
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C, K = 4, 6                                                # classes A to D, six satellites
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]  # class centers; each class has spread SD
SD = 1.0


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
    """One standard normal draw from the uniform generator r (Box-Muller)."""
    a = math.sqrt(-2 * math.log(1 - r()))
    return a * math.cos(6.2832 * r())

def gamma(a, r):
    """One Gamma(a, 1) draw (Marsaglia-Tsang). Dirichlet shares are Gamma draws divided by their sum."""
    if a &lt; 1:
        g = gamma(a + 1, r)
        return g * math.pow(r(), 1 / a)
    d = a - 1 / 3
    c = 1 / math.sqrt(9 * d)
    while True:
        x = gauss(r)
        v = 1 + c * x
        if v &lt;= 0:
            continue
        v = v * v * v
        u = r()
        if math.log(u) &lt; .5 * x * x + d - d * v + d * math.log(v):
            return d * v

def js_round(x):
    return math.floor(x + 0.5)                             # JavaScript's Math.round


# --- data ---
def point(c, r):
    x = CEN[c][0] + gauss(r) * SD
    y = CEN[c][1] + gauss(r) * SD
    return [x, y, c]

def make_data(mode="dir", alpha=0.3, ncls=1, mix=None, sizes=None, shift=0.0, unequal=False, seed=11):
    """The six satellites' data and the 1,000-point test set.
    mode: "dir" (Dirichlet(alpha) class shares), "cls" (ncls classes each, handed out in turn)
    or "mix" (class shares typed in, one row per satellite).
    Returns {"clients": [{"X", "y", "p", "n"}], "test": (X, y)}; X has columns (x, y, 1)."""
    r = rng(seed or 11)
    if sizes is None:
        sizes = [max(12, js_round(50 * math.exp(0.9 * gauss(r) - 0.4))) if unequal else 50 for _ in range(K)]
    clients = []
    for k in range(K):
        if mode == "cls":
            p = [0.0] * C
            for j in range(ncls):
                p[(k + j) % C] = 1 / ncls
        elif mode == "mix":
            t = 0.0
            for c in range(C):
                t += mix[k][c]
            p = [mix[k][c] / t for c in range(C)]
        else:
            p, s = [], 0.0
            for _ in range(C):
                gv = gamma(alpha, r)
                p.append(gv)
                s += gv
            p = [v / s for v in p]
        ang = r() * 6.2832
        sh = [math.cos(ang) * shift, math.sin(ang) * shift]   # feature shift: move the whole satellite
        pts = []
        for _ in range(sizes[k]):                          # draw a class from the mix, then a point of it
            u, acc, cc = r(), 0.0, C - 1
            for c in range(C):
                acc += p[c]
                if u &lt; acc:
                    cc = c
                    break
            x, y, c = point(cc, r)
            pts.append([x + sh[0], y + sh[1], c])
        clients.append(as_client(pts, p, sizes[k]))
    rt = rng(777)
    test = [point(i % C, rt) for i in range(1000)]
    return {"clients": clients, "test": as_xy(test)}

def as_xy(pts):
    X = torch.tensor([[p[0], p[1], 1.0] for p in pts])
    y = torch.tensor([p[2] for p in pts], dtype=torch.long)
    return X, y

def as_client(pts, p, n):
    X, y = as_xy(pts)
    return {"X": X, "y": y, "p": p, "n": n, "pts": pts}

def redeal(D, seed):
    """IID re-deal: shuffle every image and deal them back out in the same sizes."""
    r = rng(seed)
    allp = [q for c in D["clients"] for q in c["pts"]]
    for i in range(len(allp) - 1, 0, -1):
        j = math.floor(r() * (i + 1))
        allp[i], allp[j] = allp[j], allp[i]
    clients, o = [], 0
    for c in D["clients"]:
        pts = allp[o:o + c["n"]]
        o += c["n"]
        cnt = [0] * C
        for q in pts:
            cnt[q[2]] += 1
        clients.append(as_client(pts, [v / c["n"] for v in cnt], c["n"]))
    return {"clients": clients, "test": D["test"]}


# --- model: a linear softmax classifier, W[c] = (wx, wy, b) for each class ---
def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()

def class_accuracy(W, data):
    X, y = data
    right = torch.argmax(X @ W.T, dim=1) == y
    return [right[y == c].double().mean().item() if (y == c).any() else None for c in range(C)]

def train(W0, data, E, lr, mu=0.0, G=None):
    """Local training: E passes of full-batch gradient descent on the cross-entropy loss.
    With mu &gt; 0 the proximal term of FedProx, (mu / 2) * |W - G|^2, pulls W back toward the global weights G."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        loss = F.cross_entropy(X @ W.T, y)
        if mu:
            loss = loss + mu / 2 * ((W - G) ** 2).sum()
        grad, = torch.autograd.grad(loss, W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def agreement(Ws, G):
    """Update agreement: the average cosine similarity between every pair of updates (W_k - G)."""
    ds = [(W - G).flatten() for W in Ws]
    s, m = 0.0, 0
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            nx, ny = (ds[i] @ ds[i]).item(), (ds[j] @ ds[j]).item()
            s += (ds[i] @ ds[j]).item() / math.sqrt(nx * ny) if nx and ny else 0.0
            m += 1
    return s / m


# --- the server's rules: updates is a list of {"w", "n", "mix"} ---
def rule_fedavg(G, updates):
    n = sum(u["n"] for u in updates)
    return sum(u["n"] / n * u["w"] for u in updates)

def rule_mean(G, updates):
    return torch.stack([u["w"] for u in updates]).mean(dim=0)


def fedavg(D, rounds, E, lr, mu=0.0, rule=rule_fedavg):
    """Every satellite trains each round; the server applies the rule (FedAvg by default).
    Returns the test accuracy after each round, the final weights and round 1's update agreement."""
    G = torch.zeros(C, 3)
    h, cos1 = [accuracy(G, D["test"])], None
    for t in range(rounds):
        Ws = [train(G, (c["X"], c["y"]), E, lr, mu, G) for c in D["clients"]]
        if t == 0:
            cos1 = agreement(Ws, G)
        G = rule(G.clone(), [{"w": W, "n": c["n"], "mix": list(c["p"])} for W, c in zip(Ws, D["clients"])])
        h.append(accuracy(G, D["test"]))
    return {"h": h, "g": G, "cos1": cos1}

def pooled(D, rounds, E, lr):
    """The same number of gradient steps on all the images in one place."""
    X = torch.cat([c["X"] for c in D["clients"]])
    y = torch.cat([c["y"] for c in D["clients"]])
    G = torch.zeros(C, 3)
    h = [accuracy(G, D["test"])]
    for _ in range(rounds):
        G = train(G, (X, y), E, lr)
        h.append(accuracy(G, D["test"]))
    return {"h": h, "g": G}

def local_only(D, rounds, E, lr):
    """Section 5: each satellite alone, with the same total number of steps (rounds x E)."""
    out = []
    for c in D["clients"]:
        W = train(torch.zeros(C, 3), (c["X"], c["y"]), rounds * E, lr)
        out.append({"own": accuracy(W, (c["X"], c["y"])), "glob": accuracy(W, D["test"])})
    return out

def skew_score(D):
    """Each satellite's distance from the pooled mix (half the sum of absolute differences),
    averaged with weights n_k / n. 0 = every satellite has the same mix; 0.75 = one class each."""
    n = torch.tensor([float(c["n"]) for c in D["clients"]])
    P = torch.tensor([c["p"] for c in D["clients"]])
    q = (n[:, None] * P).sum(dim=0) / n.sum()
    return ((n / n.sum()) * (P - q).abs().sum(dim=1) / 2).sum().item()

def class_totals(D):
    return torch.bincount(torch.cat([c["y"] for c in D["clients"]]), minlength=C).tolist()

def within(h, target):
    """First round at which a curve reaches a target (None if never)."""
    return next((i for i, a in enumerate(h) if a &gt;= target), None)


# --- section 1: the land-cover map ---
MAPS = ["AAAAAAAABBBBBAAAAAAAAAAA", "AAAAABBBBBBBBBBBAAAAAAAA", "AAABBBBBBBDDBBBBBAACCAAA", "AAABBBBDDBBBBBBAACCCCCAA",
        "AAAACCCCCBBBBBAAACCCCCDA", "AAAACCCCCCCBBBAAAAACCDDA", "AAAAAACCCCBBBBBAAAAAAAAA", "AAAAAAAACBBBBBBAAAAAAAAA",
        "AAAAAAAAAABBBBBBAAAAAAAA", "AAAAAAAAAAABBBBAAAAAAAAA", "AAAAAAAAAAAAAAAAAAAAAAAA", "AAAAAAAAAAAAAAAAAAAAAAAA"]

def track_row(k, x, amp):
    """The row a satellite's ground track crosses at column x."""
    mid, ph = [2, 5.5, 9], [0, 1.2, 2.4]
    return mid[k] + amp * math.sin(2 * math.pi * (x + .5) / 24 * 1.5 + ph[k])

def map_counts(amp, w):
    """How many cells of each land type lie under each of the three satellites' strips."""
    cls = torch.tensor([["ABCD".index(ch) for ch in row] for row in MAPS])        # 12 rows x 24 columns
    rows = torch.arange(12, dtype=torch.float64)
    cnt = torch.zeros(3, C, dtype=torch.long)
    for k in range(3):
        for x in range(24):
            ry = track_row(k, x, amp)
            under = (rows + .5 - ry - .5 + .5 - .5).abs() &lt;= w / 2       # cells under the strip in this column
            cnt[k] += torch.bincount(cls[under, x], minlength=C)
    return cnt.tolist()


# --- section 6: client drift on three quadratic bowls ---
DRO = [[-1.5, -.8], [1.6, -.9], [0, 1.7]]                 # each satellite's own optimum (before scaling)
DRP = [[2, .3, 20], [.3, 2, 0], [1.2, .5, -40]]           # bowl curvatures and tilt in degrees

def bowl_matrix(l1, l2, deg):
    t = deg * math.pi / 180
    Rm = torch.tensor([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return Rm @ torch.diag(torch.tensor([float(l1), float(l2)])) @ Rm.T

def drift_run(s, E, lr=0.2, rounds=30, scaffold=False):
    """FedAvg (or idealized SCAFFOLD) with E local gradient steps per round on loss_k(w) = 1/2 (w - a_k)^T H_k (w - a_k)."""
    H = [bowl_matrix(*p) for p in DRP]
    A = [torch.tensor([o[0] * s, o[1] * s]) for o in DRO]
    g = torch.tensor([-3.0, 2.5])
    path, cos1 = [g.clone()], None
    for r in range(rounds):
        # SCAFFOLD: c_k is satellite k's gradient at the global model, c their average (both zero for FedAvg)
        cs = [Hk @ (g - ak) if scaffold else torch.zeros(2) for Hk, ak in zip(H, A)]
        c = torch.stack(cs).mean(dim=0)
        ws = []
        for Hk, ak, ck in zip(H, A, cs):
            w = g.clone()
            for _ in range(E):
                w = w - lr * (Hk @ (w - ak) - ck + c)
            ws.append(w)
        if r == 0:
            d = [w - g for w in ws]
            pairs = [(i, j) for i in range(3) for j in range(i + 1, 3)]
            cos1 = sum(((d[i] @ d[j]) / (d[i].norm() * d[j].norm() or 1)).item() for i, j in pairs) / len(pairs)
        g = torch.stack(ws).mean(dim=0)
        path.append(g.clone())
    opt = torch.linalg.solve(sum(H), sum(Hk @ ak for Hk, ak in zip(H, A)))   # best single model
    return {"path": torch.stack(path), "g": g, "opt": opt, "dist": (g - opt).norm().item(), "cos1": cos1}


# --- averages over several draws, as in the "10 random draws" button and the Intermediate experiments ---
def draws(setting, rounds, E, lr, mu=0.0, n=10, rule=rule_fedavg):
    """Repeat a whole experiment over seeds 1..n: the partition, its IID re-deal, and pooled training."""
    out = []
    for s in range(1, n + 1):
        D = make_data(**dict(setting, seed=s))
        I = redeal(D, 5 + s)
        out.append({"D": D, "part": fedavg(D, rounds, E, lr, mu, rule), "iid": fedavg(I, rounds, E, lr, mu, rule),
                    "pool": pooled(D, rounds, E, lr)})
    return out

def add_up(v):
    """Plain left-to-right sum, as JavaScript does (Python's sum() of floats is compensated since 3.12)."""
    s = 0.0
    for x in v:
        s += x
    return s

def mean(v):
    return add_up(v) / len(v)

def mean_sd(x):
    m = mean(x)
    return m, math.sqrt(add_up([(v - m) * (v - m) for v in x]) / (len(x) - 1))


def summarize(R, L):
    """Averages over several draws at round L, as shown in the experiment table and the design studio."""
    fin = [r["part"]["h"][L] for r in R]
    iid = [r["iid"]["h"][L] for r in R]
    gaps = [i - f for i, f in zip(iid, fin)]
    ca = [class_accuracy(r["part"]["g"], r["D"]["test"]) for r in R]
    cm = [mean([a[c] for a in ca]) for c in range(C)]
    worst = min(range(C), key=lambda c: (cm[c], c))
    return {"final": mean(fin), "lo": min(fin), "hi": max(fin), "iid": mean(iid),
            "pooled": mean([r["pool"]["h"][L] for r in R]), "gap": mean(gaps),
            "gap_sd": mean_sd(gaps)[1] if len(R) &gt; 1 else 0.0,
            "agreement": mean([r["part"]["cos1"] for r in R]), "class_means": cm, "worst": cm[worst], "worst_class": worst,
            "skew": mean([skew_score(r["D"]) for r in R]),
            "missing": any(min(class_totals(r["D"])) &lt; 5 for r in R),
            "curve": [mean([r["part"]["h"][t] for r in R]) for t in range(L + 1)]}


# --- Intermediate: the three guided experiments (each setting averaged over seeds 1 to 10) ---
EXPERIMENTS = {
    "alpha": [(dict(mode="dir", alpha=a), dict(rounds=15, E=20, lr=0.5, mu=0.0)) for a in (100, 0.5, 0.1)],
    "epochs": [(dict(mode="cls", ncls=1), dict(rounds=15, E=E, lr=0.5, mu=0.0)) for E in (1, 5, 50)],
    "prox": [(dict(mode="dir", alpha=0.3), dict(rounds=3, E=20, lr=0.5, mu=mu)) for mu in (0.0, 0.5, 1.0)],
}

def experiment(key, n=10):
    out = []
    for part, plan in EXPERIMENTS[key]:
        R = draws(part, plan["rounds"], plan["E"], plan["lr"], plan["mu"], n)
        out.append(summarize(R, plan["rounds"]))
    return out


# --- the Advanced design studio: one design, averaged over five draws ---
def run_design(design, rule=rule_fedavg, n=5):
    """design: the partition (mode, alpha, ncls, mix, sizes, shift, unequal) and the plan (E, lr, rounds, mu)."""
    part = {k: design[k] for k in ("mode", "alpha", "ncls", "mix", "sizes", "shift", "unequal")}
    R = draws(part, design["rounds"], design["E"], design["lr"], design["mu"], n, rule)
    return summarize(R, design["rounds"])


if __name__ == "__main__":
    pct = lambda a: f"{a * 100:.1f}%"
    D = make_data("dir", alpha=0.3, seed=11)                # section 3 and 4 defaults
    print("Section 3: skew score", round(skew_score(D), 2), "| class mixes", [[round(v, 2) for v in c["p"]] for c in D["clients"]])
    A = fedavg(D, rounds=15, E=20, lr=0.5)
    B = fedavg(redeal(D, 16), rounds=15, E=20, lr=0.5)
    P = pooled(D, rounds=15, E=20, lr=0.5)
    print("Section 4: pooled", pct(P["h"][15]), "| IID re-deal", pct(B["h"][15]), "| your partition", pct(A["h"][15]),
          "| update agreement", round(B["cos1"], 2), "vs", round(A["cos1"], 2))
    print("Section 5:", [(pct(x["own"]), pct(x["glob"])) for x in local_only(D, 15, 20, 0.5)])
    d = drift_run(1.0, 20)
    print("Section 6: distance from the best single model", round(d["dist"], 2))
    print("Section 1 map counts:", map_counts(1.0, 2.0))
    base = run_design(dict(mode="dir", alpha=0.3, ncls=1, mix=None, sizes=None, shift=0.0, unequal=False, E=20, lr=0.5, rounds=15, mu=0.0))
    print("Studio baseline: final", pct(base["final"]), "| IID re-deal", pct(base["iid"]), "| worst class",
          "ABCD"[base["worst_class"]], pct(base["worst"]), "| skew score", round(base["skew"], 2))
    for key in EXPERIMENTS:
        print("Experiment", key, [(pct(r["final"]), round(r["agreement"], 2)) for r in experiment(key)])
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 and 2, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> IID and non-IID data, and <b>identify</b> which part of P<sub>i</sub>(x, y) changes in each of the five kinds of difference.</li>
<li><span class="bl">Understand</span><b>Explain</b> why a satellite’s orbit makes its data non-IID, and <b>classify</b> satellite scenarios into the five kinds.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured demo in sections 3 to 6. Each guided experiment asks for a prediction first, then averages ten draws.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> a skew score and an update agreement, and <b>predict</b> how α, local epochs and μ change training before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Differentiate</b> between pooled training, the IID re-deal and your partition, and <b>break down</b> a gap into its cause: label skew, drift, feature shift or unequal sizes.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read how real studies split their data and what this demo cannot show, then build your own partition and training plan. The studio averages five draws and judges every run against the same baseline.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> your own class mix for each satellite, and <b>modify</b> the server’s aggregation rule in code.</li>
<li><span class="bl">Evaluate</span><b>Judge</b> your designs on accuracy, the gap to the IID re-deal and the weakest class, then <b>defend</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 What IID means, and why federated data almost never is</h2>
<p class="cap" style="margin:0 0 8px">“IID” stands for independent and identically distributed. For training it means every example is drawn from the same pool, in no special order. If you shuffled all the data and dealt it out to clients, each client’s share would look like the whole. Federated data can be thought of as drawn in two steps: first pick a client <i>i</i> from some distribution Q over clients, then draw an example (x, y) from that client’s own distribution P<sub>i</sub>(x, y), where x is the input (an image) and y its label. “Non-IID” usually means P<sub>i</sub> differs from P<sub>j</sub> for different clients. The most common sources of difference are that each client is a particular user, a particular place, or a particular time window. A hospital’s records reflect the region it serves, and a phone’s data reflects its owner’s habits. The IID assumption almost never holds when data stays on devices.</p>
<div class="loop l3">
<div><b>IID</b>Every satellite’s images look like a random sample of all images. Every client’s update points roughly the same way, so averaging them is almost the same as training on pooled data.</div>
<div><b>Non-IID</b>Each satellite’s images follow its own distribution P<sub>i</sub>. Its local training pulls the model toward what it sees, so updates can disagree.</div>
<div><b>Why it matters for satellites</b>A satellite’s data is set by where and when it looks: its ground track, the season, the sun angle and cloud. Geography and time are typical sources of non-IID data.</div>
</div>
<p class="cap" style="margin-top:10px">Data on one device is non-IID in a second way if it is in an unshuffled order, for example consecutive video frames. That kind of intra-client correlation can generally be fixed by local shuffling, so this module is about differences <em>between</em> clients.</p>
<h3 class="sub">How orbits turn into label skew: a sample map</h3>
<p class="cap" style="margin:0 0 8px">The map below is a world of four land-cover types: A water, B forest, C desert, D city. Three satellites each image a strip along their ground track. What a satellite sees is whatever lies under its strip, so satellites that fly over different places collect different class mixes. Widen the swath and each strip covers more kinds of land, so the mixes grow more alike. Tilt does the same only once it is large, more than about 3 rows. A small tilt just moves each track over its own bands of land, and the mixes can differ more than with no tilt at all.</p>
<div class="two">
<div><svg id="mp" viewBox="0 0 360 190" role="img" aria-label="A land-cover map with three ground tracks"></svg></div>
<div>
<div class="sl v"><label for="mpa">Track tilt (rows swept)</label><input id="mpa" type="range" min="0" max="5" step="0.5" value="1"><output id="mpao"></output></div>
<div class="sl v"><label for="mpw">Swath width (rows)</label><input id="mpw" type="range" min="1" max="4" step="0.5" value="2"><output id="mpwo"></output></div>
<svg id="mpb" viewBox="0 0 300 100" role="img" aria-label="Class mix collected by each satellite"></svg>
<div class="lg" id="mpl"></div>
</div>
</div>
<div class="lc" id="lcbox-m3map">
<p><span class="lk">Try</span>Widen the <b>Swath width</b>, then set <b>Track tilt</b> to 1 and then to 5.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m3map"></span></p>
<p><span class="lk">Takeaway</span>A satellite does not choose its data: the ground under its track does. So satellite data is non-IID from the start, and how different the satellites are depends on how much of the world each one covers.</p>
</div>
<p class="key"><b>How to read it.</b> Each cell of the map is one patch of ground. Track tilt is how far, in rows, a satellite’s track swings north and south of its middle row as it goes round; swath width is how many rows wide the camera strip is. A satellite’s class mix is the share of each land type among the cells under its strip. A real satellite’s ground track shifts from one orbit to the next, which this picture does not show.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Which land types lie under each satellite’s strip.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def track_row(k, x, amp):
    """The row a satellite's ground track crosses at column x."""
    mid, ph = [2, 5.5, 9], [0, 1.2, 2.4]
    return mid[k] + amp * math.sin(2 * math.pi * (x + .5) / 24 * 1.5 + ph[k])

def map_counts(amp, w):
    """How many cells of each land type lie under each of the three satellites' strips."""
    cls = torch.tensor([["ABCD".index(ch) for ch in row] for row in MAPS])        # 12 rows x 24 columns
    rows = torch.arange(12, dtype=torch.float64)
    cnt = torch.zeros(3, C, dtype=torch.long)
    for k in range(3):
        for x in range(24):
            ry = track_row(k, x, amp)
            under = (rows + .5 - ry - .5 + .5 - .5).abs() &lt;= w / 2       # cells under the strip in this column
            cnt[k] += torch.bincount(cls[under, x], minlength=C)
    return cnt.tolist()</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-map-state"></pre></details></div>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Five ways client data can differ</h2>
<p class="cap" style="margin:0 0 8px">Non-IID data splits into the cases below, according to which part of P<sub>i</sub>(x, y) changes. The last column names the control in this module’s demo that creates each kind, and says what it does.</p>
<div class="five" id="tx" style="margin-bottom:10px"></div>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="scroll"><table class="wrap">
<tr><th>Kind</th><th>What changes</th><th>Example</th><th>A satellite version</th><th>Variable you change</th></tr>
<tr><td><b>Label distribution skew</b> (prior probability shift)</td><td>P<sub>i</sub>(y): how common each class is</td><td>Kangaroos only in Australia or zoos; clients tied to geo-regions</td><td>A satellite over ocean sees mostly water; one over farmland sees mostly crops</td><td><b>Dirichlet α</b>, or <b>classes per satellite n</b>. Each satellite’s class shares are drawn from a Dirichlet distribution with concentration α. A large α (100) gives every satellite nearly the same mix as the whole, so the data is close to IID. A small α (0.1) puts most of a satellite’s images in one or two classes. With n, each satellite instead sees exactly n of the 4 classes, equally often, and the classes are handed out in turn: n = 1 is one class each, a different one for each satellite, so they differ as much as they can; n = 4 is all of them, so every satellite looks like the whole.</td></tr>
<tr><td><b>Feature distribution skew</b> (covariate shift)</td><td>P<sub>i</sub>(x), with P(y | x) shared</td><td>Handwriting: same words, different stroke width and slant</td><td>Different sensors, calibration or sun angle</td><td><b>Feature shift s</b>. Moves all of one satellite’s points by the distance s, in a random direction that differs from satellite to satellite, so its inputs sit in a different place from the others’. The four classes are clusters with spread 1 and centers at ±1.5, so s = 2 moves a satellite by more than one cluster’s spread. This is a simple offset, only a rough stand-in for a different sensor or sun angle.</td></tr>
<tr><td><b>Same label, different features</b> (concept drift)</td><td>P<sub>i</sub>(x | y)</td><td>Homes look different around the world; parked cars snow-covered only in some places; day vs night, seasons</td><td>The same land cover in summer vs winter, or under cloud</td><td><b>Feature shift s</b> again; there is no separate control for this kind. The shift moves every class on a satellite together, so each class sits somewhere else than it does on the other satellites, like the same forest looking different in another season. It imitates this kind only roughly.</td></tr>
<tr><td><b>Same features, different label</b> (concept shift)</td><td>P<sub>i</sub>(y | x)</td><td>Sentiment and next-word labels vary by person and region</td><td>Two operators label the same scene differently</td><td><b>None.</b> The demo does not model this kind: every point keeps the label of the cluster it was drawn from. Modeling it would mean giving the same input different labels on different satellites.</td></tr>
<tr><td><b>Quantity skew</b> (unbalancedness)</td><td>How much data each client has</td><td>Clients can hold vastly different amounts</td><td>Different imaging volumes per satellite</td><td><b>Unequal sizes</b> (the checkbox). Off, every satellite holds 50 images. On, each satellite’s size n<sub>k</sub> is drawn at random, never below 12, so some satellites hold several times as many images as others. FedAvg weights each satellite by n<sub>k</sub> / n, so a larger satellite pulls the average harder. With an even label mix this changes almost nothing. With skewed labels it can cost several points (averaged over 50 draws: about 1 at α = 0.3, 3 with two classes per satellite and 9 with one class per satellite), because the classes held by the large satellites then dominate the average and the others are under-represented.</td></tr>
</table></div>
<p class="cap"><b>Two further sources of difference.</b> If Q, the distribution over which clients take part, changes during training, independence is violated; an example is phones that train at night, which ties participation to longitude. For satellites the analogue is that which satellites are in contact depends on orbit and place, which Module 4 takes up. Training and deployment clients can also differ (dataset shift). Real datasets probably mix these effects, and most synthetic non-IID experiments only use label skew, made by splitting a flat dataset by label. This module’s sliders do the same kind of synthetic splitting.</p>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 and 2. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Which part of P<sub>i</sub>(x, y) changes?</h3><div id="bparts"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which kind of difference is each scenario?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “Why is satellite data almost never IID?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> What a satellite records depends on where and when it looks. Its ground track decides which land it passes over, and the season, sun angle and cloud change how that land looks. Two satellites on different tracks therefore see different mixes of classes (label skew), and the same class can look different from one to the other (feature skew). So each satellite’s data follows its own distribution instead of being a random sample of all the data.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said a satellite’s data depends on where (and when) it looks.</label>
<label><input type="checkbox"> I named at least one kind of difference: the class mix, or how a class looks.</label>
<label><input type="checkbox"> I said why that breaks IID: one satellite’s data is not a random sample of the whole.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec" id="s3" data-lv="2">
<h2>3 Set the skew and look at the partition</h2>
<p class="cap" style="margin:0 0 8px">The setup: 4 classes, A to D (think of them as land-cover types), each a blob of points in a 2-D feature space, six satellites. The model is a small linear softmax classifier with 12 numbers. It is a stand-in so the effects are visible; it is not satellite imagery.</p>
<h3 class="sub">What the settings look like</h3>
<p class="cap" style="margin:0 0 8px">Each square is one partition of the same 300 images over six satellites (rows S1 to S6) and four classes (columns A to D); darker means a larger share of that satellite’s images. These are drawn from the same code as the demo below, with the same random seed, so you can compare them with the controls. The first is close to IID. The last gives every satellite exactly one class, handed out in turn (S1 only A, S2 only B, and so on), so the satellites differ as much as they can.</p>
<div class="six" id="gal"></div>
<div class="two">
<div>
<div class="ctl" style="margin:0 0 6px"><button type="button" id="mdir" class="p">Label mix (Dirichlet α)</button><button type="button" id="mcls">Classes per satellite (n)</button></div>
<div class="sl v" id="rowa"><label for="al">Dirichlet α</label><input id="al" type="range" min="0" max="5" value="3"><output id="alo"></output></div>
<div class="sl v" id="rown" style="display:none"><label for="nc">Classes per satellite n</label><input id="nc" type="range" min="1" max="4" value="1"><output id="nco"></output></div>
<div class="sl v"><label for="sh">Feature shift s</label><input id="sh" type="range" min="0" max="2" step="0.1" value="0"><output id="sho"></output></div>
<label style="display:block;font-size:14px;color:var(--mute);margin-top:10px"><input type="checkbox" id="uq"> Unequal sizes (quantity skew)</label>
<div class="ctl"><button type="button" id="rs">Resample the data</button></div>

</div>
<div>
<svg id="mix" viewBox="0 0 360 190" role="img" aria-label="Class mix of each satellite, as stacked bars"></svg>
<div class="lg" id="lgc"></div>
<p class="cap" id="skw" style="margin-top:6px"></p>
</div>
</div>
<div class="two" style="margin-top:12px">
<div>
<svg id="sc" viewBox="0 0 300 300" role="img" aria-label="Scatter plot of the points held by the selected satellites"></svg>
<div class="ctl" id="chips" style="margin-top:6px"></div>
</div>
<div>
<div class="f">class mix of satellite k:
  p_k = (p_k,A, p_k,B, p_k,C, p_k,D)
Dirichlet mode:  p_k ~ Dirichlet(α)
n-class mode:    n classes each,
                 k, k+1, ... (wrapping)
feature shift:   inputs of satellite k
                 move by s, random angle</div>
<p class="key"><b>Symbols.</b> <b>α</b>: Dirichlet concentration. Large α gives every satellite a mix close to the global one (near-IID). Small α puts most of a satellite’s data in one or two classes. <b>n</b>: how many classes each satellite sees at all (4 means all of them). The classes are handed out in turn: with n = 1, S1 sees only A, S2 only B, and so on. IID asks that the satellites look like one another, not that each one be simple, so the fewer classes each satellite gets, the less alike they are; at n = 4 every satellite sees every class and they all look alike. <b>s</b>: size of the per-satellite shift, in the same units as the features; each class blob has spread 1 and the blob centers sit at ±1.5. <b>n<sub>k</sub></b>: how many images satellite k holds (50 each unless “unequal sizes” is on).</p>
</div>
</div>
<div class="lc" id="lcbox-m3part">
<p><span class="lk">Try</span>Step <b>Dirichlet α</b> from 100 down to 0.1 and watch the squares and the skew score. Switch to <b>Classes per satellite (n)</b> and try n = 1, then press <b>Resample</b> at α = 0.1 a few times.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lcw-m3part"><span id="lc-m3part"></span> <span id="cov"></span></span></p>
<p><span class="lk">Takeaway</span>These settings control how different the satellites’ data is. Small α or small n gives each satellite a narrow slice of the classes, and the skew score measures how far each satellite’s mix is from the pooled one. Section 4 trains on whatever you set here.</p>
</div>
<h3 class="sub">What each control does</h3>
<ul class="cap" style="margin:4px 0 8px;padding-left:20px">
<li><b>Label mix (Dirichlet α):</b> each satellite’s class shares are drawn at random. A large α gives every satellite about the same mix, and a small α lets one or two classes take most of a satellite’s share.</li>
<li><b>Classes per satellite (n):</b> each satellite gets exactly n of the four classes, handed out in turn.</li>
<li><b>Feature shift s:</b> moves all of one satellite’s points by s in a random direction.</li>
<li><b>Unequal sizes:</b> satellites hold different numbers of images.</li>
<li><b>Resample:</b> draws the same kind of split again. Small α varies widely between draws.</li>
</ul>
<p class="cap"><b>Reading the sliders.</b> The slider offers α = 100 (effectively IID), 1, 0.5, 0.3, 0.2 and 0.1, a range used in published split-learning experiments. The Dirichlet split comes from Hsu, Qi and Brown (2019). The n-class mode follows the “pathological” split used when FedAvg was introduced: MNIST sorted by digit and cut into 200 shards of 300 images, two shards for each of 100 clients, so most clients see only two digits (McMahan et al., 2017). “Resample” changes the random seed of the generated partition.</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the six satellites’ data is drawn, and the skew score.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def rng(seed):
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
    """One standard normal draw from the uniform generator r (Box-Muller)."""
    a = math.sqrt(-2 * math.log(1 - r()))
    return a * math.cos(6.2832 * r())

def gamma(a, r):
    """One Gamma(a, 1) draw (Marsaglia-Tsang). Dirichlet shares are Gamma draws divided by their sum."""
    if a &lt; 1:
        g = gamma(a + 1, r)
        return g * math.pow(r(), 1 / a)
    d = a - 1 / 3
    c = 1 / math.sqrt(9 * d)
    while True:
        x = gauss(r)
        v = 1 + c * x
        if v &lt;= 0:
            continue
        v = v * v * v
        u = r()
        if math.log(u) &lt; .5 * x * x + d - d * v + d * math.log(v):
            return d * v

def point(c, r):
    x = CEN[c][0] + gauss(r) * SD
    y = CEN[c][1] + gauss(r) * SD
    return [x, y, c]

def make_data(mode="dir", alpha=0.3, ncls=1, mix=None, sizes=None, shift=0.0, unequal=False, seed=11):
    """The six satellites' data and the 1,000-point test set.
    mode: "dir" (Dirichlet(alpha) class shares), "cls" (ncls classes each, handed out in turn)
    or "mix" (class shares typed in, one row per satellite).
    Returns {"clients": [{"X", "y", "p", "n"}], "test": (X, y)}; X has columns (x, y, 1)."""
    r = rng(seed or 11)
    if sizes is None:
        sizes = [max(12, js_round(50 * math.exp(0.9 * gauss(r) - 0.4))) if unequal else 50 for _ in range(K)]
    clients = []
    for k in range(K):
        if mode == "cls":
            p = [0.0] * C
            for j in range(ncls):
                p[(k + j) % C] = 1 / ncls
        elif mode == "mix":
            t = 0.0
            for c in range(C):
                t += mix[k][c]
            p = [mix[k][c] / t for c in range(C)]
        else:
            p, s = [], 0.0
            for _ in range(C):
                gv = gamma(alpha, r)
                p.append(gv)
                s += gv
            p = [v / s for v in p]
        ang = r() * 6.2832
        sh = [math.cos(ang) * shift, math.sin(ang) * shift]   # feature shift: move the whole satellite
        pts = []
        for _ in range(sizes[k]):                          # draw a class from the mix, then a point of it
            u, acc, cc = r(), 0.0, C - 1
            for c in range(C):
                acc += p[c]
                if u &lt; acc:
                    cc = c
                    break
            x, y, c = point(cc, r)
            pts.append([x + sh[0], y + sh[1], c])
        clients.append(as_client(pts, p, sizes[k]))
    rt = rng(777)
    test = [point(i % C, rt) for i in range(1000)]
    return {"clients": clients, "test": as_xy(test)}

def skew_score(D):
    """Each satellite's distance from the pooled mix (half the sum of absolute differences),
    averaged with weights n_k / n. 0 = every satellite has the same mix; 0.75 = one class each."""
    n = torch.tensor([float(c["n"]) for c in D["clients"]])
    P = torch.tensor([c["p"] for c in D["clients"]])
    q = (n[:, None] * P).sum(dim=0) / n.sum()
    return ((n / n.sum()) * (P - q).abs().sum(dim=1) / 2).sum().item()</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-part-state"></pre></details></div>
</section>

<section class="box sec" id="s4" data-lv="2">
<h2>4 Train on it: federated averaging against two baselines</h2>
<p class="cap" style="margin:0 0 8px" id="cur"></p>
<p class="cap" style="margin:0 0 8px">Three runs use the same data and the same number of local steps. <b>Pooled</b> trains on all the data in one place, as if you could download everything (Module 2 says you usually cannot). <b>FedAvg, IID re-deal</b> shuffles the same images and deals them back out to the satellites in the same sizes, so only the <em>distribution across satellites</em> changes. <b>FedAvg, your partition</b> uses the skew you set in section 3. All six satellites join every round (partial participation is Module 4). The gap is largest in the first few rounds, so try lowering Rounds to 3.</p>
<div class="two">
<div>
<svg id="cv" viewBox="0 0 380 230" role="img" aria-label="Test accuracy over rounds for three runs"></svg>
<div class="lg"><span><i style="background:var(--mute)"></i>Pooled</span><span><i style="background:var(--c1)"></i>FedAvg, IID re-deal</span><span><i style="background:var(--c0)"></i>FedAvg, your partition</span></div>
</div>
<div>
<div class="sl v"><label for="E">Local epochs E</label><input id="E" type="range" min="1" max="50" value="20"><output id="Eo"></output></div>
<div class="sl v"><label for="lr">Learning rate η</label><input id="lr" type="range" min="0.1" max="1" step="0.05" value="0.5"><output id="lro"></output></div>
<div class="sl v"><label for="R">Rounds R</label><input id="R" type="range" min="3" max="40" value="15"><output id="Ro"></output></div>
<div class="sl v"><label for="mu">Proximal strength μ</label><input id="mu" type="range" min="0" max="1.5" step="0.1" value="0"><output id="muo"></output></div>
<div class="scroll"><table class="wrap" style="margin-top:10px">
<tr><th></th><th>Pooled</th><th>IID re-deal</th><th>Your partition</th></tr>
<tr><td>Final accuracy</td><td id="fp">–</td><td id="fi">–</td><td id="fc">–</td></tr>
<tr><td>Rounds to be within 2 points of pooled</td><td>–</td><td id="ri">–</td><td id="rc">–</td></tr>
<tr><td>Update agreement, round 1</td><td>–</td><td id="ai">–</td><td id="ac">–</td></tr>
</table></div>
</div>
</div>
<div class="lc" id="lcbox-m3train">
<p><span class="lk">Try</span>Make the partition more skewed in section 3 (α = 0.1, or n = 1) and compare the three curves here. Then raise <b>Local epochs E</b> to 50, and after that set <b>Proximal strength μ</b> to 1.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v4"></span></p>
<p><span class="lk">Takeaway</span>Skewed data makes the satellites’ updates disagree. The model still trains, but it converges more slowly and usually ends a few points below the IID re-deal of the same images. More local epochs widen the gap, and FedProx’s μ mostly slows the early rounds.</p>
</div>

<div class="ctl"><button type="button" id="ten">Average over 10 random draws</button></div>
<p class="cap" id="tenr" role="status" style="min-height:20px"></p>
<p class="cap" style="margin-top:10px"><b>Accuracy of the global model on each class.</b> Gray outline: IID re-deal. Filled: your partition.</p>
<svg id="pc" style="max-width:480px" viewBox="0 0 380 120" role="img" aria-label="Per-class accuracy of the final global model"></svg>
<div class="f">local training (satellite k):  repeat E times:  w ← w − η · ( ∇loss_k(w) + μ · (w − w_global) )
aggregation:                      w_global ← Σ_k (n_k / n) · w_k          (n = Σ n_k)
update agreement:                 average cosine similarity between pairs of updates (w_k − w_global)</div>
<p class="key"><b>Symbols.</b> <b>w</b>: the 12 model numbers (a weight pair and a bias for each of 4 classes). <b>E</b>: local epochs, each one a full pass of gradient descent over the satellite’s own images (as in Module 1). <b>η</b>: learning rate, the step size. A step that is too large overshoots the low point of the loss. This model’s loss is gentle, so even the slider’s top value shows no clear overshoot; bouncing needs a step several times larger. Small wobbles in the curves near the plateau come mainly from the satellites pulling in different directions (section 6), not from the step size. <b>R</b>: rounds. <b>μ</b>: strength of the proximal term from FedProx (section 6); 0 is plain FedAvg. The slider’s top value falls as η rises, so that η × μ never goes above 0.5. That keeps the proximal step well inside its stable range: once η × μ passes about 1 the local training in this simulation becomes unstable, and from about 1.3 the accuracy collapses, which would only show a broken run. <b>n<sub>k</sub>/n</b>: satellite k’s share of all images, its weight in the average. <b>Update agreement</b>: 1 means all satellites’ updates point the same way, 0 means unrelated. Low agreement is the sign that the local models are diverging from the global model and from each other, which is the core difficulty of non-IID data. Test accuracy is measured on 1,000 fresh points, 250 per class, drawn with no shift.</p>
<p class="cap"><b>Reading the numbers.</b> All curves are computed live from the simplified model by the code on this page. If the data had no shift and the classes were perfectly known, the best any classifier could do on this layout is about 87%, by arithmetic: each axis is separated at a point 1.5 spread-units from each blob, so Φ(1.5)² ≈ 0.933² ≈ 0.87. With only 1,000 test points an accuracy has about ±1 point of sampling noise, so differences of a point or two are not meaningful on one draw. “Rounds to be within 2 points” and “update agreement” are the measures used here. The 10-draw button repeats the whole experiment with ten seeds and reports the mean and spread.</p>
<p class="cap"><b>When the IID re-deal scores lower.</b> With a large feature shift (s = 2, for example) the re-deal can end below your partition, and so can the pooled run, even though all three use the same images. The test points are drawn with no shift. The pooled run and the re-deal mix the six differently shifted clouds together, which blurs each class, and the model fits that blur instead of the clean test points. On your partition each satellite first trains on its own cloud, which is clean by itself, so less is lost. Over 200 draws with the default settings and s = 2, the partition ended about 1 point above the re-deal with an even label mix (α = 100) and about 4 points above it at α = 0.3. Giving every satellite the same shift removes the effect, and with one class per satellite the re-deal still comes out ahead on average. So with feature shift on, the re-deal no longer isolates the label skew: set s = 0 to compare the label skew alone.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<h3 class="sub">What goes wrong when updates disagree</h3>
<div class="loop l3">
<div><b>Conflicting updates</b>Each satellite’s update is biased toward its own data. Averaged together, the updates can pull the model in different directions, so the path toward a good model can zigzag instead of running straight. Low update agreement, above, is this measured.</div>
<div><b>Model drift</b>The zigzag can keep the shared model from settling: it may oscillate or stall instead of approaching the best single model. Section 6 draws one cause, client drift, where each satellite runs toward its own best model.</div>
<div><b>A compromise model</b>Even when training settles, the result is a compromise. It is not the best model for any one satellite or for the whole mix, and it often scores lower than a model trained on IID data. Section 5 compares it with each satellite’s own model.</div>
</div>
<p class="cap" style="margin-top:8px">In this simulation you see the mild versions: low agreement, slower early progress, and a final model often a little below the IID re-deal. Stronger skew makes all three worse, and in harder settings training can fail to reach an accurate model at all.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The model, local training with the optional proximal term, FedAvg, the pooled baseline and the IID re-deal.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def train(W0, data, E, lr, mu=0.0, G=None):
    """Local training: E passes of full-batch gradient descent on the cross-entropy loss.
    With mu &gt; 0 the proximal term of FedProx, (mu / 2) * |W - G|^2, pulls W back toward the global weights G."""
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        loss = F.cross_entropy(X @ W.T, y)
        if mu:
            loss = loss + mu / 2 * ((W - G) ** 2).sum()
        grad, = torch.autograd.grad(loss, W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def agreement(Ws, G):
    """Update agreement: the average cosine similarity between every pair of updates (W_k - G)."""
    ds = [(W - G).flatten() for W in Ws]
    s, m = 0.0, 0
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            nx, ny = (ds[i] @ ds[i]).item(), (ds[j] @ ds[j]).item()
            s += (ds[i] @ ds[j]).item() / math.sqrt(nx * ny) if nx and ny else 0.0
            m += 1
    return s / m

def rule_fedavg(G, updates):
    n = sum(u["n"] for u in updates)
    return sum(u["n"] / n * u["w"] for u in updates)

def fedavg(D, rounds, E, lr, mu=0.0, rule=rule_fedavg):
    """Every satellite trains each round; the server applies the rule (FedAvg by default).
    Returns the test accuracy after each round, the final weights and round 1's update agreement."""
    G = torch.zeros(C, 3)
    h, cos1 = [accuracy(G, D["test"])], None
    for t in range(rounds):
        Ws = [train(G, (c["X"], c["y"]), E, lr, mu, G) for c in D["clients"]]
        if t == 0:
            cos1 = agreement(Ws, G)
        G = rule(G.clone(), [{"w": W, "n": c["n"], "mix": list(c["p"])} for W, c in zip(Ws, D["clients"])])
        h.append(accuracy(G, D["test"]))
    return {"h": h, "g": G, "cos1": cos1}

def pooled(D, rounds, E, lr):
    """The same number of gradient steps on all the images in one place."""
    X = torch.cat([c["X"] for c in D["clients"]])
    y = torch.cat([c["y"] for c in D["clients"]])
    G = torch.zeros(C, 3)
    h = [accuracy(G, D["test"])]
    for _ in range(rounds):
        G = train(G, (X, y), E, lr)
        h.append(accuracy(G, D["test"]))
    return {"h": h, "g": G}

def redeal(D, seed):
    """IID re-deal: shuffle every image and deal them back out in the same sizes."""
    r = rng(seed)
    allp = [q for c in D["clients"] for q in c["pts"]]
    for i in range(len(allp) - 1, 0, -1):
        j = math.floor(r() * (i + 1))
        allp[i], allp[j] = allp[j], allp[i]
    clients, o = [], 0
    for c in D["clients"]:
        pts = allp[o:o + c["n"]]
        o += c["n"]
        cnt = [0] * C
        for q in pts:
            cnt[q[2]] += 1
        clients.append(as_client(pts, [v / c["n"] for v in cnt], c["n"]))
    return {"clients": clients, "test": D["test"]}

def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-train-state"></pre></details></div>
</section>

<section class="box sec" id="s5" data-lv="2">
<h2>5 Each satellite on its own, and the global model on each satellite</h2>
<p class="cap" style="margin:0 0 8px">Same partition as section 3. For each satellite: its class mix, how well the <em>global</em> model does on that satellite’s own images, how well a model trained only on that satellite does on its own images, and how well that local-only model does on the global test set. The local-only models get the same total number of gradient steps (R × E) and no averaging.</p>
<div class="scroll"><table id="tb" class="wrap">
<tr><th>Satellite</th><th>Images n<sub>k</sub></th><th>Class mix</th><th>Global model, own data</th><th>Local-only, own data</th><th>Local-only, global test</th></tr>
</table></div>
<div class="lc" id="lcbox-m3local">
<p><span class="lk">Try</span>In section 3 set <b>Classes per satellite n</b> to 1, then try α = 100, and compare the last two columns.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m3local"></span></p>
<p><span class="lk">Takeaway</span>Alone, a satellite learns only what it sees and fails on the rest. The federated model gives up a little on each satellite’s own data in exchange for working on all of it, and the more skewed the data, the larger that trade.</p>
</div>
<p class="cap" style="margin-top:8px"><b>What to look for.</b> With n = 1 (one class per satellite) a local-only model is perfect on its own data and only about 25 to 50% on the global test, because it learns to say one thing. The same point in words: if each client’s P<sub>i</sub>(y) has only a single label, finding a good global model can be hard but a good local model is trivial, since a constant prediction suffices. This is also Module 1’s missing-digits result in a controlled form. The global model is a compromise in the same sense: on a satellite’s own images it scores at or a little below that satellite’s local-only model (compare the two columns), but it keeps working on every class, which the local-only model does not.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<p class="cap"><b>Reading the numbers.</b> Computed live from the simulation, as in section 4. “Own data” accuracy uses the satellite’s training images, so the local-only column is optimistic; the model is small enough that overfitting is slight, but it is not a held-out score.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Each satellite trained on its own images only.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def local_only(D, rounds, E, lr):
    """Section 5: each satellite alone, with the same total number of steps (rounds x E)."""
    out = []
    for c in D["clients"]:
        W = train(torch.zeros(C, 3), (c["X"], c["y"]), rounds * E, lr)
        out.append({"own": accuracy(W, (c["X"], c["y"])), "glob": accuracy(W, D["test"])})
    return out</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-local-state"></pre></details></div>
</section>

<section class="box sec" id="s6" data-lv="2">
<h2>6 What helps</h2>
<p class="cap" style="margin:0 0 8px">Non-IID data can slow convergence, make training less stable and in severe cases make it diverge. These are the common responses. The proximal slider in section 4 lets you try the first.</p>
<h3 class="sub">Why disagreement hurts: client drift, drawn</h3>
<p class="cap" style="margin:0 0 8px">Here each satellite’s loss is drawn as a tilted oval bowl (dashed). Its low point is the spot that fits that satellite’s data best. The ✕ is the best single model for everyone together. Starting from the black dot at the lower left, the black path is the shared model over 30 rounds of averaging. With one local step per round the path ends on the ✕. With many local steps each satellite runs all the way to the bottom of its own bowl, and the average of those bottoms is not the ✕.</p>
<div class="two">
<div><svg id="dr" viewBox="0 0 360 300" role="img" aria-label="Three loss bowls, their optima, and the path of federated averaging"></svg></div>
<div>
<div class="sl v"><label for="drs">Disagreement between satellites</label><input id="drs" type="range" min="0" max="10" value="10"><output id="drso"></output></div>
<div class="sl v"><label for="dre">Local steps per round E</label><input id="dre" type="range" min="1" max="50" value="20"><output id="dreo"></output></div>
<label style="display:block;font-size:14px;color:var(--mute);margin-top:10px"><input type="checkbox" id="drsc"> Correct the drift (SCAFFOLD)</label>
<div class="stats" style="margin-top:12px"><div><b id="drd">–</b><span>distance from the best single model</span></div></div>
<div class="lc" id="lcbox-m3drift">
<p><span class="lk">Try</span>Set <b>Disagreement</b> to 0, then raise it to 10. With disagreement high, drag <b>Local steps per round E</b> from 50 down to 1. Then set E back to 20 and tick <b>Correct the drift (SCAFFOLD)</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="drt"></span></p>
<p><span class="lk">Takeaway</span>When the satellites’ best models differ, many local steps let each satellite run toward its own low point, and the average settles away from the best shared model. Fewer local steps keep it closer, at the price of more rounds. Correcting each satellite’s pull (SCAFFOLD) removes the gap while keeping the local steps, at the price of extra communication.</p>
</div>

<div class="lg"><span><i style="background:var(--ink)"></i>shared model path</span><span><i style="background:var(--acc)"></i>best single model ✕</span></div>
</div>
</div>
<p class="key"><b>Symbols.</b> Each bowl is the loss ½ (w − a<sub>k</sub>)ᵀ H<sub>k</sub> (w − a<sub>k</sub>), where a<sub>k</sub> is satellite k’s own optimum and H<sub>k</sub> sets the oval’s shape and tilt. “Disagreement” scales how far apart the a<sub>k</sub> are: at 0 they coincide, as for IID data. E is the number of gradient steps each satellite takes per round, with step size 0.2.</p>
<p class="cap"><b>What this shows.</b> Three quadratic bowls with fixed shapes, equal weights for the three satellites, and no sampling noise. It reproduces a known effect: FedAvg with many local steps settles away from the pooled optimum when client objectives differ, because with too many epochs each client drifts toward its own data. It is not the model of the demo above, and the distances are in map units.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="loop l2">
<div><b>Limit how far local training drifts</b>FedProx adds a proximal term that keeps each local model near the global one, and lets slow clients contribute partial work. In this simulation it mostly slows the early rounds and gives little in the end (averages over 20 draws, μ = 0.5). After 3 rounds it is about 3 points lower with a Dirichlet label mix (α = 0.1 to 0.3). On the final accuracy it is within about 1 point for most settings and about 2 points lower at α = 0.1. It is higher, by about 1.5 points, only when each satellite holds one class and local training drifts strongly (in section 3 choose n = 1, then set E = 50 and μ = 0.5 in section 4). With an even label mix it changes almost nothing. So it is not a free improvement; whether it pays depends on how the data is skewed and how far local training drifts.</div>
<div><b>Do fewer local steps</b>The analysis of local SGD gets worse under non-IID data: to reach the same rate the number of local updates has to be much smaller than in the IID case. Move E down in section 4 and the gap to the IID re-deal closes; the simulation shows the same direction. The price depends on the skew. With a Dirichlet label mix, E = 1 ends about 1 to 4 points lower after 15 rounds than E = 5 for α between 0.1 and 1 (at α = 0.3, about 79 against 82 with the 10-draw button), so a smaller E needs more rounds. With one class per satellite the extra local steps are what cause the drift, so a smaller E is as good or better there.</div>
<div style="grid-column:1/-1"><b>Correct the drift directly</b>SCAFFOLD (Karimireddy et al., 2020) gives every client a <em>control variate</em> c<sub>k</sub>, an estimate of the direction its own data pulls the model, and the server keeps their average c. Each local step uses the corrected gradient ∇F<sub>k</sub>(w) − c<sub>k</sub> + c: the client’s own pull is subtracted and the average pull is added back, so local training heads for the shared low point instead of the client’s own. Tick <em>Correct the drift (SCAFFOLD)</em> beside the drawing above: with many local steps the path now ends on the ✕. The price is twofold. Every round also sends a control variate as large as the model in each direction, so communication doubles. And each client must keep its c<sub>k</sub> from one round to the next, because the real algorithm corrects this round’s steps with the estimate made at the client’s previous round. That rules SCAFFOLD out for phones that may take part only once (Reddi et al., 2021), but a constellation sends to the same satellites every round, so it suits satellites. The drawing uses an idealized version: each c<sub>k</sub> is the satellite’s exact gradient at the current global model.</div>
<div><b>Share a small common dataset, or model outputs</b>A small globally shared dataset can be used (public, non-sensitive, or a distillation of the data) to make clients more similar. For example, the server holds a small public set that every client uses to fine-tune its local model. Related is knowledge distillation: clients share what their models output (their logits, the scores before the final probabilities) instead of raw data. Sending local data to the server breaks the privacy premise of FL, and sending proxy data to everyone needs effort to collect. How much it can help: sharing a common set of 5% of the data with every client has raised accuracy on non-IID CIFAR-10 by about 30% (Zhao et al., 2018).</div>
<div><b>Give the server an optimizer</b>FedAvg’s server simply moves to the average. Treating the average change as a gradient and adding momentum (FedAvgM; Hsu et al., 2019) or an adaptive step such as Adam or Yogi on the server (FedAdam, FedYogi; Reddi et al., 2021) smooths the zigzag between rounds. Server momentum alone has lifted CIFAR-10 accuracy from 30.1% to 76.9% in a highly skewed split (Hsu et al., 2019). On CIFAR-10 split by a Dirichlet distribution with α = 0.1 (100 clients, 10 per round, a 5-layer CNN), the mean accuracy over the last 10% of rounds was 42.8% for FedAvg, 46.3% for FedProx, 50.1% with server momentum and 54.6% with FedYogi (Zeng et al., 2024).</div>
<div style="grid-column:1/-1"><b>Allow more than one model</b>Personalized or multi-task models are another option. Each client’s identity then becomes part of the model, which makes the degenerate cases easy (section 5). Common forms: fine-tune the global model on each client’s own data afterward; share the lower layers and keep a small final layer on each client (FedPer; Arivazhagan et al., 2019); keep k models and let each client train the one that fits its data best (clustered FL, such as IFCA; Ghosh et al., 2020), where satellites in the same orbital plane or over the same region are natural clusters; or learn a starting point that adapts in a few local steps (Per-FedAvg; Fallah et al., 2020). The cost is that a client with no data has no model, and a single global model is easier to validate before deployment.</div>
<div style="grid-column:1/-1"><b>Choose or group the clients</b>Instead of picking clients at random, a round can pick clients whose combined data looks more like the whole, so the sample is more representative. Hierarchical FL goes further: it groups clients with similar data, trains a sub-model for each group, then combines the sub-models into the global model. Which satellites can join a round is set by the orbit (Module 4), so free choice is limited. The demo uses all six satellites every round, so it cannot show this one.</div>
</div>
<p class="cap" style="margin-top:10px">Different kinds of skew call for different fixes. Under feature skew the labeling rule P(y | x) is shared, so one global model can make sense. One documented fix for it keeps each client’s batch-normalization layers, which normalize the signals between layers of the network, local and averages the rest (FedBN; Li et al., 2021). That suits satellites whose sensors or calibration differ. When the same features get different labels on different clients, some personalization may be essential. And limiting any one client’s contribution, which privacy also needs (Module 1 section 7), is another way to change the objective under heterogeneity. Each of these trades something for its gain, often extra communication or extra computation, so a more robust method is not free.</p>
<div class="dv"><b>Developer view</b> <span class="cap">FedAvg on three quadratic bowls, and the best single model.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def bowl_matrix(l1, l2, deg):
    t = deg * math.pi / 180
    Rm = torch.tensor([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return Rm @ torch.diag(torch.tensor([float(l1), float(l2)])) @ Rm.T

def drift_run(s, E, lr=0.2, rounds=30, scaffold=False):
    """FedAvg (or idealized SCAFFOLD) with E local gradient steps per round on loss_k(w) = 1/2 (w - a_k)^T H_k (w - a_k)."""
    H = [bowl_matrix(*p) for p in DRP]
    A = [torch.tensor([o[0] * s, o[1] * s]) for o in DRO]
    g = torch.tensor([-3.0, 2.5])
    path, cos1 = [g.clone()], None
    for r in range(rounds):
        # SCAFFOLD: c_k is satellite k's gradient at the global model, c their average (both zero for FedAvg)
        cs = [Hk @ (g - ak) if scaffold else torch.zeros(2) for Hk, ak in zip(H, A)]
        c = torch.stack(cs).mean(dim=0)
        ws = []
        for Hk, ak, ck in zip(H, A, cs):
            w = g.clone()
            for _ in range(E):
                w = w - lr * (Hk @ (w - ak) - ck + c)
            ws.append(w)
        if r == 0:
            d = [w - g for w in ws]
            pairs = [(i, j) for i in range(3) for j in range(i + 1, 3)]
            cos1 = sum(((d[i] @ d[j]) / (d[i].norm() * d[j].norm() or 1)).item() for i, j in pairs) / len(pairs)
        g = torch.stack(ws).mean(dim=0)
        path.append(g.clone())
    opt = torch.linalg.solve(sum(H), sum(Hk @ ak for Hk, ak in zip(H, A)))   # best single model
    return {"path": torch.stack(path), "g": g, "opt": opt, "dist": (g - opt).norm().item(), "cos1": cos1}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-drift-state"></pre></details></div>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one setting and averages ten draws (seeds 1 to 10), as the 10-draw button in section 4 does. Every other setting stays at the defaults: E = 20, η = 0.5, 15 rounds, no shift, equal sizes.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">Two satellites hold the same number of images. S1’s mix is 50% A and 50% B; S2’s is 50% C and 50% D. What is the skew score?</label><input id="q1" type="number" step="any" inputmode="decimal"> <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">Two satellites’ updates are (1, 0) and (1, 1). What is their update agreement (cosine similarity), to two decimals?</label><input id="q2" type="number" step="any" inputmode="decimal"> <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="alpha">Label skew: α = 100, 0.5 or 0.1</option><option value="epochs">Local epochs with one class per satellite: E = 1, 5 or 50</option><option value="prox">FedProx after 3 rounds: μ = 0, 0.5 or 1.0</option></select></div>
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
<div class="dv"><b>Developer view</b> <span class="cap">The experiment runner: ten draws per setting, and the averages in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def draws(setting, rounds, E, lr, mu=0.0, n=10, rule=rule_fedavg):
    """Repeat a whole experiment over seeds 1..n: the partition, its IID re-deal, and pooled training."""
    out = []
    for s in range(1, n + 1):
        D = make_data(**dict(setting, seed=s))
        I = redeal(D, 5 + s)
        out.append({"D": D, "part": fedavg(D, rounds, E, lr, mu, rule), "iid": fedavg(I, rounds, E, lr, mu, rule),
                    "pool": pooled(D, rounds, E, lr)})
    return out

def summarize(R, L):
    """Averages over several draws at round L, as shown in the experiment table and the design studio."""
    fin = [r["part"]["h"][L] for r in R]
    iid = [r["iid"]["h"][L] for r in R]
    gaps = [i - f for i, f in zip(iid, fin)]
    ca = [class_accuracy(r["part"]["g"], r["D"]["test"]) for r in R]
    cm = [mean([a[c] for a in ca]) for c in range(C)]
    worst = min(range(C), key=lambda c: (cm[c], c))
    return {"final": mean(fin), "lo": min(fin), "hi": max(fin), "iid": mean(iid),
            "pooled": mean([r["pool"]["h"][L] for r in R]), "gap": mean(gaps),
            "gap_sd": mean_sd(gaps)[1] if len(R) &gt; 1 else 0.0,
            "agreement": mean([r["part"]["cos1"] for r in R]), "class_means": cm, "worst": cm[worst], "worst_class": worst,
            "skew": mean([skew_score(r["D"]) for r in R]),
            "missing": any(min(class_totals(r["D"])) &lt; 5 for r in R),
            "curve": [mean([r["part"]["h"][t] for r in R]) for t in range(L + 1)]}

EXPERIMENTS = {
    "alpha": [(dict(mode="dir", alpha=a), dict(rounds=15, E=20, lr=0.5, mu=0.0)) for a in (100, 0.5, 0.1)],
    "epochs": [(dict(mode="cls", ncls=1), dict(rounds=15, E=E, lr=0.5, mu=0.0)) for E in (1, 5, 50)],
    "prox": [(dict(mode="dir", alpha=0.3), dict(rounds=3, E=20, lr=0.5, mu=mu)) for mu in (0.0, 0.5, 1.0)],

def experiment(key, n=10):
    out = []
    for part, plan in EXPERIMENTS[key]:
        R = draws(part, plan["rounds"], plan["E"], plan["lr"], plan["mu"], n)
        out.append(summarize(R, plan["rounds"]))
    return out</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s7" data-lv="3">
<h2>7 How satellite studies handle it</h2>
<div class="scroll"><table class="wrap">
<tr><th>Study</th><th>How data is made non-IID</th><th>What it reports</th></tr>
<tr><td>Split federated learning on satellites (Zhang et al., 2026)</td><td>EuroSAT (27,000 images, 10 categories) and RESISC45 (31,500 images, 45 scene classes); 12 satellites in 3 orbital planes; VGG-16. Class mix per satellite follows a Dirichlet(α) split, or a “pathological” split with only n classes.</td><td>Sequential split learning (the model is cut between satellite and ground, and satellites take turns; Module 8) is fast under IID but is not robust under non-IID data (smaller α or n), since each global update depends on data from a single satellite. The design adds class balance to which gradients are sent. A motivating figure uses α = 0.5 to show that missing gradients cause local overfitting, worse under high heterogeneity.</td></tr>
<tr><td>Federated learning in satellite constellations (Matthiesen et al., 2024)</td><td>ResNet-18 on CIFAR-10, 40 satellites in 5 orbital planes. Half of the 10 classes go to 20 satellites (orbits one and two and the first four of orbit three); the other half go to the remaining 20. So each satellite sees 5 of 10 classes.</td><td>FedSat, an asynchronous method, outperformed FedAvg and FedAsync in convergence time with a single ground station in Bremen, including on non-IID data. Satellite participation rates differ, and handling this algorithmically is an open problem.</td></tr>
</table></div>
<h3 class="sub">The constellation split, drawn</h3>
<svg id="mt" style="max-width:640px" viewBox="0 0 460 190" role="img" aria-label="A grid of 5 orbital planes of 8 satellites; the first 20 hold half the classes and the remaining 20 hold the other half"></svg>
<p class="cap" style="margin-top:4px">The constellation has 40 satellites in 5 orbital planes. The first 20 (planes 1 and 2 and the first four satellites of plane 3) share half of the CIFAR-10 classes equally; the other 20 share the other half. The order within plane 3 is only indicative.</p>
<p class="cap"><b>How to read this.</b> CIFAR-10 and EuroSAT are ordinary image sets split by a rule, not data recorded by satellites with real ground tracks.</p>
</section>

<section class="box sec" id="s8" data-lv="3">
<h2>8 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>A linear model on two features is far simpler than the CNNs used in practice. The class-mix effect shows clearly in update agreement and in per-satellite results, but the final-accuracy gap is often only a few points here. Larger effects (slower, unstable or divergent training) are described in harder settings and are not reproduced here.</li>
<li><b>How large the cost gets in real studies.</b> A small CNN needs 18 rounds of FedAvg to reach 99% on MNIST with IID clients and 173 with the two-digit pathological split, about 10 times more, yet it still reaches the target; its authors called it “impressive that averaging provides any advantage (vs. actually diverging)” on such data (McMahan et al., 2017). With highly skewed data, in the extreme one class per client, accuracy drops of up to 11% on MNIST, 51% on CIFAR-10 and 55% on keyword spotting have been measured (Zhao et al., 2018). Non-IID is not always worse, though: on Shakespeare split by speaking role, which is naturally non-IID and unbalanced, FedAvg needs 41 rounds against 192 for an IID shuffle of the same text, probably because some roles have large local datasets, which makes extra local training worthwhile (McMahan et al., 2017).</li>
<li>In this simulation the non-IID cost shows up mostly as slower progress. With one class per satellite, the gap to the IID re-deal averages about 5 points after 2 rounds, 3 after 5 and 2 after 15 (10 seeds, E = 20, η = 0.5; reproduce it with the 10-draw button and Rounds set to 2, 5 and 15).</li>
<li>One draw can mislead. If a class barely appears anywhere (small α), no method can learn it, and the pooled run suffers too. The 10-draw button shows how much results move between draws.</li>
<li>All six satellites take part every round and each one holds the same number of images unless you switch that. Real satellites join unevenly (Module 4) and arrive stale (Module 5).</li>
<li>Concept shift (same input, different label) is not modeled, and the feature shift is a simple per-satellite offset.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own partition and training plan</h2>
<p class="cap" style="margin:0 0 4px">Choose how the images are split over the six satellites and how they train, then run it. Each run averages five draws (seeds 1 to 5) and is judged against the same baseline: Dirichlet α = 0.3, E = 20, η = 0.5, 15 rounds, plain FedAvg.</p>
<div class="two">
<div>
<div class="inl"><label for="stMode">Partition</label><select id="stMode"><option value="dir">Dirichlet label mix α</option><option value="cls">Classes per satellite n</option><option value="mix">Your own grid (below)</option></select></div>
<div class="inl" id="stRowA"><label for="stA">Dirichlet α</label><input id="stA" type="number" min="0.05" max="100" step="any" value="0.3"></div>
<div class="sl w" id="stRowN"><label for="stN">Classes per satellite n</label><input id="stN" type="range" min="1" max="4" value="1"><output id="stNo">1</output></div>
<div id="stGridBox"><p class="cap" style="margin:8px 0 0">Images n<sub>k</sub> (5 to 200) and class shares for each satellite. Shares are relative and are rescaled to add up to 1. The starting grid is the constellation split of section 7: S1 to S3 hold A and B, S4 to S6 hold C and D.</p><div class="mixg" id="stGrid"></div></div>
<div class="sl w"><label for="stS">Feature shift s</label><input id="stS" type="range" min="0" max="2" step="0.1" value="0"><output id="stSo">0.0</output></div>
<div class="inl" id="stRowU"><label><input type="checkbox" id="stU"> Unequal sizes (random, as in section 3)</label></div>
</div>
<div>
<div class="inl"><label for="stRule">Server’s rule</label><select id="stRule"><option value="fedavg">FedAvg: weighted by n_k / n</option><option value="mean">Unweighted mean</option><option value="custom">Your own code (below)</option></select></div>
<div class="sl w"><label for="stE">Local epochs E</label><input id="stE" type="range" min="1" max="50" value="20"><output id="stEo">20</output></div>
<div class="sl w"><label for="stL">Learning rate η</label><input id="stL" type="range" min="0.1" max="1" step="0.05" value="0.5"><output id="stLo">0.50</output></div>
<div class="sl w"><label for="stR">Rounds R</label><input id="stR" type="range" min="2" max="40" value="15"><output id="stRo">15</output></div>
<div class="sl w"><label for="stMu">Proximal μ</label><input id="stMu" type="range" min="0" max="1.5" step="0.1" value="0"><output id="stMuo">0.0</output></div>
<p class="cap" style="margin:4px 0 0">As in section 4, μ is capped so that η × μ stays at or below 0.5.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: n = 1, E = 1"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="fair">Fair on skewed data: skew score at least 0.5 and every class at least 75%, in the fewest rounds</option><option value="gap">Match IID: skew score at least 0.4, within 1 point of the IID re-deal and at least 80%, in the fewest rounds</option><option value="sizes">Unequal sizes: your own grid with the largest satellite at least 3 times the smallest, every class at least 75%, in the fewest rounds</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: <b>accuracy</b> after the last round, the <b>gap</b> to the IID re-deal of the same images, the <b>weakest class</b>, round-1 <b>update agreement</b>, the <b>skew score</b> of the partition, and <b>rounds</b> (in each round every satellite receives and returns the model). Every number is the average of 5 draws.</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: averages of 5 draws of a simplified problem. A gap under about 1 point is within the noise.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your change have that effect, and would it still hold with real satellite images and a deeper model (section 8)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own aggregation rule</h2>
<p class="cap" style="margin:0">This is the body of the function the server calls once per round, for your partition and for its IID re-deal. Edit it, choose “Your own code” as the server’s rule above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="fedavg">Start from FedAvg</button><button type="button" data-ex="balanced">Example: class-balanced weights</button><button type="button" data-ex="half">Example: half-step server</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (globalW, updates) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code>.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_design(design, rule=rule_fedavg, n=5):
    """design: the partition (mode, alpha, ncls, mix, sizes, shift, unequal) and the plan (E, lr, rounds, mu)."""
    part = {k: design[k] for k in ("mode", "alpha", "ncls", "mix", "sizes", "shift", "unequal")}
    R = draws(part, design["rounds"], design["E"], design["lr"], design["mu"], n, rule)
    return summarize(R, design["rounds"])

def summarize(R, L):
    """Averages over several draws at round L, as shown in the experiment table and the design studio."""
    fin = [r["part"]["h"][L] for r in R]
    iid = [r["iid"]["h"][L] for r in R]
    gaps = [i - f for i, f in zip(iid, fin)]
    ca = [class_accuracy(r["part"]["g"], r["D"]["test"]) for r in R]
    cm = [mean([a[c] for a in ca]) for c in range(C)]
    worst = min(range(C), key=lambda c: (cm[c], c))
    return {"final": mean(fin), "lo": min(fin), "hi": max(fin), "iid": mean(iid),
            "pooled": mean([r["pool"]["h"][L] for r in R]), "gap": mean(gaps),
            "gap_sd": mean_sd(gaps)[1] if len(R) &gt; 1 else 0.0,
            "agreement": mean([r["part"]["cos1"] for r in R]), "class_means": cm, "worst": cm[worst], "worst_class": worst,
            "skew": mean([skew_score(r["D"]) for r in R]),
            "missing": any(min(class_totals(r["D"])) &lt; 5 for r in R),
            "curve": [mean([r["part"]["h"][t] for r in R]) for t in range(L + 1)]}

def rule_fedavg(G, updates):
    n = sum(u["n"] for u in updates)
    return sum(u["n"] / n * u["w"] for u in updates)

def rule_mean(G, updates):
    return torch.stack([u["w"] for u in updates]).mean(dim=0)</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>Data is IID when every client’s share looks like a random sample of the whole. Satellites are rarely IID, because what a satellite sees depends on where and when it looks.</li>
<li>Non-IID data comes in five kinds: label skew, feature skew, the same label looking different, the same features getting different labels, and unequal amounts. Orbits mostly create label skew and feature skew.</li>
<li>The effects to watch are updates that disagree (low update agreement), slower progress in early rounds, and weaker accuracy on some classes. In this simulation the final-accuracy gap is small, and the larger effects appear in harder settings.</li>
<li>Responses include fewer local steps, a proximal term (FedProx), choosing or grouping clients, a small shared dataset or shared model outputs, and personalized models. Each has a cost.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Understand</span>One satellite flies over open ocean and another over farmland, so their class proportions differ. Which kind of non-IID is this?</div>
<button type="button" data-m="Not quite. Feature skew changes how the inputs look, with the labeling rule shared. Here the proportion of each class differs.">Feature distribution skew</button>
<button type="button" data-m="Right. P_i(y) differs between clients, as with kangaroos found only in certain regions. (The Dirichlet and n-class sliders in this module produce exactly this.)">Label distribution skew</button>
<button type="button" data-m="Not quite. Quantity skew is about how much data each client holds, not what is in it.">Quantity skew</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Understand</span>The same land cover looks different in summer and in winter. Which kind is that?</div>
<button type="button" data-m="Right. P_i(x | y) changes while the label’s frequency can stay the same. Seasonal effects and day versus night belong under this heading.">Same label, different features</button>
<button type="button" data-m="Not quite. The label has not changed meaning; the look of the same label has.">Same features, different label</button>
<button type="button" data-m="Not quite. Label skew is about how often each class occurs.">Label distribution skew</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Analyze</span>In section 5, set n = 1. Why is each local-only model perfect on its own data but poor on the global test?</div>
<button type="button" data-m="Not quite. The model is the same size. It is the data that is narrow.">The model is too small</button>
<button type="button" data-m="Right. With one class it can just predict that class, which is trivially accurate locally and wrong for the other three classes. This is the constant-prediction point.">It learns to predict its one class everywhere</button>
<button type="button" data-m="Not quite. Nothing is lost in transmission; local-only models are never averaged.">Its updates were lost in transmission</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Remember</span>What does a small Dirichlet α, such as 0.1, do to the partition?</div>
<button type="button" data-m="Right. Small α makes each satellite’s class shares very uneven, so most of its images fall in one or two classes (compare the α = 0.1 square in section 3).">It puts most of each satellite’s images in one or two classes</button>
<button type="button" data-m="Not quite. That is what a large α does: every satellite’s mix then looks like the whole.">It gives every satellite the same mix of classes</button>
<button type="button" data-m="Not quite. Image counts are set by the unequal sizes switch, not by α.">It gives some satellites far more images than others</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Understand</span>In the drift picture, each satellite takes many local steps per round. Where does the shared model settle?</div>
<button type="button" data-m="Not quite. That happens with one local step per round. With many steps each satellite runs to the bottom of its own bowl, and the average of those bottoms is not the ✕.">Exactly on the best single model ✕</button>
<button type="button" data-m="Right. With many local steps FedAvg settles away from the pooled optimum when the satellites’ objectives differ. At zero disagreement they coincide, as for IID data.">Away from the best single model, because each satellite drifts toward its own optimum</button>
<button type="button" data-m="Not quite. The path settles after enough rounds. It just settles at the wrong place when the satellites disagree and take many steps.">Nowhere, the path never stops moving</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Remember</span>In this simulation, what did FedProx (the μ slider) do?</div>
<button type="button" data-m="Not quite. Not in this simulation. The final accuracy is within about 1 point for most settings, and about 2 points lower at α = 0.1.">It reliably raised the final accuracy on skewed data</button>
<button type="button" data-m="Not quite. The proximal term keeps each local model near the global one, but it does not make the updates agree.">It made the update agreement perfect</button>
<button type="button" data-m="Right. After 3 rounds it was about 3 points lower with a Dirichlet label mix. It helped, by about 1.5 points, only with one class per satellite and heavy local training. So it is not a free improvement.">It mostly slowed the early rounds and gave little in the end</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>You lower the number of local epochs E to reduce drift. With a Dirichlet label mix, what is the price?</div>
<button type="button" data-m="Right. Fewer local steps close the gap to the IID re-deal, but each round does less, so a smaller E needs more rounds to catch up.">It needs more rounds: E = 1 ends about 1 to 4 points lower than E = 5 after 15 rounds</button>
<button type="button" data-m="Not quite. With a Dirichlet mix a smaller E ends lower after the same number of rounds. Only with one class per satellite is a smaller E as good or better.">Nothing, a smaller E is always at least as good</button>
<button type="button" data-m="Not quite. E changes how much each satellite trains per round, not the size of the model.">The model becomes larger and costs more to send</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Analyze</span>With one class per satellite, when is the gap between your partition and the IID re-deal largest?</div>
<button type="button" data-m="Not quite. The gap shrinks with rounds in this simulation: about 5 points after 2 rounds, 3 after 5 and 2 after 15.">After many rounds, once the drift has built up</button>
<button type="button" data-m="Not quite. It changes considerably: about 5 points after 2 rounds, 3 after 5 and 2 after 15.">It is the same after every round</button>
<button type="button" data-m="Right. About 5 points after 2 rounds, 3 after 5 and 2 after 15 (10 seeds, E = 20, η = 0.5). In this simulation the non-IID cost shows up mostly as slower progress.">In the first few rounds</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Evaluate</span>A team’s satellites each hold one class (n = 1), and they can afford 15 rounds. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. With one class per satellite more local steps mean more drift: over ten draws E = 50 ended about 2.5 points below the IID re-deal, the furthest of the settings tried.">E = 50 local epochs, plain FedAvg</button>
<button type="button" data-m="Right. Fewer local steps cause less drift: E = 1 matched the IID re-deal and E = 5 ended within about 1 point (ten draws). With a Dirichlet mix a small E would cost rounds instead, so the choice depends on how the data is skewed.">E = 1 to 5 local epochs, plain FedAvg</button>
<button type="button" data-m="Not quite. FedProx won back only part of the drift (about 84% against about 83% without it), still below E = 1 (about 85%). Fewer local steps avoid the drift instead of correcting it.">E = 50 with FedProx, μ = 0.5</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<p class="key" style="margin-top:16px">Next: Module 4, intermittent contact (choose it from the module list at the top of the page)</p>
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

/* ---------- Module 3 simulation: data, partitions, model, training ---------- */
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
function gamma(a, r) {
  /* One Gamma(a, 1) draw (Marsaglia–Tsang). Dirichlet shares are Gamma draws divided by their sum. */
  if (a < 1) return gamma(a + 1, r) * Math.pow(r(), 1 / a);
  var d = a - 1 / 3, c = 1 / Math.sqrt(9 * d);
  for (;;) {
    var x = gauss(r), v = 1 + c * x;
    if (v <= 0) continue;
    v = v * v * v;
    var u = r();
    if (Math.log(u) < .5 * x * x + d - d * v + d * Math.log(v)) return d * v;
  }
}
var C = 4, K = 6, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0;
/* One point of class c: a draw from that class's blob (spread SD around its center). */
function pt(c, r) { return { x: CEN[c][0] + gauss(r) * SD, y: CEN[c][1] + gauss(r) * SD, c: c }; }

function makeData(o) {
  /* Make the six satellites' data and the test set.
     o: { mode: 'dir' | 'cls' | 'mix', alpha, ncls, mix: [six class-share rows], sizes: [six counts] or null,
          shift, unequal, seed } */
  var r = rng(o.seed || 11), sizes = [], i, k, c;
  for (k = 0; k < K; k++)                                  // how many images each satellite holds
    sizes.push(o.sizes ? o.sizes[k] : o.unequal ? Math.max(12, Math.round(50 * Math.exp(0.9 * gauss(r) - 0.4))) : 50);
  var cl = [];
  for (k = 0; k < K; k++) {
    var p = [];                                            // satellite k's class mix
    if (o.mode == 'cls') {                                 // n classes each, handed out in turn
      for (c = 0; c < C; c++) p.push(0);
      for (var j = 0; j < o.ncls; j++) p[(k + j) % C] = 1 / o.ncls;
    } else if (o.mode == 'mix') {                          // a mix typed in by the learner
      var t = 0;
      for (c = 0; c < C; c++) t += o.mix[k][c];
      for (c = 0; c < C; c++) p.push(o.mix[k][c] / t);
    } else {                                               // Dirichlet(alpha) shares
      var s = 0;
      for (c = 0; c < C; c++) { var gv = gamma(o.alpha, r); p.push(gv); s += gv; }
      for (c = 0; c < C; c++) p[c] /= s;
    }
    var ang = r() * 6.2832, sh = [Math.cos(ang) * o.shift, Math.sin(ang) * o.shift], d = [];
    for (i = 0; i < sizes[k]; i++) {                       // draw a class from the mix, then a point of that class
      var u = r(), acc = 0, cc = C - 1;
      for (c = 0; c < C; c++) { acc += p[c]; if (u < acc) { cc = c; break; } }
      var q = pt(cc, r);
      q.x += sh[0]; q.y += sh[1];                          // feature shift: move the whole satellite
      d.push(q);
    }
    cl.push({ d: d, p: p, n: sizes[k] });
  }
  var rt = rng(777), test = [];                            // 1,000 test points, 250 per class, no shift
  for (i = 0; i < 1000; i++) test.push(pt(i % C, rt));
  return { cl: cl, test: test };
}
function redeal(D, seed) {
  /* IID re-deal: shuffle every image and deal them back out in the same sizes. */
  var r = rng(seed), all = [];
  D.cl.forEach(function (c) { c.d.forEach(function (q) { all.push(q); }); });
  for (var i = all.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), t = all[i]; all[i] = all[j]; all[j] = t; }
  var o = 0, cl = D.cl.map(function (c) {
    var d = all.slice(o, o + c.n), cnt = [0, 0, 0, 0];
    o += c.n;
    d.forEach(function (q) { cnt[q.c]++; });
    return { d: d, p: cnt.map(function (v) { return v / c.n; }), n: c.n };
  });
  return { cl: cl, test: D.test };
}
function logits(w, q) {
  /* The model: a linear softmax classifier. w holds [wx, wy, b] for each of the 4 classes (12 numbers). */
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
  /* Local training: E passes of full-batch gradient descent on the cross-entropy loss.
     With mu > 0 the proximal term of FedProx, mu * (w - g), pulls w back toward the global weights g. */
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
function cosine(a, b) {
  var s = 0, x = 0, y = 0;
  for (var i = 0; i < a.length; i++) { s += a[i] * b[i]; x += a[i] * a[i]; y += b[i] * b[i]; }
  return x && y ? s / Math.sqrt(x * y) : 0;
}
function agreement(ws, g) {
  /* Update agreement: the average cosine similarity between every pair of updates (w_k - g). */
  var ds = ws.map(function (w) { return w.map(function (v, i) { return v - g[i]; }); }), s = 0, m = 0;
  for (var i = 0; i < ds.length; i++) for (var j = i + 1; j < ds.length; j++) { s += cosine(ds[i], ds[j]); m++; }
  return s / m;
}
/* The server's rules. updates: one entry per satellite, { w, n, mix }. FedAvg weights each by n_k / n. */
var RULES = {
  fedavg: function (globalW, updates) {
    var n = 0, out = new Array(C * 3).fill(0);
    updates.forEach(function (u) { n += u.n; });
    updates.forEach(function (u) { var f = u.n / n; for (var k = 0; k < C * 3; k++) out[k] += f * u.w[k]; });
    return out;
  },
  mean: function (globalW, updates) {
    var out = new Array(C * 3).fill(0);
    updates.forEach(function (u) { for (var k = 0; k < C * 3; k++) out[k] += u.w[k] / updates.length; });
    return out;
  }
};
function fedavg(D, o, rule) {
  /* Federated training: every satellite trains each round, the server applies the rule (FedAvg by default).
     o: { rounds, E, lr, mu }. Returns the accuracy after each round, the final weights and round 1's update agreement. */
  rule = rule || RULES.fedavg;
  var g = new Array(C * 3).fill(0), h = [acc(g, D.test)], cos1 = null;
  for (var t = 0; t < o.rounds; t++) {
    var ws = D.cl.map(function (c) { return train(g, c.d, o.E, o.lr, o.mu, g); });
    if (t == 0) cos1 = agreement(ws, g);
    var ng = rule(g.slice(), ws.map(function (w, i) { return { w: w, n: D.cl[i].n, mix: D.cl[i].p.slice() }; }));
    if (!ng || ng.length !== C * 3 || !ng.every(function (x) { return typeof x === 'number' && isFinite(x); }))
      throw new Error('The rule must return 12 finite numbers.');
    g = ng;
    h.push(acc(g, D.test));
  }
  return { h: h, g: g, cos1: cos1 };
}
function pooled(D, o) {
  /* Pooled baseline: the same number of gradient steps on all the images in one place. */
  var all = [];
  D.cl.forEach(function (c) { c.d.forEach(function (q) { all.push(q); }); });
  var g = new Array(C * 3).fill(0), h = [acc(g, D.test)];
  for (var t = 0; t < o.rounds; t++) { g = train(g, all, o.E, o.lr, 0, g); h.push(acc(g, D.test)); }
  return { h: h, g: g };
}
function localOnly(D, o) {
  /* Section 5: a model trained only on one satellite's images, with the same total steps (rounds × E). */
  return D.cl.map(function (c) {
    var w = train(new Array(12).fill(0), c.d, o.rounds * o.E, o.lr, 0, null);
    return { own: acc(w, c.d), glob: acc(w, D.test) };
  });
}
function skewScore(D) {
  /* Skew score: each satellite's distance from the pooled mix (half the sum of absolute differences),
     averaged with weights n_k / n. 0 = every satellite has the same mix; 0.75 = one class each. */
  var nT = 0, q = [0, 0, 0, 0], sk = 0, j;
  D.cl.forEach(function (s) { nT += s.n; for (j = 0; j < 4; j++) q[j] += s.n * s.p[j]; });
  q = q.map(function (v) { return v / nT; });
  D.cl.forEach(function (s) { var tv = 0; for (j = 0; j < 4; j++) tv += Math.abs(s.p[j] - q[j]); sk += s.n / nT * tv / 2; });
  return sk;
}
function classTotals(D) {
  var tot = [0, 0, 0, 0];
  D.cl.forEach(function (s) { s.d.forEach(function (q) { tot[q.c]++; }); });
  return tot;
}
/* First round at which a curve reaches a target (null if never). */
function within(h, target) { for (var i = 0; i < h.length; i++) if (h[i] >= target) return i; return null; }

/* Section 1 map: how many cells of each land type lie under each satellite's strip. */
var MAPS = ['AAAAAAAABBBBBAAAAAAAAAAA', 'AAAAABBBBBBBBBBBAAAAAAAA', 'AAABBBBBBBDDBBBBBAACCAAA', 'AAABBBBDDBBBBBBAACCCCCAA', 'AAAACCCCCBBBBBAAACCCCCDA', 'AAAACCCCCCCBBBAAAAACCDDA',
            'AAAAAACCCCBBBBBAAAAAAAAA', 'AAAAAAAACBBBBBBAAAAAAAAA', 'AAAAAAAAAABBBBBBAAAAAAAA', 'AAAAAAAAAAABBBBAAAAAAAAA', 'AAAAAAAAAAAAAAAAAAAAAAAA', 'AAAAAAAAAAAAAAAAAAAAAAAA'];
function trackRow(k, x, amp) {                              // the row a satellite's track crosses at column x
  var mid = [2, 5.5, 9], ph = [0, 1.2, 2.4];
  return mid[k] + amp * Math.sin(2 * Math.PI * (x + .5) / 24 * 1.5 + ph[k]);
}
function mapCounts(amp, w) {
  var cnt = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
  for (var k = 0; k < 3; k++)
    for (var x = 0; x < 24; x++) {
      var ry = trackRow(k, x, amp);
      for (var y = 0; y < 12; y++)
        if (Math.abs(y + .5 - ry - .5 + .5 - .5) <= w / 2) cnt[k]['ABCD'.indexOf(MAPS[y][x])]++;   // cell under the strip
    }
  return cnt;
}

/* Section 6 drift picture: three quadratic bowls, FedAvg with E local steps of size 0.2, 30 rounds. */
var DRO = [[-1.5, -.8], [1.6, -.9], [0, 1.7]], DRP = [[2, .3, 20], [.3, 2, 0], [1.2, .5, -40]];
function bowls() {
  return DRP.map(function (p) { var t = p[2] * Math.PI / 180; return { l1: p[0], l2: p[1], c: Math.cos(t), s: Math.sin(t) }; });
}
function Hx(h, u) {                                         // multiply u by the bowl's curvature matrix
  var a = h.c * u[0] + h.s * u[1], b = -h.s * u[0] + h.c * u[1];
  a *= h.l1; b *= h.l2;
  return [h.c * a - h.s * b, h.s * a + h.c * b];
}
function driftRun(s, E, scaf) {
  var H = bowls(), A = DRO.map(function (o) { return [o[0] * s, o[1] * s]; }), g = [-3, 2.5], tr = [g.slice()], cos1 = null, lr = .2, R = 30;
  for (var r = 0; r < R; r++) {
    // SCAFFOLD (idealized): c_k is satellite k's gradient at the global model, c their average; both zero for FedAvg
    var cs = A.map(function (a, k) { return scaf ? Hx(H[k], [g[0] - a[0], g[1] - a[1]]) : [0, 0]; }),
        c = [(cs[0][0] + cs[1][0] + cs[2][0]) / 3, (cs[0][1] + cs[1][1] + cs[2][1]) / 3];
    var ws = A.map(function (a, k) {                       // each satellite runs E gradient steps on its own bowl
      var w = g.slice();
      for (var e = 0; e < E; e++) { var gr = Hx(H[k], [w[0] - a[0], w[1] - a[1]]); gr = [gr[0] - cs[k][0] + c[0], gr[1] - cs[k][1] + c[1]]; w = [w[0] - lr * gr[0], w[1] - lr * gr[1]]; }
      return w;
    });
    if (r == 0) {
      var r1 = ws.map(function (w) { return [w[0] - g[0], w[1] - g[1]]; }), sc = 0, m = 0;
      for (var i = 0; i < 3; i++) for (var j = i + 1; j < 3; j++) {
        var u = r1[i], v = r1[j];
        sc += (u[0] * v[0] + u[1] * v[1]) / (Math.hypot(u[0], u[1]) * Math.hypot(v[0], v[1]) || 1); m++;
      }
      cos1 = sc / m;
    }
    g = [(ws[0][0] + ws[1][0] + ws[2][0]) / 3, (ws[0][1] + ws[1][1] + ws[2][1]) / 3];
    tr.push(g.slice());
  }
  var M = [[0, 0], [0, 0]], b = [0, 0];                     // best single model: solve (sum H_k) w = sum H_k a_k
  H.forEach(function (h, k) {
    var e1 = Hx(h, [1, 0]), e2 = Hx(h, [0, 1]);
    M[0][0] += e1[0]; M[1][0] += e1[1]; M[0][1] += e2[0]; M[1][1] += e2[1];
    var ha = Hx(h, A[k]); b[0] += ha[0]; b[1] += ha[1];
  });
  var det = M[0][0] * M[1][1] - M[0][1] * M[1][0], opt = [(b[0] * M[1][1] - b[1] * M[0][1]) / det, (M[0][0] * b[1] - M[1][0] * b[0]) / det];
  return { H: H, A: A, tr: tr, g: g, opt: opt, dist: Math.hypot(g[0] - opt[0], g[1] - opt[1]), cos1: cos1 };
}

function draws(o, op, n, rule) {
  /* Repeat a whole experiment over seeds 1..n: your partition, the IID re-deal of it, and pooled. */
  var out = [];
  for (var s = 1; s <= n; s++) {
    var oo = {}, k; for (k in o) oo[k] = o[k]; oo.seed = s;
    var d = makeData(oo), i = redeal(d, 5 + s);
    out.push({ seed: s, D: d, part: fedavg(d, op, rule), iid: fedavg(i, op, rule), pool: pooled(d, op) });
  }
  return out;
}
function meanSd(x) {
  var m = x.reduce(function (u, v) { return u + v; }, 0) / x.length,
      v = x.reduce(function (u, w) { return u + (w - m) * (w - m); }, 0) / (x.length - 1);
  return [m, Math.sqrt(v)];
}
function summarize(R, L) {
  /* Summary of several draws at round L: the averages shown in the experiment table and the design studio. */
  function mean(a) { return a.reduce(function (u, v) { return u + v; }, 0) / a.length; }
  var fin = R.map(function (r) { return r.part.h[L]; }), iid = R.map(function (r) { return r.iid.h[L]; }),
      gaps = R.map(function (r, i) { return iid[i] - fin[i]; }),
      ca = R.map(function (r) { return classAcc(r.part.g, r.D.test); }),
      cm = [0, 1, 2, 3].map(function (c) { return mean(ca.map(function (a) { return a[c]; })); }),
      worst = 0;
  for (var c = 1; c < 4; c++) if (cm[c] < cm[worst]) worst = c;
  var curve = [];
  for (var t = 0; t <= L; t++) curve.push(mean(R.map(function (r) { return r.part.h[t]; })));
  return {
    final: mean(fin), lo: Math.min.apply(null, fin), hi: Math.max.apply(null, fin),
    iid: mean(iid), pooled: mean(R.map(function (r) { return r.pool.h[L]; })),
    gap: mean(gaps), gapSd: R.length > 1 ? meanSd(gaps)[1] : 0,
    agreement: mean(R.map(function (r) { return r.part.cos1; })),
    classMeans: cm, worst: cm[worst], worstClass: worst,
    skew: mean(R.map(function (r) { return skewScore(r.D); })),
    missing: R.some(function (r) { return classTotals(r.D).some(function (v) { return v < 5; }); }),
    curve: curve
  };
}

/* ---------- Module 3: levels, activities, experiments, design studio, developer view ---------- */
var CN = ['A', 'B', 'C', 'D'], CCOL = ['--c0', '--c1', '--c2', '--c3'];

/* ----- Beginner: remember and understand ----- */
function m3Beginner() {
  var DEFS = ['Every client’s data looks like a random sample of all the data',
              'Each client’s data follows its own distribution, which differs from the others’',
              'The distribution of inputs x and labels y on client i',
              'The distribution that decides which clients take part',
              'Data on one device that arrives in order, such as consecutive video frames',
              'How many rows of the map the camera strip covers'];
  var h1 = 'Reread the start of section 1.';
  quizSel('bmatch', [
    { q: '<b>IID</b> data', opts: DEFS, a: 0, why: 'Independent and identically distributed: shuffle and deal, and each share looks like the whole.', hint: h1 },
    { q: '<b>Non-IID</b> data', opts: DEFS, a: 1, why: 'P_i differs from P_j for different clients.', hint: h1 },
    { q: '<b>P<sub>i</sub>(x, y)</b>', opts: DEFS, a: 2, why: 'Federated data is drawn by first picking a client, then an example from that client’s own distribution.', hint: h1 },
    { q: '<b>Q</b>', opts: DEFS, a: 3, why: 'If Q changes during training, as with phones that train at night, independence breaks too.', hint: 'See “Two further sources of difference” at the end of section 2.' },
    { q: '<b>Intra-client correlation</b>', opts: DEFS, a: 4, why: 'It can usually be fixed by shuffling locally, so this module is about differences between clients.', hint: 'See the paragraph after the three boxes in section 1.' },
    { q: '<b>Swath width</b>', opts: DEFS, a: 5, why: 'A wider strip covers more kinds of land, so the satellites’ mixes grow more alike.', hint: 'See “How to read it” under the map.' }
  ], function () { mark(1, 'match'); });
  var PARTS = ['P_i(y): how common each class is', 'P_i(x), with the labeling rule P(y | x) shared', 'P_i(x | y): how one label looks',
               'P_i(y | x): which label one input gets', 'How much data each client holds'], h2 = 'Use the “What changes” column of the table in section 2.';
  quizSel('bparts', [
    { q: '<b>Label distribution skew</b>', opts: PARTS, a: 0, why: 'Also called prior probability shift.', hint: h2 },
    { q: '<b>Feature distribution skew</b>', opts: PARTS, a: 1, why: 'Also called covariate shift.', hint: h2 },
    { q: '<b>Same label, different features</b>', opts: PARTS, a: 2, why: 'Also called concept drift.', hint: h2 },
    { q: '<b>Same features, different label</b>', opts: PARTS, a: 3, why: 'Also called concept shift.', hint: h2 },
    { q: '<b>Quantity skew</b>', opts: PARTS, a: 4, why: 'Also called unbalancedness.', hint: h2 }
  ], function () { mark(1, 'parts'); });
  var KINDS = ['Label distribution skew', 'Feature distribution skew', 'Same label, different features', 'Same features, different label', 'Quantity skew'],
      h3 = 'Ask which part of P_i(x, y) changes, then use section 2.';
  quizSel('bclass', [
    { q: 'Satellite 1’s track crosses mostly ocean; Satellite 2’s crosses mostly farmland.', opts: KINDS, a: 0, why: 'The share of each class differs.', hint: h3 },
    { q: 'Two satellites carry cameras with different calibration.', opts: KINDS, a: 1, why: 'The inputs look different; the labeling rule is the same.', hint: h3 },
    { q: 'One satellite images a forest under snow, another in summer.', opts: KINDS, a: 2, why: 'One label, “forest”, looks different on each satellite.', hint: h3 },
    { q: 'Two operators label the same flooded field “wet” and “flooded”.', opts: KINDS, a: 3, why: 'The same input gets different labels.', hint: h3 },
    { q: 'One satellite collects five times as many images as another.', opts: KINDS, a: 4, why: 'The amount differs, not the content.', hint: h3 },
    { q: 'In the section 1 map you widen the swath. The satellites’ class mixes become…', opts: ['More alike', 'Less alike', 'Unchanged'], a: 0,
      why: 'Each strip covers more kinds of land, so each mix looks more like the whole map.', hint: 'Try it: move the swath slider in section 1 and watch the bars.' }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
function m3Compare(list) {                                  // list: [{ name, o, op }]; each averaged over seeds 1 to 10
  return list.map(function (x) {
    var o = { mode: x.o.mode, alpha: x.o.alpha || 1, ncls: x.o.ncls || 1, shift: 0, unequal: false };
    return summarize(draws(o, x.op, 10), x.op.rounds);
  });
}
function m3Exp(names, list, pick, verdict, why, tie) {
  var res = m3Compare(list.map(function (x, i) { return { name: names[i], o: x[0], op: x[1] }; })), L = list[0][1].rounds,
      score = res.map(pick), best = Math.max.apply(null, score),
      win = score.map(function (s, i) { return best - s <= tie ? i : -1; }).filter(function (i) { return i >= 0; }),
      cols = ['--c0', '--acc', '--c1'];
  var correct = win.length === res.length ? [res.length] : win;
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], pts: r.curve.map(function (v, t) { return [t, v]; }) }; }),
    chart: { x0: 0, x1: L, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: L > 6 ? [0, 5, 10, L] : [0, 1, 2, L], xlab: 'round (average of 10 draws)', ref: { y: .871, label: 'best possible ≈ 87%' } },
    head: ['Setting', 'Your partition', 'IID re-deal', 'Gap', 'Agreement, round 1', 'Worst class'],
    rows: res.map(function (r, i) {
      return [dot(cols[i]) + names[i], pc(r.final), pc(r.iid), (r.gap * 100).toFixed(1) + ' points', r.agreement.toFixed(2), CN[r.worstClass] + ' ' + pc(r.worst, 0)];
    }),
    correct: correct,
    verdict: win.length === res.length ? 'All three came out about the same.' : win.map(function (i) { return names[i]; }).join(' and ') + ' ' + verdict,
    why: why,
    live: res.map(function (r, i) { return { setting: names[i], finalAccuracy: r.final, iidRedeal: r.iid, gap: r.gap, agreementRound1: r.agreement, classMeans: r.classMeans, curve: r.curve }; })
  };
}
var M3EXP = {
  alpha: { q: 'Which label mix makes the six satellites’ round-1 updates agree least?', opts: ['α = 100', 'α = 0.5', 'α = 0.1', 'No difference'],
    run: function () {
      return m3Exp(['α = 100', 'α = 0.5', 'α = 0.1'], [100, .5, .1].map(function (a) { return [{ mode: 'dir', alpha: a }, { rounds: 15, E: 20, lr: .5, mu: 0 }]; }),
        function (r) { return -r.agreement; }, 'had the lowest update agreement.',
        'A small α puts most of each satellite’s images in one or two classes, so each satellite’s first update points toward its own classes and the six updates agree less: the cosine falls from near 1 at α = 100 to about 0.3 at α = 0.1. The final model also ends lower, and the loss is concentrated on the classes few satellites hold (compare the worst-class column).', 0.02);
    } },
  epochs: { q: 'With one class per satellite, which number of local epochs ends closest to the IID re-deal after 15 rounds?', opts: ['E = 1', 'E = 5', 'E = 50', 'No difference'],
    run: function () {
      return m3Exp(['E = 1', 'E = 5', 'E = 50'], [1, 5, 50].map(function (E) { return [{ mode: 'cls', ncls: 1 }, { rounds: 15, E: E, lr: .5, mu: 0 }]; }),
        function (r) { return -r.gap; }, 'ended closest to the IID re-deal.',
        'With one class per satellite, every local step pulls a satellite’s model toward predicting its own class. More local epochs mean more drift before the server averages, so E = 50 ends furthest from the re-deal. With E = 1 and every satellite taking part, FedAvg is the same as one step of gradient descent on all the data, so it matches the re-deal exactly. With a Dirichlet mix the trade-off is different: E = 1 needs more rounds (section 6).', 0.003);
    } },
  prox: { q: 'At α = 0.3, which proximal strength μ gives the highest accuracy after only 3 rounds?', opts: ['μ = 0 (plain FedAvg)', 'μ = 0.5', 'μ = 1.0', 'No difference'],
    run: function () {
      return m3Exp(['μ = 0', 'μ = 0.5', 'μ = 1.0'], [0, .5, 1].map(function (mu) { return [{ mode: 'dir', alpha: .3 }, { rounds: 3, E: 20, lr: .5, mu: mu }]; }),
        function (r) { return r.final; }, 'had the highest accuracy after 3 rounds.',
        'The proximal term pulls each local model back toward the global one, so every round moves the global model less. After only 3 rounds that shows as lower accuracy, 3 to 5 points here. FedProx is a brake on drift, not a free improvement: in this simulation it helped only with one class per satellite and heavy local training (section 6).', 0.003);
    } }
};
function m3Intermediate() {
  numPair({ id: 'q1', ans: 0.5, tol: 0.011, right: 'The pooled mix is 25% of each class. Each satellite differs from it by ½ × (0.25 + 0.25 + 0.25 + 0.25) = 0.5, and the average of 0.5 and 0.5 is 0.5.',
            hint: 'First work out the pooled mix, then half the sum of absolute differences for each satellite, then average.' },
          { id: 'q2', ans: 0.707, tol: 0.011, right: '(1 × 1 + 0 × 1) ÷ (1 × √2) = 0.71. The updates point 45° apart.',
            hint: 'Cosine similarity = (u · v) ÷ (|u| × |v|), with |(1, 1)| = √2.' }, 2, 'calc');
  initPredict({ exps: M3EXP });
  var hb = 'Reread the paragraph in the section named in the question.';
  quizSel('bill', [
    { q: 'Section 4, feature shift s = 2 and α = 100: the IID re-deal ends below your partition. What causes it?',
      opts: ['The re-deal mixes six differently shifted clouds, which blurs each class, while the test set has no shift', 'The re-deal holds fewer images', 'FedAvg weights the re-deal differently'],
      a: 0, why: 'Each satellite’s own cloud is clean by itself; mixed together they blur.', hint: 'See “When the IID re-deal scores lower” in section 4.' },
    { q: 'Section 5, n = 1: a local-only model scores about 25 to 50% on the global test. What explains the 25%?',
      opts: ['The test set has four equally common classes and the model predicts only its own', 'The learning rate is too small', 'The test points are shifted'],
      a: 0, why: 'Always saying one class is right on a quarter of a balanced test set.', hint: hb },
    { q: 'Section 6: the shared model settles away from ✕. What must both be present?',
      opts: ['Disagreement above 0 and more than one local step per round', 'Disagreement above 0, with any number of steps', 'Many local steps, with or without disagreement'],
      a: 0, why: 'With no disagreement every bowl has the same low point; with one step per round the average of the gradients is the pooled gradient.', hint: 'Set each slider in section 6 to its lowest value in turn.' },
    { q: 'Unequal sizes cost about 9 points with one class per satellite but almost nothing with an even mix. Why?',
      opts: ['With one class each, the large satellites’ classes dominate the n_k / n average', 'Unequal sizes add noise to every update', 'Small satellites train for fewer epochs'],
      a: 0, why: 'The weights follow image counts, so a class held by small satellites is under-represented.', hint: 'See the quantity-skew row of the table in section 2.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
function m3Grid() {
  var DEF = [[1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]],
      h = '<span></span><b>n<sub>k</sub></b>' + CN.map(function (c) { return '<b>' + c + '</b>'; }).join('');
  $('stGrid').style.gridTemplateColumns = '44px repeat(5,minmax(0,1fr))';
  for (var k = 0; k < 6; k++) {
    h += '<span>S' + (k + 1) + '</span><input type="number" min="5" max="200" step="1" value="50" aria-label="Images held by S' + (k + 1) + '">';
    for (var c = 0; c < 4; c++) h += '<input type="number" min="0" max="100" step="any" value="' + DEF[k][c] + '" aria-label="Share of class ' + CN[c] + ' on S' + (k + 1) + '">';
  }
  $('stGrid').innerHTML = h;
}
function m3Mode() {
  var m = $('stMode').value;
  $('stRowA').hidden = m !== 'dir'; $('stRowN').hidden = m !== 'cls'; $('stGridBox').hidden = m !== 'mix'; $('stRowU').hidden = m === 'mix';
}
function m3Mu() {
  var lr = +$('stL').value, mc = Math.min(1.5, Math.floor(0.5 / Math.max(.1, lr) * 10 + 1e-9) / 10);
  $('stMu').max = mc; if (+$('stMu').value > mc) $('stMu').value = mc;
  $('stMuo').textContent = (+$('stMu').value).toFixed(1); $('stLo').textContent = lr.toFixed(2);
}
function m3Read() {
  var m = $('stMode').value, mix = null, sizes = null;
  if (m === 'mix') {
    var v = []; each('#stGrid input', function (i) { v.push(+i.value); });
    mix = []; sizes = [];
    for (var k = 0; k < 6; k++) {
      sizes.push(Math.max(5, Math.min(200, Math.round(v[k * 5]) || 5)));
      var row = v.slice(k * 5 + 1, k * 5 + 5).map(function (x) { return Math.max(0, x || 0); });
      if (row[0] + row[1] + row[2] + row[3] <= 0) throw new Error('Row S' + (k + 1) + ' needs at least one class share above 0.');
      mix.push(row);
    }
  }
  var a = parseFloat($('stA').value);
  if (m === 'dir' && !(a >= 0.05 && a <= 100)) throw new Error('Choose α between 0.05 and 100.');
  return { mode: m, alpha: m === 'dir' ? a : 1, ncls: +$('stN').value, mix: mix, sizes: sizes, shift: +$('stS').value,
           unequal: m !== 'mix' && $('stU').checked, E: +$('stE').value, lr: +$('stL').value, rounds: +$('stR').value, mu: +$('stMu').value };
}
/* One design, averaged over seeds 1 to 5: the studio's measure of a run. */
function m3RunDesign(d, rule) {
  var o = { mode: d.mode, alpha: d.alpha, ncls: d.ncls, mix: d.mix, sizes: d.sizes, shift: d.shift, unequal: d.unequal };
  return summarize(draws(o, { rounds: d.rounds, E: d.E, lr: d.lr, mu: d.mu }, 5, rule), d.rounds);
}
var M3BASE = { mode: 'dir', alpha: .3, ncls: 1, mix: null, sizes: null, shift: 0, unequal: false, E: 20, lr: .5, rounds: 15, mu: 0 };
function m3Diff(d, rule) {
  var x = [];
  if (d.mode === 'dir' && d.alpha !== .3) x.push('α = ' + d.alpha);
  if (d.mode === 'cls') x.push(d.ncls + ' class' + (d.ncls > 1 ? 'es' : '') + ' per satellite');
  if (d.mode === 'mix') x.push('own grid: ' + d.mix.map(function (r, k) { return d.sizes[k] + ' (' + r.join(':') + ')'; }).join(', '));
  if (d.shift) x.push('shift s = ' + d.shift.toFixed(1));
  if (d.unequal) x.push('unequal sizes');
  if (d.E !== 20) x.push('E = ' + d.E);
  if (d.lr !== .5) x.push('η = ' + d.lr.toFixed(2));
  if (d.rounds !== 15) x.push(d.rounds + ' rounds');
  if (d.mu) x.push('μ = ' + d.mu.toFixed(1));
  if (rule !== 'fedavg') x.push({ mean: 'unweighted mean', custom: 'your own rule' }[rule]);
  return x.length ? x.join('; ') : 'nothing (same as baseline)';
}
function m3Notes(r, b) {
  var d = r.design, n = [], g = r.gap * 100;
  n.push('Accuracy: ' + pc(r.final) + ' at the last round, the average of 5 draws (' + pc(r.lo) + ' to ' + pc(r.hi) + '). The baseline averaged ' + pc(b.final) + '.');
  n.push('Cost of the partition: the IID re-deal of the same images reached ' + pc(r.iid) + ', so your partition ends ' +
    (g >= 0 ? g.toFixed(1) + ' points below it' : (-g).toFixed(1) + ' points above it') +
    (r.gapSd ? ' (draw-to-draw spread about ±' + (r.gapSd * 100).toFixed(1) + ')' : '') + '.' + (Math.abs(g) < 1 ? ' That is within the noise of a few draws, so treat the two as equal.' :
    g < 0 ? ' The re-deal uses the same rule and sizes, so here the split itself is not what costs accuracy.' : ''));
  n.push('Fairness: the weakest class is ' + CN[r.worstClass] + ' at ' + pc(r.worst) + ' (baseline: class ' + CN[b.worstClass] + ' at ' + pc(b.worst) + ').');
  n.push('Disagreement: round-1 update agreement ' + r.agreement.toFixed(2) + ' against ' + b.agreement.toFixed(2) + ' for the baseline; skew score ' + r.skew.toFixed(2) + '.');
  if (r.missing) n.push('Coverage: in at least one draw a class has fewer than 5 images on all six satellites together, so no rule can learn it. Average over draws hides how bad that draw is.');
  if (d.E === 1 && d.mu === 0 && !d.unequal && d.mode !== 'mix') n.push('E = 1: with every satellite taking part and equal sizes, one local step then averaging is exactly one gradient step on all the data, so the IID re-deal and your partition coincide. The price is progress per round.');
  else if (d.E !== 20) n.push('Local epochs: E = ' + d.E + ' against 20. More local steps per round mean more progress per round but more drift when the satellites differ (section 6).');
  if (d.mu) n.push('Proximal term: μ = ' + d.mu.toFixed(1) + ' keeps local models near the global one. In this simulation it slows early rounds and helps only with one class per satellite and heavy local training.');
  if (d.shift) n.push('Feature shift: with s = ' + d.shift.toFixed(1) + ' the IID re-deal mixes differently shifted clouds, so it is no longer a clean comparison (section 4).');
  if (d.unequal || (d.mode === 'mix' && Math.max.apply(null, d.sizes) >= 3 * Math.min.apply(null, d.sizes)))
    n.push('Sizes: FedAvg weights each satellite by n_k / n, so the classes held by large satellites dominate the average. An unweighted mean gives every satellite the same say.');
  if (r.rule === 'mean' && !d.unequal && d.mode !== 'mix') n.push('Rule: with equal sizes the unweighted mean is the same as FedAvg.');
  if (r.rule === 'custom') n.push('Rule: your own code ran in every round, for your partition and for its IID re-deal.');
  n.push('Communication: ' + d.rounds + ' rounds means each satellite receives and returns the model ' + d.rounds + ' times.');
  return n;
}
function m3StudioChart(runs) {
  var N = Math.max.apply(null, runs.map(function (r) { return r.design.rounds; })),
      ser = runs.map(function (r) { return { name: r.name, col: r.col, w: r.base ? 2 : 2.5, dash: r.base ? 1 : 0, pts: r.curve.map(function (v, t) { return [t, v]; }) }; });
  lineChart('stc', ser, { x0: 0, x1: N, y0: .2, y1: 1, yt: [.25, .5, .75, 1], yfmt: function (y) { return y * 100 + '%'; }, xt: [0, Math.round(N / 2), N], xlab: 'round (average of 5 draws)', ref: { y: .871, label: 'best possible ≈ 87%' } });
  legend('stl', ser);
}
var M3EX = {
  fedavg: '// updates: one entry per satellite, { w: 12 numbers, n: images, mix: [shares of A, B, C, D] }\n// globalW: the weights the server sent out this round\n// return the new global weights (12 numbers)\nvar n = 0, out = new Array(12).fill(0);\nupdates.forEach(function (u) { n += u.n; });\nupdates.forEach(function (u) {\n  for (var k = 0; k < 12; k++) out[k] += (u.n / n) * u.w[k];\n});\nreturn out;',
  balanced: '// Class-balanced: weight each satellite by its share of every class,\n// so a class held by small satellites still gets a full say.\nvar total = [0, 0, 0, 0];\nupdates.forEach(function (u) { for (var c = 0; c < 4; c++) total[c] += u.n * u.mix[c]; });\nvar wts = updates.map(function (u) {\n  var s = 0;\n  for (var c = 0; c < 4; c++) if (total[c] > 0) s += u.n * u.mix[c] / total[c];\n  return s;\n});\nvar sum = wts.reduce(function (a, b) { return a + b; }, 0), out = new Array(12).fill(0);\nupdates.forEach(function (u, i) {\n  for (var k = 0; k < 12; k++) out[k] += wts[i] / sum * u.w[k];\n});\nreturn out;',
  half: '// FedAvg, but the server moves only halfway toward the average\nvar n = 0, avg = new Array(12).fill(0);\nupdates.forEach(function (u) { n += u.n; });\nupdates.forEach(function (u) {\n  for (var k = 0; k < 12; k++) avg[k] += (u.n / n) * u.w[k];\n});\nreturn globalW.map(function (g, k) { return g + 0.5 * (avg[k] - g); });'
};
function m3Studio() {
  m3Grid(); m3Mode(); m3Mu();
  $('stMode').onchange = m3Mode;
  $('stL').oninput = m3Mu; $('stMu').oninput = m3Mu;
  [['stN', 'stNo', function (x) { return x; }], ['stS', 'stSo', function (x) { return x.toFixed(1); }], ['stE', 'stEo', function (x) { return x; }], ['stR', 'stRo', function (x) { return x; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  initStudio({
    read: m3Read, baseline: M3BASE, isOwn: function (r) { return r.design.mode === 'mix'; }, baseName: 'Baseline (α = 0.3, FedAvg)', baseRule: 'fedavg',
    run: function (d, rule) { return m3RunDesign(d, rule.fn); },
    rules: { fedavg: { fn: RULES.fedavg }, mean: { fn: RULES.mean } }, codeArgs: ['globalW', 'updates'], examples: M3EX, diff: m3Diff,
    columns: [{ h: 'Final accuracy', f: function (r) { return pc(r.final); } }, { h: 'IID re-deal', f: function (r) { return pc(r.iid); } },
              { h: 'Gap', f: function (r) { return (r.gap * 100).toFixed(1) + ' points'; } }, { h: 'Weakest class', f: function (r) { return CN[r.worstClass] + ' ' + pc(r.worst, 0); } },
              { h: 'Agreement, round 1', f: function (r) { return r.agreement.toFixed(2); } }, { h: 'Skew score', f: function (r) { return r.skew.toFixed(2); } },
              { h: 'Rounds', f: function (r) { return String(r.design.rounds); } }],
    goals: {
      fair: { met: function (r) { return r.skew >= .5 && r.worst >= .75; }, cost: function (r) { return r.design.rounds + r.design.E / 1000; },
              costText: function (r) { return r.design.rounds + ' rounds, E = ' + r.design.E; } },
      gap: { met: function (r) { return r.skew >= .4 && r.gap <= .01 && r.final >= .8; }, cost: function (r) { return r.design.rounds + r.design.E / 1000; },
             costText: function (r) { return r.design.rounds + ' rounds, E = ' + r.design.E; } },
      sizes: { met: function (r) { var d = r.design; return d.mode === 'mix' && Math.max.apply(null, d.sizes) >= 3 * Math.min.apply(null, d.sizes) && r.worst >= .75; },
               cost: function (r) { return r.design.rounds + r.design.E / 1000; }, costText: function (r) { return r.design.rounds + ' rounds, E = ' + r.design.E; } }
    },
    notes: m3Notes, chart: m3StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, finalAccuracy: r.final, iidRedeal: r.iid, pooled: r.pooled, gap: r.gap, classMeans: r.classMeans, agreementRound1: r.agreement, skewScore: r.skew, curve: r.curve }; }
  });
}

/* ----- developer view: live values of the existing visualizations ----- */
function devM3Map(amp, w, cnt) {
  show('dv-map-state', { trackTilt: amp, swathWidth: w, cellsUnderStrip: cnt.map(function (c, k) { return { satellite: 'S' + (k + 1), A: c[0], B: c[1], C: c[2], D: c[3] }; }) });
}
function devM3(st) {
  show('dv-part-state', { settings: st.o, imagesPerSatellite: st.D.cl.map(function (c) { return c.n; }), classMix: st.D.cl.map(function (c) { return c.p; }),
                          classTotals: classTotals(st.D), skewScore: skewScore(st.D) });
  show('dv-train-state', { plan: st.op, pooled: { final: st.P.h[st.op.rounds], curve: st.P.h }, iidRedeal: { final: st.B.h[st.op.rounds], agreementRound1: st.B.cos1, curve: st.B.h },
                           yourPartition: { final: st.A.h[st.op.rounds], agreementRound1: st.A.cos1, curve: st.A.h, perClass: classAcc(st.A.g, st.D.test) }, globalWeights: st.A.g });
  show('dv-local-state', st.D.cl.map(function (c, k) { return { satellite: 'S' + (k + 1), images: c.n, globalModelOwnData: acc(st.A.g, c.d), localOnlyOwnData: st.loc[k].own, localOnlyGlobalTest: st.loc[k].glob }; }));
}
function devM3Drift(s, E, DR) {
  show('dv-drift-state', { disagreement: s, localSteps: E, scaffold: !!DR.scaffold, optima: DR.A, bestSingleModel: DR.opt, afterRound30: DR.g, distance: DR.dist, agreementRound1: DR.cos1 });
}

function initM3() {
  initLevels({
    navs: {
      1: [['#s1', '1 What IID means'], ['#s2', '2 Ways to differ'], ['#bact', 'Recall and explain']],
      2: [['#s3', '3 Set the skew'], ['#s4', '4 Train on it'], ['#s5', '5 Each satellite'], ['#s6', '6 What helps'], ['#lab', 'Guided experiments']],
      3: [['#s7', '7 In satellite studies'], ['#s8', '8 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz']],
    need: { 1: ['match', 'parts', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m3Beginner(); m3Intermediate(); m3Studio();
  initDev({
    map: [trackRow, mapCounts], part: [rng, gauss, gamma, pt, makeData, skewScore], train: [logits, train, agreement, RULES.fedavg, fedavg, pooled, redeal],
    local: [localOnly], drift: [bowls, Hx, driftRun], lab: [draws, summarize, m3Compare], st: [m3RunDesign, draws, summarize]
  });
}

(function(){
var $=function(i){return document.getElementById(i)};
function css(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()}
var ALPHAS=[100,1,0.5,0.3,0.2,0.1],NAMES=['A','B','C','D'];
var S={mode:'dir',seed:11,sel:-1};
function cols(){return [css('--c0'),css('--c1'),css('--c2'),css('--c3')]}
function opts(){return{mode:S.mode,alpha:ALPHAS[+$('al').value],ncls:+$('nc').value,shift:+$('sh').value,unequal:$('uq').checked,seed:S.seed}}
function pct(v){return v==null?'–':(v*100).toFixed(0)+'%'}
function pct1(v){return (v*100).toFixed(1)+'%'}
var D,I,A,B,P,op,loc;
function compute(){
 var o=opts();D=makeData(o);I=redeal(D,5+S.seed);
 op={rounds:+$('R').value,E:+$('E').value,lr:+$('lr').value,mu:+$('mu').value};
 A=fedavg(D,op);B=fedavg(I,op);P=pooled(D,{rounds:op.rounds,E:op.E,lr:op.lr});
 loc=localOnly(D,op);
}
function labels(){
 var o=opts();
 $('alo').textContent=o.alpha>=100?'100 (≈IID)':o.alpha;$('nco').textContent=o.ncls+(o.ncls==4?' (IID-like)':'');
 $('sho').textContent=o.shift.toFixed(1);
 var mc=Math.min(1.5,Math.floor(0.5/Math.max(.1,+$('lr').value)*10+1e-9)/10);$('mu').max=mc;if(+$('mu').value>mc)$('mu').value=mc;
 $('Eo').textContent=$('E').value;$('lro').textContent=(+$('lr').value).toFixed(2);$('Ro').textContent=$('R').value;$('muo').textContent=(+$('mu').value).toFixed(1)+(mc<1.5?' (largest allowed at this η: '+mc.toFixed(1)+')':'');
 $('cur').textContent='Current partition (from section 3): '+(o.mode=='dir'?'Dirichlet α = '+(o.alpha>=100?'100 (≈IID)':o.alpha):o.ncls+' class'+(o.ncls>1?'es':'')+' per satellite')+', feature shift s = '+o.shift.toFixed(1)+', '+(o.unequal?'unequal':'equal')+' sizes.';
}
function drawMix(){
 var c=cols(),h='',W=360,y0=6,bh=22,gap=8;
 D.cl.forEach(function(s,k){var y=y0+k*(bh+gap),x=34;
  h+='<text x="0" y="'+(y+15)+'" font-size="12" fill="'+css('--mute')+'">S'+(k+1)+'</text>';
  for(var j=0;j<4;j++){var w=s.p[j]*(W-34-52);if(w>0)h+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+bh+'" fill="'+c[j]+'"/>';x+=w}
  h+='<text x="'+(W-48)+'" y="'+(y+15)+'" font-size="12" fill="'+css('--mute')+'">n = '+s.n+'</text>'});
 $('mix').innerHTML=h;
 $('lgc').innerHTML=NAMES.map(function(n,j){return '<span><i style="background:'+c[j]+'"></i>Class '+n+'</span>'}).join('');
 var tot=classTotals(D);
 var miss=[];tot.forEach(function(v,j){if(v<5)miss.push(NAMES[j])});
 var sk=skewScore(D);
 $('skw').innerHTML='<b>Skew score '+sk.toFixed(2)+'.</b> The average gap between each satellite’s class shares and the pooled shares: half the sum of the absolute differences, averaged over satellites. 0 means every satellite has the same mix; with four equally common classes the largest possible value is 0.75 (one class each). Compare it with update agreement in section 4.';
 $('cov').textContent=miss.length?'Class '+miss.join(', ')+' has almost no examples on any satellite, so no method can learn it from this draw. Press Resample.':'';
}
function drawScatter(){
 var c=cols(),h='',sc=30,o=150;
 h+='<rect x="0" y="0" width="300" height="300" fill="none" stroke="'+css('--line')+'"/>';
 h+='<line x1="150" x2="150" y1="0" y2="300" stroke="'+css('--line')+'"/><line y1="150" y2="150" x1="0" x2="300" stroke="'+css('--line')+'"/>';
 CEN.forEach(function(p,j){h+='<circle cx="'+(o+p[0]*sc)+'" cy="'+(o-p[1]*sc)+'" r="'+(sc*1)+'" fill="none" stroke="'+c[j]+'" stroke-dasharray="3 3" opacity=".6"/>'});
 D.cl.forEach(function(s,k){if(S.sel>=0&&S.sel!=k)return;s.d.forEach(function(q){h+='<circle cx="'+(o+q.x*sc)+'" cy="'+(o-q.y*sc)+'" r="3" fill="'+c[q.c]+'" opacity=".8"/>'})});
 $('sc').innerHTML=h;
}
function chips(){
 var h=document.createElement('div');
 var el=$('chips');el.innerHTML='';
 ['All'].concat(D.cl.map(function(_,k){return 'S'+(k+1)})).forEach(function(t,i){var b=document.createElement('button');b.type='button';b.textContent=t;b.className=(S.sel==i-1)?'p':'';b.onclick=function(){S.sel=i-1;chips();drawScatter()};el.appendChild(b)});
}
function axis(){return ''}
function drawCurves(){
 var W=380,H=230,L=36,Rr=8,T=10,Bt=28,R=op.rounds,sx=function(t){return L+t/R*(W-L-Rr)},lo=.2,hi=1,sy=function(v){return T+(hi-v)/(hi-lo)*(H-T-Bt)};
 var h='';
 [.25,.5,.75,1].forEach(function(v){h+='<line x1="'+L+'" x2="'+(W-Rr)+'" y1="'+sy(v)+'" y2="'+sy(v)+'" stroke="'+css('--line')+'"/><text x="'+(L-4)+'" y="'+(sy(v)+4)+'" font-size="11" text-anchor="end" fill="'+css('--mute')+'">'+(v*100)+'%</text>'});
 h+='<line x1="'+L+'" x2="'+(W-Rr)+'" y1="'+sy(.871)+'" y2="'+sy(.871)+'" stroke="'+css('--mute')+'" stroke-dasharray="2 4"/><text x="'+(W-Rr)+'" y="'+(sy(.871)-3)+'" font-size="10" text-anchor="end" fill="'+css('--mute')+'">best possible ≈ 87%</text>';
 for(var t=0;t<=R;t+=Math.max(1,Math.round(R/6)))h+='<text x="'+sx(t)+'" y="'+(H-10)+'" font-size="11" text-anchor="middle" fill="'+css('--mute')+'">'+t+'</text>';
 h+='<text x="'+((L+W)/2)+'" y="'+(H)+'" font-size="10" text-anchor="middle" fill="'+css('--mute')+'">round</text>';
 function line(a,col,dash){return '<polyline fill="none" stroke="'+col+'" stroke-width="2.2" '+(dash?'stroke-dasharray="6 4" ':'')+'points="'+a.map(function(v,i){return sx(i).toFixed(1)+','+sy(v).toFixed(1)}).join(' ')+'"/>'}
 h+=line(P.h,css('--mute'),1)+line(B.h,css('--c1'))+line(A.h,css('--c0'));
 $('cv').innerHTML=h;
}
function within(h,target){for(var i=0;i<h.length;i++)if(h[i]>=target)return i;return null}
function stats(){
 var R=op.rounds,fp=P.h[R],fi=B.h[R],fc=A.h[R],tg=fp-.02,ri=within(B.h,tg),rc=within(A.h,tg);
 $('fp').textContent=pct1(fp);$('fi').textContent=pct1(fi);$('fc').textContent=pct1(fc);
 $('ri').textContent=ri==null?'not in '+R:ri;$('rc').textContent=rc==null?'not in '+R:rc;
 $('ai').textContent=B.cos1.toFixed(2);$('ac').textContent=A.cos1.toFixed(2);
 var gap=(fi-fc)*100,cs=B.cos1-A.cos1;
 $('v4').textContent='Update agreement '+(cs>.02?'falls from '+B.cos1.toFixed(2)+' (IID re-deal) to '+A.cos1.toFixed(2)+' (your partition)':(cs<-.02?'is '+B.cos1.toFixed(2)+' for the IID re-deal and '+A.cos1.toFixed(2)+' for your partition, which is higher by chance on this draw':'is about the same for the IID re-deal ('+B.cos1.toFixed(2)+') and your partition ('+A.cos1.toFixed(2)+'), as expected when the data is close to IID'))+'. The final-accuracy gap is '+gap.toFixed(1)+' points on this draw'+(Math.abs(gap)<2?', which is within the draw-to-draw noise of a single run (often 1 to 2 points; press “Average over 10 random draws” for a steadier number)':'')+'. '+(rc==null?'Your partition did not get within 2 points of pooled in '+R+' rounds.':(ri!=null&&rc>ri?'It needed '+(rc-ri)+' more round'+(rc-ri>1?'s':'')+' than the IID re-deal to get within 2 points of pooled.':''));
}
function drawClass(){
 var c=cols(),a=classAcc(A.g,D.test),b=classAcc(B.g,D.test),h='',W=380;
 for(var j=0;j<4;j++){var x=40+j*84;h+='<rect x="'+x+'" y="'+(100-b[j]*90)+'" width="30" height="'+(b[j]*90)+'" fill="none" stroke="'+css('--mute')+'"/><rect x="'+(x+34)+'" y="'+(100-a[j]*90)+'" width="30" height="'+(a[j]*90)+'" fill="'+c[j]+'"/><text x="'+(x+32)+'" y="116" font-size="11" text-anchor="middle" fill="'+css('--mute')+'">Class '+NAMES[j]+' · '+pct(a[j])+'</text>'}
 h+='<line x1="30" x2="'+(W-4)+'" y1="100" y2="100" stroke="'+css('--line')+'"/>';
 $('pc').innerHTML=h;
}
function table(){
 var c=cols(),R=op.rounds,html='<tr><th>Satellite</th><th>Images n<sub>k</sub></th><th>Class mix</th><th>Global model, own data</th><th>Local-only, own data</th><th>Local-only, global test</th></tr>';
 D.cl.forEach(function(s,k){var bar='<span style="display:flex;width:110px;height:12px">'+s.p.map(function(p,j){return p>0?'<i style="display:block;width:'+(p*100)+'%;background:'+c[j]+'"></i>':''}).join('')+'</span>';
  html+='<tr><td>S'+(k+1)+'</td><td>'+s.n+'</td><td>'+bar+'</td><td>'+pct(acc(A.g,s.d))+'</td><td>'+pct(loc[k].own)+'</td><td>'+pct(loc[k].glob)+'</td></tr>'});
 $('tb').innerHTML=html;
}
function full(){labels();compute();drawMix();drawScatter();chips();drawCurves();stats();drawClass();table();$('tenr').textContent='';devM3({o:opts(),op:op,D:D,A:A,B:B,P:P,loc:loc})}
function ten(){
 var o=opts(),a=[],b=[],p=[],lo=[];
 for(var s=1;s<=10;s++){var oo=Object.assign({},o,{seed:s}),d=makeData(oo),i=redeal(d,5+s),q={rounds:op.rounds,E:op.E,lr:op.lr,mu:op.mu};
  a.push(fedavg(d,q).h[q.rounds]);b.push(fedavg(i,q).h[q.rounds]);p.push(pooled(d,q).h[q.rounds])}
 function ms(x){var m=x.reduce(function(u,v){return u+v},0)/x.length,v=x.reduce(function(u,w){return u+(w-m)*(w-m)},0)/(x.length-1);return[m,Math.sqrt(v)]}
 var A_=ms(a),B_=ms(b),P_=ms(p),g=b.map(function(v,i){return v-a[i]}),G=ms(g);
 $('tenr').textContent='Over 10 draws (seeds 1 to 10), final accuracy: pooled '+pct1(P_[0])+' (sd '+(P_[1]*100).toFixed(1)+'), IID re-deal '+pct1(B_[0])+' (sd '+(B_[1]*100).toFixed(1)+'), your partition '+pct1(A_[0])+' (sd '+(A_[1]*100).toFixed(1)+'). Average gap, IID re-deal minus yours: '+(G[0]*100).toFixed(1)+' points (sd '+(G[1]*100).toFixed(1)+').';
}
function setMode(m){S.mode=m;$('mdir').className=m=='dir'?'p':'';$('mcls').className=m=='cls'?'p':'';$('rowa').style.display=m=='dir'?'':'none';$('rown').style.display=m=='cls'?'':'none';full()}
$('mdir').onclick=function(){setMode('dir')};$('mcls').onclick=function(){setMode('cls')};
['al','nc','sh','uq','E','lr','R','mu'].forEach(function(i){$(i).oninput=full;$(i).onchange=full});
$('rs').onclick=function(){S.seed++;full()};$('ten').onclick=ten;
(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
/* ---------- new visuals ---------- */
function T(x,y,s,o){o=o||{};return '<text x="'+x+'" y="'+y+'" font-size="'+(o.s||11)+'" fill="'+(o.c||css('--mute'))+'" text-anchor="'+(o.a||'start')+'"'+(o.b?' font-weight="700"':'')+'>'+s+'</text>'}
function taxo(){
 var c=cols(),ink=css('--ink'),mu=css('--mute'),ln=css('--line'),r=rng(9),h=[];
 function wrap(title,svg,cap){return '<div class="fig"><svg viewBox="0 0 150 110" role="img" aria-label="'+title+'">'+svg+'</svg><p class="cap"><b>'+title+'</b><br>'+cap+'</p></div>'}
 function side(){return '<line x1="75" x2="75" y1="14" y2="100" stroke="'+ln+'" stroke-dasharray="3 3"/>'+T(37,10,'Client 1',{a:'middle',s:9})+T(113,10,'Client 2',{a:'middle',s:9})}
 // 1 label skew
 var s='',a=[.55,.25,.1,.1],b=[.1,.15,.2,.55];
 a.forEach(function(v,j){s+='<rect x="'+(8+j*16)+'" y="'+(98-v*70)+'" width="12" height="'+(v*70)+'" fill="'+c[j]+'"/>'});
 b.forEach(function(v,j){s+='<rect x="'+(84+j*16)+'" y="'+(98-v*70)+'" width="12" height="'+(v*70)+'" fill="'+c[j]+'"/>'});
 h.push(wrap('Label skew',side()+s,'P(y) differs: classes occur in different proportions.'));
 // 2 feature skew
 s='';for(var i=0;i<18;i++){var j=i%3;s+='<circle cx="'+(24+r()*26)+'" cy="'+(36+r()*50)+'" r="3" fill="'+c[j]+'"/><circle cx="'+(98+r()*26)+'" cy="'+(36+r()*50)+'" r="3" fill="'+c[j]+'"/>'}
 h.push(wrap('Feature skew',side()+s,'P(x) differs: inputs sit in different places, same labeling rule.'));
 // 3 same label diff features
 s='';var u=function(x,col,al){var t='';for(var j=0;j<4;j++)for(var i=0;i<4;i++)t+='<rect x="'+(x+i*9)+'" y="'+(34+j*9)+'" width="8" height="8" fill="'+col+'" opacity="'+(al*(.55+.45*((i*7+j*5)%3)/2)).toFixed(2)+'"/>';return t};
 s=u(19,c[1],1)+u(95,mu,1)+T(37,90,'summer forest',{a:'middle',s:9})+T(113,90,'winter forest',{a:'middle',s:9})+T(75,104,'both labeled “forest”',{a:'middle',s:9,c:c[1]});
 h.push(wrap('Same label, different features',side()+s,'P(x | y) differs: one label looks different.'));
 // 4 same features, different label
 s='<rect x="29" y="34" width="36" height="36" fill="'+mu+'" opacity=".5"/><rect x="85" y="34" width="36" height="36" fill="'+mu+'" opacity=".5"/>'+'<rect x="22" y="76" width="50" height="16" rx="8" fill="none" stroke="'+c[0]+'"/>'+T(47,88,'“wet”',{a:'middle',s:10,c:c[0]})+'<rect x="78" y="76" width="50" height="16" rx="8" fill="none" stroke="'+c[2]+'"/>'+T(103,88,'“flooded”',{a:'middle',s:10,c:c[2]});
 h.push(wrap('Same features, different label',side()+s,'P(y | x) differs: the same input gets different labels.'));
 // 5 quantity
 s='';for(i=0;i<5;i++)s+='<circle cx="'+(30+(i%3)*8)+'" cy="'+(92-Math.floor(i/3)*8)+'" r="3.2" fill="'+ink+'"/>';for(i=0;i<30;i++)s+='<circle cx="'+(94+(i%6)*8)+'" cy="'+(92-Math.floor(i/6)*8)+'" r="3.2" fill="'+ink+'"/>';
 h.push(wrap('Quantity skew',side()+s,'One client holds far more data than another.'));
 $('tx').innerHTML=h.join('');
}
function map(){
 var amp=+$('mpa').value,w=+$('mpw').value;$('mpao').textContent=amp.toFixed(1);$('mpwo').textContent=w.toFixed(1);
 var c=cols(),cell=15,h='',R=12,Cn=24,mid=[2,5.5,9],ph=[0,1.2,2.4],cnt=mapCounts(amp,w),ink=css('--ink');
 for(var y=0;y<R;y++)for(var x=0;x<Cn;x++){var cl='ABCD'.indexOf(MAPS[y][x]);h+='<rect x="'+(x*cell)+'" y="'+(y*cell)+'" width="'+cell+'" height="'+cell+'" fill="'+c[cl]+'" opacity=".32"/>'}
 function row(k,x){return trackRow(k,x,amp)}
 for(var k=0;k<3;k++){var pts=[];
  for(var xx=0;xx<=Cn*4;xx++){var X=xx/4,Y=row(k,Math.min(Cn-.01,X));pts.push((X*cell).toFixed(1)+','+((Y+.5)*cell).toFixed(1))}
  h+='<polyline fill="none" stroke="'+ink+'" stroke-width="'+(w*cell).toFixed(1)+'" opacity=".16" stroke-linecap="butt" points="'+pts.join(' ')+'"/><polyline fill="none" stroke="'+ink+'" stroke-width="1.6" '+(k==1?'':'stroke-dasharray="'+(k==0?'6 3':'2 3')+'" ')+'points="'+pts.join(' ')+'"/>'+T(3,((row(k,0)+.5)*cell)-6,'S'+(k+1),{s:11,c:ink,b:1})}
 $('mp').innerHTML=h;
 var b='';for(k=0;k<3;k++){var tot=cnt[k].reduce(function(a,v){return a+v},0)||1,x0=40;b+=T(0,18+k*32,'S'+(k+1),{s:12,c:ink});for(var j=0;j<4;j++){var ww=cnt[k][j]/tot*250;if(ww>0)b+='<rect x="'+x0+'" y="'+(6+k*32)+'" width="'+ww+'" height="18" fill="'+c[j]+'"/>';x0+=ww}}
 $('mpb').innerHTML=b;
 devM3Map(amp,w,cnt);
 $('mpl').innerHTML=['A water','B forest','C desert','D city'].map(function(n,j){return '<span><i style="background:'+c[j]+'"></i>'+n+'</span>'}).join('');
}
function gallery(){
 var sets=[['Near-IID (α = 100)',{mode:'dir',alpha:100}],['α = 1',{mode:'dir',alpha:1}],['α = 0.3',{mode:'dir',alpha:.3}],['α = 0.1',{mode:'dir',alpha:.1}],['2 classes each',{mode:'cls',ncls:2}],['1 class each',{mode:'cls',ncls:1}]],c=cols(),h='';
 sets.forEach(function(s){var o=Object.assign({shift:0,unequal:false,seed:11},s[1]),D=makeData(o),svg='';
  D.cl.forEach(function(cl,k){for(var j=0;j<4;j++){var p=cl.p[j];svg+='<rect x="'+(18+j*22)+'" y="'+(6+k*16)+'" width="20" height="14" fill="'+c[j]+'" opacity="'+(.08+.92*p).toFixed(2)+'"/>'}svg+=T(2,17+k*16,'S'+(k+1),{s:9})});
  for(var j=0;j<4;j++)svg+=T(28+j*22,112,'ABCD'[j],{a:'middle',s:9});
  h+='<div class="fig"><svg viewBox="0 0 110 118" role="img" aria-label="Class shares for '+s[0]+'">'+svg+'</svg><p class="cap" style="text-align:center">'+s[0]+'</p></div>'});
 $('gal').innerHTML=h;
}
function drift(){
 var s=+$('drs').value/10,E=+$('dre').value;$('drso').textContent=s.toFixed(1);$('dreo').textContent=E;
 var sc=$('drsc').checked,DR=driftRun(s,E,sc),H=DR.H,A=DR.A,tr=DR.tr,g=DR.g,opt=DR.opt;DR.scaffold=sc;devM3Drift(s,E,DR);
 var S=44,ox=180,oy=140,X=function(v){return ox+v*S},Y=function(v){return oy+v*S},cl=[css('--c0'),css('--c1'),css('--c2')],h='';
 h+='<rect x="1" y="1" width="358" height="298" fill="none" stroke="'+css('--line')+'"/>';
 H.forEach(function(hh,k){var Lv=.8,r1_=Math.sqrt(2*Lv/hh.l1),r2_=Math.sqrt(2*Lv/hh.l2),ang=Math.atan2(hh.s,hh.c)*180/Math.PI;
  h+='<ellipse cx="'+X(A[k][0])+'" cy="'+Y(A[k][1])+'" rx="'+(r1_*S)+'" ry="'+(r2_*S)+'" transform="rotate('+ang+' '+X(A[k][0])+' '+Y(A[k][1])+')" fill="none" stroke="'+cl[k]+'" stroke-width="2" stroke-dasharray="5 3"/><circle cx="'+X(A[k][0])+'" cy="'+Y(A[k][1])+'" r="4" fill="'+cl[k]+'"/>'+T(X(A[k][0])+6,Y(A[k][1])-6,'S'+(k+1),{c:cl[k],b:1,s:12})});
 h+='<polyline fill="none" stroke="'+css('--ink')+'" stroke-width="1.8" points="'+tr.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1)}).join(' ')+'"/>';
 tr.forEach(function(p,i){h+='<circle cx="'+X(p[0])+'" cy="'+Y(p[1])+'" r="'+(i==0?5:2.4)+'" fill="'+css('--ink')+'"/>'});
 h+=T(X(tr[0][0])+8,Y(tr[0][1])+4,'start',{s:10,c:css('--ink')});
 h+='<circle cx="'+X(g[0])+'" cy="'+Y(g[1])+'" r="6" fill="none" stroke="'+css('--ink')+'" stroke-width="2"/>'+T(X(g[0])+9,Y(g[1])+14,'after 30 rounds',{s:10,c:css('--ink')});
 h+='<g stroke="'+css('--acc')+'" stroke-width="3"><line x1="'+(X(opt[0])-6)+'" y1="'+(Y(opt[1])-6)+'" x2="'+(X(opt[0])+6)+'" y2="'+(Y(opt[1])+6)+'"/><line x1="'+(X(opt[0])-6)+'" y1="'+(Y(opt[1])+6)+'" x2="'+(X(opt[0])+6)+'" y2="'+(Y(opt[1])-6)+'"/></g>';
 $('dr').innerHTML=h;
 var d=Math.hypot(g[0]-opt[0],g[1]-opt[1]);$('drd').textContent=d.toFixed(2);
 $('drt').textContent=s==0?'With no disagreement every bowl has the same low point, so any number of local steps leads to it.':sc?(d<.1?'SCAFFOLD subtracts each satellite’s own pull and adds back the average pull, so every local step heads for the shared low point. After 30 rounds the model is '+d.toFixed(2)+' map units from the best single model, even with '+E+' local step'+(E>1?'s':'')+'.':'SCAFFOLD has not finished correcting the drift within 30 rounds: the model is still '+d.toFixed(2)+' map units from the best single model.'):s==0?'With no disagreement every bowl has the same low point, so any number of local steps leads to it.':(d<.1?'With '+E+' local step'+(E>1?'s':'')+' the shared model ends essentially on the best single model.':'The shared model has settled '+d.toFixed(2)+' map units away from the best single model, pulled toward the satellites’ own low points. Fewer local steps shrink that gap.');
}
function mtt(){
 var c=cols(),h='';for(var p=0;p<5;p++){h+=T(0,24+p*30,'Plane '+(p+1),{s:11});for(var i=0;i<8;i++){var idx=p*8+i,set=idx<20?0:1,x=70+i*46,y=14+p*30;h+='<rect x="'+x+'" y="'+y+'" width="36" height="18" rx="4" fill="'+c[set]+'" opacity=".85"/>'+T(x+18,y+13,idx+1,{a:'middle',s:10,c:'#fff'})}}
 h+='<rect x="70" y="170" width="12" height="10" fill="'+c[0]+'"/>'+T(86,179,'classes 1–5 (satellites 1–20)',{s:10})+'<rect x="260" y="170" width="12" height="10" fill="'+c[1]+'"/>'+T(276,179,'classes 6–10 (satellites 21–40)',{s:10});
 $('mt').innerHTML=h;
}
function vis3(){taxo();map();gallery();drift();mtt()}
$('mpa').oninput=map;$('mpw').oninput=map;$('drs').oninput=drift;$('dre').oninput=drift;$('drsc').onchange=drift;

vis3();
full();
if(window.matchMedia)matchMedia('(prefers-color-scheme:dark)').addEventListener('change',function(){full();vis3();predDraw();stuDraw()});
})();
initM3();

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

var CL=['A','B','C','D'],CN=['water','forest','desert','city'];
LC('lc-m3map',['dv-map-state'],function(){var s=J('dv-map-state');if(!s)return null;var c=s.cellsUnderStrip,tot=[0,0,0,0],T=0,i,j;
 c.forEach(function(r){CL.forEach(function(k,j){tot[j]+=r[k];T+=r[k]})});
 var sk=0,parts=[];c.forEach(function(r){var n=r.A+r.B+r.C+r.D,d=0,b=0;for(j=0;j<4;j++){d+=Math.abs(r[CL[j]]/n-tot[j]/T);if(r[CL[j]]>r[CL[b]])b=j}sk+=d/2/c.length;
  parts.push(r.satellite+' mostly '+CL[b]+' '+CN[b]+' ('+Math.round(r[CL[b]]/n*100)+'%)')});
 return 'Under these strips: '+parts.join(', ')+'. The skew score, the measure section 3 uses, is '+sk.toFixed(2)+(sk>=0.25?': the three mixes are far apart.':sk>=0.15?': the mixes clearly differ.':': the mixes are fairly close.')+' No satellite chose this; its ground track did.';});
LC('lc-m3part',['dv-part-state'],function(){var s=J('dv-part-state');if(!s)return null;var m=s.classMix,sk=s.skewScore,miss=0,top=0,t;
 m.forEach(function(r){r.forEach(function(x){if(x<0.05)miss++});top+=Math.max.apply(null,r)});miss/=m.length;top/=m.length;
 t='Skew score '+sk.toFixed(2)+': '+(sk<0.1?'close to IID, every satellite holds nearly the pooled mix.':sk<0.35?'moderate skew, each satellite leans toward some classes.':sk<0.6?'strong skew, most satellites are dominated by one or two classes.':'extreme skew, the satellites hold one class or almost one.');
 t+=' On average a satellite’s largest class is '+Math.round(top*100)+'% of its images'+(miss<0.05?', and every satellite has some of every class.':', and it has almost none (under 5%) of '+(Math.round(miss*10)/10)+' of the 4 classes.');
 var n=s.imagesPerSatellite;if(s.settings.unequal)t+=' Sizes range from '+Math.min.apply(null,n)+' to '+Math.max.apply(null,n)+' images, so the larger satellites weigh more in the average.';
 if(s.settings.shift>0)t+=' Each satellite’s points are also moved by s = '+s.settings.shift+' in its own direction, so the same class sits in a different place on each satellite.';
 return t;});
LC('lc-m3local',['dv-local-state','dv-train-state'],function(){var r=J('dv-local-state'),tr=J('dv-train-state');if(!r||!r.length)return null;var a=0,b=0,c=0,w=0;
 r.forEach(function(x,i){a+=x.localOnlyOwnData;b+=x.localOnlyGlobalTest;c+=x.globalModelOwnData;if(x.localOnlyGlobalTest<r[w].localOnlyGlobalTest)w=i});a/=r.length;b/=r.length;c/=r.length;
 var g=tr&&tr.yourPartition?tr.yourPartition.final:null,t;
 t='A model trained on one satellite alone scores '+pc(a)+' on that satellite’s own images on average, but only '+pc(b)+' on the global test'+(g!=null?', against '+pc(g)+' for the federated model':'')+'. The federated model scores '+pc(c)+' on the satellites’ own images. ';
 var x=r[w];t+='Weakest on the test set is '+x.satellite+': its own model gets '+pc(x.localOnlyOwnData)+' of its images right and '+pc(x.localOnlyGlobalTest)+' of the test set.';
 if(b<0.6)t+=' Trained alone, a satellite learns only the classes it sees.';else if(g!=null&&b>g-0.05)t+=' With data this close to IID, a satellite’s own model is nearly as good as the federated one.';
 return t;});

})();
</script>
</body>
</html>
'''
