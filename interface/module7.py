"""Module 7: Inter-satellite links

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 7: Inter-satellite links'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 7: Inter-satellite links</title>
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
<p style="margin:0 0 6px"><span class="tag">Module 7 of 8 · Live demo</span></p>
<h1>Inter-satellite links: collaborating before reaching the ground</h1>
<p class="lede">In Modules 4 to 6 every satellite talked only to the server, and only during its own passes. Many constellations can also link neighboring satellites in the same orbit. Then a plane can act as one team: one satellite in view brings the model in, it spreads along the links, and the updates come back summed into one message. This module shows how much time and traffic that saves, and what links cannot fix. Every number you can move is defined.</p>
<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows PyTorch code that gives the same results as each visualization, and the live values.</span></div>
<div class="dv"><b>Developer view</b> <span class="cap">The whole module as one PyTorch file. Running it prints the same numbers as the visualizations on this page.</span><details><summary>Complete PyTorch file for this module: save it as module7_pytorch.py and run it</summary><pre>"""Module 7 (inter-satellite links) in PyTorch: the same planes, passes, ways of moving updates and
results as the visualizations on the Module 7 page.

Run it with:  python module7_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers match the page,
which computes in JavaScript double precision. Pass times, round times, message counts and
accuracies come out identical; weights and losses agree to about 1e-14.
"""
import math
import torch
import torch.nn.functional as F

torch.set_default_dtype(torch.float64)
C = 4                                                      # 4 classes
CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]
SD, NE, LR = 1.0, 20, 0.5                                  # class spread; local steps and step size per round
TO = 95 / 60                                               # orbital period in hours (about 95 minutes at 500 km, Module 2)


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


# --- planes, data and passes ---
def as_xy(pts):
    return (torch.tensor([[p[0], p[1], 1.0] for p in pts]), torch.tensor([p[2] for p in pts], dtype=torch.long))

def make_data(tied, NP, S):
    """50 images per satellite; tied = every satellite in plane p holds class p (mod 4). 1,000 test points."""
    r = rng(31)
    clients = []
    for k in range(NP * S):
        pts = []
        for _ in range(50):
            c = (k // S) % C if tied else min(3, math.floor(r() * 4))
            pts.append(point(c, r))
        clients.append(as_xy(pts))
    rt = rng(777)
    return {"clients": clients, "test": as_xy([point(i % C, rt) for i in range(1000)])}

def make_passes(o, cs):
    """The passes [start, end] of every satellite, in hours. server "gs": each plane comes into view in a window every
    24 / wpd hours, spanning `orb` orbits, its satellites passing TO / S apart for L hours each. server "sat": one
    satellite of every plane is always in view; they take turns, TO / S hours each per orbit."""
    r, S = rng(cs * 911), o["S"]
    ps = [[] for _ in range(o["NP"] * S)]
    for p in range(o["NP"]):
        off, lead, ph = r() * (24 / o["wpd"]), math.floor(r() * S), r() * TO
        for j in range(S):
            slot, k = ((j - lead + S) % S) * TO / S, p * S + j
            if o["server"] == "sat":
                m = -1
                while ph + slot + m * TO &lt; o["H"] + 48:
                    ps[k].append((ph + slot + m * TO, ph + slot + m * TO + TO / S))
                    m += 1
            else:
                m = 0
                while off + m * 24 / o["wpd"] &lt; o["H"] + 48:
                    for rr in range(o["orb"]):
                        s = off + m * 24 / o["wpd"] + rr * TO + slot
                        ps[k].append((s, s + o["L"]))
                    m += 1
    return ps

def first_time(pl, x):
    """The first moment at or after x when a satellite with these passes can talk to the server."""
    for s, e in pl:
        if e &gt;= x:
            return max(x, s)
    return math.inf

def ring_dist(a, b, S):
    """Hops between satellites a and b on a ring of S satellites."""
    d = abs(a - b)
    return min(d, S - d)


# --- one synchronous round ---
def soonest_sink(plane):
    """The built-in sink rule: the satellite whose pass comes soonest after the plane's aggregate can reach it."""
    best, bt = 0, math.inf
    for i in range(plane["S"]):
        t = plane["next"](i, plane["ready_at"](i))
        if t &lt; bt:
            best, bt = i, t
    return best

def plan_round(method, ps, t0, o, sink_rule=None):
    """method: "direct" (no links between satellites), "relay" (each update forwarded on its own over the links)
    or "agg" (partial sums on the way to one sink satellite per plane)."""
    S, K = o["S"], o["NP"] * o["S"]
    recv, ready, deliver = [0.0] * K, [0.0] * K, [0.0] * K
    gs, isl_model, isl_up, sinks = 0, 0, 0, []
    if method == "direct":
        for k in range(K):
            recv[k] = first_time(ps[k], t0)
            ready[k] = recv[k] + o["tau"]
            deliver[k] = first_time(ps[k], ready[k])
            gs += 1
    else:
        for p in range(o["NP"]):
            base, a, js = p * S, math.inf, 0
            for j in range(S):
                f = first_time(ps[base + j], t0)
                if f &lt; a:
                    a, js = f, j                           # the model enters the plane here
            for j in range(S):
                recv[base + j] = a + o["h"] * ring_dist(j, js, S)
                ready[base + j] = recv[base + j] + o["tau"]
            isl_model += S - 1
            if method == "relay":
                for j in range(S):
                    bt, bi = math.inf, 0
                    for i in range(S):
                        t = first_time(ps[base + i], ready[base + j] + o["h"] * ring_dist(j, i, S))
                        if t &lt; bt:
                            bt, bi = t, i
                    deliver[base + j] = bt
                    isl_up += ring_dist(j, bi, S)
                    gs += 1
            else:
                rd = ready[base:base + S]
                def window(i, t, base=base):
                    for s, e in ps[base + i]:
                        if e &gt;= t:
                            return {"start": s, "end": e}
                    return {"start": math.inf, "end": math.inf}
                plane = {"plane": p, "S": S, "h": o["h"], "tau": o["tau"], "ready": list(rd), "window": window,
                         "ready_at": lambda i, rd=rd: max(rd[q] + o["h"] * ring_dist(q, i, S) for q in range(S)),
                         "next": lambda i, t, base=base: first_time(ps[base + i], t)}
                sk = (sink_rule or soonest_sink)(plane)
                td = plane["next"](sk, plane["ready_at"](sk))
                for j in range(S):
                    deliver[base + j] = td
                isl_up += S - 1
                gs += 1
                sinks.append(sk)
    return {"recv": recv, "ready": ready, "deliver": deliver, "end": max(deliver), "gs_uploads": gs,
            "isl_model": isl_model, "isl_up": isl_up, "sinks": sinks}


# --- model, training and the run ---
def accuracy(W, data):
    X, y = data
    return (torch.argmax(X @ W.T, dim=1) == y).double().mean().item()

def test_loss(W, data):
    """Mean cross-entropy loss on the test points (on this easy problem, accuracy tops out after the first round)."""
    X, y = data
    return F.cross_entropy(X @ W.T, y).item()

def train(W0, data, E=NE, lr=LR):
    X, y = data
    W = W0.clone().requires_grad_(True)
    for _ in range(E):
        grad, = torch.autograd.grad(F.cross_entropy(X @ W.T, y), W)
        with torch.no_grad():
            W -= lr * grad
    return W.detach()

def run_isl(method="agg", server="gs", NP=4, S=6, L=5 / 60, wpd=2, orb=2, tau=10 / 60, h=1 / 60, tied=True, H=72, cs=1, sink_rule=None):
    """Synchronous FedAvg round after round until the clock passes H hours. The average is the same whichever way
    the updates travel; only the time a round takes and the number of messages change."""
    o = dict(server=server, NP=NP, S=S, L=L, wpd=wpd, orb=orb, tau=tau, h=h, H=H)
    d = make_data(tied, NP, S)
    ps = make_passes(o, cs)
    n = sum(len(y) for _, y in d["clients"])
    W, t0, rounds, gs, isl, lens = torch.zeros(C, 3), 0.0, 0, 0, 0, []
    pts, loss = [(0.0, accuracy(W, d["test"]))], [(0.0, test_loss(W, d["test"]))]
    while True:
        pl = plan_round(method, ps, t0, o, sink_rule)
        if not pl["end"] &lt;= H or rounds &gt;= 2000:
            break
        W = sum(len(y) / n * train(W, (X, y)) for X, y in d["clients"])
        rounds, gs, isl = rounds + 1, gs + pl["gs_uploads"], isl + pl["isl_model"] + pl["isl_up"]
        lens.append(pl["end"] - t0)
        pts.append((pl["end"], accuracy(W, d["test"])))
        loss.append((pl["end"], test_loss(W, d["test"])))
        t0 = pl["end"]
    return {"pts": pts, "loss": loss, "W": W, "rounds": rounds, "lens": lens, "gs_uploads": gs, "isl_messages": isl, "passes": ps}

def hours_to_loss(res, thr):
    """Hours until the test loss first falls to thr or below (None if it never does)."""
    return next((t for t, l in res["loss"] if l &lt;= thr), None)

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return None if not b else (b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2)

def over_patterns(n=5, first=1, loss_goal=0.4, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians."""
    runs = [run_isl(cs=first + i, **setting) for i in range(n)]
    tl = [hours_to_loss(r, loss_goal) for r in runs]
    got = [t for t in tl if t is not None]
    return {"hours_loss": tl, "hours_loss_median": median([math.inf if t is None else t for t in tl]) if len(got) * 2 &gt; n else None,
            "final_loss_median": median([r["loss"][-1][1] for r in runs]), "rounds": median([r["rounds"] for r in runs]),
            "round_hours": median([median(r["lens"]) for r in runs if r["rounds"]]),
            "gs_per_round": median([r["gs_uploads"] / r["rounds"] if r["rounds"] else 0 for r in runs]),
            "isl_per_round": median([r["isl_messages"] / r["rounds"] if r["rounds"] else 0 for r in runs])}


# --- Intermediate: the three guided experiments (median over contact patterns 1 to 5) ---
EXPERIMENTS = {
    "server": [dict(method="agg"), dict(method="agg", wpd=4), dict(method="agg", server="sat")],
    "unicast": [dict(method="direct", S=12), dict(method="relay", S=12), dict(method="agg", S=12)],
    "hop": [dict(method="agg", h=m / 60) for m in (1, 5, 15)],
}

def experiment(key):
    return [over_patterns(**setting) for setting in EXPERIMENTS[key]]


# --- Advanced: the design studio ---
def run_design(design, method, sink_rule=None):
    """design: server, wpd, orb, S, hop_min, tau_min, tied, hours. method: "direct", "relay", "agg" (with an optional sink rule)."""
    return over_patterns(method=method, server=design["server"], wpd=design["wpd"], orb=design["orb"], S=design["S"],
                         h=design["hop_min"] / 60, tau=design["tau_min"] / 60, tied=design["tied"], H=design["hours"], sink_rule=sink_rule)

def longest_window_sink(plane):
    """An example of your own sink rule (in the spirit of Razmi et al.): the satellite whose next pass after the
    aggregate can reach it lasts longest, so there is the most time to upload."""
    best, bl = 0, -1.0
    for i in range(plane["S"]):
        t = plane["ready_at"](i)
        w = plane["window"](i, t)
        left = w["end"] - max(w["start"], t)
        if left &gt; bl:
            best, bl = i, left
    return best


if __name__ == "__main__":
    o = dict(server="gs", NP=4, S=6, L=5 / 60, wpd=2, orb=2, tau=10 / 60, h=1 / 60, H=72)
    ps = make_passes(o, 1)
    for m in ("direct", "relay", "agg"):
        pl = plan_round(m, ps, 0.0, o)
        print(f"Section 3, first round, {m}: ends at {pl['end']:.2f} h | ground uploads {pl['gs_uploads']} | link messages {pl['isl_model'] + pl['isl_up']}")
    for m in ("direct", "agg"):
        for server in ("gs", "sat"):
            r = run_isl(m, server)
            t = hours_to_loss(r, 0.4)
            print(f"Section 4, {m}, server {server}: {r['rounds']} rounds in 72 h | loss 0.40 after", "never" if t is None else f"{t:.2f} h",
                  f"| final loss {r['loss'][-1][1]:.3f} | accuracy {r['pts'][-1][1] * 100:.1f}%")
    for key in EXPERIMENTS:
        print("Experiment", key, [(r["hours_loss_median"], r["gs_per_round"], r["isl_per_round"]) for r in experiment(key)])
    r = run_design(dict(server="gs", wpd=2, orb=2, S=6, hop_min=1, tau_min=10, tied=True, hours=72), "agg", longest_window_sink)
    print("Studio, longest-window sink:", r["hours_loss_median"], r["rounds"])
</pre></details></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 and 2 and “What links cannot do”, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> inter-satellite link, cluster, sink, unicast relaying, partial aggregate and near-persistent connectivity, and <b>recall</b> the steps of one round in a linked plane.</li>
<li><span class="bl">Understand</span><b>Explain</b> why summing on the way cuts traffic from growing with the square of the plane size to growing in step with it, and why links cannot reach a plane that is out of view.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured timeline and training demo in sections 3 and 4. Each guided experiment asks for a prediction first, then takes the median over five contact patterns.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> the messages on the links of a ring and the chance an update survives several hops, and <b>predict</b> what the server’s location, the plane size and the hop time change before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> where a round’s time goes: waiting for a plane’s window, spreading the model, training and gathering the updates.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read what else helps and the limits of this demo, then design your own constellation and schedule. The studio takes the median over five contact patterns and judges every run against having no links.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> where the server is, how the planes are linked and how updates travel, and <b>write</b> your own rule for choosing each plane’s sink satellite.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> your designs on time to train, rounds, uploads to the server and messages on the links, then <b>justify</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="s1" data-lv="1">
<h2>1 Satellites that talk to each other</h2>
<p class="cap" style="margin:0 0 8px">An <b>inter-satellite link</b> (ISL) is a radio or laser link between two satellites. In this module each satellite links to the one ahead of it and the one behind it in the same orbit, so the satellites of one orbital plane form a ring. Matthiesen et al. (2024) treat such a linked plane as one <b>client cluster</b> and sort satellite federated learning into three cases by how the clusters reach the server:</p>
<div class="loop l3">
<div><b>Sporadic</b>A cluster can reach the server only for short spells, with long gaps in between. This is the usual case with one ground station, and without links each single satellite is its own cluster (Modules 4 to 6).</div>
<div><b>Near-persistent</b>At least one satellite of each cluster can reach the server most of the time, for example a server on a satellite in a higher orbit. Synchronous FedAvg then works well again.</div>
<div><b>Multi-hop between clusters</b>Planes also link to each other, so updates can hop across planes to whichever satellite can reach the server. The most powerful case and the hardest to route.</div>
</div>
<h3 class="sub">One round in a plane of 8 linked satellites</h3>
<div class="steps" id="ringsteps" role="group" aria-label="Steps"><button type="button" class="st on">1 Model up</button><button type="button" class="st">2 Spread</button><button type="button" class="st">3 Train</button><button type="button" class="st">4 Sum on the way</button><button type="button" class="st">5 One message down</button></div>
<div class="lc-say"><span class="lk">What you’re seeing</span><p class="say" id="ringsay" role="status"></p></div>
<svg id="ringfig" style="max-width:640px" viewBox="0 0 560 300" role="img" aria-label="A ring of 8 satellites passing the model around and summing their updates toward one sink satellite"></svg>
<div class="ctl"><button type="button" id="ringPrev">Back</button><button type="button" class="p" id="ringNext">Next</button></div>
<div class="lc" id="lcbox-m7ring">
<p><span class="lk">Try</span>Press <b>Next</b> through the five steps of one round in a plane of 8 linked satellites.</p>
<p><span class="lk">Takeaway</span>Only one satellite needs to see the ground station. The model spreads around the ring, every satellite trains, the updates are summed on the way back, and one message carries the whole plane’s contribution down.</p>
</div>
<p class="cap">This is the scheme of Razmi et al. (2024) and of FedLEO (Elmahallawy and Luo, 2023): the model enters a plane through whichever satellite is in contact, travels along the links, every satellite trains, and the updates are gathered at a <b>sink</b> satellite that uploads them when it next passes the station. The sink is chosen ahead of time, because passes can be predicted from the orbits.</p>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Relay each update, or sum on the way</h2>
<p class="cap" style="margin:0 0 8px">There are two ways to get a plane’s updates to the sink. <b>Unicast relaying</b> forwards each update on its own, hop by hop, so an update from the far side of the ring crosses many links. <b>In-network aggregation</b> has each satellite wait for the updates coming from behind it, add its own, and pass on one <b>partial aggregate</b>: a single message that holds the weighted sum of all the updates collected so far. Each satellite adds its own update, weighted by its share of the data, to the partial aggregate it received and passes the result on, so the message stays the size of one update however many updates it holds. FedAvg needs only the weighted sum of the updates, so the sum of partial sums is exactly the same average. Adding up inside a group first and at the server second is a form of <b>hierarchical FL</b>. On the ground the middle layer is usually an edge server between the devices and the cloud (Liu et al., 2020); here it is the sink satellite.</p>
<div class="sl v" style="max-width:420px"><label for="ls7">Satellites in the plane</label><input id="ls7" type="range" min="3" max="16" step="1" value="8"><output></output></div>
<svg id="loadfig" style="max-width:680px" viewBox="0 0 560 230" role="img" aria-label="Messages on each link of a ring when updates are relayed one by one, and when they are summed on the way"></svg>
<div class="two" style="margin-top:6px">
<div><svg id="loadc" viewBox="0 0 360 200" role="img" aria-label="Messages on the links against the number of satellites in the plane"></svg><div class="lg" id="loadl"></div></div>
<div><div class="lc" id="lcbox-m7load">
<p><span class="lk">Try</span>Drag <b>Satellites in the plane</b> from 3 to 16 and compare the numbers on the links.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="loadv"></span></p>
<p><span class="lk">Takeaway</span>Relaying every update on its own piles traffic onto the links next to the sink, and the total grows roughly with the square of the plane size. Summing on the way keeps every link at one message, because FedAvg needs only the weighted sum of the updates, not each one.</p>
</div>

<p class="cap"><b>Reading the figure.</b> The red dot is the sink. The number on each link is how many messages cross it. Relayed one by one, the links next to the sink carry almost every update; with partial sums every link carries exactly one message. The total grows with the square of the plane size in the first case and in step with it in the second, as Matthiesen et al. point out. In Razmi et al.’s simulations, aggregation alone cut the traffic by about 91%, and the ground station received 5 partial aggregates per round instead of 40 updates.</p></div>
</div>
<div class="dv"><b>Developer view</b> <span class="cap">Counting the messages on each link of the ring.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def ring_dist(a, b, S):
    """Hops between satellites a and b on a ring of S satellites."""
    d = abs(a - b)
    return min(d, S - d)</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-loads-state"></pre></details></div>
</section>

<section class="box sec" id="s2b" data-lv="1">
<h2>What links cannot do</h2>
<p class="cap" style="margin:0 0 8px">Links let a plane use any of its satellites’ passes, but they cannot reach a plane when <em>none</em> of its satellites is in view. With one ground station, a whole plane comes into view only in windows: the Earth turns under each orbital plane, so a station meets a given plane twice a day, once on the northbound and once on the southbound side, for one or a few orbits each time. In between, the plane is out of reach for hours, links or not.</p>
<div class="loop l2">
<div><b>With a ground server</b>Links remove the wait for each satellite’s own second pass, but every round still waits for the plane whose window comes last. Razmi et al. found that links cut the convergence time with a ground server by up to about 50%.</div>
<div><b>With a server in orbit</b>If the server sits on a satellite that some member of every plane can almost always see, a round is just spreading, training and gathering. Razmi et al. report that a server in low Earth orbit then converged almost immediately, and about seven times faster than earlier methods overall.</div>
</div>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 and 2. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Put one round in a linked plane in order</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which way of moving updates does each statement describe?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “If satellites can pass updates to each other, why doesn’t a single ground station become as good as having one in every country?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> Links let any satellite in a plane bring the model in or send the plane’s updates down, so a plane no longer waits for each satellite’s own passes. But the links stay inside the plane. When none of the plane’s satellites is over the station, which is most of the day, the plane cannot reach the server at all, so every round still waits for the planes whose windows come last. Links help most when some satellite of every plane can almost always reach the server, for example a server in a higher orbit.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said links let any satellite of a plane use its pass for the whole plane.</label>
<label><input type="checkbox"> I said links cannot help when the whole plane is out of view.</label>
<label><input type="checkbox"> I said where links help most: a server that each plane can nearly always reach.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec nw" id="s3" data-lv="2">
<h2>3 One round on the timeline</h2>
<p class="cap" style="margin:0 0 8px">Four planes of 6 satellites (24 in all), with an orbital period of 95 minutes as in Module 2. With one ground station, each plane comes into view in a window every 24 / (windows a day) hours, at a random first time; in a window, its satellites pass one after another, 95 / 6 ≈ 16 minutes apart, for 5 minutes each, on each of the window’s orbits. With a server on a higher satellite, one satellite of every plane is always in view, taking turns. Training takes 10 minutes. Pick how updates travel and watch the first round.</p>
<div class="ctl" id="m7meth" role="group" aria-label="How updates travel" style="margin:0 0 6px"><button type="button" data-m="direct">No links</button><button type="button" data-m="relay">Links, each update on its own</button><button type="button" data-m="agg" class="p">Links with partial sums</button></div>
<div class="ctl" id="m7srv" role="group" aria-label="Where the server is" style="margin:0 0 8px"><button type="button" data-s="gs" class="p">Server: one ground station</button><button type="button" data-s="sat">Server: a satellite in a higher orbit</button></div>
<p class="cap" style="margin:0 0 8px">With the server on a satellite in a higher orbit, the global model is kept and averaged in space instead of at a ground station, and no plane has to wait for a window. In this model the server always has one satellite of every plane in view: the satellites of a plane take turns, each in view for 95 / 6 ≈ 16 minutes of every orbit, so exactly one of them can talk to the server at any moment. Windows a day and Orbits per window apply only to the ground station; Time per hop still applies. Without links, a satellite still has to wait for its own turn twice, once to receive the model and once, after training, to hand in its update. With links, the satellite in view brings the model into its plane, the ring passes it on and gathers the updates, and whichever satellite is in view when they arrive hands them in. This is the near-persistent case of Matthiesen et al. (2024).</p>
<p class="cap" style="margin:0 0 2px"><b>Reading the figure.</b></p>
<ul class="cap" style="margin:0 0 8px;padding-left:20px">
<li>Each row is a satellite, grouped by plane.</li>
<li>Gray bars are the times it can talk to the server.</li>
<li>A blue dot is when it receives the model; a green dot is when its update reaches the server.</li>
<li>Without links each satellite needs two of its own passes, one to receive the model and one to hand in its update. With links a plane needs only one satellite in view to bring the model in and one to take the updates down.</li>
<li>A red ring marks the sink (with partial sums only): the satellite that takes the plane’s combined sum down. It is chosen as the one whose pass, or turn in view, comes soonest after the whole sum can reach it.</li>
<li>The dashed line is when the round ends: the moment the last update has arrived.</li>
<li>The three counters show the round’s length, how many uploads the server received, and how many messages crossed the links.</li>
</ul>
<svg id="tl7" style="max-width:760px" viewBox="0 0 560 420" role="img" aria-label="Passes of 24 satellites in 4 planes and how the first round plays out"></svg>
<div class="lg" id="tl7l"></div>
<div class="two" style="margin-top:8px">
<div>
<div class="sl v"><label for="w7">Windows a day (ground station)</label><input id="w7" type="range" min="1" max="6" step="1" value="2"><output></output></div>
<div class="sl v"><label for="o7">Orbits per window</label><input id="o7" type="range" min="1" max="4" step="1" value="2"><output></output></div>
<div class="sl v"><label for="h7">Time per hop on a link</label><input id="h7" type="range" min="0.5" max="20" step="0.5" value="1"><output></output></div>
<div class="ctl"><button type="button" id="ncp7">New contact pattern</button></div>
</div>
<div><div class="stats" id="st7"></div></div>
</div>
<div class="lc" id="lcbox-m7tl">
<p><span class="lk">Try</span>Switch between the three ways of moving updates, first with the ground station and then with the satellite server. Then raise <b>Windows a day</b>, and after that <b>Time per hop on a link</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m7tl"></span></p>
<p><span class="lk">Takeaway</span>Links remove the wait for each satellite’s own second pass, but not the wait for each plane’s window: with one ground station the round still lasts until the last plane comes into view. Links pay off most when the server can see every plane all the time.</p>
</div>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: a simplified contact model with regular windows and passes, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The passes and how one round is planned for each way of moving updates.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def make_passes(o, cs):
    """The passes [start, end] of every satellite, in hours. server "gs": each plane comes into view in a window every
    24 / wpd hours, spanning `orb` orbits, its satellites passing TO / S apart for L hours each. server "sat": one
    satellite of every plane is always in view; they take turns, TO / S hours each per orbit."""
    r, S = rng(cs * 911), o["S"]
    ps = [[] for _ in range(o["NP"] * S)]
    for p in range(o["NP"]):
        off, lead, ph = r() * (24 / o["wpd"]), math.floor(r() * S), r() * TO
        for j in range(S):
            slot, k = ((j - lead + S) % S) * TO / S, p * S + j
            if o["server"] == "sat":
                m = -1
                while ph + slot + m * TO &lt; o["H"] + 48:
                    ps[k].append((ph + slot + m * TO, ph + slot + m * TO + TO / S))
                    m += 1
            else:
                m = 0
                while off + m * 24 / o["wpd"] &lt; o["H"] + 48:
                    for rr in range(o["orb"]):
                        s = off + m * 24 / o["wpd"] + rr * TO + slot
                        ps[k].append((s, s + o["L"]))
                    m += 1
    return ps

def first_time(pl, x):
    """The first moment at or after x when a satellite with these passes can talk to the server."""
    for s, e in pl:
        if e &gt;= x:
            return max(x, s)
    return math.inf

def soonest_sink(plane):
    """The built-in sink rule: the satellite whose pass comes soonest after the plane's aggregate can reach it."""
    best, bt = 0, math.inf
    for i in range(plane["S"]):
        t = plane["next"](i, plane["ready_at"](i))
        if t &lt; bt:
            best, bt = i, t
    return best

def plan_round(method, ps, t0, o, sink_rule=None):
    """method: "direct" (no links between satellites), "relay" (each update forwarded on its own over the links)
    or "agg" (partial sums on the way to one sink satellite per plane)."""
    S, K = o["S"], o["NP"] * o["S"]
    recv, ready, deliver = [0.0] * K, [0.0] * K, [0.0] * K
    gs, isl_model, isl_up, sinks = 0, 0, 0, []
    if method == "direct":
        for k in range(K):
            recv[k] = first_time(ps[k], t0)
            ready[k] = recv[k] + o["tau"]
            deliver[k] = first_time(ps[k], ready[k])
            gs += 1
    else:
        for p in range(o["NP"]):
            base, a, js = p * S, math.inf, 0
            for j in range(S):
                f = first_time(ps[base + j], t0)
                if f &lt; a:
                    a, js = f, j                           # the model enters the plane here
            for j in range(S):
                recv[base + j] = a + o["h"] * ring_dist(j, js, S)
                ready[base + j] = recv[base + j] + o["tau"]
            isl_model += S - 1
            if method == "relay":
                for j in range(S):
                    bt, bi = math.inf, 0
                    for i in range(S):
                        t = first_time(ps[base + i], ready[base + j] + o["h"] * ring_dist(j, i, S))
                        if t &lt; bt:
                            bt, bi = t, i
                    deliver[base + j] = bt
                    isl_up += ring_dist(j, bi, S)
                    gs += 1
            else:
                rd = ready[base:base + S]
                def window(i, t, base=base):
                    for s, e in ps[base + i]:
                        if e &gt;= t:
                            return {"start": s, "end": e}
                    return {"start": math.inf, "end": math.inf}
                plane = {"plane": p, "S": S, "h": o["h"], "tau": o["tau"], "ready": list(rd), "window": window,
                         "ready_at": lambda i, rd=rd: max(rd[q] + o["h"] * ring_dist(q, i, S) for q in range(S)),
                         "next": lambda i, t, base=base: first_time(ps[base + i], t)}
                sk = (sink_rule or soonest_sink)(plane)
                td = plane["next"](sk, plane["ready_at"](sk))
                for j in range(S):
                    deliver[base + j] = td
                isl_up += S - 1
                gs += 1
                sinks.append(sk)
    return {"recv": recv, "ready": ready, "deliver": deliver, "end": max(deliver), "gs_uploads": gs,
            "isl_model": isl_model, "isl_up": isl_up, "sinks": sinks}</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-round-state"></pre></details></div>
</section>

<section class="box sec nw" id="s4" data-lv="2">
<h2>4 Train through the links</h2>
<p class="cap" style="margin:0 0 8px">The same contacts, now trained for 72 hours with synchronous FedAvg: every round all 24 satellites train E = 20 local steps with η = 0.5 on their 50 images of Module 3’s classification problem. With the switch on, each plane holds one class (plane 1 class A, plane 2 B, and so on). On this easy problem the accuracy reaches its ceiling of about 86% after the very first round, so the charts follow the <b>test loss</b> (cross-entropy), which keeps falling as rounds go by: lower means more confident correct answers.</p>
<div class="two">
<div><svg id="cv7" viewBox="0 0 360 200" role="img" aria-label="Test loss against hours for the three ways of moving updates"></svg><div class="lg" id="cv7l"></div></div>
<div><svg id="rc7" viewBox="0 0 360 200" role="img" aria-label="Rounds completed against hours"></svg><p class="cap" style="margin:2px 0 0">Rounds completed against hours (same colors).</p>
<div class="inl"><label><input type="checkbox" id="tied7" checked> Data depends on the plane (each plane holds one class)</label></div></div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="tb7"></table></div>
<div class="lc" id="lcbox-m7run">
<p><span class="lk">Try</span>Compare the curves and the table. Then go back to section 3 and switch the server to the satellite in a higher orbit, or change <b>Windows a day</b>; this section follows those settings. Turn off <b>Data depends on the plane</b> to compare.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v7"></span></p>
<p><span class="lk">Takeaway</span>Links speed up training by letting each plane report in one window, and partial sums give exactly the same model with far fewer uploads. How much time links save depends on how often the server can reach each plane.</p>
</div>

<p class="cap"><b>Reading the results.</b> The dashed green line (partial sums) lies on top of the yellow one (each update on its own): with the same passes they finish rounds at the same times. Every way of moving updates computes the same average, so after the same number of rounds the model is the same; links change only how soon each round ends and how many messages it takes.</p>
<p class="cap est" style="margin:6px 0 8px;font-style:italic">Not exact: simulated on the lesson’s simple model, shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The training run and the measures in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_isl(method="agg", server="gs", NP=4, S=6, L=5 / 60, wpd=2, orb=2, tau=10 / 60, h=1 / 60, tied=True, H=72, cs=1, sink_rule=None):
    """Synchronous FedAvg round after round until the clock passes H hours. The average is the same whichever way
    the updates travel; only the time a round takes and the number of messages change."""
    o = dict(server=server, NP=NP, S=S, L=L, wpd=wpd, orb=orb, tau=tau, h=h, H=H)
    d = make_data(tied, NP, S)
    ps = make_passes(o, cs)
    n = sum(len(y) for _, y in d["clients"])
    W, t0, rounds, gs, isl, lens = torch.zeros(C, 3), 0.0, 0, 0, 0, []
    pts, loss = [(0.0, accuracy(W, d["test"]))], [(0.0, test_loss(W, d["test"]))]
    while True:
        pl = plan_round(method, ps, t0, o, sink_rule)
        if not pl["end"] &lt;= H or rounds &gt;= 2000:
            break
        W = sum(len(y) / n * train(W, (X, y)) for X, y in d["clients"])
        rounds, gs, isl = rounds + 1, gs + pl["gs_uploads"], isl + pl["isl_model"] + pl["isl_up"]
        lens.append(pl["end"] - t0)
        pts.append((pl["end"], accuracy(W, d["test"])))
        loss.append((pl["end"], test_loss(W, d["test"])))
        t0 = pl["end"]
    return {"pts": pts, "loss": loss, "W": W, "rounds": rounds, "lens": lens, "gs_uploads": gs, "isl_messages": isl, "passes": ps}

def test_loss(W, data):
    """Mean cross-entropy loss on the test points (on this easy problem, accuracy tops out after the first round)."""
    X, y = data
    return F.cross_entropy(X @ W.T, y).item()

def hours_to_loss(res, thr):
    """Hours until the test loss first falls to thr or below (None if it never does)."""
    return next((t for t, l in res["loss"] if l &lt;= thr), None)</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-run-state"></pre></details></div>
</section>

<section class="box sec" id="s5" data-lv="2">
<h2>5 What the results show</h2>
<p class="cap" style="margin:0 0 8px">Medians over contact patterns 1 to 5 with the defaults: 4 planes of 6, one ground station seeing each plane twice a day for 2 orbits, 1 minute per hop, 10 minutes of training, data tied to the plane, 72 hours.</p>
<div class="loop l2">
<div><b>A ground server: a solid but limited gain</b>Without links, a round takes about 12 hours and the loss reaches 0.40 after about 71 hours (in 4 of 5 contact patterns). With links, a round takes about 8 hours and the loss reaches 0.40 after about 41 hours, about 40% sooner, close to the “up to 50%” Razmi et al. report for a ground server.</div>
<div><b>A server in orbit: a different league</b>With a server that every plane can always reach, a round takes about 1.5 hours without links, because each satellite still waits for its own turn in view, and about 15 minutes with links. The loss reaches 0.40 after about 9 hours without links and 1.5 hours with them.</div>
<div><b>Same average, different delivery</b>Relaying each update and summing on the way finish rounds at the same times here and train the same model. The difference is traffic: 24 uploads and 56 link messages per round against 4 uploads and 40 link messages.</div>
<div><b>Windows decide the pace</b>With one window a day neither way reaches loss 0.40 in 72 hours; with four windows a day, links reach it after about 19 hours against about 36 without. More chances to reach the server matter more than the links themselves.</div>
</div>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one thing and runs it on contact patterns 1 to 5; the table shows medians and the chart shows the test loss on pattern 1. Everything else stays at the defaults: 4 planes of 6, one ground station seeing each plane twice a day for 2 orbits, 1 minute per hop, 10 minutes of training, data tied to the plane, 72 hours.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">A plane of 8 linked satellites in a ring; the sink is S1. If every other satellite relays its update to S1 on its own, by the shortest way round, how many messages cross the links in total?</label><input id="q1" type="number" step="any" inputmode="decimal"> <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">Each hop on a link fails with probability 0.02. What is the chance that an update from 4 hops away reaches the sink? (Give a decimal, for example 0.95.)</label><input id="q2" type="number" step="any" inputmode="decimal"> <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="server">Links with partial sums: where the server is</option><option value="unicast">12 per plane: no links, each update on its own, partial sums</option><option value="hop">Links with partial sums: 1, 5 or 15 minutes per hop</option></select></div>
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
<div class="dv"><b>Developer view</b> <span class="cap">The experiment runner: each setting on five contact patterns, and the medians in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def over_patterns(n=5, first=1, loss_goal=0.4, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians."""
    runs = [run_isl(cs=first + i, **setting) for i in range(n)]
    tl = [hours_to_loss(r, loss_goal) for r in runs]
    got = [t for t in tl if t is not None]
    return {"hours_loss": tl, "hours_loss_median": median([math.inf if t is None else t for t in tl]) if len(got) * 2 &gt; n else None,
            "final_loss_median": median([r["loss"][-1][1] for r in runs]), "rounds": median([r["rounds"] for r in runs]),
            "round_hours": median([median(r["lens"]) for r in runs if r["rounds"]]),
            "gs_per_round": median([r["gs_uploads"] / r["rounds"] if r["rounds"] else 0 for r in runs]),
            "isl_per_round": median([r["isl_messages"] / r["rounds"] if r["rounds"] else 0 for r in runs])}

def median(a):
    b = sorted(a)
    m = len(b) // 2
    return None if not b else (b[m] if len(b) % 2 else (b[m - 1] + b[m]) / 2)

EXPERIMENTS = {
    "server": [dict(method="agg"), dict(method="agg", wpd=4), dict(method="agg", server="sat")],
    "unicast": [dict(method="direct", S=12), dict(method="relay", S=12), dict(method="agg", S=12)],
    "hop": [dict(method="agg", h=m / 60) for m in (1, 5, 15)],

def experiment(key):
    return [over_patterns(**setting) for setting in EXPERIMENTS[key]]</pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s6" data-lv="3">
<h2>6 What else helps</h2>
<div class="loop l2">
<div><b>Choose the sink from the predicted passes</b>Razmi et al. pick as sink the satellite that will have the longest window to the server, so the upload has the most time to finish. FedLEO schedules sinks from predicted visibility too, and cut the time to converge from 72 to 15 hours against an earlier links-based method with a realistically placed ground station (Elmahallawy and Luo, 2023).</div>
<div><b>Plan for broken links</b>Routes over several hops fail more often than one link. Razmi et al. compare passing a failed message to a neighbor with choosing a new sink; the second cut the time spent recovering by about 4.5 times. A lost partial sum loses every update inside it, so the cost of a failure grows with what the message carries.</div>
<div><b>Send less in each message</b>Each plane can sparsify its update, sending only its largest changes (Module 1). Razmi et al. combine this with aggregation; aggregation alone saved about 91% of the traffic.</div>
<div><b>Link the planes too</b>Links between planes let updates hop to whichever plane is in view, Matthiesen et al.’s third case. It offers the most speed, but routing across moving planes is hard, and copies of an update arriving by two paths must not be counted twice in a sum.</div>
<div><b>Use more ground stations and schedule them</b>FedSpace (So et al., 2022) uses 12 ground stations and predicted contacts to decide when to aggregate, trading satellite idleness against staleness. Against synchronous FL and FedBuff it reports reaching the same accuracy 16.5 and 1.7 times sooner.</div>
<div><b>Go asynchronous when visits are sparse</b>Razmi et al. also run the clusters asynchronously when the server sees them rarely, with a minimum time between a cluster’s updates so a few clusters do not dominate. That brings back Module 5’s staleness questions.</div>
<div><b>Drop the server</b>In fully decentralized learning there is no server: each satellite trains, then averages its model with its neighbors’ over the links, round after round, until the models agree (Kairouz et al., 2021). Training then needs no ground contact at all. The cost is speed: better-connected networks reach agreement faster, and a ring, where an update moves one hop per exchange, is about as poorly connected as a network gets. Someone still has to decide what model to train and with which settings.</div>
<div><b>Mind what a partial sum reveals</b>The satellite that starts a chain passes on its own update alone, so the next satellite sees it in the clear, and each later partial sum mixes in only a few more. Inside one operator’s constellation that may not matter. When planes belong to different owners (Module 2, section 7), secure aggregation fits summing on the way: each satellite adds random masks agreed in pairs with other satellites, which cancel only once both updates of every pair are in the sum (Bonawitz et al., 2017; Module 1, section 7). A satellite that drops out mid-round leaves its masks uncanceled, which is why that protocol includes a recovery step.</div>

</div>
</section>

<section class="box sec" id="s7" data-lv="3">
<h2>7 What this demo can and cannot tell you</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>The contact model is simplified: windows come at regular times, every pass lasts 5 minutes, and satellites in a plane pass exactly 16 minutes apart. Real windows depend on the station’s latitude and the orbit, and can be computed from orbital mechanics.</li>
<li>Every hop takes the same time and never fails, and an upload takes no time once a pass has started. Real links have limited rates and can drop messages (section 6). Because uploads are instant here, choosing the sink with the longest pass, as Razmi et al. do to leave time for the upload, brings no benefit in this demo; in the studio it waits longer for nothing (about 56 hours to loss 0.40 against 41).</li>
<li>Links join only neighbors in the same plane; there are no links between planes.</li>
<li>Rounds are synchronous FedAvg with every satellite taking part. On this easy problem accuracy reaches its ceiling after one round, so the test loss shows progress; a deep network would need many more rounds, which makes the time per round matter even more.</li>
<li>Every number in the text is a median over contact patterns 1 to 5 with the default settings; another pattern moves them a little.</li>
</ul>
</section>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own linked constellation</h2>
<p class="cap" style="margin:0 0 4px">Choose where the server is, how often it sees each plane, the size of the planes, the links and how updates travel, then run it. Each run uses contact patterns 1 to 5 and reports medians. It is judged against the same baseline: no links, one ground station seeing each plane twice a day for 2 orbits, 6 per plane, 10 minutes of training, data tied to the plane, 72 hours.</p>
<div class="two">
<div>
<div class="inl"><label for="stSrv">Server</label><select id="stSrv"><option value="gs">one ground station</option><option value="sat">a satellite in a higher orbit</option></select></div>
<div class="sl w"><label for="stW">Windows a day</label><input id="stW" type="range" min="1" max="6" value="2"><output id="stWo">2 a day</output></div>
<div class="sl w"><label for="stO">Orbits per window</label><input id="stO" type="range" min="1" max="4" value="2"><output id="stOo">2</output></div>
<div class="sl w"><label for="stS">Satellites per plane</label><input id="stS" type="range" min="3" max="12" value="6"><output id="stSo">6</output></div>
<div class="sl w"><label for="stY">Run length</label><input id="stY" type="range" min="12" max="96" step="12" value="72"><output id="stYo">72 h</output></div>
<div class="inl"><label><input type="checkbox" id="stTied" checked> Data depends on the plane (each plane holds one class)</label></div>
</div>
<div>
<div class="inl"><label for="stRule">How updates travel</label><select id="stRule"><option value="direct">No links</option><option value="relay">Links, each update on its own</option><option value="agg">Links with partial sums</option><option value="custom">Partial sums with your own sink rule (below)</option></select></div>
<div class="sl w"><label for="stH">Time per hop</label><input id="stH" type="range" min="0.5" max="20" step="0.5" value="1"><output id="stHo">1 min</output></div>
<div class="sl w"><label for="stT">Training time</label><input id="stT" type="range" min="1" max="60" step="1" value="10"><output id="stTo">10 min</output></div>
<p class="cap" style="margin:4px 0 0">Windows a day and orbits per window apply to the ground station only. There are always 4 planes.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: orbit server"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="ground">One ground station, at most 2 windows a day, data tied: reach loss 0.40 with at most 4 uploads per round, in the fewest hours</option><option value="light">Data tied: reach loss 0.40 within 48 hours with the fewest uploads, then the fewest link messages</option><option value="fast">Data tied: reach loss 0.40 within 6 hours, in the fewest hours</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: the hours until the test <b>loss reaches 0.40</b>, the number of <b>rounds</b> finished, the <b>typical round</b> length, the <b>uploads</b> the server receives per round, and the <b>messages on the links</b> per round. Every number is the median over 5 contact patterns.</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: medians over 5 random contact patterns on a simplified problem with a simplified contact model. The chart shows pattern 1.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your design have that effect, and would it still hold if links sometimes failed or windows were irregular (section 7)?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for choosing each plane’s sink</h2>
<p class="cap" style="margin:0">This is the body of the function the server uses in every round to pick, for each plane, the satellite that collects the plane’s partial sums and uploads them. It sees when the sum could reach each satellite and when each satellite’s next pass starts and ends. Edit it, choose “Partial sums with your own sink rule” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="soonest">Start from the soonest upload</button><button type="button" data-ex="longest">Example: the longest pass</button><button type="button" data-ex="fixed">Example: always satellite 0</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (plane) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own sink rule is written in JavaScript; in PyTorch, pass a function as <code>sink_rule</code> (an example, <code>longest_window_sink</code>, is below).</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def run_design(design, method, sink_rule=None):
    """design: server, wpd, orb, S, hop_min, tau_min, tied, hours. method: "direct", "relay", "agg" (with an optional sink rule)."""
    return over_patterns(method=method, server=design["server"], wpd=design["wpd"], orb=design["orb"], S=design["S"],
                         h=design["hop_min"] / 60, tau=design["tau_min"] / 60, tied=design["tied"], H=design["hours"], sink_rule=sink_rule)

def over_patterns(n=5, first=1, loss_goal=0.4, **setting):
    """One setting run on contact patterns first, first + 1, ...: medians."""
    runs = [run_isl(cs=first + i, **setting) for i in range(n)]
    tl = [hours_to_loss(r, loss_goal) for r in runs]
    got = [t for t in tl if t is not None]
    return {"hours_loss": tl, "hours_loss_median": median([math.inf if t is None else t for t in tl]) if len(got) * 2 &gt; n else None,
            "final_loss_median": median([r["loss"][-1][1] for r in runs]), "rounds": median([r["rounds"] for r in runs]),
            "round_hours": median([median(r["lens"]) for r in runs if r["rounds"]]),
            "gs_per_round": median([r["gs_uploads"] / r["rounds"] if r["rounds"] else 0 for r in runs]),
            "isl_per_round": median([r["isl_messages"] / r["rounds"] if r["rounds"] else 0 for r in runs])}

def longest_window_sink(plane):
    """An example of your own sink rule (in the spirit of Razmi et al.): the satellite whose next pass after the
    aggregate can reach it lasts longest, so there is the most time to upload."""
    best, bl = 0, -1.0
    for i in range(plane["S"]):
        t = plane["ready_at"](i)
        w = plane["window"](i, t)
        left = w["end"] - max(w["start"], t)
        if left &gt; bl:
            best, bl = i, left
    return best</pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>Inter-satellite links let a plane act as one cluster: one satellite in view brings the model in, and one sink takes the plane’s updates down.</li>
<li>Summing on the way gives the same average as sending every update, with one message per link instead of traffic that grows with the square of the plane size.</li>
<li>Links cannot reach a plane that is out of view. With one ground station they help, here by about 40%, but rounds still wait for each plane’s window.</li>
<li>With a server that every plane can almost always reach, links shrink a round from about an orbit to minutes.</li>
<li>Passes can be predicted, so the sink and the schedule can be chosen in advance; long multi-hop routes need a plan for failures.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Remember</span>What does the sink satellite do?</div>
<button type="button" data-m="Not quite. Every satellite trains on its own images.">It trains for the whole plane</button>
<button type="button" data-m="Right. It is chosen ahead of time from the predicted passes.">It collects the plane’s partial sums and uploads them at its pass</button>
<button type="button" data-m="Not quite. In this module links stay inside a plane.">It relays the model between planes</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Understand</span>Why is the average the same whether updates are relayed one by one or summed on the way?</div>
<button type="button" data-m="Right. Only the number of messages changes.">FedAvg needs only the weighted sum of the updates, and a sum of partial sums is the same sum</button>
<button type="button" data-m="Not quite. No correction is needed: addition can be done in any order.">The sink corrects the sums</button>
<button type="button" data-m="Not quite. For FedAvg nothing is lost.">It is not the same; summing loses detail</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Understand</span>With one ground station, why can’t links make every round take minutes?</div>
<button type="button" data-m="Not quite. Even fast links do not help when no satellite of the plane is in view.">The links are too slow</button>
<button type="button" data-m="Right. Each round still waits for the plane whose window comes last.">A plane is out of the station’s view for hours between its windows, and links stay inside the plane</button>
<button type="button" data-m="Not quite. Training takes 10 minutes here.">The satellites train too slowly</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Apply</span>A ring of 6 satellites with the sink at S1. Relayed one by one by the shortest way, how many link messages do the other 5 updates take?</div>
<button type="button" data-m="Not quite. That is the count with partial sums.">5</button>
<button type="button" data-m="Right. Distances 1, 2, 3, 2, 1 add up to 9.">9</button>
<button type="button" data-m="Not quite. Go the short way round: no satellite is more than 3 hops away.">15</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Apply</span>Each hop fails with probability 0.05. About what share of updates from 3 hops away arrive?</div>
<button type="button" data-m="Right. 0.95³ ≈ 0.857.">About 86%</button>
<button type="button" data-m="Not quite. That is for one hop; all three must succeed.">About 95%</button>
<button type="button" data-m="Not quite. That is roughly the share lost, not the share that arrives.">About 15%</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>With one ground station, links cut the time to loss 0.40 from about 71 to about 41 hours. What did they remove?</div>
<button type="button" data-m="Right. With links, one satellite in view brings the model in and another takes the sum down minutes later.">The wait for each satellite’s own second pass inside a window</button>
<button type="button" data-m="Not quite. That wait remains, which is why the gain is about 40% and not more.">The wait for each plane’s next window</button>
<button type="button" data-m="Not quite. Training takes the same 10 minutes either way.">Training time</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>With 5 or 15 minutes per hop, training reached loss 0.40 later. Why?</div>
<button type="button" data-m="Right. A missed window costs about 12 hours.">The trip around the ring and back took a larger part of what was left of the window, so planes missed windows more often</button>
<button type="button" data-m="Not quite. The average is the same.">Slow links change the average</button>
<button type="button" data-m="Not quite. Training time is fixed.">Slow links make satellites train longer</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Remember</span>According to Razmi et al., how much did links speed up convergence with a ground server, and with a server in low Earth orbit?</div>
<button type="button" data-m="Right. Where the server is matters as much as the links.">Up to about 50% faster with a ground server; almost immediate with a server in orbit</button>
<button type="button" data-m="Not quite. They report up to about 50% less time.">No change with a ground server</button>
<button type="button" data-m="Not quite. The gain depends strongly on the server’s location.">Ten times faster in both cases</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>9.</b> <span class="bl">Understand</span>What is a risk of in-network aggregation that unicast relaying does not have?</div>
<button type="button" data-m="Right. Failures are correlated, which is why recovery plans matter.">A lost partial sum loses every update it carries at once</button>
<button type="button" data-m="Not quite. It sends fewer.">It sends more messages</button>
<button type="button" data-m="Not quite. The average is the same.">It changes the average</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>10.</b> <span class="bl">Evaluate</span>A mission has one ground station that sees each plane twice a day and wants the fewest uploads to the ground, while training within two days. Which plan is easiest to defend?</div>
<button type="button" data-m="Not quite. Every satellite uploads on its own: 24 uploads per round, and rounds are slower (about 71 hours to loss 0.40 here).">No links, so nothing is relayed</button>
<button type="button" data-m="Right. One upload per plane per round (4 here) and loss 0.40 after about 41 hours. It needs links and a plan for failed messages.">Links with partial sums</button>
<button type="button" data-m="Not quite. Same speed as partial sums, but 24 uploads per round and more messages on the links.">Links relaying each update on its own</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>
<section class="box sec src" id="sources" style="margin-top:16px">
<h2>Sources for this module</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>B. Matthiesen, N. Razmi, I. Leyva-Mayorga, A. Dekorsy and P. Popovski, “Federated Learning in Satellite Constellations,” <i>IEEE Network</i>, vol. 38, no. 2, 2024. <a href="https://arxiv.org/abs/2206.00307">arXiv:2206.00307</a>. The three connectivity cases, clusters joined by links, in-network aggregation and its quadratic-versus-linear traffic.</li>
<li>N. Razmi, B. Matthiesen, A. Dekorsy and P. Popovski, “On-Board Federated Learning for Satellite Clusters With Inter-Satellite Links,” IEEE Transactions on Communications, vol. 72, no. 6, pp. 3408–3424, 2024. <a href="https://arxiv.org/abs/2307.08346">arXiv:2307.08346</a>. Sinks, aggregation trees, failure handling, sparsification, and the speedups with ground and orbit servers.</li>
<li>M. Elmahallawy and T. Luo, “Optimizing Federated Learning in LEO Satellite Constellations via Intra-Plane Model Propagation and Sink Satellite Scheduling,” 2023. <a href="https://arxiv.org/abs/2302.13447">arXiv:2302.13447</a>. FedLEO.</li>
<li>J. So, K. Hsieh, B. Arzani, S. Noghabi, S. Avestimehr and R. Chandra, “FedSpace: An Efficient Federated Learning Framework at Satellites and Ground Stations,” 2022. <a href="https://arxiv.org/abs/2202.01267">arXiv:2202.01267</a>. Scheduling aggregation across many ground stations.</li>
<li>J. Wang, T. Ouyang, S. Yu, F. Zhang, L. Cao and X. Chen, “Age-Aware and Energy-Constrained Optimization for Routing and Computation Offloading in LEO Satellite Networks,” <i>IEEE Transactions on Mobile Computing</i>, 2026. Multi-hop routing over inter-satellite links.</li>
<li>L. Liu, J. Zhang, S. H. Song and K. B. Letaief, “Client-Edge-Cloud Hierarchical Federated Learning,” <i>IEEE ICC</i>, 2020. <a href="https://arxiv.org/abs/1905.06641">arXiv:1905.06641</a>. Aggregating at edge servers before the cloud: hierarchical FL.</li>
<li>P. Kairouz, H. B. McMahan et al., “Advances and Open Problems in Federated Learning,” 2021. <a href="https://arxiv.org/abs/1912.04977">arXiv:1912.04977</a>. Fully decentralized (peer-to-peer) learning and how network connectivity sets its speed.</li>
<li>K. Bonawitz, V. Ivanov, B. Kreuter, A. Marcedone, H. B. McMahan, S. Patel, D. Ramage, A. Segal and K. Seth, “Practical Secure Aggregation for Privacy-Preserving Machine Learning,” <i>ACM CCS</i>, 2017. <a href="https://doi.org/10.1145/3133956.3133982">doi:10.1145/3133956.3133982</a>. Pairwise masks that cancel in the sum, with recovery when clients drop out.</li>
</ul>
</section>
<p class="key" style="margin-top:16px">Next in the series: Module 8, split federated learning, for satellites that cannot train the whole model.</p>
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

/* ---------- Module 7 simulation: inter-satellite links, relaying and in-network aggregation ---------- */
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
/* The model of Modules 3 to 6: a linear softmax classifier, [wx, wy, b] for each of 4 classes. */
var C = 4, P = 12, CEN = [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]], SD = 1.0, NE = 20, LR = .5;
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
var TO = 95 / 60;                                          // orbital period, hours (about 95 minutes at 500 km, Module 2)
/* NP planes of S satellites: satellite k is number k mod S in plane floor(k / S). */
function planeOf(k, S) { return Math.floor(k / S); }
function makeData(tied, NP, S) {
  /* 50 images per satellite; tied = every satellite in plane p holds class p (mod 4), otherwise a random mix. */
  var r = rng(31), cl = [], k, i;
  for (k = 0; k < NP * S; k++) {
    var d = [];
    for (i = 0; i < 50; i++) { var c = tied ? planeOf(k, S) % C : Math.min(3, Math.floor(r() * 4)); d.push(pt(c, r)); }
    cl.push(d);
  }
  var rt = rng(777), test = [];                            // 1,000 test points, 250 per class
  for (i = 0; i < 1000; i++) test.push(pt(i % C, rt));
  return { cl: cl, test: test };
}
function makePasses(o, cs) {
  /* Contact pattern cs: the passes [start, end] of every satellite, in hours.
     server 'gs': one ground station. Each plane comes into view in a window every 24 / wpd hours (its first window at a
     random time); a window spans `orb` consecutive orbits, and in each orbit the plane's satellites pass one after another,
     TO / S apart, for L hours each.
     server 'sat': a server on a satellite in a higher orbit. One satellite of every plane is always in view: they take
     turns, each for TO / S hours of every orbit (the near-persistent cluster connectivity of Matthiesen et al.). */
  var r = rng(cs * 911), S = o.S, ps = [], k, p, j, m;
  for (k = 0; k < o.NP * S; k++) ps.push([]);
  for (p = 0; p < o.NP; p++) {
    var off = r() * (24 / o.wpd), lead = Math.floor(r() * S), ph = r() * TO;
    for (j = 0; j < S; j++) {
      var slot = ((j - lead + S) % S) * TO / S, k2 = p * S + j;
      if (o.server === 'sat') { for (m = -1; ph + slot + m * TO < o.H + 48; m++) ps[k2].push([ph + slot + m * TO, ph + slot + m * TO + TO / S]); }
      else for (m = 0; off + m * 24 / o.wpd < o.H + 48; m++) for (var rr = 0; rr < o.orb; rr++) {
        var s = off + m * 24 / o.wpd + rr * TO + slot; ps[k2].push([s, s + o.L]);
      }
    }
  }
  return ps;
}
function firstTime(pl, x) {
  /* The first moment at or after x when a satellite with these passes can talk to the server. */
  for (var i = 0; i < pl.length; i++) if (pl[i][1] >= x) return Math.max(x, pl[i][0]);
  return Infinity;
}
/* Hops between satellites a and b on a ring of S satellites (links to both neighbors). */
function ringDist(a, b, S) { var d = Math.abs(a - b); return Math.min(d, S - d); }
function soonestSink(pl) {
  /* The built-in sink rule: the satellite whose pass comes soonest after the whole plane's aggregate can reach it. */
  var best = 0, bt = Infinity;
  for (var i = 0; i < pl.S; i++) { var t = pl.next(i, pl.readyAt(i)); if (t < bt) { bt = t; best = i; } }
  return best;
}
function planRound(method, ps, t0, o, sinkRule) {
  /* One synchronous round that starts at t0. method: 'direct' (no links between satellites), 'relay' (inter-satellite
     links, each update forwarded on its own) or 'agg' (inter-satellite links with partial sums on the way to one sink).
     o: { NP, S, tau, h (hours per hop), ... }; sinkRule(plane) picks the sink for 'agg'. */
  var S = o.S, K = o.NP * S, recv = [], ready = [], deliver = [], gs = 0, islModel = 0, islUp = 0, sinks = [], k, j, i;
  if (method === 'direct') {
    for (k = 0; k < K; k++) { recv.push(firstTime(ps[k], t0)); ready.push(recv[k] + o.tau); deliver.push(firstTime(ps[k], ready[k])); gs++; }
  } else {
    for (var p = 0; p < o.NP; p++) {
      var base = p * S, a = Infinity, js = 0;
      for (j = 0; j < S; j++) { var f = firstTime(ps[base + j], t0); if (f < a) { a = f; js = j; } }   // the model enters the plane here
      for (j = 0; j < S; j++) { recv[base + j] = a + o.h * ringDist(j, js, S); ready[base + j] = recv[base + j] + o.tau; }
      islModel += S - 1;                                   // each satellite but the first receives the model once
      if (method === 'relay') {
        for (j = 0; j < S; j++) {
          var bt = Infinity, bi = 0;
          for (i = 0; i < S; i++) { var t = firstTime(ps[base + i], ready[base + j] + o.h * ringDist(j, i, S)); if (t < bt) { bt = t; bi = i; } }
          deliver[base + j] = bt; islUp += ringDist(j, bi, S); gs++;
        }
      } else {
        var rd = ready.slice(base, base + S), plane = {
          plane: p, S: S, h: o.h, tau: o.tau, ready: rd.slice(),
          window: function (i, t) { var pl = ps[base + i]; for (var q = 0; q < pl.length; q++) if (pl[q][1] >= t) return { start: pl[q][0], end: pl[q][1] }; return { start: Infinity, end: Infinity }; },
          readyAt: function (i) { var m = -Infinity; for (var q = 0; q < S; q++) m = Math.max(m, rd[q] + o.h * ringDist(q, i, S)); return m; },
          next: function (i, t) { return firstTime(ps[base + i], t); }
        }, sk = (sinkRule || soonestSink)(plane);
        if (!(sk >= 0 && sk < S && sk === Math.floor(sk))) throw new Error('The sink rule must return a satellite number from 0 to ' + (S - 1) + '.');
        var td = plane.next(sk, plane.readyAt(sk));
        for (j = 0; j < S; j++) deliver[base + j] = td;
        islUp += S - 1; gs++; sinks.push(sk);
      }
    }
  }
  var end = Math.max.apply(null, deliver);
  return { recv: recv, ready: ready, deliver: deliver, end: end, gsUploads: gs, islModel: islModel, islUp: islUp, sinks: sinks };
}
function runISL(o) {
  /* Synchronous FedAvg round after round until the clock passes H hours: every satellite trains E local steps from the
     model it received, and the server takes the n_k / n average (the same average whichever way the updates travel). */
  var d = makeData(o.tied, o.NP, o.S), ps = makePasses(o, o.cs), K = o.NP * o.S, W = new Array(P).fill(0), t0 = 0,
      pts = [[0, acc(W, d.test)]], loss = [[0, testLoss(W, d.test)]], lens = [], gs = 0, isl = 0, rounds = 0, plans = [], n = 0, k, j;
  d.cl.forEach(function (x) { n += x.length; });
  for (;;) {
    var pl = planRound(o.method, ps, t0, o, o.sinkRule);
    if (!(pl.end <= o.H) || rounds >= 2000) break;
    var ng = new Array(P).fill(0);
    for (k = 0; k < K; k++) { var w = train(W, d.cl[k], NE, LR), f = d.cl[k].length / n; for (j = 0; j < P; j++) ng[j] += f * w[j]; }
    W = ng; rounds++; lens.push(pl.end - t0); gs += pl.gsUploads; isl += pl.islModel + pl.islUp; plans.push(pl);
    pts.push([pl.end, acc(W, d.test)]); loss.push([pl.end, testLoss(W, d.test)]); t0 = pl.end;
  }
  return { pts: pts, loss: loss, W: W, test: d.test, rounds: rounds, lens: lens, gsUploads: gs, islMessages: isl, plans: plans, passes: ps };
}
/* Mean cross-entropy loss on the test points: lower means more confident correct answers. On this easy problem accuracy
   reaches its ceiling (about 86%) after the first round, so the loss shows how far training has got. */
function testLoss(w, d) { var s = 0; for (var i = 0; i < d.length; i++) s -= Math.log(probs(w, d[i])[d[i].c]); return s / d.length; }
/* Hours until the test loss first falls to thr or below (null if it never does). */
function hoursToLoss(res, thr) { for (var i = 0; i < res.loss.length; i++) if (res.loss[i][1] <= thr) return res.loss[i][0]; return null; }
function hoursToStay(res, thr) {
  /* Hours until test accuracy reaches thr and stays there to the end of the run (null if it never settles). */
  var t = null;
  for (var i = 0; i < res.pts.length; i++) { if (res.pts[i][1] >= thr) { if (t === null) t = res.pts[i][0]; } else t = null; }
  return t;
}
function median(a) { if (!a.length) return null; var b = a.slice().sort(function (x, y) { return x - y; }), m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
function overPatterns(o, n, first) {
  /* One setting run on contact patterns first, first + 1, ...: medians. */
  var runs = [], i;
  for (i = 0; i < n; i++) { var oo = {}, k; for (k in o) oo[k] = o[k]; oo.cs = first + i; runs.push(runISL(oo)); }
  var tl = runs.map(function (r) { return hoursToLoss(r, o.lossGoal || .4); }), got = tl.filter(function (t) { return t !== null; });
  return {
    runs: runs, hoursLoss: tl, hoursLossMedian: got.length * 2 > n ? median(tl.map(function (t) { return t === null ? Infinity : t; })) : null, reachedLoss: got.length,
    finalLossMedian: median(runs.map(function (r) { return r.loss[r.loss.length - 1][1]; })),
    finalMedian: median(runs.map(function (r) { return r.pts[r.pts.length - 1][1]; })), rounds: median(runs.map(function (r) { return r.rounds; })),
    roundHours: median(runs.filter(function (r) { return r.rounds; }).map(function (r) { return median(r.lens); })),
    gsPerRound: median(runs.map(function (r) { return r.rounds ? r.gsUploads / r.rounds : 0; })),
    islPerRound: median(runs.map(function (r) { return r.rounds ? r.islMessages / r.rounds : 0; }))
  };
}

/* ---------- Module 7: figures, demos, activities, experiments, design studio, developer view ---------- */
var S7 = { method: 'agg', server: 'gs', NP: 4, S: 6, L: 5 / 60, wpd: 2, orb: 2, tau: 10 / 60, h: 1 / 60, tied: true, H: 72, cs: 1 };
var M7M = ['direct', 'relay', 'agg'], M7MN = { direct: 'No links', relay: 'Links, each update on its own', agg: 'Links with partial sums' }, M7MC = { direct: '--c0', relay: '--c3', agg: '--c1' };
var M7RES = null;
function m7Hours(t) { return t === null ? 'not reached' : t < 10 ? t.toFixed(1) + ' h' : Math.round(t) + ' h'; }
function svgT(x, y, s, o) {
  o = o || {};
  return '<text x="' + x + '" y="' + y + '" font-size="' + (o.s || 12) + '" fill="' + (o.c || cv('--mute')) + '" text-anchor="' + (o.a || 'start') + '"' +
    (o.b ? ' font-weight="700"' : '') + (o.h ? ' stroke="' + cv('--surf') + '" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' : '') + '>' + s + '</text>';
}
function m7Opt(x) { var o = {}, k; for (k in S7) o[k] = S7[k]; for (k in x) o[k] = x[k]; return o; }
function arrowDefs(id, col) { return '<marker id="' + id + '" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="' + col + '"/></marker>'; }

/* ----- Section 1: one plane of 8 satellites, step by step ----- */
var RING = { i: 0, S: 8, entry: 0, sink: 7 };
var M7SAY = [
  '<b>The model goes up.</b> Only one satellite of this plane, S1, is passing over the ground station. It receives the new global model.',
  '<b>It spreads around the ring.</b> Each satellite forwards the model to its neighbor on the inter-satellite links. The number by each satellite is how many hops the model took to reach it: at most 4 in a ring of 8. That is 7 messages on the links.',
  '<b>Every satellite trains.</b> All eight train on their own images at the same time, while out of contact with the ground.',
  '<b>Partial sums flow to the sink.</b> S8 will be the next to pass over the station, so it is the sink. Each satellite adds its update to what it received and passes one message on; the number on each arrow is how many updates that message already holds. That is 7 more messages.',
  '<b>One message comes down.</b> S8 uploads a single partial aggregate that holds all 8 updates. Without links, each satellite would have had to wait for its own two passes: one to receive the model, one to send its update.'
];
function m7Ring() {
  var W = 560, H = 300, cx = 280, cy = 138, R = 104, S = RING.S, i = RING.i, h = '', ink = cv('--ink'), mu = cv('--mute'), k;
  function pos(j) { var a = Math.PI / 2 + (j - RING.entry) * 2 * Math.PI / S; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; }   // entry at the bottom
  function dist(a, b) { var d = Math.abs(a - b); return Math.min(d, S - d); }
  h += '<defs>' + arrowDefs('m7a', cv('--acc')) + arrowDefs('m7b', cv('--c1')) + arrowDefs('m7c', cv('--c0')) + '</defs>';
  h += '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="none" stroke="' + cv('--line') + '" stroke-width="2"/>';
  h += '<circle cx="' + cx + '" cy="' + cy + '" r="34" fill="' + cv('--acc') + '" opacity=".12"/>' + svgT(cx, cy + 4, 'Earth', { a: 'middle', s: 12 });
  var gx = cx, gy = H - 18;
  h += '<path d="M' + (gx - 16) + ' ' + (gy + 8) + ' L' + gx + ' ' + (gy - 12) + ' L' + (gx + 16) + ' ' + (gy + 8) + ' z" fill="' + mu + '"/>' + svgT(gx + 22, gy + 4, 'ground station', { s: 12 });
  if (i === 0) h += '<path d="M' + gx + ' ' + (gy - 14) + ' L' + pos(0)[0] + ' ' + (pos(0)[1] + 14) + '" stroke="' + cv('--acc') + '" stroke-width="2.5" marker-end="url(#m7a)"/>';
  if (i === 1) for (k = 0; k < S; k++) {
    var nb = dist(k, 0) === 0 ? -1 : (((k - 0 + S) % S) <= S / 2 ? (k - 1 + S) % S : (k + 1) % S);
    if (nb < 0) continue;
    var a = pos(nb), b = pos(k), mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
    h += '<path d="M' + (a[0] + (b[0] - a[0]) * .18) + ' ' + (a[1] + (b[1] - a[1]) * .18) + ' L' + (a[0] + (b[0] - a[0]) * .82) + ' ' + (a[1] + (b[1] - a[1]) * .82) + '" stroke="' + cv('--acc') + '" stroke-width="2.5" marker-end="url(#m7a)"/>';
  }
  if (i === 3) {
    var cnt = [];
    for (k = 0; k < S; k++) cnt.push(1);
    var order = []; for (k = 0; k < S; k++) if (k !== RING.sink) order.push(k);
    order.sort(function (x, y) { return dist(y, RING.sink) - dist(x, RING.sink); });
    order.forEach(function (k2) {
      var dir = (((k2 - RING.sink + S) % S) <= S / 2) ? -1 : 1, nx = (k2 + dir + S) % S;
      var a = pos(k2), b = pos(nx);
      h += '<path d="M' + (a[0] + (b[0] - a[0]) * .18) + ' ' + (a[1] + (b[1] - a[1]) * .18) + ' L' + (a[0] + (b[0] - a[0]) * .82) + ' ' + (a[1] + (b[1] - a[1]) * .82) + '" stroke="' + cv('--c1') + '" stroke-width="2.5" marker-end="url(#m7b)"/>' +
           svgT((a[0] + b[0]) / 2 + ((a[0] + b[0]) / 2 - cx) * .22, (a[1] + b[1]) / 2 + ((a[1] + b[1]) / 2 - cy) * .22 + 4, String(cnt[k2]), { a: 'middle', s: 12, c: cv('--c1'), b: 1, h: 1 });
      cnt[nx] += cnt[k2];
    });
  }
  if (i === 4) { var sp = pos(RING.sink); h += '<path d="M' + sp[0] + ' ' + (sp[1] + 14) + ' L' + (gx + 8) + ' ' + (gy - 14) + '" stroke="' + cv('--c0') + '" stroke-width="3" marker-end="url(#m7c)"/>' + svgT((sp[0] + gx) / 2 + 10, (sp[1] + gy) / 2, '1 message, 8 updates', { s: 12, c: cv('--c0'), b: 1, h: 1 }); }
  for (k = 0; k < S; k++) {
    var p = pos(k), fill = i >= 2 && i <= 3 ? cv('--c1') : (i === 1 ? cv('--acc') : cv('--surf')), stroke = k === RING.sink && i >= 3 ? cv('--c0') : ink;
    if (i === 0 && k === 0) fill = cv('--acc');
    if (i === 4 && k === RING.sink) fill = cv('--c0');
    h += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="13" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + (k === RING.sink && i >= 3 ? 3 : 1.5) + '"/>' +
         svgT(p[0], p[1] + 4, 'S' + (k + 1), { a: 'middle', s: 10, c: fill === cv('--surf') ? ink : '#fff', b: 1 });
    if (i === 1) { var ox = (p[0] - cx) * .28, oy = (p[1] - cy) * .28; h += svgT(p[0] + ox, p[1] + oy + 4, dist(k, 0) + ' hop' + (dist(k, 0) === 1 ? '' : 's'), { a: 'middle', s: 11, c: cv('--acc'), h: 1 }); }
    if (i >= 3 && k === RING.sink) h += svgT(p[0] - 18, p[1] - 4, 'sink', { a: 'end', s: 12, c: cv('--c0'), b: 1, h: 1 });
  }
  var msgs = [['0 on the links', '1 up from the ground'], ['7 on the links', '1 up'], ['7 on the links', '1 up'], ['14 on the links', '1 up'], ['14 on the links', '1 up, 1 down']][i];
  h += svgT(12, 22, 'Messages so far', { s: 12, c: ink, b: 1 }) + svgT(12, 40, msgs[0], { s: 12 }) + svgT(12, 56, msgs[1], { s: 12 });
  $('ringfig').innerHTML = h; $('ringsay').innerHTML = M7SAY[i];
  each('#ringsteps .st', function (b, j) { b.className = 'st' + (j === i ? ' on' : ''); });
  $('ringPrev').disabled = i === 0; $('ringNext').disabled = i === 4;
}
function m7RingInit() {
  $('ringPrev').onclick = function () { RING.i = Math.max(0, RING.i - 1); m7Ring(); };
  $('ringNext').onclick = function () { RING.i = Math.min(4, RING.i + 1); m7Ring(); };
  each('#ringsteps .st', function (b, j) { b.onclick = function () { RING.i = j; m7Ring(); }; });
  m7Ring();
}

/* ----- Section 2: how much traffic each way of sending causes ----- */
/* Messages on each link of a ring of S satellites when every update goes to `sink` on the shortest path:
   unicast (each update on its own) or aggregated (one partial sum per link). Link j joins satellites j and j + 1. */
function linkLoads(S, sink) {
  var uni = new Array(S).fill(0), agg = new Array(S).fill(0), k;
  for (k = 0; k < S; k++) {
    if (k === sink) continue;
    var fwd = (sink - k + S) % S, dir = fwd <= S - fwd ? 1 : -1, steps = Math.min(fwd, S - fwd), j = k;
    for (var s = 0; s < steps; s++) { var link = dir === 1 ? j : (j - 1 + S) % S; uni[link]++; agg[link] = 1; j = (j + dir + S) % S; }
  }
  var su = 0, sa = 0; for (k = 0; k < S; k++) { su += uni[k]; sa += agg[k]; }
  return { unicast: uni, aggregated: agg, unicastTotal: su, aggregatedTotal: sa };
}
var LOADS = { S: 8 };
function m7Loads() {
  var S = LOADS.S, ll = linkLoads(S, 0), W = 560, H = 230, h = '';
  [[140, 'Each update on its own', ll.unicast, ll.unicastTotal, '--c3'], [420, 'Partial sums', ll.aggregated, ll.aggregatedTotal, '--c1']].forEach(function (c) {
    var cx = c[0], cy = 112, R = 78;
    function pos(j) { var a = Math.PI / 2 + j * 2 * Math.PI / S; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; }
    for (var j = 0; j < S; j++) {
      var a = pos(j), b = pos((j + 1) % S), v = c[2][j], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      h += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="' + (v ? cv(c[4]) : cv('--line')) + '" stroke-width="' + (1.5 + 1.6 * v) + '" opacity=".85"/>';
      if (v) h += svgT(mx + (mx - cx) * .25, my + (my - cy) * .25 + 4, String(v), { a: 'middle', s: 12, c: cv(c[4]), b: 1, h: 1 });
    }
    for (j = 0; j < S; j++) { var p = pos(j); h += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + (j === 0 ? 8 : 6) + '" fill="' + (j === 0 ? cv('--c0') : cv('--ink')) + '"/>'; }
    h += svgT(cx, 18, c[1], { a: 'middle', s: 13, c: cv('--ink'), b: 1 }) + svgT(cx, H - 6, c[3] + ' messages on the links', { a: 'middle', s: 13, c: cv(c[4]), b: 1 });
  });
  $('loadfig').innerHTML = h;
  var xs = [], u = [], a = [];
  for (var s = 2; s <= 16; s++) { var x = linkLoads(s, 0); xs.push(s); u.push([s, x.unicastTotal]); a.push([s, x.aggregatedTotal]); }
  var ser = [{ name: 'each update on its own', col: '--c3', pts: u }, { name: 'partial sums', col: '--c1', pts: a }];
  lineChart('loadc', ser, { x0: 2, x1: 16, y0: 0, y1: 64, yt: [0, 16, 32, 48, 64], xt: [2, 4, 6, 8, 10, 12, 14, 16], xlab: 'satellites in the plane' });
  legend('loadl', ser);
  $('loadv').textContent = 'With ' + S + ' satellites, sending every update on its own takes ' + ll.unicastTotal + ' messages on the links, and the sink then uploads all ' + S + ' updates in separate messages; partial sums take ' + ll.aggregatedTotal + ' messages on the links and one upload.';
  show('dv-loads-state', { satellitesInPlane: S, sink: 'S1', unicastPerLink: ll.unicast, aggregatedPerLink: ll.aggregated, unicastTotal: ll.unicastTotal, aggregatedTotal: ll.aggregatedTotal });
}

/* ----- Section 3: one round on the timeline ----- */
function m7Timeline() {
  var o = m7Opt({}), ps = makePasses(o, o.cs), pl = planRound(S7.method, ps, 0, o), K = o.NP * o.S, x1 = Math.max(12, Math.min(48, Math.ceil((pl.end + 2) / 6) * 6)),
      W = 560, L = 40, R = 10, top = 6, rh = 15, h = '', k, y = top, ys = [];
  function sx(t) { return L + t / x1 * (W - L - R); }
  for (k = 0; k < K; k++) { if (k > 0 && k % o.S === 0) y += 9; ys.push(y + rh / 2); y += rh; }
  var step = x1 <= 12 ? 2 : x1 <= 24 ? 4 : 6;
  for (var t = 0; t <= x1; t += step) h += '<line x1="' + sx(t) + '" x2="' + sx(t) + '" y1="' + top + '" y2="' + (y + 2) + '" stroke="' + cv('--line') + '"/>' + svgT(sx(t), y + 17, t + ' h', { a: 'middle', s: 11 });
  var pc_ = [cv('--c0'), cv('--c1'), cv('--c2'), cv('--c3')];
  for (k = 0; k < K; k++) {
    var p = Math.floor(k / o.S), yy = ys[k];
    if (k % o.S === 0) h += svgT(4, yy + 4, 'plane ' + (p + 1), { s: 10, c: pc_[p % 4], b: 1 });
    ps[k].forEach(function (q) { if (q[0] < x1) h += '<rect x="' + sx(q[0]) + '" y="' + (yy - 5) + '" width="' + Math.max(2, sx(Math.min(q[1], x1)) - sx(q[0])) + '" height="10" fill="' + cv('--mute') + '" opacity=".35"/>'; });
    if (pl.recv[k] <= x1) h += '<circle cx="' + sx(pl.recv[k]) + '" cy="' + yy + '" r="3.5" fill="' + cv('--acc') + '"/>';
    if (pl.deliver[k] <= x1) h += '<circle cx="' + sx(pl.deliver[k]) + '" cy="' + yy + '" r="3.5" fill="' + cv('--c1') + '"/>';
  }
  if (S7.method === 'agg') pl.sinks.forEach(function (sk, p) { var kk = p * o.S + sk; if (pl.deliver[kk] <= x1) h += '<circle cx="' + sx(pl.deliver[kk]) + '" cy="' + ys[kk] + '" r="7" fill="none" stroke="' + cv('--c0') + '" stroke-width="2"/>'; });
  if (pl.end <= x1) h += '<line x1="' + sx(pl.end) + '" x2="' + sx(pl.end) + '" y1="' + top + '" y2="' + (y + 2) + '" stroke="' + cv('--ink') + '" stroke-width="2" stroke-dasharray="6 4"/>' + (sx(pl.end) < 120 ? svgT(sx(pl.end) + 4, top + 10, 'round ends', { a: 'start', s: 11, c: cv('--ink'), h: 1 }) : svgT(sx(pl.end) - 4, top + 10, 'round ends', { a: 'end', s: 11, c: cv('--ink'), h: 1 }));
  $('tl7').setAttribute('viewBox', '0 0 ' + W + ' ' + (y + 24)); $('tl7').innerHTML = h;
  $('tl7l').innerHTML = '<span><i style="background:' + cv('--mute') + ';opacity:.5"></i>in contact with the server</span><span><i style="background:' + cv('--acc') + '"></i>receives the model</span><span><i style="background:' + cv('--c1') + '"></i>its update reaches the server</span>' + (S7.method === 'agg' ? '<span><i style="background:none;border:2px solid ' + cv('--c0') + ';height:8px;border-radius:50%"></i>sink</span>' : '');
  $('st7').innerHTML = '<div><b>' + m7Hours(pl.end) + '</b><span>first round</span></div><div><b>' + pl.gsUploads + '</b><span>uploads to the server</span></div><div><b>' + (pl.islModel + pl.islUp) + '</b><span>messages on the links</span></div>';
  each('#m7meth button', function (b) { b.className = b.getAttribute('data-m') === S7.method ? 'p' : ''; });
  each('#m7srv button', function (b) { b.className = b.getAttribute('data-s') === S7.server ? 'p' : ''; });
  show('dv-round-state', { method: S7.method, server: S7.server, windowsPerDay: S7.wpd, orbitsPerWindow: S7.orb, hopMinutes: S7.h * 60, contactPattern: S7.cs,
    roundEnds: pl.end, uploadsToServer: pl.gsUploads, linkMessages: pl.islModel + pl.islUp, sinks: pl.sinks.map(function (s, p) { return 'plane ' + (p + 1) + ': S' + (p * S7.S + s + 1); }),
    satellites: pl.recv.map(function (r, k) { return { satellite: 'S' + (k + 1), plane: Math.floor(k / S7.S) + 1, receives: r, ready: pl.ready[k], reachesServer: pl.deliver[k] }; }) });
}

/* ----- Section 4: train through the links ----- */
function m7Compute() { M7RES = {}; M7M.forEach(function (m) { M7RES[m] = runISL(m7Opt({ method: m })); }); }
function m7Curves() {
  var ser = M7M.map(function (m) { return { name: M7MN[m], col: M7MC[m], step: true, xend: S7.H, w: m === 'agg' ? 2 : 3.4, dash: m === 'agg' ? 1 : 0, pts: M7RES[m].loss }; });
  lineChart('cv7', ser, { x0: 0, x1: S7.H, y0: .3, y1: 1.4, yt: [.4, .6, .8, 1, 1.2, 1.4], yfmt: function (y) { return y.toFixed(1); }, xt: [0, 12, 24, 36, 48, 60, 72], xlab: 'hours (contact pattern ' + S7.cs + ')', ref: { y: .4, label: 'loss 0.40' } });
  legend('cv7l', ser);
  var rs = M7M.map(function (m) { var c = 0; return { name: M7MN[m], col: M7MC[m], step: true, xend: S7.H, w: m === 'agg' ? 2 : 3.4, dash: m === 'agg' ? 1 : 0, pts: M7RES[m].loss.map(function (p) { return [p[0], c++]; }) }; });
  var mx = Math.max.apply(null, M7M.map(function (m) { return M7RES[m].rounds; })), top = Math.max(5, Math.ceil(mx / 5) * 5);
  lineChart('rc7', rs, { x0: 0, x1: S7.H, y0: 0, y1: top, yt: [0, 1, 2, 3, 4, 5].map(function (i) { return i * top / 5; }), xt: [0, 12, 24, 36, 48, 60, 72], xlab: 'hours' });
}
function m7Table() {
  $('tb7').innerHTML = tableHTML(['How updates travel', 'Rounds in ' + S7.H + ' h', 'Typical round', 'Loss ≤ 0.40 after', 'Final loss', 'Accuracy', 'Uploads per round', 'Link messages per round'], M7M.map(function (m) {
    var r = M7RES[m];
    return [dot(M7MC[m]) + M7MN[m], String(r.rounds), m7Hours(median(r.lens)), m7Hours(hoursToLoss(r, .4)), r.loss[r.loss.length - 1][1].toFixed(3), pc(r.pts[r.pts.length - 1][1]),
            r.rounds ? String(Math.round(r.gsUploads / r.rounds)) : '–', r.rounds ? String(Math.round(r.islMessages / r.rounds)) : '–'];
  }));
}
function m7Sentence() {
  var d = M7RES.direct, a = M7RES.agg, td = hoursToLoss(d, .4), ta = hoursToLoss(a, .4);
  var s = 'Without links the satellites finished ' + d.rounds + ' rounds in ' + S7.H + ' hours; with links, ' + a.rounds + '. ';
  s += 'The loss fell to 0.40 after ' + m7Hours(td) + ' without links and ' + m7Hours(ta) + ' with them. ';
  s += 'Relaying each update and summing on the way take the same time here; the difference is traffic: ' + Math.round(M7RES.relay.gsUploads / Math.max(1, M7RES.relay.rounds)) + ' uploads per round against ' + Math.round(a.gsUploads / Math.max(1, a.rounds)) + '.';
  if (S7.server === 'gs') s += ' With one ground station, a plane that is out of view cannot be reached at all, however good its links are.';
  else s += ' With the server on a higher satellite, every plane can always reach it through one of its satellites, so rounds take minutes.';
  $('v7').textContent = s;
}
function m7Dev4() {
  var out = { settings: { server: S7.server, windowsPerDay: S7.wpd, orbitsPerWindow: S7.orb, hopMinutes: S7.h * 60, tied: S7.tied, hours: S7.H, contactPattern: S7.cs } };
  M7M.forEach(function (m) { var r = M7RES[m]; out[m] = { rounds: r.rounds, roundHours: r.lens, lossToFour: hoursToLoss(r, .4), loss: r.loss, accuracy: r.pts[r.pts.length - 1][1], uploadsToServer: r.gsUploads, linkMessages: r.islMessages }; });
  show('dv-run-state', out);
}
function m7Full() { m7Timeline(); m7Compute(); m7Curves(); m7Table(); m7Sentence(); m7Dev4(); }
function m7Controls() {
  function sl(id, key, fmt, scale) {
    var el = $(id), out = el.nextElementSibling, sc = scale || 1;
    el.value = S7[key] * sc; out.textContent = fmt(S7[key] * sc);
    el.oninput = function () { out.textContent = fmt(+el.value); };
    el.onchange = function () { S7[key] = +el.value / sc; m7Full(); };
  }
  sl('w7', 'wpd', function (x) { return x + ' a day'; });
  sl('o7', 'orb', function (x) { return x; });
  sl('h7', 'h', function (x) { return x + ' min'; }, 60);
  each('#m7meth button', function (b) { b.onclick = function () { S7.method = b.getAttribute('data-m'); m7Timeline(); }; });
  each('#m7srv button', function (b) { b.onclick = function () { S7.server = b.getAttribute('data-s'); m7Full(); }; });
  $('ncp7').onclick = function () { S7.cs++; m7Full(); };
  $('tied7').onchange = function () { S7.tied = this.checked; m7Compute(); m7Curves(); m7Table(); m7Sentence(); m7Dev4(); };
  var ls = $('ls7'); ls.value = LOADS.S; ls.nextElementSibling.textContent = LOADS.S;
  ls.oninput = function () { LOADS.S = +ls.value; ls.nextElementSibling.textContent = LOADS.S; m7Loads(); };
}

/* ----- Beginner: remember and understand ----- */
function m7Beginner() {
  var DEFS = ['A radio or laser link between two satellites', 'The satellites of one orbital plane, linked into a ring', 'The satellite that collects the plane’s updates and uploads them',
              'An update forwarded on its own, hop by hop, to the satellite in contact', 'A message that already holds the sum of several satellites’ updates', 'Some satellite of a plane can reach the server most of the time'];
  var h = 'Reread sections 1 and 2.';
  quizSel('bmatch', [
    { q: '<b>Inter-satellite link</b> (ISL)', opts: DEFS, a: 0, why: 'Here the links join neighbors in the same orbit.', hint: h },
    { q: '<b>Cluster</b>', opts: DEFS, a: 1, why: 'Matthiesen et al. treat each linked plane as one client cluster.', hint: h },
    { q: '<b>Sink</b> satellite', opts: DEFS, a: 2, why: 'It is chosen from the predicted passes.', hint: h },
    { q: '<b>Unicast relaying</b>', opts: DEFS, a: 3, why: 'Traffic grows with the square of the plane size.', hint: h },
    { q: '<b>Partial aggregate</b>', opts: DEFS, a: 4, why: 'Each satellite sends one message, so traffic grows in step with the plane size.', hint: h },
    { q: '<b>Near-persistent</b> connectivity', opts: DEFS, a: 5, why: 'For example a server on a satellite in a higher orbit.', hint: h }
  ], function () { mark(1, 'match'); });
  var pos = ['First', 'Second', 'Third', 'Fourth', 'Fifth'], ho = 'Use the five steps of the figure in section 1.';
  quizSel('border', [
    { q: 'Every satellite trains on its own images', opts: pos, a: 2, why: 'In parallel, out of contact.', hint: ho },
    { q: 'The sink uploads one partial aggregate', opts: pos, a: 4, why: 'At its pass over the station.', hint: ho },
    { q: 'The satellite in view receives the global model', opts: pos, a: 0, why: 'Only one satellite of the plane needs a pass.', hint: ho },
    { q: 'Partial sums flow along the ring to the sink', opts: pos, a: 3, why: 'Each satellite adds its update and passes one message on.', hint: ho },
    { q: 'The model spreads from neighbor to neighbor', opts: pos, a: 1, why: 'At most half the ring in hops.', hint: ho }
  ], function () { mark(1, 'order'); });
  var R = ['No links', 'Links, each update on its own', 'Links with partial sums'], hr = 'Compare sections 1 and 2.';
  quizSel('bclass', [
    { q: 'Each satellite needs its own pass to receive the model and its own pass to send the update.', opts: R, a: 0, why: 'That was the rule of Module 4.', hint: hr },
    { q: 'The ground station receives one message per plane per round.', opts: R, a: 2, why: 'The sink uploads one sum.', hint: hr },
    { q: 'Link traffic grows with the square of the number of satellites in the plane.', opts: R, a: 1, why: 'Far satellites’ updates cross many links.', hint: hr },
    { q: 'If one partial sum is lost, the updates of every satellite behind it are lost with it.', opts: R, a: 2, why: 'They travel together.', hint: hr },
    { q: 'No messages go between satellites at all.', opts: R, a: 0, why: 'Every update goes straight down.', hint: hr }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
var M7BASE = { server: 'gs', wpd: 2, orb: 2, S: 6, hop: 1, tau: 10, tied: true, hours: 72 };
function m7Setting(x) { var o = { server: 'gs', NP: 4, S: 6, L: 5 / 60, wpd: 2, orb: 2, tau: 10 / 60, h: 1 / 60, tied: true, H: 72 }, k; for (k in x) o[k] = x[k]; return o; }
function m7Exp(names, list, pickCorrect, verdict, why) {
  var res = list.map(function (x) { return overPatterns(m7Setting(x), 5, 1); }), cols = ['--c0', '--acc', '--c1'];
  return {
    series: res.map(function (r, i) { return { name: names[i], col: cols[i], step: true, xend: 72, w: 2.2, dash: i === 2 ? 1 : 0, pts: r.runs[0].loss }; }),
    chart: { x0: 0, x1: 72, y0: .3, y1: 1.4, yt: [.4, .6, .8, 1, 1.2, 1.4], yfmt: function (y) { return y.toFixed(1); }, xt: [0, 12, 24, 36, 48, 60, 72], xlab: 'hours (contact pattern 1), test loss', ref: { y: .4, label: 'loss 0.40' } },
    head: ['Setting', 'Loss ≤ 0.40 after', 'Rounds in 72 h', 'Typical round', 'Uploads per round', 'Link messages per round'],
    rows: res.map(function (r, i) { return [dot(cols[i]) + names[i], m7Hours(r.hoursLossMedian), String(r.rounds), m7Hours(r.roundHours), String(Math.round(r.gsPerRound)), String(Math.round(r.islPerRound))]; }),
    correct: pickCorrect(res), verdict: verdict(res), why: why,
    live: res.map(function (r, i) { return { setting: names[i], hoursToLoss040: r.hoursLoss, median: r.hoursLossMedian, rounds: r.rounds, roundHours: r.roundHours, uploadsPerRound: r.gsPerRound, linkMessagesPerRound: r.islPerRound }; })
  };
}
var M7EXP = {
  server: { q: 'Links with partial sums. Where must the server be for the loss to reach 0.40 within 2 hours?', opts: ['One ground station is enough', 'A ground station that sees each plane 4 times a day', 'A server on a satellite in a higher orbit', 'None of them'],
    run: function () {
      var names = ['1 station, windows twice a day', 'windows 4 times a day', 'server on a higher satellite'];
      return m7Exp(names, [{ method: 'agg' }, { method: 'agg', wpd: 4 }, { method: 'agg', server: 'sat' }],
        function (res) { var w = []; res.forEach(function (r, i) { if (r.hoursLossMedian !== null && r.hoursLossMedian <= 2) w.push(i); }); return w.length ? w : [3]; },
        function (res) { return 'Loss 0.40 after: ' + names.map(function (n, i) { return n + ' ' + m7Hours(res[i].hoursLossMedian); }).join(', ') + ' (medians of 5 contact patterns).'; },
        'Links let a plane act as one cluster, but they cannot create contact when the whole plane is out of the server’s view. With one ground station each plane comes into view only in its windows, so every round still waits for the planes whose window is hours away. More windows help, but the big change is a server that some satellite of every plane can almost always see: then a round takes minutes. Razmi et al. found the same: with links, a ground server converged up to about 50% faster, and a server in low Earth orbit almost immediately.');
    } },
  unicast: { q: 'Twelve satellites per plane. How do relaying each update on its own and summing on the way compare?', opts: ['Same speed; partial sums send far fewer messages', 'Partial sums are much faster', 'Relaying each update sends fewer messages'],
    run: function () {
      var names = ['no links', 'each update on its own', 'partial sums'];
      return m7Exp(names, [{ method: 'direct', S: 12 }, { method: 'relay', S: 12 }, { method: 'agg', S: 12 }],
        function (res) { var same = Math.abs(res[1].hoursLossMedian - res[2].hoursLossMedian) < .5; return [same && res[2].islPerRound < res[1].islPerRound ? 0 : res[2].hoursLossMedian < res[1].hoursLossMedian - .5 ? 1 : 2]; },
        function (res) { return 'Link messages per round: ' + Math.round(res[1].islPerRound) + ' relaying each update, ' + Math.round(res[2].islPerRound) + ' with partial sums; uploads per round: ' + Math.round(res[1].gsPerRound) + ' against ' + Math.round(res[2].gsPerRound) + '.'; },
        'Both use the same passes, so they finish rounds at the same times here. The difference is traffic. Relayed one by one, an update from the far side of a 12-satellite ring crosses up to 6 links, and every update reaches the ground in its own message: 48 uploads a round for 4 planes. Summed on the way, each satellite sends one message, and each plane uploads one: 4 uploads a round. That is the quadratic-versus-linear growth Matthiesen et al. describe, and the reason the ground station receives 5 partial aggregates instead of 40 updates in their example.');
    } },
  hop: { q: 'Links with partial sums. Each hop takes 1, 5 or 15 minutes. When does the hop time start to slow training down?', opts: ['Already at 5 minutes', 'Only at 15 minutes', 'Never: hops are always fast enough'],
    run: function () {
      var names = ['1 min per hop', '5 min per hop', '15 min per hop'];
      return m7Exp(names, [1, 5, 15].map(function (m) { return { method: 'agg', h: m / 60 }; }),
        function (res) { var a = res[0].hoursLossMedian, b = res[1].hoursLossMedian, c = res[2].hoursLossMedian; return [b > a + 2 ? 0 : c > a + 2 ? 1 : 2]; },
        function (res) { return 'Loss 0.40 after: ' + names.map(function (n, i) { return n + ' ' + m7Hours(res[i].hoursLossMedian); }).join(', ') + '.'; },
        'A plane’s window lasts only about two orbits, and the model often arrives part-way through it. Then the model has to spread around the ring (up to 3 hops with 6 satellites), every satellite has to train for 10 minutes, and the partial sums have to come back to a satellite that is still in view. At 1 minute per hop that takes about 16 minutes; at 5 minutes, 40; at 15 minutes, 100. The longer it takes, the more often what is left of the window is too short, and the plane waits about 12 hours for its next one. Link speed matters as soon as the trip around the ring is a sizable part of a window.');
    } }
};
function m7Intermediate() {
  numPair({ id: 'q1', ans: 16, tol: 0.01, right: 'With the sink at S1, the other satellites are 1, 2, 3, 4, 3, 2 and 1 hops away: 1 + 2 + 3 + 4 + 3 + 2 + 1 = 16 messages. With partial sums each of the 7 others sends one: 7.',
            hint: 'Add up every satellite’s hop distance to the sink on the ring, going the short way round.' },
          { id: 'q2', ans: 0.922, tol: 0.002, right: '0.98⁴ = 0.922: about 92% of updates from 4 hops away arrive. With partial sums the same chance applies, but a lost message loses every update it carries together.',
            hint: 'Each of the 4 hops must succeed, with probability 0.98 each: multiply.' }, 2, 'calc');
  initPredict({ exps: M7EXP });
  quizSel('bill', [
    { q: 'With one ground station, links cut the time to loss 0.40 by about 40%, not by a factor of 6. Why?',
      opts: ['Rounds still wait for planes whose next window is hours away; links cannot reach a plane out of view', 'The links are too slow', 'The model learns less with links'],
      a: 0, why: 'Links remove the wait for each satellite’s own second pass, not the wait for the plane’s window.', hint: 'Compare the timeline in section 3 with no links and with links.' },
    { q: 'Why does every way of sending updates end at the same accuracy and loss for the same number of rounds?',
      opts: ['All three take the same n_k / n average of the same updates; only the time and the messages differ', 'The links add noise', 'Partial sums lose information'],
      a: 0, why: 'A sum of partial sums is the same sum.', hint: 'See the box “Same average, different delivery” in section 5.' },
    { q: 'Relaying each update and summing on the way end rounds at the same times here. When could summing be slower?',
      opts: ['When the updates would reach the ground fastest through different satellites, since a sum has to wait for all of them at one sink', 'Never', 'When there are fewer satellites'],
      a: 0, why: 'One sink means everyone waits for the slowest path to it.', hint: 'Compare how plan_round in the PyTorch code picks satellites for the two methods.' },
    { q: 'With the server on a higher satellite, links cut rounds from about 1.5 hours to about 15 minutes. What removes the time?',
      opts: ['A satellite of every plane is always in view, so no one waits for its own pass', 'The training gets faster', 'Fewer satellites take part'],
      a: 0, why: 'With near-persistent cluster connectivity, a round is spreading, training and gathering.', hint: 'Switch the server in section 3.' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: design studio ----- */
function m7Read() {
  return { server: $('stSrv').value, wpd: +$('stW').value, orb: +$('stO').value, S: +$('stS').value, hop: +$('stH').value, tau: +$('stT').value, tied: $('stTied').checked, hours: +$('stY').value };
}
function m7RunDesign(d, method, sinkRule) {
  return overPatterns({ method: method, server: d.server, NP: 4, S: d.S, L: 5 / 60, wpd: d.wpd, orb: d.orb, tau: d.tau / 60, h: d.hop / 60, tied: d.tied, H: d.hours, sinkRule: sinkRule }, 5, 1);
}
function m7Diff(d, rule) {
  var x = [], B = M7BASE;
  x.push({ direct: 'no links', relay: 'links, each update on its own', agg: 'links with partial sums', custom: 'partial sums, your own sink rule' }[rule]);
  if (d.server !== B.server) x.push('server on a higher satellite');
  if (d.server === 'gs' && d.wpd !== B.wpd) x.push(d.wpd + ' windows a day');
  if (d.server === 'gs' && d.orb !== B.orb) x.push(d.orb + ' orbits per window');
  if (d.S !== B.S) x.push(d.S + ' per plane');
  if (d.hop !== B.hop) x.push(d.hop + ' min per hop');
  if (d.tau !== B.tau) x.push('training ' + d.tau + ' min');
  if (!d.tied) x.push('data not tied to the plane');
  if (d.hours !== B.hours) x.push(d.hours + ' hours');
  return x.join('; ');
}
function m7Notes(r, b) {
  var d = r.design, n = [];
  n.push('Speed: ' + (r.hoursLossMedian === null ? 'the loss reached 0.40 in only ' + r.reachedLoss + ' of 5 contact patterns' : 'the loss reached 0.40 after a median of ' + m7Hours(r.hoursLossMedian)) + ' (baseline: ' + m7Hours(b.hoursLossMedian) + ').');
  n.push(r.roundHours === null ? 'Rounds: no round finished in ' + d.hours + ' hours.' : 'Rounds: a median of ' + r.rounds + ' rounds in ' + d.hours + ' hours, typically ' + m7Hours(r.roundHours) + ' each.');
  n.push('Traffic: ' + Math.round(r.gsPerRound) + ' uploads to the server and ' + Math.round(r.islPerRound) + ' messages on the links per round.');
  if (d.server === 'gs') n.push('Server: one ground station sees each plane ' + d.wpd + ' times a day for ' + d.orb + ' orbit' + (d.orb > 1 ? 's' : '') + '; rounds wait for the plane whose window comes last.');
  else n.push('Server: on a higher satellite, every plane always has a satellite in view, so rounds are limited by spreading, training and gathering.');
  if (r.rule === 'custom') n.push('Sink: your own rule chose each plane’s sink.');
  return n;
}
function m7StudioChart(runs) {
  var H = Math.max.apply(null, runs.map(function (r) { return r.design.hours; })), step = H <= 24 ? 4 : H <= 72 ? 12 : 24, xt = [];
  for (var t = 0; t <= H; t += step) xt.push(t);
  var ser = runs.map(function (r) { return { name: r.name, col: r.col, step: true, xend: r.design.hours, w: r.base ? 2 : 2.4, dash: r.base ? 1 : 0, pts: r.runs[0].loss }; });
  lineChart('stc', ser, { x0: 0, x1: H, y0: .3, y1: 1.4, yt: [.4, .6, .8, 1, 1.2, 1.4], yfmt: function (y) { return y.toFixed(1); }, xt: xt, xlab: 'hours (contact pattern 1), test loss', ref: { y: .4, label: 'loss 0.40' } });
  legend('stl', ser);
}
var M7EX = {
  soonest: '// plane: { plane, S, h, tau, ready, readyAt(i), next(i, t), window(i, t) }\n//   readyAt(i): when the plane\'s whole sum can reach satellite i over the links\n//   next(i, t): when satellite i can next talk to the server at or after time t\n//   window(i, t): { start, end } of that pass\n// return the number of the sink satellite, 0 to S - 1\nvar best = 0, bt = Infinity;                   // the built-in rule: the soonest upload\nfor (var i = 0; i < plane.S; i++) {\n  var t = plane.next(i, plane.readyAt(i));\n  if (t < bt) { bt = t; best = i; }\n}\nreturn best;',
  longest: '// In the spirit of Razmi et al.: the satellite whose pass, once the sum can reach it,\n// has the most time left, so the upload has the best chance to finish.\nvar best = 0, bl = -1;\nfor (var i = 0; i < plane.S; i++) {\n  var t = plane.readyAt(i), w = plane.window(i, t);\n  var left = w.end - Math.max(w.start, t);\n  if (left > bl) { bl = left; best = i; }\n}\nreturn best;',
  fixed: '// Always the same sink, satellite 0, whatever the passes say.\nreturn 0;'
};
function m7Studio() {
  [['stW', 'stWo', function (x) { return x + ' a day'; }], ['stO', 'stOo', function (x) { return x; }], ['stS', 'stSo', function (x) { return x; }], ['stH', 'stHo', function (x) { return x + ' min'; }],
   ['stT', 'stTo', function (x) { return x + ' min'; }], ['stY', 'stYo', function (x) { return x + ' h'; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  initStudio({
    read: m7Read, baseline: M7BASE, baseName: 'Baseline (no links)', baseRule: 'direct',
    run: function (d, rule) { return rule.key === 'custom' ? m7RunDesign(d, 'agg', rule.fn) : m7RunDesign(d, rule.key); },
    rules: { direct: { fn: 'direct', src: 'Built-in: plan_round with method "direct" (see the PyTorch file at the top of the page).' }, relay: { fn: 'relay', src: 'Built-in: plan_round with method "relay" (see the PyTorch file at the top of the page).' },
             agg: { fn: 'agg', src: soonestSink.toString() } },
    codeArgs: ['plane'], examples: M7EX, diff: m7Diff,
    columns: [{ h: 'Loss ≤ 0.40 after', f: function (r) { return m7Hours(r.hoursLossMedian); } }, { h: 'Rounds', f: function (r) { return String(r.rounds); } },
              { h: 'Typical round', f: function (r) { return r.roundHours === null ? 'no round finished' : m7Hours(r.roundHours); } }, { h: 'Uploads per round', f: function (r) { return String(Math.round(r.gsPerRound)); } },
              { h: 'Link messages per round', f: function (r) { return String(Math.round(r.islPerRound)); } }],
    goals: {
      ground: { met: function (r) { return r.design.server === 'gs' && r.design.wpd <= 2 && r.design.tied && r.hoursLossMedian !== null && r.gsPerRound <= 4; },
                cost: function (r) { return r.hoursLossMedian; }, costText: function (r) { return m7Hours(r.hoursLossMedian) + ' to loss 0.40'; } },
      light: { met: function (r) { return r.design.tied && r.hoursLossMedian !== null && r.hoursLossMedian <= 48; },
               cost: function (r) { return r.gsPerRound * 1000 + r.islPerRound; }, costText: function (r) { return Math.round(r.gsPerRound) + ' uploads and ' + Math.round(r.islPerRound) + ' link messages per round'; } },
      fast: { met: function (r) { return r.design.tied && r.hoursLossMedian !== null && r.hoursLossMedian <= 6; },
              cost: function (r) { return r.design.S * 0 + r.hoursLossMedian; }, costText: function (r) { return m7Hours(r.hoursLossMedian) + ' to loss 0.40'; } }
    },
    notes: m7Notes, chart: m7StudioChart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, hoursToLoss040: r.hoursLoss, median: r.hoursLossMedian, rounds: r.rounds, roundHours: r.roundHours, uploadsPerRound: r.gsPerRound, linkMessagesPerRound: r.islPerRound, finalLoss: r.finalLossMedian }; }
  });
}

function initM7() {
  initLevels({
    navs: {
      1: [['#s1', '1 Satellites that talk to each other'], ['#s2', '2 Relay or sum on the way'], ['#s2b', 'What links cannot do'], ['#bact', 'Recall and explain']],
      2: [['#s3', '3 One round on the timeline'], ['#s4', '4 Train through the links'], ['#s5', '5 What the results show'], ['#lab', 'Guided experiments']],
      3: [['#s6', '6 What else helps'], ['#s7', '7 Limits'], ['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own sink rule']]
    },
    tail: [['#keypoints', 'Key points'], ['#quiz', 'Quiz'], ['#sources', 'Sources']],
    need: { 1: ['match', 'order', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m7RingInit(); m7Controls(); m7Loads(); m7Full();
  m7Beginner(); m7Intermediate(); m7Studio();
  initDev({ loads: [linkLoads], round: [makePasses, firstTime, ringDist, soonestSink, planRound], run: [runISL, testLoss, hoursToLoss], lab: [overPatterns, median, m7Exp], st: [m7RunDesign, overPatterns, planRound] });
  if (window.matchMedia && matchMedia('(prefers-color-scheme:dark)').addEventListener)
    matchMedia('(prefers-color-scheme:dark)').addEventListener('change', function () { m7Ring(); m7Loads(); m7Timeline(); m7Curves(); predDraw(); stuDraw(); });
}

(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
initM7();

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

var MN={direct:'No links',relay:'Links, each update on its own',agg:'Links with partial sums'};
LC('lc-m7tl',['dv-round-state'],function(){var s=J('dv-round-state');if(!s)return null;var rch={},rcv={},p,last=null;
 s.satellites.forEach(function(x){rch[x.plane]=Math.max(rch[x.plane]||0,x.reachesServer);rcv[x.plane]=Math.min(rcv[x.plane]==null?1e9:rcv[x.plane],x.receives)});
 for(p in rch)if(last===null||rch[p]>rch[last])last=p;
 var t=MN[s.method]+', '+(s.server==='gs'?'one ground station':'a satellite server')+': the first round ends at hour '+s.roundEnds.toFixed(2)+', with '+s.uploadsToServer+' uploads to the server and '+s.linkMessages+' messages on the links. ';
 if(s.server==='gs'){
  if(s.method==='direct')t+='Without links every satellite needs two passes of its own, one to receive the model and one to hand in its update, so the round waits for the last satellite of plane '+last+', whose window opens at hour '+rcv[last].toFixed(1)+'.';
  else{t+='With links, each plane’s updates travel along the ring to whichever satellite is in view, so a plane needs only one window. The round still waits for plane '+last+', whose window opens at hour '+rcv[last].toFixed(1)+'.';
   if(rch[last]-rcv[last]>0.75)t+=' Here the trip along the links is so slow ('+s.hopMinutes+' min per hop) that the plane misses the pass it could have used and waits for a later one.';}
 }else{
  t+='A satellite server always sees one satellite of each plane, so no plane waits for a window. '+(s.method==='direct'?'Without links, though, each satellite still has to wait for its own turn in view, twice.':'With links the round takes minutes: the model and the sums travel along the ring while one satellite of each plane is always in view.');}
 return t;});

})();
</script>
</body>
</html>
'''
