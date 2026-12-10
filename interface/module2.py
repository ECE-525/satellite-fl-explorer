"""Module 2: Why not download all the satellite data

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 2: Why not download all the satellite data'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 2: The case against downloading all the satellite data</title>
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
.bar{height:22px;border-radius:6px;background:var(--line);overflow:hidden;margin-top:6px}
.bar i{display:block;height:100%;width:0}
a{color:var(--acc)}
.nav a{color:var(--ink)}
.ctl button.p{color:#fff}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@media(max-width:760px){.trio{grid-template-columns:minmax(0,1fr)}}
.fig{min-width:0;border:1px solid var(--line);border-radius:10px;padding:10px;background:var(--surf)}
.fig .cap{margin-top:6px}
h3.sub{font-size:15px;margin:16px 0 6px}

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
<p style="margin:0 0 6px"><span class="tag">Module 2 of 8 · Visual explanation with labs</span></p>
<h1>The case against downloading all the satellite data</h1>
<p class="lede">Federated learning only makes sense if the obvious alternative, sending every image to the ground and training there, does not work. This module tests that claim one obstacle at a time: too much data, too little contact, a poor link, and a satellite that is not a data center. The Intermediate level has a lab for each obstacle, with numbers you can move.</p>

<div id="lvtop"></div>
<div class="lv" role="group" aria-label="Learning level">
<button type="button" data-go="1" aria-selected="true"><b>Beginner</b><span>Remember &amp; Understand</span><i id="lvd1"></i></button>
<button type="button" data-go="2" aria-selected="false"><b>Intermediate</b><span>Apply &amp; Analyze</span><i id="lvd2"></i></button>
<button type="button" data-go="3" aria-selected="false"><b>Advanced</b><span>Evaluate &amp; Create</span><i id="lvd3"></i></button>
<button type="button" data-go="0" aria-selected="false"><b>All</b><span>Show every level</span></button>
</div>
<div class="devbar"><label><input type="checkbox" id="dev"> Developer view</label><span class="cap" style="margin:0">Shows the code that runs each visualization, a PyTorch version that gives the same results, and the live values.</span></div>
<section class="box sec obj" data-lv="1">
<h2>Beginner goals</h2>
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 to 8, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> ground station, contact window, uplink, downlink and bent pipe, and <b>recall</b> the key numbers of a satellite link.</li>
<li><span class="bl">Understand</span><b>Explain</b> why downloading every image does not work, and <b>classify</b> facts by the obstacle they belong to.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the six labs, one per obstacle. Each guided experiment asks for a prediction first, then shows what happened.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> daily downlink capacity and the time to receive a model, and <b>predict</b> what bits, blocks and passes change before you <b>use</b> the labs to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> each lab’s formula into its factors, and <b>work out</b> which factor limits the result.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Read what federated learning does not fix, then plan a whole federated mission for one satellite. The studio judges every plan against the same baseline and against downloading everything.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> a mission (model, precision, link, contacts, onboard compute and rounds), and <b>modify</b> in code how a round uses the passes.</li>
<li><span class="bl">Evaluate</span><b>Judge</b> your missions on time, fit and traffic, <b>compare</b> them with downloading everything, and <b>defend</b> one with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="gloss" data-lv="1">
<h2>Words used on this page</h2>
<div class="loop l3">
<div><b>Ground station (GS)</b>An antenna on Earth that talks to satellites. In FL terms it hosts the server (the “parameter server”, PS).</div>
<div><b>Pass / contact window</b>The stretch of time during which a satellite is in view of a GS and can send or receive. Outside it, nothing can be exchanged.</div>
<div><b>Uplink and downlink</b>Uplink is ground to satellite. Downlink is satellite to ground. In FL wording “upload” means client to server, which for a satellite uses the downlink. This page uses the satellite terms.</div>
</div>
</section>

<section class="box sec" id="s1" data-lv="1">
<h2>1 Too much data: what an Earth-observation satellite collects</h2>
<p class="cap" style="margin:0 0 8px">Earth-observation satellites image continuously. Constellations such as Planet now collect over 350 million km² of imagery per day, which is tens to hundreds of terabytes per day for the whole constellation. About 45% of LEO satellites in orbit are on Earth-observation missions, and most systems still use a “bent-pipe” design: the satellite relays raw data to the ground. Short contact windows and limited bandwidth can cause weeks- or even months-long delays in downloading daily terabytes of satellite data.</p>
<div class="stats">
<div><b>350 M km²</b><span>imaged per day, Planet</span></div>
<div><b>10s–100s TB</b><span>per day, whole constellation</span></div>
<div><b>~45%</b><span>of LEO satellites are Earth observation</span></div>
<div><b>weeks–months</b><span>to download daily terabytes</span></div>
</div>
<h3 class="sub">Three ways to use what the satellite sees</h3>
<div class="trio">
<div class="fig"><svg id="a1" viewBox="0 0 240 150" role="img" aria-label="Bent pipe: all raw images are sent to the ground station"></svg><p class="cap"><b>Download everything (“bent pipe”).</b> Every image goes down first and training happens on the ground. This architecture hits a downlink bottleneck.</p></div>
<div class="fig"><svg id="a2" viewBox="0 0 240 150" role="img" aria-label="Onboard inference: the satellite sends results or compressed images"></svg><p class="cap"><b>Process on board, send less (inference).</b> The satellite runs a model and sends answers or compressed images. Nothing here improves a shared model.</p></div>
<div class="fig"><svg id="a3" viewBox="0 0 240 150" role="img" aria-label="Federated learning: the model goes up to the satellite and the update comes down"></svg><p class="cap"><b>Federated learning.</b> The global model goes up to the satellite, it trains on its own images, and only the update comes back down.</p></div>
</div>
<p class="cap" style="margin-top:6px">Arrow thickness shows roughly how much travels.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 Too little contact: a satellite is mostly out of reach</h2>
<p class="cap" style="margin:0 0 8px">A LEO satellite moves at about 7.6 km/s, so it is only in view of any one ground station briefly. Each satellite averages 12 contact opportunities a day, each under 6 minutes, so data transfer is unavailable for over 96% of the orbital period. A second view: contact lasts about 4 minutes of a 95-minute orbit. A typical ground-station contact is a few minutes.</p>
<div class="stats">
<div><b>~7.6 km/s</b><span>speed of a LEO satellite</span></div>
<div><b>~12</b><span>contacts a day with one station</span></div>
<div><b>under 6 min</b><span>each contact</span></div>
<div><b>over 96%</b><span>of the orbit out of contact</span></div>
</div>

</section>

<section class="box sec" id="s3" data-lv="1">
<h2>3 A poor link: slow, lopsided, and lossy in bursts</h2>
<p class="cap" style="margin:0 0 8px">Even during a pass the link is not a clean pipe. These are measured figures for real satellite links.</p>
<svg id="asym" style="max-width:560px;margin:0 auto" viewBox="0 0 360 172" role="img" aria-label="Downlink is thick and has low loss; uplink is thin and has higher loss"></svg>
<p class="cap" style="margin:4px 0 10px">Arrow thickness is drawn in proportion to the rates (111.01 : 12.43). The jagged marks on the uplink stand for the bursts in the table below.</p>
<div class="scroll"><table class="wrap">
<tr><th>Property</th><th>Value</th><th>Note</th></tr>
<tr><td>Downlink vs uplink rate</td><td>111.01 vs 12.43 Mbps (8.93×)</td><td>Starlink ground-station measurements. Another measurement study uses 15 Mbps for the uplink.</td></tr>
<tr><td>Packet loss, uplink vs downlink</td><td>1.24% vs 0.24% (5.2×)</td><td>Average in non-congested conditions. Uplink here means ground to satellite, the direction that carries the global model.</td></tr>
<tr><td>Bursts</td><td>Loss jumps to 3–15% every 3–5 s; one episode can lose over 100 packets in a row</td><td>From measurement studies.</td></tr>
<tr><td>Heavy tail</td><td>About 12% of samples above 5% loss, 6% above 10%, rare peaks of 50%. A ground station reconnects about 4 times a minute.</td><td>From measurement studies.</td></tr>
</table></div>
<p class="cap" style="margin-top:10px"><b>Lopsided the other way from phones.</b> In phone FL the slow side is the client’s upload, often 1 MB/s or less (McMahan et al., 2017), so early work on shrinking messages compressed what clients send back (Konečný et al., 2016). Here the slow, lossy direction is the uplink, which carries the global model <em>to</em> the satellite, so shrinking what the server sends matters at least as much. Lossy compression of the server’s model, plus Federated Dropout, where each client trains a smaller part of the model, combined with compression of what clients send back, has cut server-to-client traffic by up to 14 times and upload traffic by up to 28 times without degrading the final model (Caldas et al., 2018).</p>
</section>

<section class="box sec" id="s4" data-lv="1">
<h2>4 Send the model, not the data</h2>
<p class="cap" style="margin:0 0 8px">Federated learning sends model weights instead of images. That helps only if the weights are small compared with the data, and if they fit through the link during a contact. Lab 4, in the Intermediate level, checks both.</p>
<p class="cap">The labs use three models: MobileNetV3 Large (22 MB), EfficientNetB3 (48 MB) and ResNet50 (98 MB). Each is tiny next to the terabytes a constellation collects every day, but each still has to cross the slow uplink during short contacts, so small is not automatically fast enough.</p>

</section>

<section class="box sec" id="s5" data-lv="1">
<h2>5 A constellation is not one satellite</h2>
<p class="cap" style="margin:0 0 8px">Satellite FL differs from phones in two ways. A constellation is owned and run by one operator and contacts follow orbital mechanics, so client availability is predictable instead of random. And there are orders of magnitude fewer clients, so each carries more of the data; it is prudent to include as many satellites as possible in each round rather than sampling a few. Constellations fall into three connectivity classes:</p>
<div class="trio" style="margin-bottom:8px">
<div class="fig"><svg id="k1" viewBox="0 0 240 150" role="img" aria-label="Sporadic direct: satellites on separate orbits, one connected to the ground station at a time"></svg><p class="cap"><b>Sporadic direct.</b> Each satellite is alone on its orbit. Only the one currently passing over the station can talk to it.</p></div>
<div class="fig"><svg id="k2" viewBox="0 0 240 150" role="img" aria-label="Near-persistent: satellites in one orbit linked to each other, one linked to the ground station"></svg><p class="cap"><b>Near-persistent.</b> Satellites in one orbit are linked to their neighbours, so whichever member is over the station can carry the whole cluster’s updates.</p></div>
<div class="fig"><svg id="k3" viewBox="0 0 240 150" role="img" aria-label="Multi-hop: two clusters linked together, the route to the ground station passes through both"></svg><p class="cap"><b>Multi-hop.</b> Clusters are linked to each other too, so an update can hop from a cluster that never sees the station to one that does.</p></div>
</div>
<p class="cap" style="margin:0 0 8px">Solid lines are working links, dashed are unavailable at this moment.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="loop l3">
<div><b>Sporadic direct</b>Long offline gaps between short contacts with the server. Typical when satellites have no inter-satellite links or a single ground station runs the learning.</div>
<div><b>Near-persistent direct</b>Satellites in a cluster share data over links between neighbours in the same orbit, so some member is usually in contact.</div>
<div><b>Multi-hop</b>Clusters also reach each other over inter-cluster links, so updates can be relayed through several satellites and clusters.</div>
</div>
<p class="cap" style="margin-top:10px">An example: with FedAvg, a single ground station and one satellite per orbit, the first global iteration takes over nine hours, because of one slow satellite (C4 in the example). Each client gets the model on its first contact, trains, returns the update on its second, and the server waits for everyone. Asynchronous methods avoid the wait by updating whenever an update arrives, at the price of staleness (Module 5).</p>
</section>

<section class="box sec" id="s6" data-lv="1">
<h2>6 A satellite is not a data center</h2>
<p class="cap" style="margin:0 0 8px">FL training is often about 10 times more compute-intensive than inference, which makes it impractical for resource-constrained satellites. One example is Planet’s onboard NVIDIA Jetson, which has about one-tenth the GPU cores of an RTX 3090. Satellites also have a limited energy supply that depends on sunlight and eclipse. Orbital data-center projects are a different design from the Earth-observation satellites studied here, so this module does not cover them.</p>
</section>

<section class="box sec" id="s7" data-lv="1">
<h2>7 Who owns the data</h2>
<p class="cap" style="margin:0 0 8px">The centralized approach has two bottlenecks. The first is the constrained link (sections 1 to 3). The second is that satellites often keep their data locally because of commercial competition and data-ownership concerns. FL fits this: each owner trains on its own images and shares only model updates. Infringed data ownership is also one of the costs of collecting everything in one place. Two cautions:</p>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>A single constellation is usually owned by one operator, so within one constellation the ownership argument is weaker and the bandwidth argument carries more of the weight. Ownership matters most when several operators want one shared model.</li>
<li>Keeping data local is not the same as keeping it private. Module 1 section 7 covers what updates can still leak and how differential privacy limits it.</li>
</ul>
</section>

<section class="box sec" id="s8" data-lv="1">
<h2>8 The main points side by side</h2>
<p class="cap" style="margin:0 0 8px">Three obstacles (data volume, contact, link), the comparison that favours sending the model, and the compute limit. Each row says what it means for training a shared model.</p>
<div class="scroll"><table class="wrap">
<tr><th>Topic</th><th>What it means for training</th></tr>
<tr><td><b>Too much data</b></td><td>Only 5% of a day’s data can be sent, so the backlog grows every day (section 1).</td></tr>
<tr><td><b>Too little contact</b></td><td>A satellite can exchange anything only in a few short windows (section 2).</td></tr>
<tr><td><b>A poor link</b></td><td>Sending the model to the satellite uses the slow, lossy direction (section 3).</td></tr>
<tr><td><b>Model versus data</b></td><td>FL moves far fewer bytes than downloading, but a 22 MB model needs 11.7 s at 15 Mbps, longer than a 10 s window (section 4).</td></tr>
<tr><td><b>Weak onboard compute</b></td><td>Local training takes about 10 times as long as on the ground (section 6).</td></tr>
</table></div>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
</section>


<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 to 8. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its meaning</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Recall the key numbers</h3><div id="bnums"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which obstacle does each fact belong to?</h3><div id="bclass"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3><label for="bown" style="font-size:14px">A classmate asks: “Why not just download every image and train on the ground?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> An Earth-observation satellite collects far more data than it can send. It is in contact with a ground station only about 12 times a day for a few minutes each, so it can downlink roughly 50 GB a day against about a terabyte collected, and the backlog grows every day. Federated learning sends the model instead, tens of megabytes, which fits the link far better. It does not remove every obstacle: the model still has to cross the slow uplink in short windows, and the satellite has to train with limited compute.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said the satellite collects more than it can send, so a backlog builds up.</label>
<label><input type="checkbox"> I said why: few, short contacts and a limited link.</label>
<label><input type="checkbox"> I said what federated learning sends instead (the model) and named one obstacle that remains.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<section class="box sec" id="lab1" data-lv="2">
<h2>Lab 1 · Volume: time to send one day of imagery</h2>
<p class="cap" style="margin-top:12px">The contact assumptions are fixed and shown below. You choose how much the satellite collects and how long it keeps running.</p>
<div class="two">
<div>
<div class="sl v"><label for="d1">Data per day D</label><input id="d1" type="range" min="0.05" max="5" step="0.05" value="1"><output id="d1o"></output></div>
<div class="sl v"><label for="n1">Days running N</label><input id="n1" type="range" min="1" max="90" value="30"><output id="n1o"></output></div>
<table class="wrap" style="margin-top:12px">
<tr><th>Fixed assumption</th><th>Value</th></tr>
<tr><td>Passes per day P₀</td><td>12</td></tr>
<tr><td>Minutes per pass T₀</td><td>5</td></tr>
<tr><td>Downlink rate R₀</td><td>111.01 Mbps</td></tr>
</table>
</div>
<div>
<div class="stats">
<div><b id="c1">–</b><span>can be downlinked per day</span></div>
<div><b id="s1s">–</b><span>of one day’s data fits</span></div>
</div>
<div class="bar"><i id="b1" style="background:var(--c1)"></i></div>
<div class="stats" style="margin-top:12px">
<div><b id="t1">–</b><span>to send one day of data</span></div>
<div><b id="bk1">–</b><span>unsent after N days</span></div>
</div>
<div class="lc" id="lcbox-m2l1">
<p><span class="lk">Try</span>Drag <b>Data per day D</b> down to 0.05 TB and up to 5 TB, then lengthen <b>Days running N</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v1"></span></p>
<p><span class="lk">Takeaway</span>A satellite collects far more than its passes can send. About 50 GB a day fits through 12 five-minute passes, so anything above that piles up, and the backlog grows for as long as the satellite keeps collecting. That is the first argument for training where the data is.</p>
</div>

</div>
</div>
<div class="f">capacity per day  C = P₀ × T₀ × 60 s × R₀ ÷ 8 ÷ 1000   (GB)
days to send one day  = D × 1000 ÷ C
unsent after N days   = N × (D × 1000 − C) ÷ 1000   (TB, if D × 1000 &gt; C)</div>
<p class="key"><b>Symbols.</b> D: terabytes collected per satellite per day (your choice). N: days the satellite keeps collecting without the backlog being cleared. P₀, T₀, R₀: passes per day, minutes per pass, and downlink rate in megabits per second. The ÷ 8 turns bits into bytes.</p>
<p class="cap"><b>Reading the numbers.</b> Capacity (about 50 GB per day) is 12 × 5 × 60 = 3,600 s of contact, times 111.01 Mbps, divided by 8. The 5 minutes per pass sits between the reported “under 6” and “about 4”. The data volume D is your choice. Real systems report “daily terabytes” without saying for how many satellites; the default of 1 TB is the smallest value that matches delays of weeks or months: at 1 TB the lab gives 20 days. The downlink rate was measured on a communications network, and an Earth-observation downlink can differ.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Daily downlink capacity and the backlog it leaves.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def downlink_gb(passes, minutes, mbps):
    """Gigabytes one satellite can downlink per day."""
    return passes * minutes * 60 * mbps / 8 / 1000

def volume_backlog(D, N, passes=12, minutes=5, mbps=111.01):
    """D terabytes collected per day for N days, against what the contacts can carry."""
    cap = downlink_gb(passes, minutes, mbps)
    gen = D * 1000
    return {"cap_gb": cap, "share": min(1, cap / gen), "days": gen / cap, "backlog_tb": max(0, N * (gen - cap) / 1000)}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab1-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab1-state"></pre></details><details><summary>Complete PyTorch file for this module: save it as module2_pytorch.py and run it</summary><pre>"""Module 2 (why not download all the satellite data) in PyTorch: the same calculations and the same
random draws as the labs on the Module 2 page.

Run it with:  python module2_pytorch.py
Needs only PyTorch (pip install torch). Module 2 trains no model: its labs are arithmetic about data
volume, contact time, links and compute. PyTorch tensors (float64) hold the arrays here, such as the
2,000 packets of Lab 3 or the contact times of Lab 5, so the code reads like the other modules.
Counts and displayed numbers come out identical to the page; a few results that go through cos or
acos can differ in the last digit (about 1e-16), because the browser and Python round those functions
differently in the last bit.
"""
import math
import torch

torch.set_default_dtype(torch.float64)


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

def js_round(x):
    return math.floor(x + 0.5)                             # JavaScript's Math.round


# --- Lab 1: too much data ---
def downlink_gb(passes, minutes, mbps):
    """Gigabytes one satellite can downlink per day."""
    return passes * minutes * 60 * mbps / 8 / 1000

def volume_backlog(D, N, passes=12, minutes=5, mbps=111.01):
    """D terabytes collected per day for N days, against what the contacts can carry."""
    cap = downlink_gb(passes, minutes, mbps)
    gen = D * 1000
    return {"cap_gb": cap, "share": min(1, cap / gen), "days": gen / cap, "backlog_tb": max(0, N * (gen - cap) / 1000)}


# --- Lab 2: too little contact ---
def pass_geometry(h, e):
    """How long a pass can last (h in km, e in degrees): spherical Earth and Kepler's third law."""
    Re = 6371
    a = torch.tensor(Re + h, dtype=torch.float64)
    er = torch.tensor(e * math.pi / 180)
    lam = torch.acos(Re * torch.cos(er) / a) - er          # half-angle of the arc in view (radians)
    T = 2 * math.pi * torch.sqrt(a * a * a / 398600)       # orbital period (seconds)
    lam, T = lam.item(), T.item()
    return {"lam": lam, "period": T, "pass": 2 * lam / (2 * math.pi) * T, "in_view": lam / math.pi}

def contact_day(P, T):
    """Share of the day in contact, and the average wait between evenly spaced passes (minutes)."""
    return {"in_contact": min(1, P * T / 1440), "wait_min": 1440 / P - T}


# --- Lab 3: a poor link ---
def packet_loss(p, L, mode, seed, N=2000):
    """N packets in a row with average loss p. Mode "r" drops each packet independently;
    mode "b" drops bursts of about L packets, with the same expected total."""
    r = rng(seed * 7919 + (13 if mode == "b" else 0))
    lost = torch.zeros(N, dtype=torch.uint8)
    if mode == "r":
        for i in range(N):
            if r() &lt; p:
                lost[i] = 1
    else:
        nb = p * N / L
        whole = math.floor(nb)
        k = whole + (1 if r() &lt; nb - whole else 0)         # how many bursts
        for _ in range(k):
            s = math.floor(r() * N)                        # where it starts
            length = max(1, js_round(-math.log(1 - r()) * L))   # how long it lasts
            lost[s:min(N, s + length)] = 1
    starts = (lost == 1) &amp; torch.cat([torch.tensor([True]), lost[:-1] == 0])   # first packet of each loss event
    longest, run = 0, 0
    for v in lost.tolist():
        run = run + 1 if v else 0
        longest = max(longest, run)
    return {"lost": lost, "lost_share": int(lost.sum()) / N, "events": int(starts.sum()), "longest": longest}


# --- Lab 4: send the model, not the data ---
MODELS = {"MobileNetV3 Large": 22, "EfficientNetB3": 48, "ResNet50": 98}   # megabytes at 32 bits

def model_link(size_mb32, bits, U, R, W, K, D):
    """Model size at `bits` bits per weight, the time to receive it (uplink U) and send it back (downlink R),
    the windows of W seconds needed, the traffic over K rounds, and how that compares with D terabytes of raw data."""
    s = size_mb32 * bits / 32
    rx, tx, tot = s * 8 / U, s * 8 / R, K * 2 * s
    return {"size": s, "receive": rx, "send": tx, "windows": math.ceil(rx / W), "traffic": tot,
            "share_of_raw": tot / (D * 1e6), "break_even": D * 1e6 / (2 * s)}

def window_lengths(seed):
    """16 contact-window lengths, random between 2 and 10 seconds."""
    r = rng(seed * 77)
    return torch.tensor([2 + 8 * r() for _ in range(16)])

def overlap_schedule(M, Dt=14.7, Tt=22.1):
    """Download Dt seconds and train Tt seconds, cut into M equal blocks. Block i is trained
    once it has arrived and block i - 1 is done."""
    d, t, fin, starts = Dt / M, Tt / M, 0.0, []
    for i in range(M):
        st = max((i + 1) * d, fin)
        starts.append(st)
        fin = st + t
    return {"block": d, "train": t, "starts": starts, "overlapped": fin, "sequential": Dt + Tt}


# --- Lab 5: a constellation is not one satellite ---
def contact_schedule(K, gmax, seed):
    """Eight satellites with revisit gaps between 1.5 h and gmax and random offsets; the first K take part.
    Synchronous FedAvg has every update once each satellite's second contact has passed."""
    r = rng(seed * 104729)
    gs, os_ = [], []
    for _ in range(8):
        gk = 1.5 + (gmax - 1.5) * r()
        ok = r() * gk
        gs.append(gk)
        os_.append(ok)
    g, o = torch.tensor(gs[:K]), torch.tensor(os_[:K])
    Ts = (o + g).max().item()
    asy = int(torch.floor((Ts - o) / g).sum())             # updates an asynchronous server would have applied
    return {"gaps": gs, "offsets": os_, "sync_first": Ts, "async_updates": asy}


# --- Lab 6: a satellite is not a data center ---
def onboard_time(tg, E, rho):
    """E epochs at tg seconds each on a ground GPU, and on a satellite with rho of its compute."""
    ground = E * tg
    sat = ground / rho
    return {"ground": ground, "satellite": sat, "inference": sat / 10}


# --- Intermediate: the three guided experiments ---
def experiment(key):
    if key == "bits":                                      # EfficientNetB3 over a 15 Mbps uplink, 10 s windows
        return [model_link(48, b, 15, 111, 10, 50, 1) for b in (32, 16, 8)]
    if key == "blocks":                                    # the overlapped schedule with 1, 4 and 16 blocks
        return [overlap_schedule(M) for M in (1, 4, 16)]
    if key == "passes":                                    # Lab 1 at 1 TB a day with 12, 60 and 300 passes
        return [volume_backlog(1, 30, P) for P in (12, 60, 300)]


# --- Advanced: a whole federated mission for one satellite ---
def standard_round(x):
    """Receive the model, train on board, send the update back. Passes come every gap; receiving and
    sending each need enough pass time, and the update leaves at the first pass after training."""
    rx_passes = math.ceil(x["rx_seconds"] / x["pass_seconds"])
    train_passes = max(1, math.ceil(x["train_seconds"] / x["gap_seconds"]))
    tx_passes = math.ceil(x["tx_seconds"] / x["pass_seconds"])
    return rx_passes + train_passes + tx_passes - 1

def mission_plan(d, rule=standard_round):
    """d: model_mb32, bits, U, R, W, P, pass_min, tg, E, rho, K, D. rule(x) returns the passes one round takes."""
    s = d["model_mb32"] * d["bits"] / 32
    x = {"size": s, "rx_seconds": s * 8 / d["U"], "tx_seconds": s * 8 / d["R"], "window_seconds": d["W"],
         "pass_seconds": d["pass_min"] * 60, "gap_seconds": 86400 / d["P"], "train_seconds": d["E"] * d["tg"] / d["rho"],
         "passes_per_day": d["P"]}
    x["rx_windows"] = math.ceil(x["rx_seconds"] / d["W"])
    x["tx_windows"] = math.ceil(x["tx_seconds"] / d["W"])
    passes = rule(x)
    round_hours = passes * 24 / d["P"]
    days = d["K"] * round_hours / 24
    cap = downlink_gb(d["P"], d["pass_min"], d["R"])
    traffic = d["K"] * 2 * s
    return {"x": x, "passes": passes, "round_hours": round_hours, "days": days,
            "fits_window": x["rx_seconds"] &lt;= d["W"], "ready_by_next_pass": x["train_seconds"] &lt;= x["gap_seconds"],
            "traffic_mb": traffic, "share_of_raw": traffic / (d["D"] * 1e6 * days),
            "bent_days_per_day": d["D"] * 1000 / cap, "backlog_tb": max(0, days * (d["D"] * 1000 - cap) / 1000)}


if __name__ == "__main__":
    v = volume_backlog(1, 30)
    print("Lab 1: capacity %.1f GB a day, one day of 1 TB takes %.0f days, backlog after 30 days %.2f TB" % (v["cap_gb"], v["days"], v["backlog_tb"]))
    g = pass_geometry(500, 20)
    print("Lab 2: period %.1f min, longest pass %.1f min" % (g["period"] / 60, g["pass"] / 60))
    for mode in ("r", "b"):
        L3 = packet_loss(0.0124, 40, mode, 7)
        print("Lab 3 (%s): lost %.2f%%, %d events, longest run %d" % ({"r": "scattered", "b": "bursty"}[mode], L3["lost_share"] * 100, L3["events"], L3["longest"]))
    m = model_link(22, 32, 15, 111, 10, 50, 1)
    print("Lab 4: 22 MB model takes %.1f s to receive; %d windows of 10 s; break-even %.0f rounds" % (m["receive"], m["windows"], m["break_even"]))
    print("Lab 4 overlap: %.1f s against %.1f s" % (overlap_schedule(4)["overlapped"], overlap_schedule(4)["sequential"]))
    c = contact_schedule(5, 9, 3)
    print("Lab 5: first synchronous aggregate at %.1f h, %d asynchronous updates by then" % (c["sync_first"], c["async_updates"]))
    print("Lab 6:", onboard_time(20, 5, 0.1))
    base = dict(model_mb32=22, bits=32, U=15, R=111, W=10, P=12, pass_min=5, tg=20, E=5, rho=0.1, K=50, D=1)
    r = mission_plan(base)
    print("Studio baseline: %d passes a round, %.1f h a round, %.1f days for 50 rounds" % (r["passes"], r["round_hours"], r["days"]))
</pre></details></div>
</section>

<section class="box sec" id="lab2" data-lv="2">
<h2>Lab 2 · Contact: why a pass is short, and how much of the day is in contact</h2>
<h3 class="sub">Why a pass is short: the geometry</h3>
<svg id="orb" style="max-width:720px;margin:0 auto" viewBox="0 0 360 172" role="img" aria-label="A satellite orbiting Earth with a ground station; the part of the orbit in view is highlighted"></svg>
<div class="two" style="margin-top:8px">
<div>
<div class="sl v"><label for="oh">Orbit altitude h</label><input id="oh" type="range" min="300" max="2000" step="50" value="500"><output id="oho"></output></div>
<div class="sl v"><label for="oe">Minimum elevation e</label><input id="oe" type="range" min="5" max="40" value="20"><output id="oeo"></output></div>
</div>
<div>
<div class="stats" style="margin-top:0"><div><b id="op">–</b><span>orbital period</span></div><div><b id="ot">–</b><span>longest possible pass</span></div><div><b id="of">–</b><span>of one orbit in view</span></div></div>
<div class="lc" id="lcbox-m2geo">
<p><span class="lk">Try</span>Raise <b>Orbit altitude h</b> to 2,000 km, then bring it back to 500 km and raise <b>Minimum elevation e</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="ov"></span></p>
<p><span class="lk">Takeaway</span>A low orbit is fast: at 500 km a satellite crosses the station’s sky in under 5 minutes. Going higher lengthens each pass but also the orbit, and antennas that need a higher elevation shorten every pass.</p>
</div>

</div>
</div>
<div class="f">visible half-angle   λ = arccos( R · cos e ÷ (R + h) ) − e
orbital period       T = 2π · √( (R + h)³ ÷ μ )
longest pass         = 2λ ÷ 360° × T      (satellite passes directly over the station)</div>
<p class="key"><b>Symbols.</b> R: Earth’s radius, 6,371 km. h: orbit altitude above the ground. e: the lowest angle above the horizon at which the station can still use the link (antennas and terrain block lower angles). λ: how many degrees of orbit, either side of straight overhead, the satellite is in view. μ: Earth’s gravitational parameter, 398,600 km³/s². Earth and orbit are drawn at true relative size, with the satellite’s sweep slowed down for viewing.</p>
<p class="cap"><b>Reading the numbers.</b> These are standard spherical-Earth geometry and Kepler’s third law. The defaults are a 20° minimum elevation and a 500 km altitude. At 500 km the period comes out at about 94.5 minutes, close to a 95-minute orbit. The result is a best case: a satellite that passes off to one side of the station is in view for less time, which is consistent with passes of 4 to under 6 minutes. Atmosphere, terrain and antenna limits are ignored.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">How long a pass can last, from the orbit’s geometry.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def pass_geometry(h, e):
    """How long a pass can last (h in km, e in degrees): spherical Earth and Kepler's third law."""
    Re = 6371
    a = torch.tensor(Re + h, dtype=torch.float64)
    er = torch.tensor(e * math.pi / 180)
    lam = torch.acos(Re * torch.cos(er) / a) - er          # half-angle of the arc in view (radians)
    T = 2 * math.pi * torch.sqrt(a * a * a / 398600)       # orbital period (seconds)
    lam, T = lam.item(), T.item()
    return {"lam": lam, "period": T, "pass": 2 * lam / (2 * math.pi) * T, "in_view": lam / math.pi}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-geo-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-geo-state"></pre></details></div>
<h3 class="sub">How much of the day is in contact</h3>
<div class="two">
<div>
<svg id="tl" viewBox="0 0 720 88" role="img" aria-label="24-hour timeline with ground-contact windows"></svg>
<p class="cap">Blue bars are contact windows, drawn evenly spaced. Real passes are not evenly spaced: in one worked example, a single satellite’s long gap delayed a whole round by over nine hours. Faint ticks mark one 95-minute orbit each.</p>
</div>
<div>
<div class="sl v"><label for="p2">Passes per day P</label><input id="p2" type="range" min="2" max="40" value="12"><output id="p2o"></output></div>
<div class="sl v"><label for="t2">Minutes per pass T</label><input id="t2" type="range" min="1" max="10" value="5"><output id="t2o"></output></div>
<div class="stats" style="margin-top:12px">
<div><b id="in2">–</b><span>of the day in contact</span></div>
<div><b id="out2">–</b><span>out of contact</span></div>
<div><b id="gap2">–</b><span>average wait between passes</span></div>
</div>
<div class="lc" id="lcbox-m2con">
<p><span class="lk">Try</span>Drag <b>Passes per day P</b> and <b>Minutes per pass T</b> and watch how little of the day is blue.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v2"></span></p>
<p><span class="lk">Takeaway</span>With a dozen passes of a few minutes, a satellite is out of contact about 96% of the day and waits close to two hours between passes. Federated training has to fit into short, rare windows.</p>
</div>

</div>
</div>
<div class="f">in contact   = P × T ÷ 1440 min
average wait = 1440 ÷ P − T   (minutes, if passes were evenly spaced)
orbits / day = 1440 ÷ 95 ≈ 15.2</div>
<p class="key"><b>Symbols.</b> P: contact windows per day. T: minutes per window. 1440 is the number of minutes in a day. 95 minutes is the orbital period.</p>
<p class="cap"><b>Reading the numbers.</b> 12 passes of under 6 minutes leave over 96% of the day out of contact; 4 minutes in a 95-minute orbit gives the same picture, since 4 ÷ 95 is 4.2%. The sliders are yours. Note that 12 passes at the full 6 minutes would be 72 minutes, or 5% of the day, so “over 96% unavailable” implies passes averaging about 4.8 minutes or less.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Share of the day in contact, and the wait between passes.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def contact_day(P, T):
    """Share of the day in contact, and the average wait between evenly spaced passes (minutes)."""
    return {"in_contact": min(1, P * T / 1440), "wait_min": 1440 / P - T}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab2-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab2-state"></pre></details></div>
</section>

<section class="box sec" id="lab3" data-lv="2">
<h2>Lab 3 · The link: same average loss, different shape</h2>
<p class="cap" style="margin-top:12px">2,000 packets are sent in a row. Each square is a packet; red means lost. Compare scattered loss with bursts at the same average rate.</p>
<div class="two">
<div>
<svg id="pk" viewBox="0 0 700 140" role="img" aria-label="2000 packets, lost ones in red"></svg>
<div class="ctl"><button type="button" id="mr" class="p">Scattered</button><button type="button" id="mb">Bursty</button><button type="button" id="mn">Resample</button></div>
</div>
<div>
<div class="sl v"><label for="p3">Average loss p</label><input id="p3" type="range" min="0.1" max="10" step="0.01" value="1.24"><output id="p3o"></output></div>
<div class="sl v"><label for="l3">Burst length L</label><input id="l3" type="range" min="2" max="120" value="40"><output id="l3o"></output></div>
<div class="stats" style="margin-top:12px">
<div><b id="x3">–</b><span>lost in this sample</span></div>
<div><b id="e3">–</b><span>separate loss events</span></div>
<div><b id="r3">–</b><span>longest run lost</span></div>
</div>
<div class="lc" id="lcbox-m2l3">
<p><span class="lk">Try</span>Compare <b>Scattered</b> and <b>Bursty</b> at the same <b>Average loss p</b>, press <b>Resample</b>, then lengthen <b>Burst length L</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v3"></span></p>
<p><span class="lk">Takeaway</span>The same average loss can be harmless or crippling, depending on its shape. Scattered losses are fixed with a quick resend each; a burst wipes out a long run that has to wait for the link to recover. That is why one measured training round slowed by 89.6%, far more than the 1.3% that p ÷ (1 − p) predicts.</p>
</div>

</div>
</div>
<div class="f">extra time if each lost packet were re-sent once = p ÷ (1 − p)
at p = 1.24%  →  about 1.3%      a measured retransmission result: +89.6%</div>
<p class="key"><b>Symbols.</b> p: the average fraction of packets lost (default 1.24%, the measured uplink figure). L: the average burst length in packets, used only in “Bursty” mode (default 40; bursts of over 100 packets are reported). Scattered mode drops each packet independently. Bursty mode drops runs of about L packets, with the same expected total.</p>
<p class="cap"><b>Reading the numbers.</b> The formula p ÷ (1 − p) assumes independent losses, each fixed by one resend. The +89.6% is the measured slowdown of one training round (RSD46-WHU dataset) when parameters were sent with retransmission over real satellite loss traces. The gap between 1.3% and 89.6% is the point: average loss understates the damage, and the bursty, persistent, highly dynamic loss pattern is the main bottleneck. Ignoring lost packets is no fix either: with plain UDP at a uniform 10% loss, accuracy fell by up to 27.5% in the worst case. Across realistic satellite loss, conventional terrestrial transmission methods cost over 7% average accuracy and over 20% more convergence time. Earlier work found that DenseNet needed over 190% longer to converge in non-terrestrial settings than on the ground.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the 2,000 packets are lost, scattered or in bursts.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def rng(seed):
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

def packet_loss(p, L, mode, seed, N=2000):
    """N packets in a row with average loss p. Mode "r" drops each packet independently;
    mode "b" drops bursts of about L packets, with the same expected total."""
    r = rng(seed * 7919 + (13 if mode == "b" else 0))
    lost = torch.zeros(N, dtype=torch.uint8)
    if mode == "r":
        for i in range(N):
            if r() &lt; p:
                lost[i] = 1
    else:
        nb = p * N / L
        whole = math.floor(nb)
        k = whole + (1 if r() &lt; nb - whole else 0)         # how many bursts
        for _ in range(k):
            s = math.floor(r() * N)                        # where it starts
            length = max(1, js_round(-math.log(1 - r()) * L))   # how long it lasts
            lost[s:min(N, s + length)] = 1
    starts = (lost == 1) &amp; torch.cat([torch.tensor([True]), lost[:-1] == 0])   # first packet of each loss event
    longest, run = 0, 0
    for v in lost.tolist():
        run = run + 1 if v else 0
        longest = max(longest, run)
    return {"lost": lost, "lost_share": int(lost.sum()) / N, "events": int(starts.sum()), "longest": longest}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab3-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab3-state"></pre></details></div>
</section>

<section class="box sec" id="lab4" data-lv="2">
<h2>Lab 4 · Send the model: does it fit, and is it worth it?</h2>
<div id="mbtn" class="ctl" style="margin-top:0"></div>
<div class="two" style="margin-top:12px">
<div>
<div id="bbtn" class="ctl" style="margin:0 0 4px"></div>
<div class="sl v"><label for="u4">Uplink rate U</label><input id="u4" type="range" min="5" max="50" value="15"><output id="u4o"></output></div>
<div class="sl v"><label for="r4">Downlink rate R</label><input id="r4" type="range" min="10" max="300" value="111"><output id="r4o"></output></div>
<div class="sl v"><label for="w4">Usable window W</label><input id="w4" type="range" min="2" max="60" value="10"><output id="w4o"></output></div>
<div class="sl v"><label for="k4">Training rounds K</label><input id="k4" type="range" min="1" max="500" value="50"><output id="k4o"></output></div>
<div class="sl v"><label for="d4">Raw data D</label><input id="d4" type="range" min="0.05" max="5" step="0.05" value="1"><output id="d4o"></output></div>
</div>
<div>
<div class="stats">
<div><b id="sz4">–</b><span>model size s</span></div>
<div><b id="rx4">–</b><span>to receive it (uplink)</span></div>
<div><b id="tx4">–</b><span>to send it back (downlink)</span></div>
</div>

<div class="stats" style="margin-top:12px">
<div><b id="tot4">–</b><span>model traffic over K rounds</span></div>
<div><b id="sh4">–</b><span>of the raw data D</span></div>
<div><b id="be4">–</b><span>rounds until it equals D</span></div>
</div>
<div class="lc" id="lcbox-m2l4">
<p><span class="lk">Try</span>Pick each model and bit width. Raise <b>Uplink rate U</b> or <b>Usable window W</b> until the model fits in one window, then raise <b>Training rounds K</b> toward 500 and lower <b>Raw data D</b> to see when federated learning stops saving bytes.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lcw-m2l4"><span id="f4"></span> <span id="v4"></span></span></p>
<p><span class="lk">Takeaway</span>Sending the model is cheap in bytes but not always in time. A 22 MB model is a tiny share of a terabyte of raw data, yet at 15 Mbps it needs more than one 10-second window. Fewer bits per weight or a faster uplink make it fit, and every extra round eats into the byte saving.</p>
</div>

</div>
</div>
<h3 class="sub">How the quantities compare (log scale)</h3>
<p class="cap" style="margin:0 0 6px">Each bar is one of the quantities above, on a scale where every step to the right is ten times more. It follows the sliders: change the model, the rounds or the raw data and watch the bars move.</p>
<div class="scroll"><div style="min-width:560px"><svg id="lad" viewBox="0 0 640 170" role="img" aria-label="Log-scale bars comparing raw data, daily downlink capacity, model size and total model traffic"></svg></div></div>
<h3 class="sub">Whether the model fits in a contact window</h3>
<p class="cap" style="margin:0 0 6px">Each bar is one contact window, in seconds. The red line is how long it takes to receive the model at the uplink rate above (U). Green windows are long enough to deliver the whole model in one go; grey ones are not.</p>
<div class="scroll"><div style="min-width:560px"><svg id="wnd" viewBox="0 0 640 190" role="img" aria-label="Sixteen contact windows compared with the time needed to receive the model"></svg></div></div>
<p class="cap" id="wndt" style="margin-top:4px"></p>
<p class="cap"><b>About these two drawings.</b> The bars in the first are the same arithmetic as the numbers above. In the second, the 16 window lengths are random values between 2 and 10 seconds, matching windows of at most 10 s. Resample to see another set.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="ctl"><button type="button" id="wnr">New set of windows</button></div>
<div class="f">size            s = s₃₂ × b ÷ 32            (s₃₂ = the preset’s size at 32 bits)
receive time    t_rx = s × 8 ÷ U            windows needed = ⌈ t_rx ÷ W ⌉
send-back time  t_tx = s × 8 ÷ R
model traffic   = K × 2 × s                 (one copy down, one copy up, per round)
break-even      = D × 1,000,000 ÷ (2 × s)</div>
<p class="key"><b>Symbols.</b> s: model size in megabytes. b: bits stored per weight (32 is full precision; fewer is quantization, Module 1 section 8). U and R: uplink and downlink rate in Mbps. W: the length of one usable stretch of contact, in seconds. K: how many rounds this one satellite takes part in. D: terabytes of raw data it would otherwise send (same scale as Lab 1). The factor 8 converts megabytes to megabits.</p>
<p class="cap"><b>Reading the numbers.</b> The three model sizes are MobileNetV3 Large 22 MB, EfficientNetB3 48 MB and ResNet50 98 MB. They look like full 32-bit weights, so 32 is the default. The uplink default is 15 Mbps and the downlink default is 111 Mbps. For the 22 MB model the lab gives 11.7 s. The 10 s window is the stretch of a pass that is usable, since a whole pass is minutes long. K and D are your what-ifs, and the bit widths are arithmetic. The traffic comparison counts weights only, ignoring protocol overhead and retransmissions.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>

<div class="dv"><b>Developer view</b> <span class="cap">Model size, transfer times, traffic over K rounds, and the 16 random windows.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def model_link(size_mb32, bits, U, R, W, K, D):
    """Model size at `bits` bits per weight, the time to receive it (uplink U) and send it back (downlink R),
    the windows of W seconds needed, the traffic over K rounds, and how that compares with D terabytes of raw data."""
    s = size_mb32 * bits / 32
    rx, tx, tot = s * 8 / U, s * 8 / R, K * 2 * s
    return {"size": s, "receive": rx, "send": tx, "windows": math.ceil(rx / W), "traffic": tot,
            "share_of_raw": tot / (D * 1e6), "break_even": D * 1e6 / (2 * s)}

def window_lengths(seed):
    """16 contact-window lengths, random between 2 and 10 seconds."""
    r = rng(seed * 77)
    return torch.tensor([2 + 8 * r() for _ in range(16)])</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab4-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab4-state"></pre></details></div>
<h3 class="sub" style="margin-top:16px">Start training before the download ends</h3>
<p class="cap" style="margin:0 0 8px">A worked example: downloading the model takes 14.7 s (11.7 s of transmission plus 3 s waiting for the next window), training takes 22.1 s, and the whole round takes 37.9 s because training only starts after the last block arrives; the other stages make up the rest. The fix, overlapped block-wise scheduling (OBS), splits the model into blocks and trains on a block as soon as it arrives, so the GPU is not idle during the download. It has been reported to give up to a 20.5× speedup in end-to-end training against baselines.</p>
<div class="two">
<div>
<svg id="gt" viewBox="0 0 400 142" role="img" aria-label="Timeline of download and training, sequential versus overlapped"></svg>
</div>
<div>
<div class="sl v"><label for="m4">Blocks M</label><input id="m4" type="range" min="1" max="16" value="4"><output id="m4o"></output></div>
<div class="stats" style="margin-top:12px">
<div><b id="sq4">–</b><span>download then train</span></div>
<div><b id="ov4">–</b><span>overlapped</span></div>
</div>
</div>
</div>
<div class="lc" id="lcbox-m2obs">
<p><span class="lk">Try</span>Drag <b>Blocks M</b> from 1 to 16 and watch the overlapped bar shrink.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m2obs"></span></p>
<p><span class="lk">Takeaway</span>Overlapping hides the download behind training, but it cannot make training faster: however many blocks you use, the round cannot finish before the 22.1 s of training plus the first block’s download.</p>
</div>
<div class="f">download D_t = 14.7 s    training T_t = 22.1 s    blocks M
block i is trained when it has arrived and block i−1 is done
M = 1 gives download then train: 14.7 + 22.1 = 36.8 s</div>
<p class="key"><b>Symbols.</b> D_t and T_t: the example durations for downloading and training. M: how many equal blocks the model is cut into (real blocks can be adaptive; here they are equal, to keep the demo simple).</p>
<p class="cap"><b>Reading the numbers.</b> The overlapped finish time assumes equal blocks, no waiting between windows, and no upload. It shows why overlap helps, not how much it helps in a real system.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The overlapped schedule: each block is trained once it has arrived.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def overlap_schedule(M, Dt=14.7, Tt=22.1):
    """Download Dt seconds and train Tt seconds, cut into M equal blocks. Block i is trained
    once it has arrived and block i - 1 is done."""
    d, t, fin, starts = Dt / M, Tt / M, 0.0, []
    for i in range(M):
        st = max((i + 1) * d, fin)
        starts.append(st)
        fin = st + t
    return {"block": d, "train": t, "starts": starts, "overlapped": fin, "sequential": Dt + Tt}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-obs-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-obs-state"></pre></details></div>
</section>

<section class="box sec" id="lab5" data-lv="2">
<h2>Lab 5 · Constellations: the slowest satellite sets the pace</h2>
<p class="cap">Each row is a satellite; dots are its contacts over 24 hours with the one ground station. The red line is when synchronous FedAvg first has all the updates.</p>
<div class="two">
<div>
<svg id="cs" viewBox="0 0 720 230" role="img" aria-label="Contact times for several satellites over 24 hours"></svg>
<div class="ctl"><button type="button" id="cn">Resample</button></div>
</div>
<div>
<div class="sl v"><label for="k5">Satellites K</label><input id="k5" type="range" min="2" max="8" value="5"><output id="k5o"></output></div>
<div class="sl v"><label for="g5">Longest revisit gap g_max</label><input id="g5" type="range" min="2" max="12" value="9"><output id="g5o"></output></div>
<div class="stats" style="margin-top:12px">
<div><b id="ts5">–</b><span>first synchronous aggregate</span></div>
<div><b id="as5">–</b><span>asynchronous updates by then</span></div>
</div>
<p class="cap" id="v5" style="margin-top:10px"></p>
<div class="lc" id="lcbox-m2l5">
<p><span class="lk">Try</span>Press <b>Resample</b> a few times, then raise <b>Longest revisit gap g_max</b> and add satellites.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m2l5"></span></p>
<p><span class="lk">Takeaway</span>A synchronous round is only as fast as its slowest satellite. One satellite with a long gap holds every other update back, while an asynchronous server would already be using them. Modules 4 and 5 deal with this.</p>
</div>
</div>
</div>
<div class="f">satellite k:  revisit gap g_k (hours),  first contact o_k
contacts at   o_k, o_k + g_k, o_k + 2·g_k, ...
synchronous first aggregate  T_s = max over k of (o_k + g_k)
asynchronous updates by T_s  = sum over k of floor((T_s − o_k) ÷ g_k)</div>
<p class="key"><b>Symbols.</b> K: number of satellites. g_k: hours between satellite k’s contacts, drawn between 1.5 h and g_max. o_k: when its first contact happens, between 0 and g_k. T_s: when the server has every client’s first returned update. Local training is assumed to fit inside one gap.</p>
<p class="cap"><b>Reading the numbers.</b> The structure is that the first contact receives the model, the second returns the update, and the server waits for all. The gaps and offsets here are random values. Real contact times are computable from orbits, so a real scheduler would not use random numbers.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Eight satellites’ contacts and when synchronous FedAvg first has every update.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def contact_schedule(K, gmax, seed):
    """Eight satellites with revisit gaps between 1.5 h and gmax and random offsets; the first K take part.
    Synchronous FedAvg has every update once each satellite's second contact has passed."""
    r = rng(seed * 104729)
    gs, os_ = [], []
    for _ in range(8):
        gk = 1.5 + (gmax - 1.5) * r()
        ok = r() * gk
        gs.append(gk)
        os_.append(ok)
    g, o = torch.tensor(gs[:K]), torch.tensor(os_[:K])
    Ts = (o + g).max().item()
    asy = int(torch.floor((Ts - o) / g).sum())             # updates an asynchronous server would have applied
    return {"gaps": gs, "offsets": os_, "sync_first": Ts, "async_updates": asy}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab5-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab5-state"></pre></details></div>
</section>

<section class="box sec" id="lab6" data-lv="2">
<h2>Lab 6 · Onboard compute: how long local training takes</h2>
<div class="two">
<div>
<div class="sl v"><label for="tg6">Ground epoch time t_g</label><input id="tg6" type="range" min="5" max="120" value="20"><output id="tg6o"></output></div>
<div class="sl v"><label for="e6">Local epochs E</label><input id="e6" type="range" min="1" max="20" value="5"><output id="e6o"></output></div>
<div class="sl v"><label for="q6">Compute ratio ρ</label><input id="q6" type="range" min="0.05" max="1" step="0.05" value="0.1"><output id="q6o"></output></div>
</div>
<div>
<div class="stats">
<div><b id="gs6">–</b><span>ground GPU, E epochs</span></div>
<div><b id="ss6">–</b><span>satellite, E epochs</span></div>
<div><b id="inf6">–</b><span>satellite, inference only (÷10)</span></div>
</div>
<div class="lc" id="lcbox-m2l6">
<p><span class="lk">Try</span>Lower <b>Compute ratio ρ</b> to model a weaker satellite, then raise <b>Local epochs E</b>.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="v6"></span></p>
<p><span class="lk">Takeaway</span>Onboard computers are much weaker than ground GPUs, so local training that takes minutes on the ground can take hours in orbit. Whether the update is ready by the next pass decides whether that satellite can take part in the round (Modules 4 and 6).</p>
</div>

</div>
</div>
<div class="f">ground time    = E × t_g
satellite time = E × t_g ÷ ρ
inference time ≈ satellite time ÷ 10</div>
<p class="key"><b>Symbols.</b> t_g: seconds to train one pass over the local data on a ground GPU (your choice). E: local epochs (Module 1). ρ: the satellite’s compute as a fraction of the ground GPU, default 0.1.</p>
<p class="cap"><b>Reading the numbers.</b> ρ = 0.1 is one-tenth the GPU cores, and the ÷ 10 is “often 10×” for training versus inference. Treating GPU cores as speed is crude: memory, clocks and power limits also matter, so real ratios differ. t_g is your what-if. The results are arithmetic, not benchmarks.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Training time on the ground and on the satellite.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def onboard_time(tg, E, rho):
    """E epochs at tg seconds each on a ground GPU, and on a satellite with rho of its compute."""
    ground = E * tg
    sat = ground / rho
    return {"ground": ground, "satellite": sat, "inference": sat / 10}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab6-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab6-state"></pre></details></div>
</section>

<section class="box sec nw" id="lab" data-lv="2">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">Each experiment changes one thing in a lab and keeps everything else at the lab’s defaults.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate by hand</h3><div class="inl qn"><label for="q1">A satellite has 8 passes a day of 6 minutes each at 200 Mbps. How many gigabytes can it downlink per day?</label><input id="q1" type="number" step="any" inputmode="decimal"> GB <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">A 48 MB model is sent up at 15 Mbps. How many seconds does it take to receive?</label><input id="q2" type="number" step="any" inputmode="decimal"> s <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3><div class="inl"><label for="labp">Experiment</label><select id="labp"><option value="bits">Lab 4: EfficientNetB3 at 32, 16 or 8 bits</option><option value="blocks">Lab 4: overlap with 1, 4 or 16 blocks</option><option value="passes">Lab 1: 12, 60 or 300 passes a day</option></select></div>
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
<div class="dv"><b>Developer view</b> <span class="cap">The three experiments: each calls the lab functions above with three settings.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def experiment(key):
    if key == "bits":                                      # EfficientNetB3 over a 15 Mbps uplink, 10 s windows
        return [model_link(48, b, 15, 111, 10, 50, 1) for b in (32, 16, 8)]
    if key == "blocks":                                    # the overlapped schedule with 1, 4 and 16 blocks
        return [overlap_schedule(M) for M in (1, 4, 16)]
    if key == "passes":                                    # Lab 1 at 1 TB a day with 12, 60 and 300 passes
        return [volume_backlog(1, 30, P) for P in (12, 60, 300)]</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec" id="s9" data-lv="3">
<h2>9 What FL does not fix: where the next modules pick up</h2>
<p class="cap" style="margin:0 0 8px">Sending the model removes the data-volume problem, and the rest of this series is about what remains.</p>
<div class="loop l3">
<div><b>Module 3: IID vs non-IID</b>Each satellite sees different parts of the Earth, so local datasets differ. Module 1 section 1 showed what missing classes do.</div>
<div><b>Module 4: intermittent contact</b>Sections 2 and 5 here: clients can be reached only briefly and unevenly, so who joins a round is decided by the orbit.</div>
<div><b>Module 5: staleness and scheduling</b>Asynchronous updates arrive late, and pipelining is a scheduling answer to waiting.</div>
<div><b>Module 6: resource heterogeneity</b>Section 6: satellites differ in compute and energy, and slower ones hold up synchronous rounds.</div>
<div><b>Module 7: inter-satellite links</b>Section 5: near-persistent and multi-hop connectivity let satellites combine updates before reaching the ground.</div>
<div><b>Module 8: split FL</b>Training a whole model on board strains a satellite, so split FL keeps only the first layers there. Intermittent contact still hurts: in one study it made split-learning convergence roughly ten times slower than with constant contact (VGG-16; Lin et al., LEO-Split).</div>
</div>
</section>
<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Mission studio: plan a federated mission for one satellite</h2>
<p class="cap" style="margin:0 0 4px">Choose the model, its precision, the contacts, the link, the onboard compute and the number of rounds, then run it. Every plan is judged against the same baseline: MobileNetV3 at 32 bits, 12 passes a day of 5 minutes, a 10 s usable window, 15 and 111 Mbps, E = 5 at 20 s per epoch with ρ = 0.1, 50 rounds and 1 TB of raw data a day.</p>
<div class="two">
<div>
<div class="inl"><label for="stModel">Model</label><select id="stModel"><option value="22">MobileNetV3 Large, 22 MB</option><option value="48">EfficientNetB3, 48 MB</option><option value="98">ResNet50, 98 MB</option><option value="own">Your own size</option></select></div>
<div class="inl" id="stSizeRow" hidden><label for="stSize">Size at 32 bits (MB)</label><input id="stSize" type="number" min="1" max="2000" step="any" value="250"></div>
<div class="inl"><label for="stBits">Bits per weight</label><select id="stBits"><option value="32">32 (full precision)</option><option value="16">16</option><option value="8">8</option><option value="4">4</option></select></div>
<div class="sl w"><label for="stE">Local epochs E</label><input id="stE" type="range" min="1" max="20" value="5"><output id="stEo">5</output></div>
<div class="sl w"><label for="stTg">Ground epoch t_g</label><input id="stTg" type="range" min="5" max="120" value="20"><output id="stTgo">20 s</output></div>
<div class="sl w"><label for="stRho">Compute ratio ρ</label><input id="stRho" type="range" min="0.05" max="1" step="0.05" value="0.1"><output id="stRhoo">0.10</output></div>
<div class="sl w"><label for="stK">Rounds K</label><input id="stK" type="range" min="1" max="500" value="50"><output id="stKo">50</output></div>
<div class="sl w"><label for="stD">Raw data D a day</label><input id="stD" type="range" min="0.05" max="5" step="0.05" value="1"><output id="stDo">1.00 TB</output></div>
</div>
<div>
<div class="inl"><label for="stRule">How a round uses the passes</label><select id="stRule"><option value="standard">Standard: receive, train, send back</option><option value="custom">Your own code (below)</option></select></div>
<div class="sl w"><label for="stP">Passes per day</label><input id="stP" type="range" min="2" max="48" value="12"><output id="stPo">12</output></div>
<div class="sl w"><label for="stPm">Pass length</label><input id="stPm" type="range" min="1" max="10" value="5"><output id="stPmo">5 min</output></div>
<div class="sl w"><label for="stW">Usable window W</label><input id="stW" type="range" min="2" max="60" value="10"><output id="stWo">10 s</output></div>
<div class="sl w"><label for="stU">Uplink U (Mbps)</label><input id="stU" type="range" min="5" max="50" value="15"><output id="stUo">15</output></div>
<div class="sl w"><label for="stRr">Downlink R (Mbps)</label><input id="stRr" type="range" min="10" max="300" value="111"><output id="stRro">111</output></div>
<p class="cap" style="margin:4px 0 0">Passes are evenly spaced. One ground station gives about 12 a day (section 2); more stations add passes.</p>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: 8-bit, 16 passes"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="week">Finish 50 rounds within 7 days, with the model arriving in one usable window, at 8 bits or more, in the fewest days</option><option value="big">ResNet50 at 16 bits or more: finish 50 rounds within 14 days with the fewest passes a day</option><option value="bent">Download everything instead: the bent pipe keeps up (one day of data in a day or less), with the most data a day</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: the model’s <b>size</b> and <b>receive time</b>, whether it arrives in <b>one usable window</b>, the length of a <b>round</b> and of the whole <b>mission</b>, the federated <b>traffic</b> as a share of the raw data collected meanwhile, and how many days the <b>bent pipe</b> would need to send one day of raw data.</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Chart of the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: arithmetic with evenly spaced passes, no packet loss and no protocol overhead (section 3 shows why real links are worse).</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your plan come out that way, and which assumption of the studio (even passes, no loss, unmeasured precision) would most change it?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own rule for a round</h2>
<p class="cap" style="margin:0">This is the body of the function that turns the quantities of one round into the number of passes it takes. The standard rule receives the model, waits for training, then sends the update back. Edit it, choose “Your own code” above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="standard">Start from the standard round</button><button type="button" data-ex="overlap">Example: overlap the return and the next model</button><button type="button" data-ex="windows">Example: one pass per usable window</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (x) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio plans a mission, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code>.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def mission_plan(d, rule=standard_round):
    """d: model_mb32, bits, U, R, W, P, pass_min, tg, E, rho, K, D. rule(x) returns the passes one round takes."""
    s = d["model_mb32"] * d["bits"] / 32
    x = {"size": s, "rx_seconds": s * 8 / d["U"], "tx_seconds": s * 8 / d["R"], "window_seconds": d["W"],
         "pass_seconds": d["pass_min"] * 60, "gap_seconds": 86400 / d["P"], "train_seconds": d["E"] * d["tg"] / d["rho"],
         "passes_per_day": d["P"]}
    x["rx_windows"] = math.ceil(x["rx_seconds"] / d["W"])
    x["tx_windows"] = math.ceil(x["tx_seconds"] / d["W"])
    passes = rule(x)
    round_hours = passes * 24 / d["P"]
    days = d["K"] * round_hours / 24
    cap = downlink_gb(d["P"], d["pass_min"], d["R"])
    traffic = d["K"] * 2 * s
    return {"x": x, "passes": passes, "round_hours": round_hours, "days": days,
            "fits_window": x["rx_seconds"] &lt;= d["W"], "ready_by_next_pass": x["train_seconds"] &lt;= x["gap_seconds"],
            "traffic_mb": traffic, "share_of_raw": traffic / (d["D"] * 1e6 * days),
            "bent_days_per_day": d["D"] * 1000 / cap, "backlog_tb": max(0, days * (d["D"] * 1000 - cap) / 1000)}

def standard_round(x):
    """Receive the model, train on board, send the update back. Passes come every gap; receiving and
    sending each need enough pass time, and the update leaves at the first pass after training."""
    rx_passes = math.ceil(x["rx_seconds"] / x["pass_seconds"])
    train_passes = max(1, math.ceil(x["train_seconds"] / x["gap_seconds"]))
    tx_passes = math.ceil(x["tx_seconds"] / x["pass_seconds"])
    return rx_passes + train_passes + tx_passes - 1</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-st-code"></pre></details><details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details><details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Apply</span>A satellite has 12 passes a day, each under 6 minutes. About what share of the day can it exchange data?</div>
<button type="button" data-m="Not quite. 12 passes of at most 6 minutes is at most 72 minutes, which is 5% of 1,440 minutes, not a quarter.">About a quarter of the day</button>
<button type="button" data-m="Right. At most 72 of 1,440 minutes is 5%, and the unavailable share is over 96%, which fits passes averaging under about 4.8 minutes. 4 of 95 minutes gives the same picture.">Roughly 4 to 5%</button>
<button type="button" data-m="Not quite. That is the share it is out of contact. In contact it is only about 4 to 5%.">About 96%</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Apply</span>A 22 MB model is sent at 15 Mbps. Why is this a problem for a 10 s window?</div>
<button type="button" data-m="Right. 22 × 8 ÷ 15 is about 11.7 s, longer than the window, so the model cannot be delivered in one stretch and has to wait for a rare long connection or be split.">It takes about 11.7 s, longer than the window</button>
<button type="button" data-m="Not quite. 22 MB is the model’s size, and the problem is how long it takes to move at 15 Mbps.">22 MB is bigger than the satellite’s memory</button>
<button type="button" data-m="Not quite. Packet loss makes it worse, but the 11.7 s figure comes from size and rate alone, before any loss.">Packet loss makes every transfer fail</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Understand</span>Why does synchronous FedAvg with a single ground station start slowly?</div>
<button type="button" data-m="Not quite. The satellites do not need to share data; the issue is timing.">The satellites cannot share data with each other</button>
<button type="button" data-m="Right. The server waits for every selected client, so the satellite with the longest gap between contacts decides when the first aggregate exists. In the example that was over nine hours.">It waits for the slowest satellite’s contacts</button>
<button type="button" data-m="Not quite. Model size matters in other sections, but their example is about contact timing.">The model is too large to aggregate</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Remember</span>In federated learning, what travels between the ground and the satellites?</div>
<button type="button" data-m="Not quite. That is the download-everything design from section 1. In federated learning the images stay on the satellite.">The raw images, so the ground can train on them</button>
<button type="button" data-m="Not quite. Each satellite has to send its update back, or the server has nothing to average.">Only the global model; nothing comes back</button>
<button type="button" data-m="Right. Each satellite trains on its own images and only model updates travel, so the model improves without the images moving.">The model out to the satellites and the updates back</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Remember</span>The global model goes from the ground to the satellite. Using the measured Starlink figures in section 3, how does that direction compare with the other one?</div>
<button type="button" data-m="Not quite. The direction that carries the global model, ground to satellite (the uplink), is the slower one: 12.43 Mbps against 111.01 Mbps.">It is the faster direction, about 9 times faster</button>
<button type="button" data-m="Not quite. They are far apart. The measured downlink is 111.01 Mbps and the uplink 12.43 Mbps, a ratio of 8.93.">The two directions run at about the same rate</button>
<button type="button" data-m="Right. Ground to satellite runs at 12.43 Mbps against 111.01 Mbps the other way (8.93×), and loses 1.24% of packets against 0.24%. The model travels the weaker direction.">It is the slower direction, about 9 times slower, and it also loses more packets</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>In Lab 3, scattered loss and bursty loss have the same average loss rate. Why does the lesson say average loss is not enough?</div>
<button type="button" data-m="Not quite. In the lab the averages are the same. The difference is in how the losses are grouped.">Because bursty loss has a higher average than scattered loss</button>
<button type="button" data-m="Right. The simple formula gives about 1.3% extra time, but the measured slowdown of one training round with retransmission was 89.6%. The bursty, persistent loss pattern is the main bottleneck.">Because losses that come in bursts hurt much more than the average suggests</button>
<button type="button" data-m="Not quite. Resending helps only when losses are independent. Bursts, where over 100 packets in a row can be lost, break that assumption.">Because packet loss never matters if each packet is resent once</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Apply</span>A ground GPU needs 100 s per epoch. A satellite has a tenth of the compute (ρ = 0.1). About how long does it take to train E = 5 epochs?</div>
<button type="button" data-m="Not quite. 500 s is the ground time, E × t_g. The satellite is slower by the factor ρ.">500 s</button>
<button type="button" data-m="Not quite. That multiplies by ρ instead of dividing. A satellite with a tenth of the compute takes ten times longer, not a tenth of the time.">50 s</button>
<button type="button" data-m="Right. Satellite time = E × t_g ÷ ρ = 5 × 100 ÷ 0.1 = 5,000 s, about 83 minutes. This is arithmetic from the lesson’s assumption, not a benchmark.">5,000 s</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Evaluate</span>A mission must train ResNet50 (98 MB at 32 bits) on one satellite with one ground station. Which change is easiest to defend first?</div>
<button type="button" data-m="Not quite. At about 50 GB a day of downlink, one day of 1 TB takes about 20 days to send, so the backlog only grows (Lab 1).">Download all the raw images instead</button>
<button type="button" data-m="Right. The model shrinks to 24.5 MB and arrives in about 13 s at 15 Mbps instead of 52 s, and every round’s traffic falls by 4 times. The cost, possible accuracy lost to quantization, is not measured in this module, so it needs checking.">Send the model at 8 bits per weight</button>
<button type="button" data-m="Not quite. More rounds multiply the traffic (K × 2 × s) without making a single transfer fit.">Run more training rounds</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>


<p class="key" style="margin-top:16px">Next: Module 3, IID vs non-IID data (choose it from the module list at the top of the page)</p>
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
function show(id, obj) { var e = $(id); if (e) e.textContent = typeof obj === 'string' ? obj : JSON.stringify(r3all(obj), null, 2); }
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

/* ---------- Module 2 calculations: one function per lab, used by the page and by the design studio ---------- */
function rng(a) {
  /* Seeded random numbers (mulberry32), so every visitor sees the same draws. */
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}
function downlinkGB(passes, minutes, mbps) {
  /* Lab 1: gigabytes one satellite can downlink per day. */
  return passes * minutes * 60 * mbps / 8 / 1000;
}
function volumeBacklog(D, N, passes, minutes, mbps) {
  /* Lab 1: D terabytes collected per day for N days, against what the contacts can carry. */
  var cap = downlinkGB(passes, minutes, mbps), gen = D * 1000;
  return { capGB: cap, share: Math.min(1, cap / gen), days: gen / cap, backlogTB: Math.max(0, N * (gen - cap) / 1000) };
}
function passGeometry(h, e) {
  /* Lab 2: how long a pass can last, from spherical-Earth geometry and Kepler's third law (h in km, e in degrees). */
  var Re = 6371, a = Re + h, er = e * Math.PI / 180,
      lam = Math.acos(Re * Math.cos(er) / a) - er,           // half-angle of the arc in view (radians)
      T = 2 * Math.PI * Math.sqrt(a * a * a / 398600);       // orbital period (seconds)
  return { lam: lam, period: T, pass: 2 * lam / (2 * Math.PI) * T, inView: lam / Math.PI };
}
function contactDay(P, T) {
  /* Lab 2: share of the day in contact, and the average wait between evenly spaced passes (minutes). */
  return { inContact: Math.min(1, P * T / 1440), waitMin: 1440 / P - T };
}
function packetLoss(p, L, mode, seed, N) {
  /* Lab 3: N packets in a row with average loss p. Mode 'r' drops each packet independently;
     mode 'b' drops bursts of about L packets, with the same expected total. */
  var r = rng(seed * 7919 + (mode == 'b' ? 13 : 0)), lost = new Uint8Array(N), i;
  if (mode == 'r') { for (i = 0; i < N; i++) if (r() < p) lost[i] = 1; }
  else {
    var nb = p * N / L, whole = Math.floor(nb), k = whole + (r() < nb - whole ? 1 : 0);   // how many bursts
    for (var b = 0; b < k; b++) {
      var s = Math.floor(r() * N), len = Math.max(1, Math.round(-Math.log(1 - r()) * L)); // where, and how long
      for (var j = s; j < Math.min(N, s + len); j++) lost[j] = 1;
    }
  }
  var cnt = 0, ev = 0, run = 0, best = 0;
  for (i = 0; i < N; i++) { if (lost[i]) { cnt++; run++; if (run > best) best = run; if (run == 1) ev++; } else run = 0; }
  return { lost: lost, lostShare: cnt / N, events: ev, longest: best };
}
function modelLink(sizeMB32, bits, U, R, W, K, D) {
  /* Lab 4: a model of sizeMB32 megabytes at 32 bits, stored at `bits` bits per weight, over an uplink U and a
     downlink R (Mbps), usable windows of W seconds, K rounds, and D terabytes of raw data for comparison. */
  var s = sizeMB32 * bits / 32, rx = s * 8 / U, tx = s * 8 / R, tot = K * 2 * s;
  return { size: s, receive: rx, send: tx, windows: Math.ceil(rx / W), traffic: tot, shareOfRaw: tot / (D * 1e6), breakEven: D * 1e6 / (2 * s) };
}
function windowLengths(seed) {
  /* Lab 4: 16 contact-window lengths, random between 2 and 10 seconds. */
  var r = rng(seed * 77), w = [];
  for (var i = 0; i < 16; i++) w.push(2 + 8 * r());
  return w;
}
function overlapSchedule(M, Dt, Tt) {
  /* Lab 4: download Dt seconds and train Tt seconds, cut into M equal blocks. Block i is trained
     once it has arrived and block i - 1 is done. */
  var d = Dt / M, t = Tt / M, fin = 0, starts = [];
  for (var i = 0; i < M; i++) { var st = Math.max((i + 1) * d, fin); starts.push(st); fin = st + t; }
  return { block: d, train: t, starts: starts, overlapped: fin, sequential: Dt + Tt };
}
function contactSchedule(K, gmax, seed) {
  /* Lab 5: eight satellites with revisit gaps between 1.5 h and gmax and random offsets. The first K take part.
     Synchronous FedAvg has every update once each satellite's second contact has passed. */
  var r = rng(seed * 104729), gs = [], os = [], Ts = 0, k;
  for (k = 0; k < 8; k++) { var gk = 1.5 + (gmax - 1.5) * r(), ok = r() * gk; gs.push(gk); os.push(ok); }
  for (k = 0; k < K; k++) Ts = Math.max(Ts, os[k] + gs[k]);
  var asy = 0;
  for (k = 0; k < K; k++) asy += Math.floor((Ts - os[k]) / gs[k]);   // updates an asynchronous server would have applied
  return { gaps: gs, offsets: os, syncFirst: Ts, asyncUpdates: asy };
}
function onboardTime(tg, E, rho) {
  /* Lab 6: E epochs at tg seconds each on a ground GPU, and on a satellite with rho of its compute. */
  var ground = E * tg, sat = ground / rho;
  return { ground: ground, satellite: sat, inference: sat / 10 };
}

/* ---------- Advanced: a whole federated mission for one satellite ---------- */
function standardRound(x) {
  /* The standard round: receive the model, train on board, send the update back. Passes come every gap;
     receiving and sending each need enough pass time, and the update leaves at the first pass after training. */
  var rxPasses = Math.ceil(x.rxSeconds / x.passSeconds),                     // passes to receive the model
      trainPasses = Math.max(1, Math.ceil(x.trainSeconds / x.gapSeconds)),   // passes that go by while it trains
      txPasses = Math.ceil(x.txSeconds / x.passSeconds);                     // passes to send the update back
  return rxPasses + trainPasses + txPasses - 1;
}
function missionPlan(d, rule) {
  /* d: { modelMB32, bits, U, R, W, P, passMin, tg, E, rho, K, D }; rule(x) returns the passes one round takes. */
  var s = d.modelMB32 * d.bits / 32,
      x = { size: s, rxSeconds: s * 8 / d.U, txSeconds: s * 8 / d.R, windowSeconds: d.W, passSeconds: d.passMin * 60,
            gapSeconds: 86400 / d.P, trainSeconds: d.E * d.tg / d.rho, passesPerDay: d.P };
  x.rxWindows = Math.ceil(x.rxSeconds / d.W); x.txWindows = Math.ceil(x.txSeconds / d.W);
  var passes = (rule || standardRound)(x);
  if (typeof passes !== 'number' || !isFinite(passes) || passes < 1) throw new Error('The rule must return a number of passes, 1 or more.');
  var roundHours = passes * 24 / d.P, days = d.K * roundHours / 24,
      cap = downlinkGB(d.P, d.passMin, d.R), traffic = d.K * 2 * s;
  return {
    x: x, passes: passes, roundHours: roundHours, days: days,
    fitsWindow: x.rxSeconds <= d.W, readyByNextPass: x.trainSeconds <= x.gapSeconds,
    trafficMB: traffic, shareOfRaw: traffic / (d.D * 1e6 * days),                 // against the raw data collected meanwhile
    bentDaysPerDay: d.D * 1000 / cap, backlogTB: Math.max(0, days * (d.D * 1000 - cap) / 1000)
  };
}

/* ---------- Module 2: levels, activities, experiments, mission studio, developer view ---------- */
function fmtS(s) { return s < 90 ? s.toFixed(1) + ' s' : s < 5400 ? (s / 60).toFixed(1) + ' min' : s < 172800 ? (s / 3600).toFixed(1) + ' h' : (s / 86400).toFixed(1) + ' days'; }
function fmtSize(mb) { return mb >= 1e6 ? (mb / 1e6).toFixed(2) + ' TB' : mb >= 1000 ? (mb / 1000).toFixed(1) + ' GB' : mb.toFixed(mb < 10 ? 1 : 0) + ' MB'; }

/* ----- Beginner: remember and understand ----- */
function m2Beginner() {
  var DEFS = ['An antenna on Earth that talks to satellites and hosts the FL server', 'The minutes during which a satellite is in view of a ground station',
              'Ground to satellite: the direction that carries the global model', 'Satellite to ground: the direction that carries images or updates',
              'A design that relays every raw image to the ground and trains there', 'Running a model on board and sending only its answers or compressed images'];
  var hg = 'See “Words used on this page” and section 1.';
  quizSel('bmatch', [
    { q: '<b>Ground station (GS)</b>', opts: DEFS, a: 0, why: 'In FL terms it hosts the server.', hint: hg },
    { q: '<b>Pass / contact window</b>', opts: DEFS, a: 1, why: 'Outside it nothing can be exchanged.', hint: hg },
    { q: '<b>Uplink</b>', opts: DEFS, a: 2, why: 'In satellite terms the global model goes up.', hint: hg },
    { q: '<b>Downlink</b>', opts: DEFS, a: 3, why: 'An FL “upload” from a satellite uses the downlink.', hint: hg },
    { q: '<b>“Bent pipe”</b>', opts: DEFS, a: 4, why: 'Most systems still work this way, and it hits a downlink bottleneck.', hint: 'See “Three ways to use what the satellite sees” in section 1.' },
    { q: '<b>Onboard inference</b>', opts: DEFS, a: 5, why: 'It sends less, but nothing improves a shared model.', hint: 'See “Three ways to use what the satellite sees” in section 1.' }
  ], function () { mark(1, 'match'); });
  var hn = 'The numbers are in the introductions of sections 2 to 6 and in section 3’s table.';
  quizSel('bnums', [
    { q: 'Contact opportunities a day for one LEO satellite', opts: ['About 1', 'About 12', 'About 100'], a: 1, why: 'Each one under 6 minutes.', hint: hn },
    { q: 'Length of one contact', opts: ['Under 6 minutes', 'About an hour', 'About 12 hours'], a: 0, why: 'A second view: about 4 minutes of a 95-minute orbit.', hint: hn },
    { q: 'Share of the orbit out of contact', opts: ['About half', 'About 75%', 'Over 96%'], a: 2, why: 'Data transfer is unavailable for over 96% of the orbital period.', hint: hn },
    { q: 'Measured downlink and uplink rates', opts: ['111.01 and 12.43 Mbps', '12.43 and 111.01 Mbps', 'About 1 Gbps both ways'], a: 0, why: 'The uplink, which carries the model, is about 9 times slower.', hint: hn },
    { q: 'Size of the MobileNetV3 Large model', opts: ['22 MB', '98 MB', '22 GB'], a: 0, why: 'ResNet50 is 98 MB and EfficientNetB3 48 MB.', hint: 'See section 4.' },
    { q: 'Training compute compared with inference', opts: ['Often about 10 times more', 'About the same', 'About 10 times less'], a: 0, why: 'That is why onboard training is hard for small satellites.', hint: hn }
  ], function () { mark(1, 'numbers'); });
  var OB = ['Too much data', 'Too little contact', 'A poor link', 'Weak onboard compute', 'Data ownership'], hc = 'Which section discusses it? Sections 1, 2, 3, 6 and 7 each cover one obstacle.';
  quizSel('bclass', [
    { q: 'Planet images over 350 million km² a day.', opts: OB, a: 0, why: 'Tens to hundreds of terabytes a day for the constellation.', hint: hc },
    { q: 'Data transfer is unavailable for over 96% of the orbit.', opts: OB, a: 1, why: 'A satellite is mostly out of reach.', hint: hc },
    { q: 'Loss jumps to 3 to 15% every 3 to 5 seconds.', opts: OB, a: 2, why: 'Bursty loss is the main bottleneck, not the average.', hint: hc },
    { q: 'The global model travels the slower, lossier direction.', opts: OB, a: 2, why: 'Ground to satellite runs at 12.43 Mbps and loses 1.24% of packets.', hint: hc },
    { q: 'An onboard Jetson has about a tenth of the GPU cores of an RTX 3090.', opts: OB, a: 3, why: 'Training also takes about 10 times the compute of inference.', hint: hc },
    { q: 'Operators keep their images on board for commercial reasons.', opts: OB, a: 4, why: 'FL fits: each owner shares only model updates.', hint: hc }
  ], function () { mark(1, 'classify'); });
  initExplain();
}

/* ----- Intermediate: apply and analyze ----- */
var M2EXP = {
  bits: { q: 'What is the largest bit width at which EfficientNetB3 (48 MB at 32 bits) arrives in one 10-second window over a 15 Mbps uplink?',
    opts: ['32-bit', '16-bit', '8-bit', 'None of them'],
    run: function () {
      var B = [32, 16, 8], res = B.map(function (b) { return modelLink(48, b, 15, 111, 10, 50, 1); }), cols = ['--c0', '--acc', '--c1'], ok = -1;
      res.forEach(function (r, i) { if (ok < 0 && r.receive <= 10) ok = i; });
      return {
        series: res.map(function (r, i) { return { name: B[i] + '-bit', col: cols[i], val: r.receive, text: r.receive.toFixed(1) + ' s' }; }),
        chart: { kind: 'bar', max: Math.max.apply(null, res.map(function (r) { return r.receive; })) * 1.15, ref: { val: 10, label: '10 s window' } },
        head: ['Bits per weight', 'Model size', 'Receive time', 'Windows of 10 s', 'Traffic over 50 rounds', 'Break-even rounds'],
        rows: res.map(function (r, i) { return [dot(cols[i]) + B[i] + '-bit', fmtSize(r.size), r.receive.toFixed(1) + ' s', String(r.windows), fmtSize(r.traffic), Math.round(r.breakEven).toLocaleString()]; }),
        correct: [ok < 0 ? 3 : ok], verdict: ok < 0 ? 'None of the three fits.' : B[ok] + '-bit is the largest width that fits (' + res[ok].receive.toFixed(1) + ' s).',
        why: 'Size, and with it the receive time, is proportional to the bits per weight: halving the bits halves the time. At 15 Mbps a 10-second window carries 10 × 15 ÷ 8 = 18.75 MB, so EfficientNetB3 fits only once it is cut to 12 MB at 8 bits. Every round’s traffic shrinks by the same factor, and the break-even point moves out. Whether 8-bit weights still train as well is not tested here (Module 1, section 8).',
        live: res.map(function (r, i) { return { bits: B[i], sizeMB: r.size, receiveSeconds: r.receive, windows: r.windows, trafficMB: r.traffic, breakEvenRounds: r.breakEven }; })
      };
    } },
  blocks: { q: 'Lab 4’s worked example downloads for 14.7 s and trains for 22.1 s. With many blocks, how short can one round get?',
    opts: ['Close to 0 s', 'Close to the training time, 22.1 s', 'Close to the download time, 14.7 s', 'No shorter than 36.8 s'],
    run: function () {
      var Ms = [1, 4, 16], res = Ms.map(function (M) { return overlapSchedule(M, 14.7, 22.1); }), cols = ['--c0', '--acc', '--c1'];
      return {
        series: res.map(function (r, i) { return { name: Ms[i] + ' block' + (Ms[i] > 1 ? 's' : ''), col: cols[i], val: r.overlapped, text: r.overlapped.toFixed(1) + ' s' }; }),
        chart: { kind: 'bar', max: 40, ref: { val: 22.1, label: 'training alone, 22.1 s' } },
        head: ['Blocks M', 'Download then train', 'Overlapped', 'Saving'],
        rows: res.map(function (r, i) { return [dot(cols[i]) + Ms[i], r.sequential.toFixed(1) + ' s', r.overlapped.toFixed(1) + ' s', (r.sequential - r.overlapped).toFixed(1) + ' s']; }),
        correct: [res[2].overlapped - 22.1 < 1.5 ? 1 : 3], verdict: 'With 16 blocks the round takes ' + res[2].overlapped.toFixed(1) + ' s, just above the 22.1 s of training.',
        why: 'Overlap hides the download behind training, but the satellite still has to train on every block, so the training time is a floor. Here training a block takes longer than downloading one, so the round takes one block of download plus all the training: 14.7 ÷ M + 22.1 s. More blocks only shave the first block’s download.',
        live: res.map(function (r, i) { return { blocks: Ms[i], blockDownload: r.block, blockTraining: r.train, trainingStarts: r.starts, overlapped: r.overlapped, sequential: r.sequential }; })
      };
    } },
  passes: { q: 'Downloading everything (bent pipe) at 1 TB a day: how many passes a day does it take before the backlog stops growing?',
    opts: ['12 (one ground station)', '60 (about five stations)', '300 (about 25 stations)', 'None of these'],
    run: function () {
      var Ps = [12, 60, 300], res = Ps.map(function (P) { return volumeBacklog(1, 30, P, 5, 111.01); }), cols = ['--c0', '--acc', '--c1'], ok = -1;
      res.forEach(function (r, i) { if (ok < 0 && r.days <= 1) ok = i; });
      return {
        series: res.map(function (r, i) { return { name: Ps[i] + ' passes', col: cols[i], val: r.days, text: r.days.toFixed(1) + ' days' }; }),
        chart: { kind: 'bar', max: 22, ref: { val: 1, label: 'keeps up' } },
        head: ['Passes per day', 'Capacity per day', 'Days to send one day', 'Backlog after 30 days'],
        rows: res.map(function (r, i) { return [dot(cols[i]) + Ps[i], r.capGB.toFixed(0) + ' GB', r.days.toFixed(1), r.backlogTB.toFixed(1) + ' TB']; }),
        correct: [ok < 0 ? 3 : ok], verdict: ok < 0 ? 'None of the three keeps up.' : 'Only ' + Ps[ok] + ' passes a day keep up (' + res[ok].days.toFixed(1) + ' days per day of data).',
        why: 'Capacity grows in proportion to the passes, so five times the passes cut the time by five. With about 50 GB a day from 12 passes, 1 TB a day needs about 20 times the contact of one ground station before the backlog stops growing. Federated learning sends only the model across the link, which is why it works with far fewer stations.',
        live: res.map(function (r, i) { return { passesPerDay: Ps[i], capacityGB: r.capGB, daysToSendOneDay: r.days, backlogTBAfter30Days: r.backlogTB }; })
      };
    } }
};
function m2Intermediate() {
  numPair({ id: 'q1', ans: 72, tol: 0.5, right: '8 × 6 × 60 = 2,880 s of contact; × 200 Mbps = 576,000 Mb; ÷ 8 = 72,000 MB = 72 GB.',
            hint: 'Use C = P × T × 60 × R ÷ 8 ÷ 1000 from Lab 1.' },
          { id: 'q2', ans: 25.6, tol: 0.1, right: '48 MB × 8 = 384 megabits; ÷ 15 Mbps = 25.6 s, so it needs 3 windows of 10 s.',
            hint: 'Convert megabytes to megabits (× 8), then divide by the rate.' }, 2, 'calc');
  initPredict({ exps: M2EXP });
  quizSel('bill', [
    { q: 'Lab 1: you double the passes per day and halve the minutes per pass. The daily capacity C…',
      opts: ['Stays the same: C depends on their product', 'Doubles', 'Halves'], a: 0, why: 'C = P × T × 60 × R ÷ 8 ÷ 1000.', hint: 'Look at where P and T appear in the formula.' },
    { q: 'Lab 4: why does model traffic over K rounds keep growing while the model stays the same size?',
      opts: ['The model crosses the link twice per round, every round: K × 2 × s', 'The model grows each round', 'Retransmissions add up'], a: 0,
      why: 'That is also why there is a break-even number of rounds.', hint: 'See the “model traffic” line of Lab 4’s formula box.' },
    { q: 'Lab 5: which satellite sets the time of the first synchronous aggregate?',
      opts: ['The one whose second contact (o_k + g_k) comes last', 'The one with the shortest gap', 'The first one to make contact'], a: 0,
      why: 'T_s = max over k of (o_k + g_k).', hint: 'See Lab 5’s formula box.' },
    { q: 'The 22 MB model misses the 10 s window. Which two quantities decide that?',
      opts: ['Model size and uplink rate', 'Model size and downlink rate', 'Rounds and raw data'], a: 0,
      why: 'Receive time = s × 8 ÷ U: the global model goes up to the satellite over the slower uplink.', hint: 'Which direction carries the global model?' }
  ], function () { mark(2, 'bill'); });
}

/* ----- Advanced: mission studio ----- */
function m2Read() {
  var preset = $('stModel').value, size = preset === 'own' ? parseFloat($('stSize').value) : +preset;
  if (!(size >= 1 && size <= 2000)) throw new Error('Choose a model size between 1 and 2,000 MB.');
  return { modelMB32: size, bits: +$('stBits').value, U: +$('stU').value, R: +$('stRr').value, W: +$('stW').value, P: +$('stP').value,
           passMin: +$('stPm').value, tg: +$('stTg').value, E: +$('stE').value, rho: +$('stRho').value, K: +$('stK').value, D: +$('stD').value };
}
var M2BASE = { modelMB32: 22, bits: 32, U: 15, R: 111, W: 10, P: 12, passMin: 5, tg: 20, E: 5, rho: .1, K: 50, D: 1 };
function m2Diff(d, rule) {
  var x = [], B = M2BASE, NAMES = { 22: 'MobileNetV3', 48: 'EfficientNetB3', 98: 'ResNet50' };
  if (d.modelMB32 !== B.modelMB32) x.push(NAMES[d.modelMB32] || d.modelMB32 + ' MB model');
  if (d.bits !== B.bits) x.push(d.bits + '-bit');
  if (d.P !== B.P) x.push(d.P + ' passes a day');
  if (d.passMin !== B.passMin) x.push(d.passMin + ' min passes');
  if (d.W !== B.W) x.push('W = ' + d.W + ' s');
  if (d.U !== B.U) x.push('uplink ' + d.U + ' Mbps');
  if (d.R !== B.R) x.push('downlink ' + d.R + ' Mbps');
  if (d.E !== B.E) x.push('E = ' + d.E);
  if (d.tg !== B.tg) x.push('t_g = ' + d.tg + ' s');
  if (d.rho !== B.rho) x.push('ρ = ' + d.rho.toFixed(2));
  if (d.K !== B.K) x.push(d.K + ' rounds');
  if (d.D !== B.D) x.push('D = ' + d.D.toFixed(2) + ' TB');
  if (rule === 'custom') x.push('your own round');
  return x.length ? x.join('; ') : 'nothing (same as baseline)';
}
function m2Notes(r, b) {
  var d = r.design, x = r.x, n = [];
  n.push('Fit: the ' + fmtSize(x.size) + ' model takes ' + x.rxSeconds.toFixed(1) + ' s to receive at ' + d.U + ' Mbps; ' +
    (r.fitsWindow ? 'it fits one usable window of ' + d.W + ' s.' : 'that needs ' + x.rxWindows + ' windows of ' + d.W + ' s, so it has to be split or wait for a longer window.'));
  var bott = x.trainSeconds > x.gapSeconds ? 'onboard training (' + fmtS(x.trainSeconds) + ') is longer than the ' + fmtS(x.gapSeconds) + ' between passes, so faster compute or fewer epochs would shorten rounds'
    : 'training (' + fmtS(x.trainSeconds) + ') finishes before the next pass, so the spacing of the passes sets the pace: more passes (ground stations) would shorten rounds, faster compute would not';
  n.push('Round: ' + r.passes + ' pass' + (r.passes > 1 ? 'es' : '') + ' per round, ' + r.roundHours.toFixed(1) + ' hours. Here ' + bott + '.');
  n.push('Mission: ' + d.K + ' rounds take ' + r.days.toFixed(1) + ' days (baseline: ' + b.days.toFixed(1) + ').');
  n.push('Traffic: federated learning moves ' + fmtSize(r.trafficMB) + ' in total, ' + (r.shareOfRaw * 100).toFixed(r.shareOfRaw < .001 ? 4 : 2) + '% of the raw data the satellite collects meanwhile.');
  n.push('Download everything instead: one day of ' + d.D.toFixed(2) + ' TB takes ' + r.bentDaysPerDay.toFixed(1) + ' days to send' +
    (r.bentDaysPerDay <= 1 ? ', so the bent pipe keeps up here.' : ', and the backlog after the mission is ' + r.backlogTB.toFixed(1) + ' TB.'));
  if (d.bits < 32) n.push('Precision: ' + d.bits + '-bit weights cut size and time by ' + (32 / d.bits) + '×. Whether the model still learns as well is not measured in this module.');
  if (r.rule === 'custom') n.push('Rule: your own code decided how many passes a round takes.');
  return n;
}
function m2Chart(runs) {
  var goal = $('stGoal').value, bent = goal === 'bent', ref = bent ? { val: 1, label: 'keeps up' } : { val: goal === 'big' ? 14 : 7, label: (goal === 'big' ? 14 : 7) + ' days' };
  var bars = runs.map(function (r) { var v = bent ? r.bentDaysPerDay : r.days; return { name: r.name.length > 16 ? r.name.slice(0, 15) + '…' : r.name, col: r.col, val: v, text: v.toFixed(1) + ' days' }; });
  barChart('stc', bars, { max: Math.max(ref.val * 1.4, Math.max.apply(null, bars.map(function (b) { return b.val; })) * 1.15), ref: ref });
  $('stl').innerHTML = bent ? 'Days to send one day of raw data by downloading it (bent pipe)' : 'Days to finish the mission’s rounds';
}
var M2EX = {
  standard: '// x: size (MB), rxSeconds, txSeconds, windowSeconds, passSeconds, gapSeconds,\n//    trainSeconds, rxWindows, txWindows, passesPerDay\n// return how many passes one round takes, from the pass that starts receiving the model\nvar rxPasses = Math.ceil(x.rxSeconds / x.passSeconds);\nvar trainPasses = Math.max(1, Math.ceil(x.trainSeconds / x.gapSeconds));\nvar txPasses = Math.ceil(x.txSeconds / x.passSeconds);\nreturn rxPasses + trainPasses + txPasses - 1;',
  overlap: '// Overlap: the pass that returns the update also delivers the next model,\n// so each round saves one pass. The next model then misses this update\n// (staleness, Module 5).\nvar rxPasses = Math.ceil(x.rxSeconds / x.passSeconds);\nvar trainPasses = Math.max(1, Math.ceil(x.trainSeconds / x.gapSeconds));\nvar txPasses = Math.ceil(x.txSeconds / x.passSeconds);\nreturn Math.max(1, rxPasses + trainPasses + txPasses - 2);',
  windows: '// Strict links: every usable window needs a pass of its own,\n// so a model that needs 3 windows needs 3 passes to arrive.\nvar trainPasses = Math.max(1, Math.ceil(x.trainSeconds / x.gapSeconds));\nreturn x.rxWindows + trainPasses + x.txWindows - 1;'
};
function m2Studio() {
  [['stE', 'stEo', function (v) { return v; }], ['stTg', 'stTgo', function (v) { return v + ' s'; }], ['stRho', 'stRhoo', function (v) { return v.toFixed(2); }],
   ['stP', 'stPo', function (v) { return v; }], ['stPm', 'stPmo', function (v) { return v + ' min'; }], ['stW', 'stWo', function (v) { return v + ' s'; }],
   ['stU', 'stUo', function (v) { return v; }], ['stRr', 'stRro', function (v) { return v; }], ['stK', 'stKo', function (v) { return v; }],
   ['stD', 'stDo', function (v) { return v.toFixed(2) + ' TB'; }]]
    .forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  $('stModel').onchange = function () { $('stSizeRow').hidden = this.value !== 'own'; };
  initStudio({
    read: m2Read, baseline: M2BASE, baseName: 'Baseline (MobileNetV3, one station)', baseRule: 'standard',
    run: function (d, rule) { return missionPlan(d, rule.fn); },
    rules: { standard: { fn: standardRound } }, codeArgs: ['x'], examples: M2EX, diff: m2Diff,
    isOwn: function (r) { return [22, 48, 98].indexOf(r.design.modelMB32) < 0; },
    columns: [{ h: 'Model', f: function (r) { return fmtSize(r.x.size); } }, { h: 'Receive', f: function (r) { return r.x.rxSeconds.toFixed(1) + ' s'; } },
              { h: 'One window?', f: function (r) { return r.fitsWindow ? 'yes' : 'no (' + r.x.rxWindows + ')'; } },
              { h: 'Round', f: function (r) { return r.roundHours.toFixed(1) + ' h'; } }, { h: 'Mission', f: function (r) { return r.days.toFixed(1) + ' days'; } },
              { h: 'FL traffic', f: function (r) { return (r.shareOfRaw * 100).toFixed(r.shareOfRaw < .001 ? 4 : 2) + '% of raw'; } },
              { h: 'Bent pipe', f: function (r) { return r.bentDaysPerDay.toFixed(1) + ' days per day'; } }],
    goals: {
      week: { met: function (r) { var d = r.design; return d.K >= 50 && r.days <= 7 && r.fitsWindow && d.bits >= 8; },
              cost: function (r) { return r.days; }, costText: function (r) { return r.days.toFixed(1) + ' days'; } },
      big: { met: function (r) { var d = r.design; return d.modelMB32 >= 98 && d.bits >= 16 && d.K >= 50 && r.days <= 14; },
             cost: function (r) { return r.design.P + r.days / 1000; }, costText: function (r) { return r.design.P + ' passes a day, ' + r.days.toFixed(1) + ' days'; } },
      bent: { met: function (r) { return r.bentDaysPerDay <= 1; }, cost: function (r) { return -r.design.D; },
              costText: function (r) { var d = r.design; return d.D.toFixed(2) + ' TB a day with ' + d.P + ' passes of ' + d.passMin + ' min at ' + d.R + ' Mbps'; } }
    },
    notes: m2Notes, chart: m2Chart,
    live: function (r) { return { run: r.name, design: r.design, rule: r.rule, quantities: r.x, passesPerRound: r.passes, roundHours: r.roundHours, missionDays: r.days,
                                  fitsWindow: r.fitsWindow, trafficMB: r.trafficMB, shareOfRaw: r.shareOfRaw, bentPipeDaysPerDay: r.bentDaysPerDay, backlogTB: r.backlogTB }; }
  });
}

function initM2() {
  initLevels({
    navs: {
      1: [['#gloss', 'Words'], ['#s1', '1 Volume'], ['#s2', '2 Contact'], ['#s3', '3 The link'], ['#s4', '4 Send the model'], ['#s5', '5 Constellations'],
          ['#s6', '6 Onboard compute'], ['#s7', '7 Ownership'], ['#s8', '8 Main points'], ['#bact', 'Recall and explain']],
      2: [['#lab1', 'Lab 1 Volume'], ['#lab2', 'Lab 2 Contact'], ['#lab3', 'Lab 3 The link'], ['#lab4', 'Lab 4 Send the model'], ['#lab5', 'Lab 5 Constellations'],
          ['#lab6', 'Lab 6 Compute'], ['#lab', 'Guided experiments']],
      3: [['#s9', '9 What FL leaves open'], ['#studio', 'Mission studio'], ['#st-eval', 'Evaluate your mission'], ['#st-code', 'Write your own round']]
    },
    tail: [['#quiz', 'Quiz']],
    need: { 1: ['match', 'numbers', 'classify'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] }
  });
  m2Beginner(); m2Intermediate(); m2Studio();
  initDev({
    lab1: [downlinkGB, volumeBacklog], geo: [passGeometry], lab2: [contactDay], lab3: [rng, packetLoss], lab4: [modelLink, windowLengths],
    obs: [overlapSchedule], lab5: [contactSchedule], lab6: [onboardTime], lab: [M2EXP.bits.run, M2EXP.blocks.run, M2EXP.passes.run], st: [missionPlan, standardRound]
  });
}

(function(){
var $=function(i){return document.getElementById(i)};
function g(i){return +$(i).value}
function css(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()}
function fmtT(s){return s<90?s.toFixed(1)+' s':s<5400?(s/60).toFixed(1)+' min':s<172800?(s/3600).toFixed(1)+' h':(s/86400).toFixed(1)+' days'}
function fmtMB(mb){if(mb<1000&&mb.toFixed(mb<10?1:0)==='1000')mb=1000;return mb>=1e6?(mb/1e6).toFixed(2)+' TB':mb>=1000?(mb/1000).toFixed(mb>=1e4?0:1)+' GB':mb.toFixed(mb<10?1:0)+' MB'}
function svgEl(h){return h}

/* ---- Lab 1 ---- */
function lab1(){
var D=g('d1'),N=g('n1');
$('d1o').textContent=D.toFixed(2)+' TB';$('n1o').textContent=N+' d';
var V=volumeBacklog(D,N,12,5,111.01),capGB=V.capGB,genGB=D*1000,share=V.share;
$('c1').textContent=capGB.toFixed(1)+' GB';
$('s1s').textContent=(share*100).toFixed(share<.1?1:0)+'%';
$('b1').style.width=(share*100)+'%';
var days=V.days;
$('t1').textContent=days<=1.05?(days<.95?'under a day':'about a day'):days.toFixed(days<10?1:0)+' days';
var bk=V.backlogTB;show('dv-lab1-state',{D:D,N:N,passesPerDay:12,minutesPerPass:5,downlinkMbps:111.01,capacityGB:V.capGB,shareThatFits:V.share,daysToSendOneDay:V.days,backlogTB:V.backlogTB});
$('bk1').textContent=bk.toFixed(bk<10?2:1)+' TB';
$('v1').textContent=days>1.05?'Each day adds a backlog. Sending one day of data takes about '+days.toFixed(days<10?1:0)+' times as long as collecting it, so the queue only grows.':'At this volume one day of data fits in one day of contact.';
}
/* ---- Lab 2 ---- */
function lab2(){
var P=g('p2'),T=g('t2');
$('p2o').textContent=P;$('t2o').textContent=T+' min';
var CD=contactDay(P,T),con=CD.inContact;
var h='<rect x="0" y="22" width="720" height="26" rx="5" fill="'+css('--line')+'"/>';
for(var o=0;o<1440;o+=95)h+='<rect x="'+(o/1440*720)+'" y="18" width="1" height="34" fill="'+css('--mute')+'" opacity=".35"/>';
for(var i=0;i<P;i++){var x=(i+.5)/P*720,w=Math.max(2,T/1440*720);h+='<rect x="'+(x-w/2)+'" y="16" width="'+w+'" height="38" fill="'+css('--acc')+'"/>'}
for(i=0;i<=24;i+=6)h+='<text x="'+(i/24*720)+'" y="82" font-size="18" fill="'+css('--mute')+'" text-anchor="'+(i==0?'start':i==24?'end':'middle')+'">'+i+' h</text>';
$('tl').innerHTML=h;
$('in2').textContent=(con*100).toFixed(1)+'%';$('out2').textContent=((1-con)*100).toFixed(1)+'%';
var gap=CD.waitMin;show('dv-lab2-state',{P:P,T:T,inContact:CD.inContact,outOfContact:1-CD.inContact,waitMinutes:CD.waitMin});$('gap2').textContent=gap>=90?(gap/60).toFixed(1)+' h':Math.max(0,gap).toFixed(0)+' min';
$('v2').textContent=con*100<=4.2?'This is at or below the 4 to 4.2% typically in contact.':'This is more contact than typical (about 4% of the day). Real satellites with one ground station sit near the low settings.';
}
/* ---- Lab 3 ---- */
var mode='r',seed=7,N3=2000;
function lab3(){
var p=g('p3')/100,L=g('l3');
$('p3o').textContent=(p*100).toFixed(2)+'%';$('l3o').textContent=L;
var LS=packetLoss(p,L,mode,seed,N3),lost=LS.lost,i;
show('dv-lab3-state',{mode:mode=='r'?'scattered':'bursty',p:p,L:L,seed:seed,lostShare:LS.lostShare,events:LS.events,longestRun:LS.longest});
var cols=100,cell=7,h='',cnt=0,ev=0,run=0,best=0;
for(i=0;i<N3;i++){
 if(lost[i]){cnt++;run++;if(run>best)best=run;if(run==1)ev++}else run=0;
 h+='<rect x="'+((i%cols)*cell)+'" y="'+(Math.floor(i/cols)*cell)+'" width="'+(cell-1)+'" height="'+(cell-1)+'" rx="1" fill="'+(lost[i]?css('--c0'):css('--line'))+'"/>';
}
$('pk').innerHTML=h;
$('x3').textContent=(cnt/N3*100).toFixed(2)+'%';$('e3').textContent=ev;$('r3').textContent=best;
$('v3').textContent=(mode=='r'?'Scattered loss: many separate single-packet gaps, each easy to repair with one resend.':'Bursty loss: far fewer events, but each removes a long stretch. A repair has to wait out the whole outage, and bursts of over 100 packets have been reported.')+' With only 2,000 packets, the actual rate wanders around the setting (press Resample). At the lowest rates (under about 0.3%) only a handful of packets are lost, so both modes show about one event.';
$('mr').className=mode=='r'?'p':'';$('mb').className=mode=='b'?'p':'';
}
/* ---- Lab 4 ---- */
var M2L4={};
var MODELS=[['MobileNetV3 Large',22],['EfficientNetB3',48],['ResNet50',98]],msel=0,BITS=[32,16,8,4],bsel=0;
function lab4(){
var U=g('u4'),R=g('r4'),W=g('w4'),K=g('k4'),D=g('d4');
$('u4o').textContent=U+' Mbps';$('r4o').textContent=R+' Mbps';$('w4o').textContent=W+' s';$('k4o').textContent=K;$('d4o').textContent=D.toFixed(2)+' TB';
var ML=modelLink(MODELS[msel][1],BITS[bsel],U,R,W,K,D),s=ML.size;
$('sz4').textContent=fmtMB(s);
var rx=ML.receive,tx=ML.send;
$('rx4').textContent=fmtT(rx);$('tx4').textContent=fmtT(tx);
var wn=ML.windows;
$('f4').textContent=rx<=W?'It fits in one window of '+W+' s ('+rx.toFixed(1)+' s needed).':'It does not fit: '+rx.toFixed(1)+' s needed against a '+W+' s window, so it must be split over at least '+wn+' windows, or wait for a longer one.';
var tot=ML.traffic;
$('tot4').textContent=fmtMB(tot);
var sh=ML.shareOfRaw;
$('sh4').textContent=(sh*100).toFixed(sh<.01?3:sh<.1?2:1)+'%';
var be=ML.breakEven;M2L4.link={model:MODELS[msel][0],bits:BITS[bsel],U:U,R:R,W:W,K:K,D:D,sizeMB:ML.size,receiveSeconds:ML.receive,sendSeconds:ML.send,windows:ML.windows,trafficMB:ML.traffic,shareOfRaw:ML.shareOfRaw,breakEvenRounds:ML.breakEven};show('dv-lab4-state',M2L4);
$('be4').textContent=be>=100?Math.round(be).toLocaleString():be.toFixed(1);
var pc=(sh*100).toFixed(sh<.01?3:sh<.1?2:1),rr=K+' round'+(K==1?'':'s');
$('v4').textContent=sh<.05?'Over '+rr+' the model traffic is only '+pc+'% of the raw data. Once rounds exceed the break-even, FL would move more bytes than simply downloading the data.':sh<1?'Over '+rr+' the model traffic is already '+pc+'% of the raw data, so the saving is shrinking. Past the break-even, FL would move more bytes than downloading.':'Over '+rr+' FL moves more bytes ('+pc+'% of the raw data) than downloading the raw data would.';
Array.prototype.forEach.call($('mbtn').children,function(c,j){c.className=j==msel?'p':''});if(window.ladder_ok){ladder();windows()}
Array.prototype.forEach.call($('bbtn').children,function(c,j){c.className=j==bsel?'p':''});
}
/* ---- pipeline gantt ---- */
function gantt(){
var M=g('m4');$('m4o').textContent=M;
var Dt=14.7,Tt=22.1,OS=overlapSchedule(M,Dt,Tt),d=OS.block,t=OS.train,fin=OS.overlapped,starts=OS.starts,i;
show('dv-obs-state',{M:M,downloadSeconds:Dt,trainSeconds:Tt,blockDownload:d,blockTraining:t,trainingStarts:starts,overlapped:fin,sequential:OS.sequential});
var seq=OS.sequential,ov=fin,scale=360/Math.max(seq,1);
var h='',c1=css('--c4'),c2=css('--c3');
function row(y,label,list){h+='<text x="0" y="'+(y-4)+'" font-size="11" fill="'+css('--mute')+'">'+label+'</text>';list.forEach(function(b){h+='<rect x="'+(20+b[0]*scale)+'" y="'+(y+(b[2]==c2?18:0))+'" width="'+Math.max(1,(b[1]-b[0])*scale-.5)+'" height="16" fill="'+b[2]+'"/>'})}
var A=[[0,Dt,c1],[Dt,seq,c2]];
var B=[];for(i=0;i<M;i++){B.push([i*d,(i+1)*d,c1]);B.push([starts[i],starts[i]+t,c2])}
B.sort(function(a,b){return a[2]==c1?-1:1});
row(28,'Download, then train',A);row(82,'Overlapped ('+M+' block'+(M>1?'s':'')+')',B);
h+='<g font-size="10" fill="'+css('--mute')+'"><text x="20" y="136">0 s</text><text x="'+(20+seq*scale)+'" y="136" text-anchor="end">'+seq.toFixed(1)+' s</text></g>';
h+='<rect x="20" y="3" width="8" height="8" fill="'+c1+'"/><text x="31" y="11" font-size="10" fill="'+css('--mute')+'">download</text><rect x="90" y="3" width="8" height="8" fill="'+c2+'"/><text x="101" y="11" font-size="10" fill="'+css('--mute')+'">train</text>';
$('gt').innerHTML=h;
$('sq4').textContent=seq.toFixed(1)+' s';$('ov4').textContent=ov.toFixed(1)+' s';
}
/* ---- Lab 5 ---- */
var s5=3;
function lab5(){
var K=g('k5'),gm=g('g5');$('k5o').textContent=K;$('g5o').textContent=gm+' h';
var CS=contactSchedule(K,gm,s5),gs=CS.gaps,os=CS.offsets,Ts=CS.syncFirst,k;
show('dv-lab5-state',{K:K,gmax:gm,pattern:s5,gaps:gs.slice(0,K),offsets:os.slice(0,K),firstSynchronousAggregate:Ts,asynchronousUpdatesByThen:CS.asyncUpdates});
var W=720,H=230,L=40,sx=function(t){return L+t/24*(W-L-6)};
var h='';
for(var k2=0;k2<K;k2++){var y=14+k2*26;
 h+='<line x1="'+L+'" x2="'+(W-6)+'" y1="'+(y+8)+'" y2="'+(y+8)+'" stroke="'+css('--line')+'"/><text x="0" y="'+(y+13)+'" font-size="16" fill="'+css('--mute')+'">S'+(k2+1)+'</text>';
 for(var t=os[k2],j=0;t<=24;t+=gs[k2],j++)h+='<circle cx="'+sx(t)+'" cy="'+(y+8)+'" r="'+(j==0?5:4)+'" fill="'+(j==0?css('--c4'):j==1?css('--c1'):css('--mute'))+'"/>';
}
for(var q=0;q<=24;q+=6)h+='<text x="'+sx(q)+'" y="'+(H-4)+'" font-size="17" fill="'+css('--mute')+'" text-anchor="'+(q==0?'start':q==24?'end':'middle')+'">'+q+' h</text>';
h+='<line x1="'+sx(Ts)+'" x2="'+sx(Ts)+'" y1="4" y2="'+(H-22)+'" stroke="'+css('--c0')+'" stroke-width="2" stroke-dasharray="5 3"/>';
$('cs').innerHTML=h;
var asy=CS.asyncUpdates;
$('ts5').textContent=Ts.toFixed(1)+' h';$('as5').textContent=asy;
$('v5').textContent='Blue dot: first contact, the model is received. Green dot: second contact, the update is returned. The server cannot aggregate before the last green dot. Asynchronous FL would already have applied '+asy+' update'+(asy==1?'':'s')+' by then.';
}
/* ---- Lab 6 ---- */
function lab6(){
var tg=g('tg6'),E=g('e6'),q=g('q6');
$('tg6o').textContent=tg+' s';$('e6o').textContent=E;$('q6o').textContent=q.toFixed(2);
var OT=onboardTime(tg,E,q),gs=OT.ground,ss=OT.satellite;show('dv-lab6-state',{t_g:tg,E:E,rho:q,groundSeconds:OT.ground,satelliteSeconds:OT.satellite,inferenceSeconds:OT.inference});
$('gs6').textContent=fmtT(gs);$('ss6').textContent=fmtT(ss);$('inf6').textContent=fmtT(ss/10);
$('v6').textContent='The satellite takes '+(1/q).toFixed(1)+' times as long as the ground GPU ('+fmtT(ss)+' against '+fmtT(gs)+'). If its next contact comes sooner than '+fmtT(ss)+', the update is not ready and the round either waits or skips this satellite (Modules 4 and 6).';
}
/* ---- wiring ---- */
/* ---------- new visuals ---------- */
function T(x,y,s,o){o=o||{};return '<text x="'+x+'" y="'+y+'" font-size="'+(o.s||11)+'" fill="'+(o.c||css('--mute'))+'" text-anchor="'+(o.a||'start')+'"'+(o.b?' font-weight="700"':'')+'>'+s+'</text>'}
function satIcon(x,y,col,op,sc){op=op==null?1:op;sc=sc||1;return '<g opacity="'+op+'" transform="translate('+x+' '+y+') scale('+sc+')"><rect x="-6" y="-4" width="12" height="8" rx="2" fill="'+col+'"/><rect x="-16" y="-3" width="8" height="6" fill="none" stroke="'+col+'"/><rect x="8" y="-3" width="8" height="6" fill="none" stroke="'+col+'"/></g>'}
function gsIcon(x,y,col){return '<path d="M'+(x-9)+' '+y+'L'+x+' '+(y-12)+'L'+(x+9)+' '+y+'Z" fill="'+col+'"/><rect x="'+(x-12)+'" y="'+y+'" width="24" height="4" fill="'+col+'"/>'}
function arrow(x1,y1,x2,y2,col,w,dash){var a=Math.atan2(y2-y1,x2-x1),hl=Math.max(6,w*1.6),px=x2-Math.cos(a)*hl*.4,py=y2-Math.sin(a)*hl*.4;return '<line x1="'+x1+'" y1="'+y1+'" x2="'+(x2-Math.cos(a)*hl*.8)+'" y2="'+(y2-Math.sin(a)*hl*.8)+'" stroke="'+col+'" stroke-width="'+w+'"'+(dash?' stroke-dasharray="4 3"':'')+'/><path d="M'+x2+' '+y2+'L'+(x2-Math.cos(a)*hl+Math.sin(a)*hl*.55)+' '+(y2-Math.sin(a)*hl-Math.cos(a)*hl*.55)+'L'+(x2-Math.cos(a)*hl-Math.sin(a)*hl*.55)+' '+(y2-Math.sin(a)*hl+Math.cos(a)*hl*.55)+'Z" fill="'+col+'"/>'}
function box(x,y,w,h,t,col,s){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="6" fill="'+css('--surf')+'" stroke="'+(col||css('--ink'))+'"/>'+T(x+w/2,y+h/2+4,t,{a:'middle',s:s||10,c:col||css('--ink')})}
function arch(){
 var ink=css('--ink'),mu=css('--mute'),c0=css('--c0'),acc=css('--acc'),c1=css('--c1');
 function base(){return satIcon(40,34,ink)+'<path d="M10 150Q120 112 230 150" fill="'+css('--line')+'" opacity=".5"/>'+gsIcon(190,118,ink)+T(190,140,'ground station',{a:'middle',s:9})}
 $('a1').innerHTML=base()+arrow(60,40,176,106,c0,10)+T(130,52,'all raw images',{a:'middle',c:c0,s:11})+T(40,18,'satellite',{a:'middle',s:9})+box(8,60,64,20,'stores images',mu,9)+T(158,138,'train here ▸',{a:'end',s:10,c:ink});
 $('a2').innerHTML=base()+box(6,52,72,22,'run model',acc,10)+arrow(60,44,176,106,acc,2.2)+T(150,62,'answers or',{a:'middle',s:10,c:acc})+T(150,75,'small images',{a:'middle',s:10,c:acc})+T(40,18,'satellite',{a:'middle',s:9})+T(158,138,'no shared model ▸',{a:'end',s:9});
 $('a3').innerHTML=base()+box(6,52,72,22,'train locally',c1,10)+arrow(176,98,62,48,mu,2.2)+arrow(66,56,176,112,c1,3.2)+T(110,40,'global model ↑',{a:'middle',s:10,c:mu})+T(160,70,'update ↓',{a:'middle',s:10,c:c1})+T(40,18,'satellite',{a:'middle',s:9});
}
function constel(){
 var ink=css('--ink'),mu=css('--mute'),acc=css('--acc'),ln=css('--line');
 function earth(){return '<path d="M0 150Q120 118 240 150Z" fill="'+ln+'" opacity=".6"/>'+gsIcon(120,128,ink)}
 function orbitArc(cx,cy,r,a1,a2){return '<path d="M'+(cx+r*Math.sin(a1))+' '+(cy-r*Math.cos(a1))+'A'+r+' '+r+' 0 0 1 '+(cx+r*Math.sin(a2))+' '+(cy-r*Math.cos(a2))+'" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/>'}
 var h=earth()+'<path d="M10 70Q120 10 230 70" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/><path d="M20 98Q120 52 220 98" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/>';
 var s=[[40,52,0],[200,52,0],[60,88,0],[120,70,1]];
 s.forEach(function(p){h+=p[2]?'<line x1="'+p[0]+'" y1="'+(p[1]+4)+'" x2="120" y2="116" stroke="'+acc+'" stroke-width="2"/>':'<line x1="'+p[0]+'" y1="'+(p[1]+4)+'" x2="120" y2="116" stroke="'+mu+'" stroke-dasharray="3 3" opacity=".5"/>';h+=satIcon(p[0],p[1],p[2]?acc:ink,p[2]?1:.5)});
 h+=T(120,18,'offline',{a:'middle',s:9})+T(120,36,'in view',{a:'middle',s:9,c:acc});
 $('k1').innerHTML=h;
 // k2
 h=earth()+'<path d="M10 78Q120 14 230 78" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/>';
 var q=[[30,64],[75,45],[120,38],[165,45],[210,64]];
 for(var i=0;i<q.length-1;i++)h+='<line x1="'+q[i][0]+'" y1="'+q[i][1]+'" x2="'+q[i+1][0]+'" y2="'+q[i+1][1]+'" stroke="'+acc+'" stroke-width="1.6"/>';
 h+='<line x1="120" y1="42" x2="120" y2="116" stroke="'+acc+'" stroke-width="2"/>';
 q.forEach(function(p,i){h+=satIcon(p[0],p[1],i==2?acc:ink,1,.75)});
 h+=T(120,22,'links between neighbours',{a:'middle',s:9});
 $('k2').innerHTML=h;
 // k3
 h=earth()+'<path d="M6 60Q60 18 114 60" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/><path d="M126 60Q180 18 234 60" fill="none" stroke="'+ln+'" stroke-dasharray="2 3"/>';
 var A=[[22,54],[50,38],[80,38],[106,54]],B=[[134,54],[160,38],[190,38],[218,54]];
 [A,B].forEach(function(c){for(var i=0;i<3;i++)h+='<line x1="'+c[i][0]+'" y1="'+c[i][1]+'" x2="'+c[i+1][0]+'" y2="'+c[i+1][1]+'" stroke="'+acc+'" stroke-width="1.4"/>'});
 h+='<line x1="106" y1="52" x2="134" y2="52" stroke="'+css('--c2')+'" stroke-width="2.4"/><line x1="106" y1="55" x2="120" y2="116" stroke="'+acc+'" stroke-width="2"/>';
 A.concat(B).forEach(function(p,i){h+=satIcon(p[0],p[1],i==3?acc:ink,1,.6)});
 h+=T(63,22,'cluster 1',{a:'middle',s:9})+T(177,22,'cluster 2',{a:'middle',s:9})+T(120,76,'link between clusters',{a:'middle',s:9,c:css('--c2')});
 $('k3').innerHTML=h;
}
function asym(){
 var ink=css('--ink'),c0=css('--c0'),c1=css('--c1'),h='';
 h+=satIcon(310,30,ink)+T(310,52,'satellite',{a:'middle',s:10})+'<path d="M0 170Q60 138 130 170Z" fill="'+css('--line')+'" opacity=".6"/>'+gsIcon(52,138,ink)+T(52,160,'ground station',{a:'middle',s:10});
 h+=arrow(284,42,86,104,c1,12)+T(8,16,'downlink: satellite → ground',{s:11,c:c1,b:1})+T(8,31,'111.01 Mbps · loss 0.24%',{s:11,c:c1});
 var x1=100,y1=128,x2=296,y2=58;h+=arrow(x1,y1,x2,y2,c0,1.4);
 for(var i=1;i<=4;i++){var t=i/5,x=x1+(x2-x1)*t,y=y1+(y2-y1)*t;h+='<path d="M'+(x-5)+' '+(y+3)+'l3 -7l3 7l3 -7" fill="none" stroke="'+c0+'" stroke-width="1.4"/>'}
 h+=T(352,150,'uplink: ground → satellite',{a:'end',s:11,c:c0,b:1})+T(352,165,'12.43 Mbps · loss 1.24%',{a:'end',s:11,c:c0});
 $('asym').innerHTML=h;
}
var os_=0,oraf=null;
function orbit(){
 var hh=+$('oh').value,e=+$('oe').value,Re=6371,a=Re+hh,G=passGeometry(hh,e),lam=G.lam,Tp=G.period;
 $('oho').textContent=hh+' km';$('oeo').textContent=e+'°';
 var pass=G.pass;show('dv-geo-state',{altitudeKm:hh,minElevationDeg:e,halfAngleRad:G.lam,periodSeconds:G.period,longestPassSeconds:G.pass,shareOfOrbitInView:G.inView});
 $('op').textContent=(Tp/60).toFixed(1)+' min';$('ot').textContent=(pass/60).toFixed(1)+' min';$('of').textContent=(lam/Math.PI*100).toFixed(1)+'%';
 $('ov').textContent='At '+hh+' km with e = '+e+'°, a satellite passing straight over the station is in view for at most about '+(pass/60).toFixed(1)+' minutes of a '+(Tp/60).toFixed(1)+'-minute orbit. Real systems: under 6 minutes to about 4.';
 var Rp=300,Ro=Rp*a/Re,cx=180,gy=120,cy=gy+Rp,gsx=cx,ink=css('--ink'),mu=css('--mute'),acc=css('--acc'),ln=css('--line');
 function pt(th){return[cx+Ro*Math.sin(th),cy-Ro*Math.cos(th)]}
 var p1=pt(-lam),p2=pt(lam),th0=Math.min(Math.asin(Math.min(.99,165/Ro)),Math.max(.3,2.2*lam)),q1=pt(-th0),q2=pt(th0);
 var h='<circle cx="'+cx+'" cy="'+cy+'" r="'+Rp+'" fill="'+ln+'" opacity=".55"/>'+T(cx,gy+34,'Earth',{a:'middle',s:13});
 h+='<path d="M'+q1[0]+' '+q1[1]+'A'+Ro+' '+Ro+' 0 0 1 '+q2[0]+' '+q2[1]+'" fill="none" stroke="'+mu+'" stroke-dasharray="3 3"/>';
 h+='<path d="M'+p1[0]+' '+p1[1]+'A'+Ro+' '+Ro+' 0 0 1 '+p2[0]+' '+p2[1]+'" fill="none" stroke="'+acc+'" stroke-width="4"/>';
 h+='<line x1="'+gsx+'" y1="'+gy+'" x2="'+p1[0]+'" y2="'+p1[1]+'" stroke="'+acc+'" stroke-dasharray="3 3" opacity=".7"/><line x1="'+gsx+'" y1="'+gy+'" x2="'+p2[0]+'" y2="'+p2[1]+'" stroke="'+acc+'" stroke-dasharray="3 3" opacity=".7"/>';
 h+=gsIcon(gsx,gy,ink)+T(gsx+14,gy+14,'ground station',{s:10})+T(8,14,'blue arc: satellite is in view of the station',{s:11,c:acc});
 h+='<g id="osat"></g><text id="ost" x="352" y="14" font-size="11" text-anchor="end" fill="'+mu+'"></text>';
 $('orb').innerHTML=h;
 orbit.s={lam:lam,th0:th0,cx:cx,cy:cy,Ro:Ro};
 if(!oraf)tick(0);else frame(os_);
}
function frame(t){var s=orbit.s;if(!s)return;var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches,ph=reduce?.5:(t/9000)%1,th=-s.th0+2*s.th0*ph,x=s.cx+s.Ro*Math.sin(th),y=s.cy-s.Ro*Math.cos(th),inv=Math.abs(th)<=s.lam,g=$('osat');if(!g)return;
 g.innerHTML=satIcon(x,y,inv?css('--acc'):css('--ink'),1);var tx=$('ost');if(tx){tx.textContent=inv?'in contact':'out of view';tx.setAttribute('fill',inv?css('--acc'):css('--mute'))}}
function tick(t){os_=t;frame(t);oraf=requestAnimationFrame(tick)}
var wins=null,wseed=5;
function ladder(){
 var s=MODELS[msel][1]*BITS[bsel]/32,K=g('k4'),D=g('d4'),R=g('r4');
 var cap=12*5*60*R/8,rows=[['One day of raw data D',D*1e6,css('--c0')],['Downlink capacity per day',cap,css('--c3')],['Model traffic over K rounds',K*2*s,css('--c1')],['One model, s',s,css('--acc')]];
 var X0=200,W=420,lo=0,hi=7.2,h='';
 function xl(v){return X0+Math.max(0,Math.log10(Math.max(v,1)))/hi*W}
 for(var e=0;e<=7;e++){var x=X0+e/hi*W;h+='<line x1="'+x+'" x2="'+x+'" y1="4" y2="128" stroke="'+css('--line')+'"/>'+T(x,146,['1 MB','10 MB','100 MB','1 GB','10 GB','100 GB','1 TB','10 TB'][e],{a:'middle',s:11})}
 rows.forEach(function(r,i){var y=10+i*30;h+=T(0,y+16,r[0],{s:12,c:css('--ink')})+'<rect x="'+X0+'" y="'+y+'" width="'+Math.max(2,xl(r[1])-X0)+'" height="22" fill="'+r[2]+'"/>'+T(Math.min(xl(r[1])+6,X0+W-70),y+16,fmtMB(r[1]),{s:12,c:css('--ink')})});
 $('lad').innerHTML=h;
}
function windows(){
 var U=g('u4'),s=MODELS[msel][1]*BITS[bsel]/32,t=s*8/U,r=rng(wseed*77);
 if(!wins||wins.seed!=wseed){wins=windowLengths(wseed);wins.seed=wseed}
 var X0=40,W=590,H=190,top=10,bot=160,ymax=Math.max(12,Math.ceil(t/2)*2+2),sy=function(v){return bot-(v/ymax)*(bot-top)};
 var h='';for(var v=0;v<=ymax;v+=ymax>30?10:2)h+='<line x1="'+X0+'" x2="'+(X0+W)+'" y1="'+sy(v)+'" y2="'+sy(v)+'" stroke="'+css('--line')+'"/>'+T(X0-6,sy(v)+4,v,{a:'end',s:11});
 var n=0;wins.forEach(function(w,i){var x=X0+8+i*(W-8)/16,ok=w>=t;if(ok)n++;h+='<rect x="'+x+'" y="'+sy(w)+'" width="'+((W-8)/16-8)+'" height="'+(bot-sy(w))+'" fill="'+(ok?css('--c1'):css('--mute'))+'" opacity="'+(ok?1:.45)+'"/>'+T(x+((W-8)/16-8)/2,bot+14,i+1,{a:'middle',s:10})});
 h+='<line x1="'+X0+'" x2="'+(X0+W)+'" y1="'+sy(t)+'" y2="'+sy(t)+'" stroke="'+css('--c0')+'" stroke-width="2.5" stroke-dasharray="6 4"/>'+T(X0+W,sy(t)-5,'time to receive the model: '+t.toFixed(1)+' s',{a:'end',s:11,c:css('--c0'),b:1})+T(8,12,'s',{s:10})+T(X0+W/2,H-2,'contact window number',{a:'middle',s:10});
 $('wnd').innerHTML=h;
 M2L4.windows={seed:wseed,lengths:wins.slice(),receiveSeconds:t,longEnough:n};show('dv-lab4-state',M2L4);
 $('wndt').textContent=n+' of 16 windows are long enough to deliver '+fmtMB(s)+' in one go at '+U+' Mbps (time needed '+t.toFixed(1)+' s).';
}
function vis(){window.ladder_ok=1;arch();constel();asym();orbit();ladder();windows()}
$('oh').oninput=orbit;$('oe').oninput=orbit;$('wnr').onclick=function(){wseed++;windows()};

function all(){lab1();lab2();lab3();lab4();gantt();lab5();lab6();vis()}
['d1','n1'].forEach(function(i){$(i).oninput=lab1});
['p2','t2'].forEach(function(i){$(i).oninput=lab2});
['p3','l3'].forEach(function(i){$(i).oninput=lab3});
$('mr').onclick=function(){mode='r';lab3()};$('mb').onclick=function(){mode='b';lab3()};$('mn').onclick=function(){seed++;lab3()};
['u4','r4','w4','k4','d4'].forEach(function(i){$(i).oninput=lab4});
$('m4').oninput=gantt;
['k5','g5'].forEach(function(i){$(i).oninput=lab5});$('cn').onclick=function(){s5++;lab5()};
['tg6','e6','q6'].forEach(function(i){$(i).oninput=lab6});
MODELS.forEach(function(x,i){var b=document.createElement('button');b.type='button';b.textContent=x[0]+' ('+x[1]+' MB)';b.onclick=function(){msel=i;lab4()};$('mbtn').appendChild(b)});
BITS.forEach(function(x,i){var b=document.createElement('button');b.type='button';b.textContent=x+'-bit';b.onclick=function(){bsel=i;lab4()};$('bbtn').appendChild(b)});
(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();
all();
if(window.matchMedia)matchMedia('(prefers-color-scheme:dark)').addEventListener('change',function(){all();predDraw();stuDraw()});
})();
initM2();

(function(){
function el(i){return document.getElementById(i)}
function J(i){var e=el(i);if(!e)return null;try{return JSON.parse(e.textContent)}catch(x){return null}}
function LC(out,watch,fn){var o=el(out);if(!o)return;var last=null,pend=false;
function run(){pend=false;var h=null;try{h=fn()}catch(x){h=null}if(h!=null&&h!==last){last=h;o.innerHTML=h}}
function sch(){if(!pend){pend=true;setTimeout(run,0)}}
(watch||[]).forEach(function(w){var e=typeof w==='string'?el(w):w;if(e)new MutationObserver(sch).observe(e,{childList:true,characterData:true,subtree:true,attributes:true})});run();return run}
function pc(x,d){return x==null?'–':(x*100).toFixed(d||0)+'%'}
function h1(x){return x==null?'never':(x<10?x.toFixed(1):Math.round(x))+' h'}
window.LCK={el:el,J:J,LC:LC,pc:pc,h1:h1};
})();

(function(){var K=window.LCK,LC=K.LC,J=K.J,el=K.el,pc=K.pc,h1=K.h1;

LC('lc-m2obs',['dv-obs-state'],function(){var s=J('dv-obs-state');if(!s)return null;
 if(s.M===1)return 'With one block, training waits for the whole download: '+s.downloadSeconds+' s of downloading, then '+s.trainSeconds+' s of training, '+s.sequential.toFixed(1)+' s in all.';
 var saved=1-s.overlapped/s.sequential;
 return 'With '+s.M+' blocks, training starts as soon as the first block arrives, after '+s.blockDownload.toFixed(1)+' s, so download and training finish after '+s.overlapped.toFixed(1)+' s instead of '+s.sequential.toFixed(1)+' s ('+Math.round(saved*100)+'% less). Each block trains for longer than the next one takes to arrive, so training never waits again, and adding blocks only shortens that first wait.';});
LC('lc-m2l5',['dv-lab5-state'],function(){var s=J('dv-lab5-state');if(!s)return null;var g=s.gaps,o=s.offsets,k=0,best=-1,first=Infinity,i;
 for(i=0;i<g.length;i++){var r=o[i]+g[i];if(r>best){best=r;k=i}if(r<first)first=r}
 return 'The server cannot aggregate until hour '+s.firstSynchronousAggregate.toFixed(1)+'. That is set by S'+(k+1)+': its first pass comes at hour '+o[k].toFixed(1)+' and its gap is '+g[k].toFixed(1)+' h, so its update returns last. The first update was back at hour '+first.toFixed(1)+', and an asynchronous server would already have applied '+s.asynchronousUpdatesByThen+' updates.';});

})();
</script>
</body>
</html>
'''
