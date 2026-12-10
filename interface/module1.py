"""Module 1: Federated learning basics

The whole lesson as one self-contained HTML document (text, charts, sliders and
quiz all run in the browser). It is shown by interface/fl_modules.py.
"""
TITLE = 'Module 1: Federated learning basics'

HTML = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Module 1: Federated Learning (FL) Basics – How local models become a global model</title>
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
<span class="tag">Module 1 of 8 · Live demo</span>
<h1>Federated learning (FL) basics: how local models become a global model</h1>
<p class="lede">Several satellites each hold their own images. They never share the images. Instead, each one trains a small model locally and sends only the model weights to a server, which averages them. Step through one round at a time and watch the shared model improve.</p>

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
<p class="cap" style="margin:0">The three levels follow Bloom’s Taxonomy. Read sections 1 to 4, then do the short activities at the end of this level.</p>
<ul>
<li><span class="bl">Remember</span><b>Define</b> client, server, weights, round and federated averaging, and <b>recall</b> the phases of a round in order.</li>
<li><span class="bl">Understand</span><b>Explain</b> in your own words why the data stays where it is, and <b>contrast</b> cross-silo, cross-device and satellite settings.</li>
</ul>
</section>
<section class="box sec obj" data-lv="2">
<h2>Intermediate goals</h2>
<p class="cap" style="margin:0">Use the preconfigured demo and labs. Each experiment asks for a prediction first, then shows what happened.</p>
<ul>
<li><span class="bl">Apply</span><b>Calculate</b> a satellite’s share n<sub>k</sub> / n and a weighted average, and <b>predict</b> how a setting changes a run before you <b>use</b> the demo to test it.</li>
<li><span class="bl">Analyze</span><b>Break down</b> the traffic formula into its factors, and <b>analyze</b> accuracy curves to work out which setting caused a difference.</li>
</ul>
</section>
<section class="box sec obj" data-lv="3">
<h2>Advanced goals</h2>
<p class="cap" style="margin:0">Build your own setup. The studio measures every run against the same criteria and explains what it sees.</p>
<ul>
<li><span class="bl">Create</span><b>Design</b> your own constellation and training plan, and <b>modify</b> the server’s aggregation rule in code.</li>
<li><span class="bl">Evaluate</span><b>Compare</b> your designs with the baseline on accuracy, speed, stability and cost, then <b>justify</b> your choice with evidence.</li>
</ul>
</section>

<nav class="nav" id="nav" aria-label="Module sections"></nav>

<section class="box sec" id="intro" data-lv="1">
<h2>Start here: what federated learning is and why it exists</h2>
<p style="margin:0 0 8px;font-size:15px"><b>Federated learning (FL)</b> trains one shared machine-learning model on data that is spread over many places, without gathering that data in one place. Each place is a <b>client</b>: a phone, a hospital or, here, a satellite. A client trains the model on its own data and sends back only what it learned, the model’s <b>weights</b> (the adjustable numbers inside it). A <b>server</b> combines the clients’ weights into one improved <b>global model</b>, by averaging them in proportion to how much data each client holds (federated averaging, or <b>FedAvg</b>), and sends it out for the next round. The raw data never leaves the client.</p>

<p class="cap" style="margin:8px 0 0">How the module is organized: the Beginner level (sections 1 to 4) shows why the data stays put and who takes part. The Intermediate level (sections 5 to 8) lets you run rounds yourself and work through the controls, the privacy leaks and the traffic bill. The Advanced level is a design studio where you build and judge your own setup.</p>
</section>

<section class="box sec" id="s1" data-lv="1">
<h2>1 The data problem: what one dataset cannot see</h2>
<h2 style="margin-top:0">First, how machine learning usually works</h2>
<div class="loop l3">
<div><b>A model</b>A function with adjustable numbers called weights. A neural network is the best-known kind. The demo in section 5 uses a tiny one: a straight-line classifier, which sorts points into two classes with a line, and has three weights.</div>
<div><b>Data</b>The examples the model learns from: labeled images, audio clips, sensor readings. For a satellite, a picture and what it shows.</div>
<div><b>Training</b>Adjusting the weights over many passes through the data until the model does a useful task well, such as spotting objects in images, transcribing speech or playing the board game Go. Using the finished model afterwards (inference) is one pass, and the weights stay fixed.</div>
</div>
<h2 style="margin-top:16px">A model can only learn what its data contains</h2>
<p class="cap" style="margin:0 0 8px">More and more varied data makes better models. Llama 3, a family of large language models from Meta, trained on about 15 trillion tokens (a token is a word or a piece of a word) against about 2 trillion for Llama 2, and the 8B version of Llama 3 (8 billion weights) beat the 70B version of Llama 2 (70 billion weights). Yet all the high-quality public English text there is comes to roughly 15 trillion tokens, while privately stored instant messages alone are estimated at about 650 trillion and stored emails at about 1,200 trillion. All of these are estimates, quoted only to compare scale.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<p class="cap" style="margin:0">A classic test uses handwritten digits from MNIST (the Modified National Institute of Standards and Technology database, a standard set of 70,000 digit images). Three clients each hold part of the data, with three digits missing from each. Red, struck-through digits are missing.</p>
<div class="dg" id="dg"></div>
<div class="ctl"><button type="button" id="ba" class="p">Each client trains alone</button><button type="button" id="bf">Train federated</button></div>
<div class="lc" id="lcbox-m1dg">
<p><span class="lk">Try</span>Click <b>Each client trains alone</b>, then <b>Train federated</b>, and compare them on the red digits each client was missing.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="dgo"></span></p>
<p><span class="lk">Takeaway</span>No client ever sees another client’s images, yet the federated model recognizes the digits each client was missing. What travels between the clients is knowledge carried in the weights, not data.</p>
</div>
<p class="cap"><b>The setup.</b> Three PyTorch models (PyTorch is a widely used Python library for building and training neural networks) are trained on MNIST, each missing three digits, then one federated model is trained for 3 rounds over the same three clients. The buttons switch which result is shown. <b>Why a model alone fails:</b> a model that never saw a digit learns never to predict it. The confusion matrix (a table counting how often each true digit is predicted as each digit) shows a missing 1 being labeled as a similar digit, often 2 or 8. <b>Why federated works:</b> the averaged model has, through the three clients, learned from all ten digits, so no column of its confusion matrix is empty.</p>
<script>(function(){var R=[[1,3,7],[2,5,8],[4,6,9],[]],h='';R.forEach(function(m,i){h+='<b>'+(i<3?'Client '+(i+1):'Together')+'</b>';for(var d=0;d<10;d++)h+='<span class="'+(m.indexOf(d)>=0?'no':'ok')+'">'+d+'</span>'});document.getElementById('dg').innerHTML=h;var o=document.getElementById('dgo'),a=document.getElementById('ba'),f=document.getElementById('bf');function s(x){a.className=x?'p':'';f.className=x?'':'p';o.textContent=x?'Alone, each model reaches about 65 to 70% on all ten digits but 0% on the digits it never saw. It learns never to predict them: a missing 1 is often labeled 2 or 8.':'Federated for 3 rounds, the same three clients reach about 96% on all digits, and 94 to 96% on the digits each one was missing. No client shared any images.'}a.onclick=function(){s(1)};f.onclick=function(){s(0)};s(1)})()</script>
</section>

<section class="box sec" id="s2" data-lv="1">
<h2>2 The idea: send the model to the data, not the data to the model</h2>
<div class="two">
<div>
<svg viewBox="0 0 360 220" role="img" aria-label="Centralized learning: three satellites send raw images to one server">
<defs><symbol id="sat" viewBox="-16 -10 32 20"><rect x="-5" y="-4" width="10" height="8" rx="1.5" fill="currentColor"/><rect x="-15" y="-3" width="8" height="6" fill="none" stroke="currentColor" stroke-width="1.4"/><rect x="7" y="-3" width="8" height="6" fill="none" stroke="currentColor" stroke-width="1.4"/></symbol>
<marker id="ar" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="var(--mute)"/></marker></defs>
<g stroke="var(--c0)" stroke-width="6" opacity=".35" stroke-linecap="round"><path d="M78 40L238 104"/><path d="M78 110L238 110"/><path d="M78 180L238 116"/></g>
<g fill="var(--c0)"><rect class="pk" width="9" height="9" x="-4" y="-4"><animateMotion dur="2.4s" repeatCount="indefinite" path="M78 40L238 104"/></rect><rect class="pk" width="9" height="9" x="-4" y="-4"><animateMotion dur="2.4s" begin=".8s" repeatCount="indefinite" path="M78 110L238 110"/></rect><rect class="pk" width="9" height="9" x="-4" y="-4"><animateMotion dur="2.4s" begin="1.6s" repeatCount="indefinite" path="M78 180L238 116"/></rect></g>
<g style="color:var(--ink)"><use href="#sat" x="22" y="26" width="56" height="28"/><use href="#sat" x="22" y="96" width="56" height="28"/><use href="#sat" x="22" y="166" width="56" height="28"/></g>
<rect x="238" y="84" width="96" height="52" rx="8" fill="var(--surf)" stroke="var(--ink)" stroke-width="1.5"/><text x="286" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">Ground server</text><text x="286" y="125" text-anchor="middle" font-size="11" fill="var(--mute)">trains on all data</text>
<text x="150" y="212" text-anchor="middle" font-size="12" fill="var(--c0)" font-weight="700">Raw images travel: huge, private</text>
</svg>
<p class="cap"><b>Centralized.</b> Every image is downlinked first. Satellite bandwidth is scarce, and the data may be sensitive.</p>
</div>
<div>
<svg viewBox="0 0 360 220" role="img" aria-label="Federated learning: server sends global model to satellites, satellites return trained weights">
<g stroke="var(--acc)" stroke-width="1.5" fill="none" marker-end="url(#ar)" marker-start="url(#ar)"><path d="M82 42L234 100"/><path d="M82 110L234 110"/><path d="M82 178L234 120"/></g>
<g fill="var(--acc)"><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M234 100L82 42" keyPoints="0;1;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="1;0;0" keyTimes="0;.5;1" calcMode="discrete"/></circle><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M234 110L82 110" keyPoints="0;1;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="1;0;0" keyTimes="0;.5;1" calcMode="discrete"/></circle><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M234 120L82 178" keyPoints="0;1;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="1;0;0" keyTimes="0;.5;1" calcMode="discrete"/></circle></g>
<g fill="var(--c1)"><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M82 42L234 100" keyPoints="0;0;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="0;1;1" keyTimes="0;.5;1" calcMode="discrete"/></circle><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M82 110L234 110" keyPoints="0;0;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="0;1;1" keyTimes="0;.5;1" calcMode="discrete"/></circle><circle class="pk" r="4.5"><animateMotion dur="5.2s" repeatCount="indefinite" path="M82 178L234 120" keyPoints="0;0;1" keyTimes="0;.5;1" calcMode="linear"/><animate attributeName="opacity" dur="5.2s" repeatCount="indefinite" values="0;1;1" keyTimes="0;.5;1" calcMode="discrete"/></circle></g>
<g style="color:var(--ink)"><use href="#sat" x="22" y="26" width="56" height="28"/><use href="#sat" x="22" y="96" width="56" height="28"/><use href="#sat" x="22" y="166" width="56" height="28"/></g>
<g fill="var(--surf)" stroke="var(--mute)"><rect x="6" y="58" width="34" height="16" rx="4" stroke-dasharray="3 2"/><rect x="6" y="128" width="34" height="16" rx="4" stroke-dasharray="3 2"/><rect x="6" y="198" width="34" height="16" rx="4" stroke-dasharray="3 2"/></g>
<g font-size="10" fill="var(--mute)" text-anchor="middle"><text x="23" y="70">data</text><text x="23" y="140">data</text><text x="23" y="210">data</text></g>
<rect x="234" y="84" width="100" height="52" rx="8" fill="var(--surf)" stroke="var(--ink)" stroke-width="1.5"/><text x="284" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">Ground server</text><text x="284" y="125" text-anchor="middle" font-size="11" fill="var(--mute)">averages weights</text>
<text x="230" y="210" text-anchor="middle" font-size="12" fill="var(--acc)" font-weight="700">Weights travel: small, no images</text>
</svg>
<p class="cap"><b>Federated.</b> Blue dots carry the global model from the server to the satellites first; then the green dots carry the trained weights back to the server. They take turns, as in a real round. The data stays in the dashed boxes.</p>
</div>
</div>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="loop">
<div><b>0 Initialize</b>The server creates the global model.</div>
<div><b>1 Send</b>It sends the model to the connected satellites.</div>
<div><b>2 Train locally</b>Each satellite trains on its own images.</div>
<div><b>3 Return</b>Each satellite sends its updated model back.</div>
<div><b>4 Aggregate</b>The server averages them into a new global model. Step 5: repeat 1 to 4 until it converges.</div>
</div>
<p class="cap" style="margin-top:10px"><b>Why averaging weights works at all.</b> Averaging the weights of two separately trained neural networks can give a model far worse than either, because their numbers need not line up. Starting every client from the same global model avoids that. Two MNIST models trained on different data from the same starting weights average into a model with a much lower loss than either of them, while two models trained from different random starting weights do not (McMahan et al., 2017). That is why step 1 sends every satellite the same global model in every round.</p>
<h2 style="margin-top:16px">Sending and receiving happen in turns, not at once</h2>
<p class="cap" style="margin:0 0 8px">In the standard version, federated averaging (FedAvg, which is also what the demo in section 5 runs), the server and the clients do not send and receive at the same time: a round runs in phases, and each phase waits for the one before it. A new phase can only start once all clients complete their computations, and FedAvg belongs to this <i>synchronous</i> class.</p>
<div class="loop l4">
<div><b>Phase 1: server sends</b>The server sends the current global model, only to the clients picked for this round. Nobody is uploading yet.</div>
<div><b>Phase 2: clients train</b>No communication at all. The server waits while each client works at its own speed.</div>
<div><b>Phase 3: clients return</b>Updates come back one by one. The server cannot aggregate until enough of them have arrived.</div>
<div><b>Phase 4: server aggregates</b>The new global model exists only now. Then the next round can start.</div>
</div>
<p class="cap" style="margin-top:10px"><b>A link can carry traffic both ways,</b> but within one round the algorithm sends first and receives later, which is why the animation above shows the two directions taking turns.</p>
<p class="cap"><b>The clients are not in lockstep with each other either.</b> They train for different lengths of time and finish at different moments, so a round lasts as long as the slowest client the server is willing to wait for. For very large populations, a round can start with extra clients and close once enough have reported, which drops the stragglers, the slowest clients.</p>
<p class="cap"><b>Satellites make the waiting much worse.</b> A satellite can only talk during a ground-contact window. In one worked example, one satellite with a late contact holds the first global FedAvg iteration back by more than nine hours. One remedy is <i>asynchronous</i> FL, such as FedAsync (a general-purpose asynchronous method) and FedSat (an asynchronous version of FedAvg designed for satellites): the server updates the global model whenever any update arrives, and satellites keep computing while offline. The price is stale updates and slower convergence. Another route: a satellite trains on the parts of the model it has already received while the remaining parts are still arriving. Modules 4 and 5 return to both ideas.</p>
<p class="cap" style="margin-top:10px">Cross-silo FL (the clients are organizations or data centers) has a few clients that are available every round; cross-device FL (the clients are phones and other small devices) has many clients that come and go. A satellite constellation sits in between: few clients, but each one is only reachable during a ground-contact window. By default the demo in section 5 selects every satellite every round; its Clients per round slider changes that, and Module 4 adds realistic contact windows.</p>
<h2 style="margin-top:16px">What federated learning changes, and when it fits</h2>
<p class="cap" style="margin:0 0 8px">FL reverses the direction of travel: the server sends the model to the data instead of collecting the data. It was invented for cases like the phone keyboard, where typed text should never leave the phone. The loop above walks through it. It fits best when three things hold:</p>
<div class="loop l3">
<div><b>Local data matters</b>The data on the device is more useful than any stand-in a server could hold. A satellite’s own images are the obvious example.</div>
<div><b>Privacy or size is a concern</b>The data is sensitive, or too large to move. Satellite imagery is large, and can be sensitive.</div>
<div><b>Labels are available</b>The client can tell what the right answer is. A keyboard learns it from what you type next. For a satellite image the label has to come from somewhere, which is a design question. The demos here sidestep it by giving every satellite labeled data.</div>
</div>
</section>

<section class="box sec" id="s3" data-lv="1">
<h2>3 The case against collecting the data</h2>
<h2 style="margin-top:0">Where the data is, and what machine learning has usually done about it</h2>
<p class="cap" style="margin:0 0 8px">Data is born on devices: a phone running an app, a car collecting sensor readings, a laptop keyboard, a smart speaker, a satellite camera. It is also born in many places at once: many devices running the same app, or several organizations producing data for the same task. The usual answer has been to copy all of it to one central server, in a data center or the cloud, and train there.</p>
<p class="cap" style="margin:0 0 8px">That works when the data already sits on a server, such as holiday photos or web-traffic analytics. It breaks down in healthcare, cars, finance and secure messaging, where the data cannot be moved, or where the data one holder has is not enough to train a good model. Three obstacles keep coming back: laws that restrict moving data, people’s expectation that some data never leaves their device, and sensors that produce more data than anyone can ship or store (taken one at a time below). A satellite constellation meets the third head-on: a camera can make more imagery than the radio link to the ground can carry, and Module 2 puts numbers on that.</p>
<div class="loop l3">
<div><b>Regulation</b>Laws such as the European Union’s General Data Protection Regulation (GDPR) and California’s Consumer Privacy Act (CCPA) restrict moving data, and can even stop one organization from pooling its own users’ data across regions.</div>
<div><b>User expectation</b>People expect sensitive input, like passwords typed on a keyboard, to stay on their device. That use case is why FL was invented.</div>
<div><b>Data volume</b>Cameras and other sensors produce more data than is practical or worthwhile to collect. Satellite imagery is the extreme case.</div>
</div>
<h2 style="margin-top:16px">What the whole system optimizes</h2>
<div class="f">min f(w) = Σ p_k · F_k(w),   k = 1 … N
min    = pick the w that makes f(w) as small as possible
Σ      = add up the terms for every client k
w      = the model's weights
N      = number of clients (devices, satellites)
F_k(w) = loss on client k's data (how wrong the model is)
p_k    = how much client k counts (in the demo, n_k / n)</div>
<p class="cap" style="margin-top:8px"><b>Why weight by data?</b> With p<sub>k</sub> = n<sub>k</sub>/n, f(w) is exactly the average loss over all n examples, which is what a server would minimize if it held the pooled data. Every example then counts once, whichever client stores it (McMahan et al., 2017). For example, three satellites holding 100, 50 and 200 images get shares of 100/350 ≈ 0.29, 50/350 ≈ 0.14 and 200/350 ≈ 0.57. Giving every client the same share, p<sub>k</sub> = 1/N, is also used. It counts every client once instead, so a small client has as much say as a large one. Either way the weight measures how much data a client has, not how good it is: a satellite with many mislabeled or cloud-covered images still gets a large vote.</p>
<h2 style="margin-top:16px">What gets hard next</h2>
<div class="loop l4">
<div><b>Statistical heterogeneity</b>Clients’ data is not identically distributed (non-IID, as described at the top). See Module 3.</div>
<div><b>Expensive communication</b>Slow links and limited contact. See section 8 and Modules 2, 4 and 5.</div>
<div><b>Systems heterogeneity</b>Different hardware, connectivity and power. See Module 6.</div>
<div><b>Privacy and security</b>Updates can still leak information, and a faulty or malicious client can send a harmful one, so extra protection may be needed. See section 7.</div>
</div>
<h2 style="margin-top:16px">The catch: the clients’ data is rarely alike</h2>
<p class="cap" style="margin:0 0 8px">Keeping raw data on the device is FL’s main privacy benefit, but the weights that come back are computed from that data and can still leak information (section 7). The second catch is statistical. In ordinary training the data is shuffled, so every batch (a small group of examples used for one training step) looks like a random sample of the whole: the data is <b>independent and identically distributed (IID)</b>. Federated clients are rarely like that. A hospital’s records reflect its region, a phone’s data reflects one person’s habits, and a satellite sees only the stretch of Earth under its orbit. Data that differs from client to client in this way is <b>non-IID</b>, and it is one of the main reasons federated training is harder than the usual kind. Here is what it does:</p>
<div class="loop l3">
<div><b>Updates disagree</b>Each client trains on its own skewed slice, so its update is biased toward what that client sees. Averaging updates that pull in different directions makes the global model zigzag instead of improving steadily.</div>
<div><b>Models drift</b>Each local model moves away from the global model and from the other clients’ models, and the more local training it does, the further it goes. This is called client drift.</div>
<div><b>Accuracy suffers</b>Even when training settles, the result is a compromise that is not best for any single client, and it is often less accurate than a model trained on pooled data (everyone’s data combined in one place).</div>
</div>
<p class="cap" style="margin:10px 0 0">Fixes exist, and each trades something away: more communication, more computation, or a little shared data. FedProx adds a penalty that keeps each client’s local model close to the global one. Other fixes pick or group clients so that each round is more representative, give every client a small shared public data set to train on as well, or have clients share what their models predict (knowledge distillation) instead of raw data. This module keeps the data IID on purpose, so the mechanics of a round stay clear. Module 3 makes it non-IID, shows the damage, and goes through the fixes.</p>
</section>

<section class="box sec" id="s4" data-lv="1">
<h2>4 Who takes part: silos, devices and satellites</h2>
<p class="cap" style="margin:0 0 8px">A working definition from the field: several clients solve a learning problem together under a coordinating server. Each client’s raw data stays put, and only focused updates meant for immediate aggregation are shared. The server coordinates but never sees raw data, and it is usually not one physical machine. There are two broad kinds. In cross-silo FL the clients are organizations or data centers, each holding a silo of data. In cross-device FL the clients are phones and Internet of Things (IoT) devices, meaning everyday objects and sensors with a network connection. A satellite constellation has features of both. Within either kind, clients can be alike (the same hardware) or very different (mixed hardware and connections).</p>
<div class="scroll"><table>
<tr><th>Difference</th><th>Cross-silo</th><th>Cross-device</th><th>A satellite constellation</th></tr>
<tr><td>Clients</td><td>Organizations or regional datacenters</td><td>Phones and IoT devices</td><td>Satellites owned by one operator</td></tr>
<tr><td>How many</td><td>Typically 2 to 100</td><td>Up to about 10¹⁰</td><td>Tens to hundreds</td></tr>
<tr><td>Availability</td><td>Almost always available</td><td>Only a fraction at any time</td><td>Predictable but intermittent contact</td></tr>
<tr><td>Reliability</td><td>Fairly reliable</td><td>5% or more drop out each round</td><td>Bursty link loss</td></tr>
<tr><td>Same client each round?</td><td>Yes, stateful</td><td>Usually a fresh sample</td><td>Yes, the same satellites</td></tr>
<tr><td>Main bottleneck</td><td>Compute or communication</td><td>Usually communication</td><td>Communication and onboard compute</td></tr>
</table></div>
<p class="cap">For scale, cross-device rounds involve 100s to 1000s of clients, 1000s of rounds, and 1 to 10 minutes per round.</p>
<div class="loop l4">
<div><b>Finance</b>Transaction data must stay in its region, yet is needed to train anti-money-laundering models.</div>
<div><b>Keyboards</b>Gboard, Google’s phone keyboard, trains across hundreds of millions of phones. A federated next-word model was reported 24% more accurate than the n-gram baseline (a model that predicts the next word from the few words before it).</div>
<div><b>Hospitals</b>The United Kingdom’s National Health Service (NHS) and the University of Oxford trained an early screener for COVID (coronavirus disease) on data from 130,000 patients.</div>
<div><b>Imaging</b>Intel and the University of Pennsylvania (Penn) set up 29 institutions to train brain-tumor detection without sharing patient data.</div>
</div>
</section>

<section class="box sec nw" id="bact" data-lv="1">
<h2>Recall and explain: check the Beginner level</h2>
<p class="cap" style="margin:0">Four short activities on sections 1 to 4. Nothing is graded or saved.</p>
<div class="act"><h3><span class="bl">Remember</span>Match each term to its definition</h3><div id="bmatch"></div></div>
<div class="act"><h3><span class="bl">Remember</span>Put the phases of one round in order</h3><div id="border"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Which setting does each description fit?</h3><div id="bcontrast"></div></div>
<div class="act"><h3><span class="bl">Understand</span>Explain it in your own words</h3>
<label for="bown" style="font-size:14px">A classmate asks: “Why do the satellites send weights instead of their images?” Write two or three sentences, then compare.</label>
<textarea id="bown" placeholder="Type your explanation here"></textarea>
<div class="ctl"><button type="button" id="bshow">Compare with a model answer</button></div>
<div id="bmodel" hidden>
<p style="font-size:14px;margin:10px 0 4px"><b>A model answer.</b> The images stay on the satellite that took them, because downlinking every image uses scarce bandwidth and the data may be sensitive. Each satellite trains the shared model on its own images and sends back only the weights, which are small and contain no images. The server averages those weights, so the global model learns from every satellite’s data without collecting it.</p>
<p class="cap" style="margin:0">Check your version against it:</p>
<div class="inl" style="flex-direction:column;align-items:flex-start">
<label><input type="checkbox"> I said the images never leave the satellite.</label>
<label><input type="checkbox"> I gave a reason: scarce bandwidth, or sensitive data.</label>
<label><input type="checkbox"> I said what the server does with the weights: it averages them into one global model.</label>
</div>
</div>
</div>
</section>
<p class="go" data-lv="1"><button type="button" class="p" data-go="2" data-jump>Continue to Intermediate: Apply &amp; Analyze →</button></p>

<div data-lv="2" id="demo">
<div class="grid">
<div class="box">
<h2 id="s5">5 Try a round: each satellite’s private data</h2>
<svg id="plot" viewBox="0 0 360 360" role="img" aria-label="Scatter plot of each satellite’s data with decision boundaries"></svg>
<div class="key">Circles are class A, diamonds are class B. Colour shows which satellite owns the point. The thick line is the global model’s boundary; dashed lines are local models.</div>
</div>

<div class="box">
<div class="steps" id="steps">
<div class="st">1 Send global</div><div class="st">2 Train locally</div><div class="st">3 Average</div>
</div>
<p class="say" id="say"></p>
<div class="stats">
<div><b id="sRound">0</b><span>rounds done</span></div>
<div><b id="sAcc">–</b><span>global accuracy</span></div>
<div><b id="sLoss">–</b><span>global loss</span></div>
</div>
<div class="ctl">
<button class="p" id="next">Next step</button>
<button id="round">Run a full round</button>
<button id="auto">Auto-play</button>
<button id="reset">Reset</button>
</div>
<div class="sl"><label for="K">Satellites K</label><input id="K" type="range" min="2" max="6" value="4"><output id="Ko">4</output></div>
<div class="sl"><label for="E">Local epochs E</label><input id="E" type="range" min="1" max="30" value="5"><output id="Eo">5</output></div>
<div class="sl"><label for="L">Learning rate η</label><input id="L" type="range" min="1" max="20" value="5"><output id="Lo">0.5</output></div>
<div class="sl"><label for="M">Clients/round m</label><input id="M" type="range" min="1" max="4" value="4"><output id="Mo">4</output></div>
<div class="sl"><label for="SC" title="2 local epochs in rounds 1 and 2, then 5">Epoch schedule</label><input id="SC" type="checkbox" style="justify-self:start;width:18px;height:18px"><output id="SCo">off</output></div>
<div class="key">The epoch schedule uses 2 local epochs in rounds 1 and 2, then 5. While it is on, it overrides the epochs slider.</div>
</div>
</div>

<div class="grid" style="margin-top:16px">
<div class="box">
<h2>What each satellite sends</h2>
<div class="scroll"><table id="tbl"></table></div>
<div class="f" id="formula"></div>
</div>
<div class="box">
<h2>Global accuracy by round</h2>
<svg id="chart" viewBox="0 0 360 200" role="img" aria-label="Line chart of global accuracy per round"></svg>
<div class="key">Accuracy is measured on a held-out set pooled from all satellites. The server never sees that data in a real system; here it only lets us check progress.</div>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
</div>
</div>
<div class="lc" id="lcbox-m1round">
<p><span class="lk">Try</span>Press <b>Next step</b> three times to see the three phases of one round, then <b>Run a full round</b> until the accuracy stops rising. Then set <b>Local epochs E</b> to 1 (or <b>Clients/round m</b> to 1), press <b>Reset</b> and compare how many rounds it takes.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m1round"></span></p>
<p><span class="lk">Takeaway</span>A round is send, train locally, average. Local training pulls each satellite’s line toward its own points, and the n<sub>k</sub>/n average pulls the lines back together. Repeating the loop reaches a line that works for every satellite’s data, and no data ever leaves a satellite.</p>
</div>
<div class="dv"><b>Developer view</b> <span class="cap">One round of FedAvg: local training, the server’s weighted average, and the random pick of satellites.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def train(w_global, data, epochs, lr):
    """Local training on one satellite: `epochs` passes of full-batch gradient descent,
    starting from the global weights. Only the returned weights leave the satellite."""
    X, y = data
    w = w_global.clone().requires_grad_(True)
    opt = torch.optim.SGD([w], lr=lr)
    for _ in range(epochs):
        opt.zero_grad()
        loss = torch.nn.functional.binary_cross_entropy_with_logits(X @ w, y)
        loss.backward()
        opt.step()
    return w.detach()

def aggregate(w_global, updates, sizes, dp=None, noise=None):
    """FedAvg: w_global = sum over picked satellites of (n_k / n) * w_k.
    With dp = {"C": ..., "sigma": ...}, each update (w_k - w_global) is first clipped
    to length C, and Gaussian noise with standard deviation sigma * C / m is added."""
    shares = torch.tensor(sizes, dtype=torch.float64) / sum(sizes)
    W = torch.stack(updates)
    if dp is None:
        return shares @ W
    delta = W - w_global
    factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)       # clip factor per satellite
    sd = dp["sigma"] * dp["C"] / len(updates)
    return w_global + shares @ (delta * factor[:, None]) + sd * torch.tensor([noise(), noise(), noise()])

def pick(K, m, r):
    """Pick m of the K satellites at random (a shuffle, then the first m)."""
    idx = list(range(K))
    for i in range(K - 1, 0, -1):
        j = math.floor(r() * (i + 1))
        idx[i], idx[j] = idx[j], idx[i]
    return idx[:m]

def evaluate(w, data):
    """Average log-loss and accuracy of weights w on (X, y)."""
    X, y = data
    q = torch.sigmoid(X @ w).clamp(1e-9, 1 - 1e-9)       # predicted chance of class B
    loss = torch.nn.functional.binary_cross_entropy(q, y)
    acc = ((q &gt; 0.5) == (y &gt; 0.5)).double().mean()
    return loss.item(), acc.item()</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-demo-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-demo-state"></pre></details><details><summary>Complete PyTorch file for this module: save it as module1_pytorch.py and run it</summary><pre>"""Module 1 in PyTorch: the same data, the same random picks and the same results
as the visualizations on the Module 1 page.

Run it with:  python module1_pytorch.py
Needs only PyTorch (pip install torch). Everything uses float64 so the numbers
match the page, which computes in JavaScript double precision.
"""
import math
import torch

torch.set_default_dtype(torch.float64)
SIZES = [40, 24, 60, 30, 46, 20]          # points held by satellites 1 to 6
W0 = [1.2, -1.4, 0.3]                     # the starting global weights (w1, w2, b)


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

def gauss_from(r):
    """Standard normal draws built from a uniform generator r."""
    def g():
        a = math.sqrt(-2 * math.log(1 - r()))
        return a * math.cos(6.2832 * r())
    return g


# --- data ---
def make_data(K, seed=7, sizes=None):
    """300 held-out test points, then n_k points for each of K satellites.
    Every point comes from the same two overlapping clouds, so the data is IID.
    Returns (test, clients); each is (X, y) with X columns (x, y, 1)."""
    R = rng(seed); gs = gauss_from(R)
    def points(n):
        rows, labels = [], []
        for _ in range(n):
            c = 0 if R() &lt; 0.5 else 1
            m = 1 if c else -1                 # class B sits near (1, 0.9), class A near (-1, -0.9)
            x = m + gs() * 0.9
            y = m * 0.9 + gs() * 0.9
            rows.append([x, y, 1.0]); labels.append(float(c))
        return torch.tensor(rows), torch.tensor(labels)
    test = points(300)
    clients = [points((sizes or SIZES)[k]) for k in range(K)]
    return test, clients


# --- model: logistic regression with three weights ---
def evaluate(w, data):
    """Average log-loss and accuracy of weights w on (X, y)."""
    X, y = data
    q = torch.sigmoid(X @ w).clamp(1e-9, 1 - 1e-9)       # predicted chance of class B
    loss = torch.nn.functional.binary_cross_entropy(q, y)
    acc = ((q &gt; 0.5) == (y &gt; 0.5)).double().mean()
    return loss.item(), acc.item()

def train(w_global, data, epochs, lr):
    """Local training on one satellite: `epochs` passes of full-batch gradient descent,
    starting from the global weights. Only the returned weights leave the satellite."""
    X, y = data
    w = w_global.clone().requires_grad_(True)
    opt = torch.optim.SGD([w], lr=lr)
    for _ in range(epochs):
        opt.zero_grad()
        loss = torch.nn.functional.binary_cross_entropy_with_logits(X @ w, y)
        loss.backward()
        opt.step()
    return w.detach()


# --- server ---
def aggregate(w_global, updates, sizes, dp=None, noise=None):
    """FedAvg: w_global = sum over picked satellites of (n_k / n) * w_k.
    With dp = {"C": ..., "sigma": ...}, each update (w_k - w_global) is first clipped
    to length C, and Gaussian noise with standard deviation sigma * C / m is added."""
    shares = torch.tensor(sizes, dtype=torch.float64) / sum(sizes)
    W = torch.stack(updates)
    if dp is None:
        return shares @ W
    delta = W - w_global
    factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)       # clip factor per satellite
    sd = dp["sigma"] * dp["C"] / len(updates)
    return w_global + shares @ (delta * factor[:, None]) + sd * torch.tensor([noise(), noise(), noise()])

def pick(K, m, r):
    """Pick m of the K satellites at random (a shuffle, then the first m)."""
    idx = list(range(K))
    for i in range(K - 1, 0, -1):
        j = math.floor(r() * (i + 1))
        idx[i], idx[j] = idx[j], idx[i]
    return idx[:m]

def epochs_for(schedule, E, rnd):
    """The optional epoch schedule: 2 local epochs in rounds 1 and 2, then 5."""
    return (2 if rnd &lt; 2 else 5) if schedule else E


# --- a whole run: global accuracy after each round ---
def simulate(K=4, m=4, E=5, lr=0.5, rounds=15, schedule=False, dp=None, noise_seed=123, sizes=None, rule=None):
    """rule(w_global, updates, sizes) can replace FedAvg, as in the Advanced design studio."""
    test, clients = make_data(K, 7, sizes)
    w = torch.tensor(W0)
    history = [evaluate(w, test)[1]]
    r = rng(99); noise = gauss_from(rng(noise_seed))
    for t in range(rounds):
        picked = pick(K, m, r)
        updates = [train(w, clients[k], epochs_for(schedule, E, t), lr) for k in picked]
        sizes_t = [len(clients[k][1]) for k in picked]
        if rule is None:
            w = aggregate(w, updates, sizes_t, dp, noise)
        else:                                               # design studio: clip, apply the rule, add noise
            if dp is not None:
                delta = torch.stack(updates) - w
                factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)
                updates = list(w + delta * factor[:, None])
            new_w = rule(w.clone(), updates, sizes_t)
            if dp is not None:
                sd = dp["sigma"] * dp["C"] / len(updates)
                new_w = new_w + sd * torch.tensor([noise(), noise(), noise()])
            w = new_w
        history.append(evaluate(w, test)[1])
    return history


# --- aggregation rules offered in the design studio ---
def rule_fedavg(w_global, updates, sizes):
    return (torch.tensor(sizes, dtype=torch.float64) / sum(sizes)) @ torch.stack(updates)

def rule_mean(w_global, updates, sizes):
    return torch.stack(updates).mean(dim=0)

def rule_median(w_global, updates, sizes):
    W = torch.stack(updates).sort(dim=0).values
    n = len(updates); mid = n // 2
    return W[mid] if n % 2 else (W[mid - 1] + W[mid]) / 2


# --- measures used in the tables ---
def first_at(history, target):
    """Rounds needed to first reach an accuracy (None if never)."""
    return next((i for i, a in enumerate(history) if a &gt;= target), None)

def jump(history):
    """Average change between consecutive rounds once the first climb is over (from round 6)."""
    if len(history) &lt; 8:
        return None
    return sum(abs(history[i] - history[i - 1]) for i in range(6, len(history))) / (len(history) - 6)

def traffic(model_mb, clients, fraction, rounds, layers=1.0, returned=1.0):
    """Traffic for a federated run, in MB."""
    out = model_mb * layers            # sent to each picked client
    back = out * returned              # returned by each picked client
    per = out + back                   # per client, per round
    return {"out": out, "back": back, "per": per, "total": per * clients * fraction * rounds}


# --- section 7, integrity: three ways to combine one weight ---
def robust_rules(values, sizes, trim=1):
    """Combine one weight reported by every satellite in three ways."""
    v = torch.tensor(values, dtype=torch.float64)
    n = torch.tensor(sizes, dtype=torch.float64)
    fedavg = (n / n.sum()) @ v                  # weighted by n_k / n
    median = torch.quantile(v, 0.5)             # with an even count: mean of the two middle values
    kept = v.sort().values[trim:len(values) - trim]
    trimmed = kept.mean()                       # drop `trim` values at each end
    return fedavg.item(), median.item(), trimmed.item()
def reported_w1(bad, value):
    """w1 from each of six satellites after one round of section 5; the last `bad` send `value`."""
    test, clients = make_data(6)
    honest = [train(torch.tensor(W0), c, 5, 0.5)[0].item() for c in clients]
    return honest[:6 - bad] + [value] * bad
if __name__ == "__main__":
    pct = lambda a: f"{a * 100:.1f}%"
    h = simulate()                                            # section 5 defaults: K=4, m=4, E=5, lr=0.5
    print("Section 5 demo, accuracy by round:", [pct(a) for a in h])
    base = simulate(K=6, m=6, rounds=30)                      # section 7, no noise
    one = simulate(K=6, m=6, rounds=30, dp={"C": 0.5, "sigma": 10.0})
    avg = sum(simulate(K=6, m=6, rounds=30, dp={"C": 0.5, "sigma": 10.0}, noise_seed=5000 + i * 37)[30] for i in range(20)) / 20
    print("Section 7 privacy: no noise", pct(base[30]), "| this one draw", pct(one[30]), "| average of 20 draws", pct(avg))
    print("Section 8 bandwidth:", traffic(53, 100, 0.2, 10))
    for E in (1, 5, 20):
        h = simulate(E=E)
        print(f"Experiment E={E}: final {pct(h[15])}, rounds to 90%: {first_at(h, 0.9)}, change between rounds: {jump(h) * 100:.1f} points")
    print("Studio, median rule:", pct(simulate(rule=rule_median)[15]))
    print("Section 7 integrity, one bad satellite sending 10:", [round(x, 3) for x in robust_rules(reported_w1(1, 10.0), SIZES)])
</pre></details></div>
</div>
<section class="box sec" id="s5b" data-lv="2" style="margin-top:16px">
<h2>What the symbols and controls in this demo mean</h2>
<p class="cap" style="margin:0 0 6px"><b>One round, written out.</b> This is exactly what the demo does each time you press Run a full round:</p>
<div class="f">for each round:
  1. the server picks m of the K satellites at random
  2. it sends each picked satellite the current global weights w_global
  3. satellite k starts from w_global and takes E gradient steps
     (step size η) on its own n_k points, giving w_k
  4. each picked satellite sends w_k back
  5. the server sets  w_global = Σ (n_k / n) · w_k
     (the sum runs over the picked satellites; n = their total n_k)</div>
<p class="cap"><b>What to look for.</b> After <i>Train locally</i>, each dashed line has moved toward what that satellite’s own points prefer, so the weights in the table differ from satellite to satellite. After <i>Average</i>, the new global line sits among them, pulled most by the satellites with the largest shares (satellite 3 by default, with 39% of the points). Then set Local epochs to 1 and see how many rounds it takes to pass 80%. Satellites K and Clients/round m change who takes part and each satellite’s share. They barely change where the accuracy settles, because every satellite draws from the same distribution. With m below K the curve is jumpier from round to round, because each round follows only the few satellites picked, and their small datasets pull the line in slightly different directions. They matter more in Module 3, where the satellites’ data differs.</p>
<p class="cap" style="margin:0 0 8px"><b>The model.</b> So everything runs in your browser, each satellite trains a three-number model: logistic regression with weights w = (w₁, w₂, b), where b is the bias that shifts the line. For a point at position (x, y) it predicts the chance of class B as 1 / (1 + e<sup>−(w₁x + w₂y + b)</sup>), where e ≈ 2.718 is Euler’s number. The straight line on the plot is where that chance is 50%, so changing w moves the line.</p>
<p class="cap"><b>The data.</b> Satellite k holds n<sub>k</sub> points drawn from two overlapping clouds: class A centred near (−1, −0.9) and class B near (1, 0.9), each with spread 0.9. Satellites 1 to 6 hold 40, 24, 60, 30, 46 and 20 points; those sizes are chosen so the shares differ. Every satellite draws from the same distribution, which is what IID (independent and identically distributed) means; Module 3 changes that. Accuracy is measured on 300 further points from the same distribution that nobody trains on.</p>
<div class="scroll" style="margin-top:8px"><table class="wrap">
<tr><th>Symbol or control</th><th>Meaning</th></tr><tr><td>n<sub>k</sub></td><td>How many data points (in the real setting, images) satellite k holds.</td></tr><tr><td>n</td><td>The total of n<sub>k</sub> over the satellites picked this round.</td></tr><tr><td>Share n<sub>k</sub> / n</td><td>Satellite k’s weight in the average. Twice the data means twice the say.</td></tr><tr><td>w<sub>k</sub></td><td>The three weights satellite k sends back after training locally.</td></tr><tr><td>w_global</td><td>The new global weights: the sum of (n<sub>k</sub> / n) · w<sub>k</sub> over the picked satellites.</td></tr><tr><td>Satellites K</td><td>How many clients exist, 2 to 6.</td></tr><tr><td>Local epochs E</td><td>One epoch is one pass of gradient descent over the satellite’s n<sub>k</sub> points. Here each pass uses all the points at once, so E epochs means E weight updates.</td></tr><tr><td>Learning rate η</td><td>The step size: each update is w ← w − η · (average gradient). The slider runs 0.1 to 2.0. A step that is too large overshoots the low point of the loss, so the loss bounces instead of falling, and one that is too small is slow. This toy’s loss is gentle, so even 2.0 shows no visible overshoot: a larger η mainly reaches the plateau in fewer rounds. Clear bouncing needs a step many times larger than the slider allows. If the global loss rises and falls from round to round, that is usually the choice of satellites (clients per round m below K), not the step size.</td></tr><tr><td>Clients/round m</td><td>How many of the K satellites are picked at random each round. The ratio m / K is the fraction picked.</td></tr><tr><td>Epoch schedule</td><td>2 local epochs in rounds 1 and 2, then 5.</td></tr><tr><td>Local loss, global loss</td><td>Average log-loss (cross-entropy) over a set of points; lower is better. Local loss uses that satellite’s own data. Global loss uses the 300 test points.</td></tr><tr><td>Global accuracy</td><td>The share of the 300 test points the global line classifies correctly.</td></tr>
</table></div>
<p class="cap"><b>One independent check.</b> Because the two clouds overlap, even the best possible straight line is right only about 93% of the time: the cloud centres are 2.69 apart with spread 0.9, which gives a ceiling of Φ(1.49) ≈ 93.3% (Φ is the standard normal cumulative distribution function: the share of a bell curve that lies below a point 1.49 standard deviations above its centre). The global curve levels off around 93 to 94%, as that ceiling predicts. With 300 test points, expect about ±1.5 points of sampling noise.</p>
</section>
<section class="box sec" id="s6" data-lv="2" style="margin-top:16px">
<h2>6 Tuning: who trains, for how long, and how results are combined</h2>
<p class="cap" style="margin:0 0 8px">Federated learning adds knobs that ordinary training does not have. Most of them are controlled on the server.</p>
<div class="loop l4">
<div><b>Client selection</b>With a handful of clients, use all of them every round. With millions of phones, pick a few hundred, at most a few thousand, per round; adding more has diminishing returns. Random choice is the common default.</div>
<div><b>Client configuration</b>The server sends settings along with the model each round: local epochs, learning rate, anything the client needs to train or evaluate. Settings can change from round to round.</div>
<div><b>Aggregation</b>Federated averaging (FedAvg) is the baseline. Others improve on it in some settings. FedAdam applies the Adam optimizer, which adapts the step size of each weight, on the server. FedMedian takes the median of each weight across clients instead of the mean, so one extreme client counts for less. <span style="white-space:nowrap">q-FedAvg</span> gives clients with higher loss more weight, aiming for a more even accuracy across clients.</div>
<div><b>Client-side processing</b>Each client can pre-process data, control its local training, and post-process the weights before sending them back.</div>
</div>
<p class="cap">Example: rounds 1 and 2 train 2 local epochs and round 3 onward trains 5. With 10 clients, picking 60% samples 6 per round, and client-side evaluation can be switched off. The demo in section 5 has matching controls: <b>Clients per round</b> and <b>Epoch schedule</b>. Cyclic training is another option, where the model visits one client after another; it is useful but, strictly speaking, not federated learning.</p>
</section>

<section class="box sec nw" id="lab" data-lv="2" style="margin-top:16px">
<h2>Guided experiments: predict, run, compare</h2>
<p class="cap" style="margin:0">These use the same simulation as section 5, with 4 satellites and 15 rounds. Only the setting named in each experiment changes.</p>
<div class="act"><h3><span class="bl">Apply</span>Calculate the average by hand</h3>
<div class="inl qn"><label for="q1">Satellites 1 to 4 hold 40, 24, 60 and 30 points and all four are picked. What share does Satellite 3 get, to the nearest percent?</label><input id="q1" type="number" step="1" inputmode="decimal"> % <button type="button" id="q1b">Check</button></div>
<p class="cap" id="q1f" role="status"></p>
<div class="inl qn"><label for="q2">Two satellites report the weight w₁. Satellite A (60 points) sends 2.0 and Satellite B (20 points) sends 1.0. What is the global w₁?</label><input id="q2" type="number" step="0.01" inputmode="decimal"> <button type="button" id="q2b">Check</button></div>
<p class="cap" id="q2f" role="status"></p>
</div>
<div class="act"><h3><span class="bl">Apply</span><span class="bl">Analyze</span>Change one setting and explain the result</h3>
<div class="inl"><label for="labp">Setting to vary</label><select id="labp"><option value="E">Local epochs E: 1, 5 or 20</option><option value="lr">Learning rate η: 0.1, 0.5 or 2.0</option><option value="m">Clients per round m: 1, 2 or 4 of 4</option></select></div>
<p style="font-size:14px;margin:10px 0 0"><b>Predict first.</b> <span id="labq"></span></p>
<div class="inl" id="labopts" role="radiogroup" aria-label="Your prediction"></div>
<div class="ctl"><button type="button" class="p" id="labrun">Run the three settings</button></div>
<p class="cap noc" id="labmsg" role="status"></p>
<div id="labout" hidden>
<div class="two" style="margin-top:10px">
<div><svg id="labc" viewBox="0 0 360 200" role="img" aria-label="Line chart of global accuracy by round for the three settings"></svg><div class="lg" id="labl"></div></div>
<div><div class="scroll"><table class="wrap" id="labtbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="labver" role="status"></p></div>
</div>
<p class="cap"><b>Why.</b> <span id="labwhy"></span></p>
<p class="cap est" style="margin:2px 0 0;font-style:italic">Not exact: one simulated run on a toy problem, shown to illustrate a trend.</p>
</div>
</div>
<div class="act"><h3><span class="bl">Analyze</span>Break the result down into its causes</h3><div id="bill"></div></div>
<div class="dv"><b>Developer view</b> <span class="cap">A whole run without drawing, and the two measures in the table.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def simulate(K=4, m=4, E=5, lr=0.5, rounds=15, schedule=False, dp=None, noise_seed=123, sizes=None, rule=None):
    """rule(w_global, updates, sizes) can replace FedAvg, as in the Advanced design studio."""
    test, clients = make_data(K, 7, sizes)
    w = torch.tensor(W0)
    history = [evaluate(w, test)[1]]
    r = rng(99); noise = gauss_from(rng(noise_seed))
    for t in range(rounds):
        picked = pick(K, m, r)
        updates = [train(w, clients[k], epochs_for(schedule, E, t), lr) for k in picked]
        sizes_t = [len(clients[k][1]) for k in picked]
        if rule is None:
            w = aggregate(w, updates, sizes_t, dp, noise)
        else:                                               # design studio: clip, apply the rule, add noise
            if dp is not None:
                delta = torch.stack(updates) - w
                factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)
                updates = list(w + delta * factor[:, None])
            new_w = rule(w.clone(), updates, sizes_t)
            if dp is not None:
                sd = dp["sigma"] * dp["C"] / len(updates)
                new_w = new_w + sd * torch.tensor([noise(), noise(), noise()])
            w = new_w
        history.append(evaluate(w, test)[1])
    return history

def first_at(history, target):
    """Rounds needed to first reach an accuracy (None if never)."""
    return next((i for i, a in enumerate(history) if a &gt;= target), None)

def jump(history):
    """Average change between consecutive rounds once the first climb is over (from round 6)."""
    if len(history) &lt; 8:
        return None
    return sum(abs(history[i] - history[i - 1]) for i in range(6, len(history))) / (len(history) - 6)</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-lab-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-lab-state"></pre></details></div>
</section>
<section class="box sec" id="s7" data-lv="2">
<h2>7 Privacy: federated learning is not private by default</h2>
<p class="cap" style="margin:0 0 8px">Keeping raw data on the device is data minimization. The model updates that leave the device can still leak information, so FL is usually paired with privacy-enhancing technologies (PETs). The attacker may be a client, the server or a third party.</p>
<p class="cap" style="margin:0 0 4px"><b>Why updates can leak at all.</b> A model update is computed from the client’s data, so it is a function of that data. The three attacks below ask for progressively more.</p>
<div class="loop l3">
<div><b>Membership inference</b>This attack works out whether one exact record was in the training data. The attacker holds a candidate record and checks how the model responds to it. Models tend to be more confident on examples they were trained on, and that gap gives the answer away. Membership can itself be sensitive: the attack has been run on hospital discharge records. Satellite example: learning that a particular site’s images were used in training could reveal that someone imaged that site.</div>
<div><b>Attribute inference</b>This attack recovers facts about the training data that the model was never meant to learn: not whether record X is in, but what kind of data a client has. Research shows that in collaborative learning, a participant who sees the updates can infer that another participant’s photos include people wearing glasses, even though the model was trained to predict gender. Satellite example: an observer of a cloud-detection model’s updates might learn that a satellite mostly images coastline.</div>
<div><b>Reconstruction</b>This attack rebuilds the data itself. In one study a malicious server rebuilt a client’s images with surprisingly good quality. A well-known example, “Deep Leakage from Gradients”, recovered images pixel by pixel and text token by token from shared gradients.</div>
</div>
<p class="cap" style="margin-top:10px"><b>What attack studies show, and their limits.</b></p>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li><b>Membership inference on a finished model.</b> The classic study attacked a model only through its prediction outputs (black box) and did not involve federated training. Leakage grew with the number of output classes: on purchase data, attack precision rose from 0.51 with 2 classes to 0.94 with 100, where 0.5 is chance. Overfitting, where a model fits its training examples so closely that it does worse on new ones, raised it too, but it is not the only cause. Differentially private training would protect against this attack by construction, possibly at a cost in accuracy.</li>
<li><b>Attribute inference in collaborative learning.</b> This study targeted federated-style training directly. In FedAvg the attacker sees only the average of the updates, and the attacks still worked, though they weakened as participants were added (an AUC of about 0.8 with 12 participants in one test; AUC, the area under the receiver operating characteristic (ROC) curve, is the chance that the attacker ranks a true case above a false one, so 0.5 is guessing and 1.0 is perfect). Secure aggregation alone does not stop these attacks, since the attacker only needs the aggregate.</li>
<li><b>Gradient inversion.</b> This attack starts from the gradient of a single step on a small batch: up to 8 images of up to 64 × 64 pixels in the tests. FedAvg with several local steps was not analyzed. What stopped the attack: noise large enough to cut accuracy on CIFAR-100 (a standard set of 60,000 small colour photos in 100 classes; CIFAR stands for the Canadian Institute For Advanced Research) from 76.3% to 45.3%, 8-bit quantization (each number stored in 8 bits instead of 32; 53.7%), or zeroing more than about 20% of the gradient entries. 16-bit precision did not help.</li>
</ul>
<p class="cap" style="margin-top:10px">Three design principles limit exposure: <b>focused collection</b> (devices report only what the computation needs), <b>ephemeral reports</b> (the server never keeps per-device reports) and <b>only-in-aggregate</b> (engineers can only see the combined result).</p>
<h2 style="margin-top:16px">Differential privacy: clip, then add noise</h2>
<p class="cap" style="margin:0 0 8px">Differential privacy (DP) answers one question: could an observer tell whether a particular client took part? Imagine training one model on everyone’s data and a second with Alice’s client removed. DP guarantees the two results are nearly indistinguishable, so nothing in the result reveals whether Alice was there. How nearly is set by a number, ε (epsilon).</p>
<div class="f">A training procedure A is (ε, δ)-differentially private if, for any two datasets
D and D′ that differ by one client, and any set S of possible outcomes:

    P( A(D) ∈ S )  ≤  e^ε · P( A(D′) ∈ S ) + δ</div>
<p class="cap">Smaller ε means more privacy; at ε = 0 the two outcomes would be identically distributed. δ is a tiny allowed probability that the guarantee fails. For FL the natural unit is a whole client (“user-level” DP), a stronger promise than protecting one record, because a client holds many records. DP hides one client’s contribution. It does not hide facts that are true of the whole population, which is also what the model is supposed to learn.</p>
<p class="cap" style="margin:8px 0 0">Two ingredients make the promise possible. <b>Clipping</b> caps how much any one client’s update can change the result, which bounds its sensitivity, the most one client can change the result. <b>Noise</b> is then calibrated to that cap so the output looks statistically the same with or without any one client. Here is the central-DP recipe, step by step:</p>
<div class="loop">
<div><b>1 Update</b>Each client computes Δ<sub>k</sub> = w<sub>k</sub> − w_global: how far local training moved its weights.</div>
<div><b>2 Clip</b>If the size of Δ<sub>k</sub> is above C, shrink Δ<sub>k</sub> to size C. Now no client can move the model by more than C.</div>
<div><b>3 Average</b>The server combines the clipped updates, as in FedAvg.</div>
<div><b>4 Add noise</b>Gaussian (bell-curve) noise with standard deviation σ · C / m is added, where σ (sigma) is the noise multiplier you choose, C is the clip size from step 2, and m is how many clients were averaged. (A common variant writes z · S / the expected clients per round, where z is the noise multiplier and S the clip size, and caps each client’s weight at 1.)</div>
<div><b>5 Account</b>Real systems then compute ε from σ, the share of clients sampled each round, and the number of rounds (a “moments accountant”, a method for adding up the privacy spent over many rounds). The demo skips this step.</div>
</div>
<div class="loop l3">
<div><b>Why clip first</b>Without the clip, one client could send an enormous update and no fixed amount of noise would hide it. Noise has to be sized against a known maximum.</div>
<div><b>What it costs</b>The noise on the average shrinks as m grows, which is why DP suits many clients. For moderate privacy budgets, without a sufficiently large dataset, the noise can cause a large drop in accuracy.</div>
<div><b>Real numbers</b>A language model was trained over 763,430 users, about 5,000 per round, and reached ε ≈ 4.6 (δ = 10<sup>−9</sup>) with top-1 accuracy (how often the model’s single best next-word guess is right) of 17.49% against 17.62% without privacy. With 10<sup>8</sup> users the same noise gives ε ≈ 1.2. With enough users, privacy costs extra computation rather than accuracy. The same algorithm on a face-attribute task with up to 30 participants never converged; thousands of participants are needed.</div>
</div>
<p class="cap" style="margin-top:8px">Six satellites is therefore a harsh case, which makes the effect easy to see in the demo below.</p>
<h3 class="sub">Where the noise can be added</h3>
<div class="loop l3">
<div><b>Central DP</b>Clients send clipped updates; the server adds noise to the aggregate. Best accuracy, but you must trust the server not to look at individual updates first.</div>
<div><b>Local DP</b>Each client clips and adds noise before anything leaves. No trusted server is needed, but noise is added once per client instead of once in total, so it takes far more clients, or a weaker ε, to reach the same accuracy.</div>
<div><b>Secure aggregation</b>Another privacy-enhancing technique. Clients mask their updates cryptographically so the server can compute the sum but cannot read any single update. The sum itself can still leak, so it is usually combined with DP.</div>
</div>
<h2 style="margin-top:16px">What does privacy cost? Try it</h2>
<div class="two">
<div>
<div class="sl w"><label for="C7">Clip norm C</label><input id="C7" type="range" min="1" max="20" value="5"><output id="C7o">0.5</output></div>
<div class="sl w"><label for="S7">Noise multiplier σ</label><input id="S7" type="range" min="0" max="40" value="20"><output id="S7o">10.0</output></div>
<div class="ctl"><button type="button" id="nd">New noise draw</button></div>
<p class="key">C is the largest size a satellite’s update may have (the update is w<sub>k</sub> − w_global, three numbers, and its size is its length). σ is the noise multiplier: the noise added to the average has standard deviation σ × C ÷ m, with m = 6 here. The gray curve is plain FedAvg with no clip or noise. The bold curve is the average of 20 different noise draws; the thin dashed one is a single draw, which can land far from the average (press New noise draw to see another).</p>
<div class="stats" style="margin-top:14px">
<div><b id="a7">–</b><span>accuracy at round 30, no noise</span></div>
<div><b id="m7">–</b><span>average over 20 noise draws (lowest to highest)</span></div>
<div><b id="d7">–</b><span>this one noise draw</span></div>
<div><b id="n7">–</b><span>noise standard deviation added per round</span></div>
<div><b id="r7">–</b><span>rounds for the average to reach 80%</span></div>
</div>
</div>
<div>
<svg id="c7" viewBox="0 0 360 200" role="img" aria-label="Line chart of global accuracy over 30 rounds with and without clipping and noise"></svg>
<div class="lg" id="l7"></div>
</div>
</div>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<div class="lc" id="lcbox-m1dp">
<p><span class="lk">Try</span>Set <b>σ</b> to 0 and drag <b>C</b> down to see clipping on its own. Then raise <b>σ</b> step by step and watch the bold average and the spread of single draws. Press <b>New noise draw</b> to see how much one run can vary.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m1dp"></span></p>
<p><span class="lk">Takeaway</span>σ sets how strong the privacy guarantee is, and C sets how big the noise is in the model’s own units, because the noise added is σ·C/m. A small clip keeps the noise small but slows learning. With only m = 6 satellites, strong privacy costs accuracy; it becomes cheap only when thousands of clients share the noise.</p>
</div>
<p class="cap">Simplified central DP on the same six satellites: each update is clipped to norm C, the weighted average is taken, then Gaussian noise with standard deviation σ·C/6 is added. A small C slows learning on its own, and a large σ makes the curve jump around. This shows the trade-off, not a guarantee. No privacy budget ε is computed, a single noise draw is one random outcome (the average of 20 is shown too), and the demo weights each satellite by n<sub>k</sub> / n while sizing the noise as if each counted 1/6. The standard recipe caps every client’s weight at 1 so the sensitivity stays bounded; with equal weights its noise is σ · C / m, the form used here, but weighting by n<sub>k</sub> / n is a different estimator. So σ is a teaching dial rather than a calibrated privacy setting. Privacy enhancements often cost utility, and noisy training converges more slowly, typically needing 50 or more rounds.</p>
<div class="dv"><b>Developer view</b> <span class="cap">The same average with clipping and noise, and the run it is used in.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def aggregate(w_global, updates, sizes, dp=None, noise=None):
    """FedAvg: w_global = sum over picked satellites of (n_k / n) * w_k.
    With dp = {"C": ..., "sigma": ...}, each update (w_k - w_global) is first clipped
    to length C, and Gaussian noise with standard deviation sigma * C / m is added."""
    shares = torch.tensor(sizes, dtype=torch.float64) / sum(sizes)
    W = torch.stack(updates)
    if dp is None:
        return shares @ W
    delta = W - w_global
    factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)       # clip factor per satellite
    sd = dp["sigma"] * dp["C"] / len(updates)
    return w_global + shares @ (delta * factor[:, None]) + sd * torch.tensor([noise(), noise(), noise()])

def simulate(K=4, m=4, E=5, lr=0.5, rounds=15, schedule=False, dp=None, noise_seed=123, sizes=None, rule=None):
    """rule(w_global, updates, sizes) can replace FedAvg, as in the Advanced design studio."""
    test, clients = make_data(K, 7, sizes)
    w = torch.tensor(W0)
    history = [evaluate(w, test)[1]]
    r = rng(99); noise = gauss_from(rng(noise_seed))
    for t in range(rounds):
        picked = pick(K, m, r)
        updates = [train(w, clients[k], epochs_for(schedule, E, t), lr) for k in picked]
        sizes_t = [len(clients[k][1]) for k in picked]
        if rule is None:
            w = aggregate(w, updates, sizes_t, dp, noise)
        else:                                               # design studio: clip, apply the rule, add noise
            if dp is not None:
                delta = torch.stack(updates) - w
                factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)
                updates = list(w + delta * factor[:, None])
            new_w = rule(w.clone(), updates, sizes_t)
            if dp is not None:
                sd = dp["sigma"] * dp["C"] / len(updates)
                new_w = new_w + sd * torch.tensor([noise(), noise(), noise()])
            w = new_w
        history.append(evaluate(w, test)[1])
    return history</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-dp-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-dp-state"></pre></details></div>
<h2 style="margin-top:16px">Integrity: a satellite can also send a bad update</h2>
<p class="cap" style="margin:0 0 8px">Privacy asks what an update reveals. Integrity asks whether an update can be trusted. The server sees only the weights, not how they were made, so it cannot tell a careful update from a wrong one. A wrong update can come from an attacker, or from a fault. The usual name for arbitrary misbehaviour, <b>Byzantine</b>, comes from faults in distributed systems, which can produce any output at all (Kairouz et al., 2021). A satellite whose memory is corrupted, for example by a radiation-induced bit flip, can send an update as arbitrary as a malicious one.</p>
<div class="loop l3">
<div><b>Data poisoning</b>The client trains honestly, but on mislabeled or doctored data, so its update teaches the wrong thing.</div>
<div><b>Model poisoning</b>The client sends crafted weights directly. An untargeted attack tries to ruin accuracy. A targeted one, a <em>backdoor</em>, keeps the main task working but adds a hidden rule, such as giving images that carry a certain pattern the attacker’s label. An attacker selected in a single round can make the global model immediately reach 100% accuracy on its backdoor task, by scaling its update so that it replaces the average (model replacement; Bagdasaryan et al., 2020).</div>
<div><b>Why the average is fragile</b>FedAvg is a weighted sum, so a client that can send any numbers can move the result anywhere. No rule that combines the updates as a weighted sum can survive even one such client (Blanchard et al., 2017).</div>
</div>
<p class="cap" style="margin-top:10px"><b>Robust aggregation</b> replaces the average with a rule that ignores extreme values. The <b>coordinate-wise median</b> takes the median of each weight across clients, and the <b>trimmed mean</b> drops the largest and smallest values of each weight and averages the rest (Yin et al., 2018). <b>Krum</b> keeps the single update that sits closest to its nearest neighbours (Blanchard et al., 2017). The figure below applies the first two to one weight.</p>
<div class="two">
<div>
<div class="sl w"><label for="bz1">Bad satellites</label><input id="bz1" type="range" min="0" max="3" step="1" value="1"><output id="bz1o">1</output></div>
<div class="sl w"><label for="bz2">Value they send</label><input id="bz2" type="range" min="-20" max="20" step="0.5" value="10"><output id="bz2o">10</output></div>
<svg id="bzfig" viewBox="0 0 560 205" role="img" aria-label="Number line of the weight w1 each satellite sends, and where the average, the median and the trimmed mean land"></svg>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
</div>
<div>
<div class="lc" id="lcbox-m1bz">
<p><span class="lk">Try</span>Drag <b>Value they send</b> from 2 to 20 with one bad satellite and watch the three rules. Then raise <b>Bad satellites</b> to 2 and to 3.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="bzv"></span></p>
<p><span class="lk">Takeaway</span>The average has no limit: one satellite can drag it as far as it likes. The median and the trimmed mean ignore extreme values, but only while the bad satellites are few enough. Dropping one value at each end fails with 2 bad satellites out of 6, and the median fails with 3, half of them.</p>
</div>
<p class="cap"><b>Reading the figure.</b> The dots are the weight w<sub>1</sub> that each of six satellites sends after one round of section 5’s demo (K = 6, E = 5, η = 0.5), coloured as in that demo. The bad satellites, taken from S6 downwards, send the value you choose instead; a value off the scale is drawn as an arrow at the edge. The shaded band is the range of the honest values. The median of six values is the mean of the middle two, and the trimmed mean drops one value at each end and averages the other four. Real rules work the same way on every weight of the model.</p>
</div>
</div>
<p class="cap" style="margin-top:10px"><b>What robust rules cost.</b> Their guarantees hold only under assumptions about the learning problem that are often not met, and several of them have done little against crafted model poisoning in federated learning (Fang et al., 2020; Kairouz et al., 2021). They are not sums, so they do not combine easily with secure aggregation, which was designed to compute sums (Kairouz et al., 2021). They also assume that honest updates look alike, which non-IID data (Module 3) does not guarantee. The clip in the differential-privacy recipe above helps too, because it caps how far any one update can move the model.</p>
<div class="dv"><b>Developer view</b> <span class="cap">Three ways to combine one weight, and the honest values they start from.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def robust_rules(values, sizes, trim=1):
    """Combine one weight reported by every satellite in three ways."""
    v = torch.tensor(values, dtype=torch.float64)
    n = torch.tensor(sizes, dtype=torch.float64)
    fedavg = (n / n.sum()) @ v                  # weighted by n_k / n
    median = torch.quantile(v, 0.5)             # with an even count: mean of the two middle values
    kept = v.sort().values[trim:len(values) - trim]
    trimmed = kept.mean()                       # drop `trim` values at each end
    return fedavg.item(), median.item(), trimmed.item()

def reported_w1(bad, value):
    """w1 from each of six satellites after one round of section 5 (K = 6, E = 5, lr = 0.5).
    The last `bad` satellites send `value` instead."""
    test, clients = make_data(6)
    honest = [train(torch.tensor(W0), c, 5, 0.5)[0].item() for c in clients]
    return honest[:6 - bad] + [value] * bad</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-bz-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-bz-state"></pre></details></div>
</section>

<section class="box sec" id="s8" data-lv="2">
<h2>8 Bandwidth: what a federated run costs to move</h2>
<p class="cap" style="margin:0 0 8px">Every round moves a model to each chosen client and an update back. Even a small model adds up fast. Sizes are in megabytes (MB), gigabytes (GB, 1,000 MB) and terabytes (TB, 1,000 GB). Link speeds are in megabits per second (Mbps), and one byte is 8 bits, so a 53 MB model is 424 megabits.</p>
<div class="f">total traffic = (model sent + update returned) × clients × fraction chosen per round × rounds</div>
<div class="two" style="margin-top:12px">
<div>
<p class="key" style="margin:0 0 6px">Example models: Pythia-14M is a small open language model with 14 million weights; MobileNetV3 is a compact image-classification network built for phones; ResNet50 is a 50-layer image-classification network.</p>
<div class="ctl" style="margin:0 0 4px"><button type="button" data-ms="53">Pythia-14M, 53 MB</button><button type="button" data-ms="22">MobileNetV3, 22 MB</button><button type="button" data-ms="98">ResNet50, 98 MB</button></div>
<div class="ctl" style="margin:0 0 6px"><button type="button" data-p="53,2,100,1,100,100">2 clients, 1 round</button><button type="button" data-p="53,100,50,1000,100,100">100 clients, half per round, 1000 rounds</button></div>
<div class="sl w"><label for="MS">Model size (MB)</label><input id="MS" type="number" min="1" max="5000" value="53" style="width:100%;font:inherit;padding:4px 6px"><output id="MSo"></output></div>
<div class="sl w"><label for="N8">Clients</label><input id="N8" type="range" min="2" max="1000" value="2"><output id="N8o">2</output></div>
<div class="sl w"><label for="FR">Chosen per round</label><input id="FR" type="range" min="10" max="100" step="10" value="100"><output id="FRo">100%</output></div>
<div class="sl w"><label for="RD">Rounds</label><input id="RD" type="range" min="1" max="1000" value="1"><output id="RDo">1</output></div>
<div class="sl w"><label for="LY">Layers communicated</label><input id="LY" type="range" min="10" max="100" step="5" value="100"><output id="LYo">100%</output></div>
<div class="sl w"><label for="RT">Returned update size</label><input id="RT" type="range" min="5" max="100" step="5" value="100"><output id="RTo">100%</output></div>
</div>
<div>
<div class="f" id="calc" style="margin-top:0"></div>
<div class="stats" style="margin-top:14px">
<div><b id="tot8">–</b><span>total traffic</span></div>
<div><b id="per8">–</b><span>per client, per round</span></div>
<div><b id="tm8">–</b><span>per satellite, per round, on Module 2’s links</span></div>
</div>
</div>
</div>
<div class="lc" id="lcbox-m1bw">
<p><span class="lk">Try</span>Click <b>2 clients, 1 round</b>, then <b>100 clients, half per round, 1000 rounds</b>. Swap in <b>ResNet50</b>, then lower <b>Layers communicated</b> and <b>Returned update size</b> to see which change saves the most.</p>
<p class="lc-live" aria-live="polite"><span class="lk">What you’re seeing</span><span class="lc-now" id="lc-m1bw"></span></p>
<p><span class="lk">Takeaway</span>Traffic is a product of its factors, so halving any one of them halves the total. The model travels twice for every chosen client in every round, which makes model size and the number of rounds the big levers. For a satellite, the slow uplink that carries the model up, not the downlink, is what takes the time.</p>
</div>
<p class="cap">Check: a 53 MB model, 2 clients, all chosen, 1 round gives (53 + 53) × 2 = 212 MB. The time line uses Module 2’s example links: 15 Mbps to send the model up to a satellite and 111 Mbps for its update to come down. Model sizes for MobileNetV3 and ResNet50 are the ones used in Module 2.</p>
<p class="cap"><b>What the sliders mean.</b> <i>Model size</i> is the size of the weights in MB. <i>Clients</i> is the total cohort, not the number picked. <i>Chosen per round</i> is the share picked each round. <i>Rounds</i> is how many times the loop runs. <i>Layers communicated</i> is the share of the model that travels in each direction, as when only some layers change (pre-trained models). <i>Returned update size</i> is what comes back as a share of what went out (sparsification, quantization). The two percentage sliders are what-ifs you choose, not measured values; for example, going from 32-bit to 8-bit numbers would be 25%.</p>
<p class="cap"><b>How far to trust the totals and times.</b> The totals are arithmetic, not measurements, and they ignore protocol overhead and retransmitted packets. The time line is size × 8 ÷ link rate, using 15 Mbps up to a satellite and 111 Mbps down. Real links lose packets and vary, which Module 2 covers.</p>
<p class="cap est" style="margin:2px 0 8px;font-style:italic">Not exact: shown to illustrate a trend.</p>
<p class="cap"><b>A note on directions.</b> In FL, “upload” means client to server. For a satellite that is the satellite-to-ground downlink, the faster direction here (111 Mbps), while the model the server sends out travels on the slower ground-to-satellite uplink (about 15 Mbps, with 5.2 times the packet loss). On phones, upload is usually the slow side. In satellite FL, these figures suggest the broadcast of the model is the more constrained leg.</p>
<div class="loop l2">
<div><b>Sparsification</b>Send only the biggest changes. Keep the k largest-magnitude entries of the update (top-k) and treat the rest as zero, so you transmit just those values and their positions. It tends to save more late in training, when more entries are small. It is one way to shrink each round’s message, but tricks borrowed from data-center training, such as carrying the dropped error into later rounds, can go stale in FL because a client may not be picked again for a long time. A constellation is the friendly case: the same satellites take part round after round (section 4), so a satellite can keep the part of its update it did not send and add it to its next one. This <em>error feedback</em> is what lets aggressive top-k work in data-center training (Stich et al., 2018), and top-k needs it because the cut is biased: entries just below it would otherwise never be sent (Karimireddy et al., 2019).</div>
<div><b>Quantization</b>Use fewer bits per number. Weights are usually 32-bit floating-point numbers (floats), so storing each in 8 bits makes the update 4 times smaller, and in 4 bits, 8 times smaller (simple arithmetic). Substantial quantization (for example 4 bits) has been reported to work without losing accuracy on EMNIST (Extended MNIST, a data set of handwritten letters and digits). It does not combine freely with everything: standard secure aggregation and DP noise were not designed for quantized values, so combining them is still open research.</div>
<div><b>Pre-trained models</b>Start from a model that already fits the task and train only part of it, so only the parts that change need to travel. A LoRA (low-rank adaptation) example: one 1024 × 1024 weight matrix has 1,048,576 values, but rank-8 adapters B (1024 × 8) and A (8 × 1024) have 16,384, which is 64× fewer to train and send. The catch: averaging A and B separately is not the same as averaging their product B·A, which adds “cross-term noise”. Methods such as FLoRA (federated LoRA, which stacks the clients’ adapters instead of averaging them) and FFA-LoRA (Federated Freeze A LoRA, which freezes A so that only B is trained and averaged) fix that.</div>
<div><b>More local training</b>Run several epochs on each client before sending, so fewer rounds, and fewer transfers, are needed. The warning: with too many epochs, each client’s model drifts toward its own data and the average can get worse. Whether that happens depends on how different the clients’ data are, which Module 3 revisits with non-IID data. The epoch schedule in section 5 is a mild version: few epochs first, more later. More local work can cut the number of rounds sharply. In <em>FedSGD</em>, the baseline, each client takes one gradient step on all its data per round (one epoch, no mini-batches). FedAvg adds two knobs: E passes over the local data and mini-batches of size B, so a client makes u = E·n<sub>k</sub>/B updates per round. Training a small convolutional network on MNIST to 99% accuracy takes 626 rounds with FedSGD and 18 with FedAvg at E = 20 and B = 10, about 35 times fewer. On a pathological non-IID split, where most clients hold only two digits, the same setting takes 173 rounds against FedSGD’s 483, only 2.8 times fewer (McMahan et al., 2017).</div>
</div>
<div class="dv"><b>Developer view</b> <span class="cap">The traffic formula behind the calculator.</span><details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def traffic(model_mb, clients, fraction, rounds, layers=1.0, returned=1.0):
    """Traffic for a federated run, in MB."""
    out = model_mb * layers            # sent to each picked client
    back = out * returned              # returned by each picked client
    per = out + back                   # per client, per round
    return {"out": out, "back": back, "per": per, "total": per * clients * fraction * rounds}</pre></details><details><summary>JavaScript that runs on this page</summary><pre id="dv-bw-code"></pre></details><details><summary>Live values (they update as you interact)</summary><pre id="dv-bw-state"></pre></details></div>
</section>

<p class="go" data-lv="2"><button type="button" class="p" data-go="3" data-jump>Continue to Advanced: Evaluate &amp; Create →</button></p>

<section class="box sec nw" id="studio" data-lv="3">
<h2><span class="bl">Create</span>Design studio: build your own federated setup</h2>
<p class="cap" style="margin:0 0 4px">Choose the satellites, their data, the training plan and the server’s rule, then run it. Every run is added to the comparison below and judged against the same baseline: 4 satellites, all picked, 5 local epochs, η = 0.5, 15 rounds, plain FedAvg.</p>
<div class="two">
<div>
<div class="sl w"><label for="stK">Satellites K</label><input id="stK" type="range" min="2" max="6" value="4"><output id="stKo">4</output></div>
<p class="cap" style="margin:8px 0 0">Points each satellite holds (5 to 200):</p>
<div class="inl" id="stSizes"></div>
<div class="sl w"><label for="stM">Clients/round m</label><input id="stM" type="range" min="1" max="4" value="4"><output id="stMo">4</output></div>
<div class="sl w"><label for="stE">Local epochs E</label><input id="stE" type="range" min="1" max="30" value="5"><output id="stEo">5</output></div>
<div class="sl w"><label for="stL">Learning rate η</label><input id="stL" type="range" min="1" max="20" value="5"><output id="stLo">0.5</output></div>
<div class="sl w"><label for="stR">Rounds</label><input id="stR" type="range" min="1" max="40" value="15"><output id="stRo">15</output></div>
</div>
<div>
<div class="inl"><label for="stRule">Server’s rule</label><select id="stRule"><option value="fedavg">FedAvg: weighted by n_k / n</option><option value="mean">Unweighted mean</option><option value="median">Median of each weight</option><option value="custom">Your own code (below)</option></select></div>
<div class="inl"><label><input type="checkbox" id="stDP"> Clip each update and add noise (privacy)</label></div>
<div class="sl w"><label for="stC">Clip norm C</label><input id="stC" type="range" min="1" max="20" value="5" disabled><output id="stCo">0.5</output></div>
<div class="sl w"><label for="stS">Noise multiplier σ</label><input id="stS" type="range" min="0" max="40" value="10" disabled><output id="stSo">5.0</output></div>
<div class="inl"><label for="stName">Name this run</label><input id="stName" type="text" maxlength="30" placeholder="for example: fewer rounds"></div>
<div class="ctl"><button type="button" class="p" id="stRun">Run and add to comparison</button><button type="button" id="stClear">Clear my runs</button></div>
<p class="cap" id="stmsg" role="status"></p>
</div>
</div>
</section>

<section class="box sec nw" id="st-eval" data-lv="3">
<h2><span class="bl">Evaluate</span>Judge your designs against a goal</h2>
<div class="inl"><label for="stGoal">Goal</label><select id="stGoal"><option value="cheap">Cheapest: at least 90% final accuracy with the fewest model transfers</option><option value="private">Private and cheap: noise σ of 5 or more, at least 90% final accuracy, fewest model transfers</option></select></div>
<p class="cap" style="margin:8px 0 0">Criteria: <b>accuracy</b> at the last round, <b>speed</b> (rounds to pass 90%), <b>stability</b> (average change between rounds after round 5) and <b>cost</b> (model transfers = 2 × m × rounds, one out and one back per picked satellite).</p>
<div class="two" style="margin-top:10px">
<div><svg id="stc" viewBox="0 0 360 200" role="img" aria-label="Line chart of global accuracy by round for the baseline and your runs"></svg><div class="lg" id="stl"></div></div>
<div id="stnotes" style="font-size:14px">Run a design to see how it compares.</div>
</div>
<div class="scroll" style="margin-top:10px"><table class="wrap" id="sttbl"></table></div>
<p style="font-size:14px;margin:10px 0 0" id="stbest" role="status"></p>
<p class="cap est" style="margin:6px 0 0;font-style:italic">Not exact: simulated runs on a toy problem with one fixed data draw. Runs with noise report the average of 20 noise draws.</p>
<div class="act"><h3><span class="bl">Evaluate</span>Justify your choice</h3>
<p class="cap" style="margin:0">Pick the design you would recommend and defend it. Nothing is saved; use the button to collect your table and reasoning as text you can copy.</p>
<label for="stW1" style="font-size:14px;display:block;margin-top:8px"><b>Claim.</b> Which design would you choose for this goal?</label><textarea id="stW1"></textarea>
<label for="stW2" style="font-size:14px;display:block;margin-top:8px"><b>Evidence.</b> Which numbers in the table support it?</label><textarea id="stW2"></textarea>
<label for="stW3" style="font-size:14px;display:block;margin-top:8px"><b>Reasoning.</b> Why did your change have that effect, and would it still hold if each satellite’s data were different?</label><textarea id="stW3"></textarea>
<div class="ctl"><button type="button" id="stSum">Collect my runs and reasoning as text</button></div>
<textarea id="stSumOut" readonly hidden style="min-height:150px" aria-label="Summary of your runs and reasoning"></textarea>
</div>
</section>

<section class="box sec nw" id="st-code" data-lv="3">
<h2><span class="bl">Create</span>Write your own aggregation rule</h2>
<p class="cap" style="margin:0">This is the body of the function the server calls once per round. Edit it, choose “Your own code” as the server’s rule above, and run. It runs only in your browser.</p>
<div class="ctl" style="margin-top:8px"><button type="button" data-ex="fedavg">Start from FedAvg</button><button type="button" data-ex="half">Example: half-step server</button><button type="button" data-ex="big">Example: largest satellite only</button></div>
<label for="stCode" class="cap" style="display:block;margin-top:8px">function (globalW, updates) {</label>
<textarea id="stCode" class="code" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p class="cap" style="margin:4px 0 0">}</p>
<div class="dv"><b>Developer view</b> <span class="cap">How the studio runs a design, and the rule and values of your latest run. Your own rule is written in JavaScript; in PyTorch, pass a function as <code>rule</code>.</span>
<details open><summary>PyTorch equivalent (gives the same results as this page)</summary><pre>def simulate(K=4, m=4, E=5, lr=0.5, rounds=15, schedule=False, dp=None, noise_seed=123, sizes=None, rule=None):
    """rule(w_global, updates, sizes) can replace FedAvg, as in the Advanced design studio."""
    test, clients = make_data(K, 7, sizes)
    w = torch.tensor(W0)
    history = [evaluate(w, test)[1]]
    r = rng(99); noise = gauss_from(rng(noise_seed))
    for t in range(rounds):
        picked = pick(K, m, r)
        updates = [train(w, clients[k], epochs_for(schedule, E, t), lr) for k in picked]
        sizes_t = [len(clients[k][1]) for k in picked]
        if rule is None:
            w = aggregate(w, updates, sizes_t, dp, noise)
        else:                                               # design studio: clip, apply the rule, add noise
            if dp is not None:
                delta = torch.stack(updates) - w
                factor = torch.clamp(dp["C"] / delta.norm(dim=1), max=1.0)
                updates = list(w + delta * factor[:, None])
            new_w = rule(w.clone(), updates, sizes_t)
            if dp is not None:
                sd = dp["sigma"] * dp["C"] / len(updates)
                new_w = new_w + sd * torch.tensor([noise(), noise(), noise()])
            w = new_w
        history.append(evaluate(w, test)[1])
    return history

def rule_fedavg(w_global, updates, sizes):
    return (torch.tensor(sizes, dtype=torch.float64) / sum(sizes)) @ torch.stack(updates)

def rule_mean(w_global, updates, sizes):
    return torch.stack(updates).mean(dim=0)

def rule_median(w_global, updates, sizes):
    W = torch.stack(updates).sort(dim=0).values
    n = len(updates); mid = n // 2
    return W[mid] if n % 2 else (W[mid - 1] + W[mid]) / 2</pre></details>
<details><summary>JavaScript that runs on this page</summary><pre id="dv-st-code"></pre></details>
<details><summary>Rule used by the latest run</summary><pre id="dv-st-rule"></pre></details>
<details><summary>Live values of the latest run</summary><pre id="dv-st-state"></pre></details></div>
</section>

<section class="box sec" id="keypoints" style="margin-top:16px">
<h2>Key points</h2>
<ul class="cap" style="margin:4px 0 0;padding-left:20px">
<li>In federated learning the data stays where it is. Each client trains locally and sends only weights, and the server averages them, giving a client with more data (n<sub>k</sub> / n) more say.</li>
<li>Clients’ data is rarely alike. When it is not IID (independent and identically distributed), local models drift toward their own data and the average can be worse than pooled training. This module keeps the data IID so the mechanics stay clear, and Module 3 breaks that on purpose.</li>
<li>A round runs in phases: the server sends, the clients train, the clients return, the server aggregates. Sending and receiving do not happen at once, and the slowest client sets the pace of a synchronous round.</li>
<li>Updates can still leak information. Clipping each update and adding noise (differential privacy) limits that, at a cost in accuracy that is largest when few clients take part.</li>
<li>Traffic is (model sent + update returned) × clients × fraction chosen × rounds. Smaller updates, fewer layers and fewer rounds all cut it.</li>
<li>The main knobs are which clients take part, how many local epochs they run, and how results are combined. More local epochs make each round more productive but can pull each client toward its own data, which Module 3 explores.</li>
</ul>
</section>

<section class="box q" id="quiz" style="margin-top:16px">
<h2>Check your understanding: all levels</h2>
<p id="qscore" role="status" style="font-size:13px;color:var(--mute);margin:0 0 6px"></p>
<div class="q2">
<div><b>1.</b> <span class="bl">Understand</span>One satellite holds twice as many images as another. In FedAvg, how much does its trained model count in the average?</div>
<button type="button" data-m="Not quite. FedAvg weights each client by its share of the data, n_k / n, so a larger dataset pulls the average harder. Try the Satellites slider and watch the Share column.">The same as the other one</button>
<button type="button" data-m="Right. The weight is n_k / n, so twice the images means twice the influence. That is also why one satellite with lots of skewed data can drag the global model, which Module 3 explores.">Twice as much, in proportion to its data</button>
<button type="button" data-m="Not quite. The server starts with a global model but learns nothing on its own: it only averages what the satellites send back.">Not at all, only the server’s model counts</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>2.</b> <span class="bl">Remember</span>In differential privacy for FL, what does clipping do?</div>
<button type="button" data-m="Not quite. Clipping does not remove anyone from training; it shrinks each client’s update to a maximum size.">It removes clients whose updates look suspicious</button>
<button type="button" data-m="Right. Capping each update bounds how much any single client can change the result, and that bound is what lets the noise be set to hide any one client.">It caps how much one client’s update can change the result</button>
<button type="button" data-m="Not quite. That is what sparsification and quantization do (section 8). Clipping is about limiting sensitivity, not size on the wire.">It compresses updates to save bandwidth</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>3.</b> <span class="bl">Apply</span>A 53 MB model goes to 100 clients, 20% are chosen each round, and an update of the same size comes back. Total traffic after 10 rounds?</div>
<button type="button" data-m="Not quite. 2,120 MB is one round: 53 × 2 × 100 × 0.2. Multiply by the 10 rounds.">2,120 MB</button>
<button type="button" data-m="Right. 53 × 2 × 100 × 0.2 × 10 = 21,200 MB, about 21 GB.">21,200 MB</button>
<button type="button" data-m="Not quite. 106,000 MB forgets that only 20% of the clients are chosen each round.">106,000 MB</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>4.</b> <span class="bl">Understand</span>The satellites’ data is not alike (not IID). What can go wrong with plain averaging?</div>
<button type="button" data-m="Not quite. Identifying the sender is not the issue. The problem is what the updates contain.">The server can no longer tell which satellite sent which update</button>
<button type="button" data-m="Not quite. Averaging does not cancel differences in the data. Each local model moves toward its own data, and the average of those can sit away from what is best for everyone.">Nothing, because averaging always cancels out the differences</button>
<button type="button" data-m="Right. This is the catch of non-IID data. This module keeps the data IID so the mechanics stay clear, and Module 3 breaks that on purpose.">Local models drift toward their own data, so the average can be worse than pooled training</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>5.</b> <span class="bl">Remember</span>In a synchronous round, what sets how long the round takes?</div>
<button type="button" data-m="Right. The server cannot average until the updates it is waiting for have arrived, so the slowest client sets the pace.">The slowest client the server waits for</button>
<button type="button" data-m="Not quite. Clients do not copy each other. The server waits for the updates it needs, so a fast client does not shorten the round.">The fastest client, because the others copy its result</button>
<button type="button" data-m="Not quite. The server holds no training data in this setup. The time depends on the clients and the links.">The size of the server’s own dataset</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>6.</b> <span class="bl">Analyze</span>With differential privacy, when is the accuracy cost largest?</div>
<button type="button" data-m="Not quite. The noise added to the average has standard deviation σ × C ÷ m, where m is the number of clients, so more clients means less noise. Try the demo with a different m in mind.">When many clients take part</button>
<button type="button" data-m="Right. The noise on the average is σ × C ÷ m, so fewer clients (a smaller m) means more noise on the average, and each client’s update is a bigger part of the result.">When few clients take part</button>
<button type="button" data-m="Not quite. The noise on the average is σ × C ÷ m, so it depends on how many clients are averaged.">It is the same whatever the number of clients</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>7.</b> <span class="bl">Analyze</span>Everything else stays the same and the fraction of clients chosen each round goes from 20% to 40%. What happens to the total traffic?</div>
<button type="button" data-m="Not quite. Traffic is (model sent + update returned) × clients × fraction chosen × rounds, so the fraction is a direct multiplier.">It stays the same, because the model size has not changed</button>
<button type="button" data-m="Not quite. The fraction doubled, from 0.2 to 0.4, so the traffic doubles. It does not grow by 20 percentage points of itself.">It goes up by about 20%</button>
<button type="button" data-m="Right. Traffic is proportional to the fraction chosen, so 0.4 instead of 0.2 means twice as many transfers per round.">It doubles</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
<div class="q2" style="margin-top:14px">
<div><b>8.</b> <span class="bl">Evaluate</span>A team must halve the traffic of a run whose satellites all hold similar (IID) data, and wants to keep the final accuracy. Which change is easiest to defend?</div>
<button type="button" data-m="Not quite. The learning rate changes how fast the model learns, but it does not appear in the traffic formula, so the traffic stays the same.">Halve the learning rate</button>
<button type="button" data-m="Right. Traffic is proportional to the fraction chosen, so it halves. With IID data the accuracy settles in about the same place, although the curve is jumpier from round to round. With non-IID data this would be harder to defend, which Module 3 shows.">Pick half as many satellites each round</button>
<button type="button" data-m="Not quite. Clipping and noise protect privacy. They do not shrink what is sent, and they cost accuracy.">Add clipping and noise to every update</button>
<p class="fb" role="status" style="min-height:44px;margin:10px 0 0;font-size:14px"></p>
</div>
</section>


<script>
/* quiz handler is in the main script */
</script>
<p class="key" style="margin-top:16px">Next: Module 2, the case against downloading all the satellite data (choose it from the module list at the top of the page)</p>
</main>
<script>
(function(){
function rng(a) {
  /* Seeded random numbers, so every visitor sees the same data and the same picks. */
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    var t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}
function gaussFrom(r) {
  return function () { return Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(6.2832 * r()); };
}
var SZ = [40, 24, 60, 30, 46, 20], COL = ['--c0', '--c1', '--c2', '--c3', '--c4', '--c5'];
var $ = function (i) { return document.getElementById(i); };

function mkData(K, seed, sizes) {
  /* Build the data: 300 held-out test points, then n_k points for each of K satellites.
     Every point comes from the same two overlapping clouds, so the data is IID. */
  var R = rng(seed), gs = gaussFrom(R);
  function pt() {
    var c = R() < 0.5 ? 0 : 1, m = c ? 1 : -1;            // class B sits near (1, 0.9), class A near (-1, -0.9)
    return { x: m + gs() * 0.9, y: m * 0.9 + gs() * 0.9, c: c };
  }
  var test = [], cl = [], i, j;
  for (i = 0; i < 300; i++) test.push(pt());
  for (i = 0; i < K; i++) {
    var d = [], n = sizes ? sizes[i] : SZ[i];
    for (j = 0; j < n; j++) d.push(pt());
    cl.push({ d: d, w: null, on: true });
  }
  return { test: test, cl: cl };
}

function sg(z) { return 1 / (1 + Math.exp(-z)); }

function ev(w, d) {
  /* Score weights w = [w1, w2, b] on points d: average log-loss and accuracy. */
  var loss = 0, right = 0;
  d.forEach(function (p) {
    var q = sg(w[0] * p.x + w[1] * p.y + w[2]);           // predicted chance of class B
    q = Math.min(Math.max(q, 1e-9), 1 - 1e-9);
    loss -= p.c ? Math.log(q) : Math.log(1 - q);
    if ((q > 0.5) == !!p.c) right++;
  });
  return { loss: loss / d.length, acc: right / d.length };
}

function train(w0, d, E, lr) {
  /* Local training on one satellite: E passes of full-batch gradient descent,
     starting from the global weights w0. Only the returned weights leave the satellite. */
  var w = w0.slice();
  for (var e = 0; e < E; e++) {
    var g = [0, 0, 0];
    d.forEach(function (p) {
      var r = sg(w[0] * p.x + w[1] * p.y + w[2]) - p.c;   // prediction minus label
      g[0] += r * p.x; g[1] += r * p.y; g[2] += r;
    });
    for (var k = 0; k < 3; k++) w[k] -= lr * g[k] / d.length;
  }
  return w;
}

function aggregate(g, parts, dp, rn) {
  /* Server step (FedAvg): w_global = sum over picked satellites of (n_k / n) * w_k.
     With dp set, each update (w_k - g) is first clipped to length C, and Gaussian
     noise with standard deviation sigma * C / m is added to the average. */
  var n = 0, k, out = [0, 0, 0];
  parts.forEach(function (c) { n += c.d.length; });
  if (!dp) {
    parts.forEach(function (c) {
      var share = c.d.length / n;
      for (k = 0; k < 3; k++) out[k] += share * c.w[k];
    });
    return out;
  }
  parts.forEach(function (c) {
    var dl = [c.w[0] - g[0], c.w[1] - g[1], c.w[2] - g[2]],
        norm = Math.sqrt(dl[0] * dl[0] + dl[1] * dl[1] + dl[2] * dl[2]),
        f = norm > dp.C ? dp.C / norm : 1,                // clip factor
        share = c.d.length / n;
    for (k = 0; k < 3; k++) out[k] += share * f * dl[k];
  });
  var sd = dp.sigma * dp.C / parts.length;
  return [g[0] + out[0] + sd * rn(), g[1] + out[1] + sd * rn(), g[2] + out[2] + sd * rn()];
}

function pickSel(K, m, r) {
  /* Pick m of the K satellites at random (a shuffle, then the first m). */
  var idx = [], i, j, t;
  for (i = 0; i < K; i++) idx.push(i);
  for (i = K - 1; i > 0; i--) { j = Math.floor(r() * (i + 1)); t = idx[i]; idx[i] = idx[j]; idx[j] = t; }
  return idx.slice(0, m);
}

function epochsFor(o, round) { return o.sched ? (round < 2 ? 2 : 5) : o.E; }

function sim(o) {
  /* A whole run without drawing: returns the global accuracy after each round. */
  var D = mkData(o.K, 7, o.sizes), g = [1.2, -1.4, 0.3], h = [ev(g, D.test).acc],
      r = rng(99), rn = gaussFrom(rng(o.nseed || 123)), cyc = 0;
  for (var t = 0; t < o.rounds; t++) {
    var E = epochsFor(o, t);
    if (o.mode == 'cyclic') { var c = D.cl[cyc % o.K]; cyc++; g = train(g, c.d, E, o.lr); }
    else {
      var sel = pickSel(o.K, o.m, r),
          parts = sel.map(function (i) { var c = D.cl[i]; return { d: c.d, w: train(g, c.d, E, o.lr) }; });
      g = aggregate(g, parts, o.dp, rn);
    }
    h.push(ev(g, D.test).acc);
  }
  return h;
}

function traffic(modelMB, clients, fraction, rounds, layers, returned) {
  /* Traffic for a federated run, in MB. */
  var out = modelMB * layers,          // sent to each picked client
      back = out * returned,           // returned by each picked client
      per = out + back;                // per client, per round
  return { out: out, back: back, per: per, total: per * clients * fraction * rounds };
}

/* Rounds needed to first reach accuracy t (null if never), and how much the
   curve moves between consecutive rounds once the first climb is over (from round 6). */
function firstAt(h, t) { for (var i = 0; i < h.length; i++) if (h[i] >= t) return i; return null; }
function jump(h) {
  if (h.length < 8) return null;                           // too short to have a settled part
  var s = 0, c = 0;
  for (var i = 6; i < h.length; i++) { s += Math.abs(h[i] - h[i - 1]); c++; }
  return s / c;
}

/* ---------- Advanced level: aggregation rules a learner can swap or rewrite ---------- */
var RULES = {
  fedavg: function (globalW, updates) {
    var total = 0, out = [0, 0, 0];
    updates.forEach(function (u) { total += u.n; });
    updates.forEach(function (u) { for (var k = 0; k < 3; k++) out[k] += (u.n / total) * u.w[k]; });
    return out;
  },
  mean: function (globalW, updates) {
    var out = [0, 0, 0];
    updates.forEach(function (u) { for (var k = 0; k < 3; k++) out[k] += u.w[k] / updates.length; });
    return out;
  },
  median: function (globalW, updates) {
    return [0, 1, 2].map(function (k) {
      var v = updates.map(function (u) { return u.w[k]; }).sort(function (a, b) { return a - b; }),
          mid = Math.floor(v.length / 2);
      return v.length % 2 ? v[mid] : (v[mid - 1] + v[mid]) / 2;
    });
  }
};

function runDesign(cfg, rule) {
  /* Run a learner's design: cfg = {K, sizes, m, E, lr, rounds, dp, nseed}, rule = one of RULES or custom code. */
  var D = mkData(cfg.K, 7, cfg.sizes), g = [1.2, -1.4, 0.3], hist = [ev(g, D.test).acc],
      pick = rng(99), noise = gaussFrom(rng(cfg.nseed || 123));
  for (var t = 0; t < cfg.rounds; t++) {
    var updates = pickSel(cfg.K, cfg.m, pick).map(function (i) {
      var w = train(g, D.cl[i].d, cfg.E, cfg.lr);
      if (cfg.dp) {                                        // clip the update to length C
        var dl = [w[0] - g[0], w[1] - g[1], w[2] - g[2]],
            norm = Math.sqrt(dl[0] * dl[0] + dl[1] * dl[1] + dl[2] * dl[2]),
            f = norm > cfg.dp.C ? cfg.dp.C / norm : 1;
        w = [g[0] + f * dl[0], g[1] + f * dl[1], g[2] + f * dl[2]];
      }
      return { w: w, n: D.cl[i].d.length };
    });
    var next = rule(g.slice(), updates);
    if (!next || next.length !== 3 || !next.every(function (x) { return typeof x === 'number' && isFinite(x); }))
      throw new Error('The rule must return three finite numbers: [w1, w2, b].');
    if (cfg.dp) {
      var sd = cfg.dp.sigma * cfg.dp.C / updates.length;
      next = next.map(function (x) { return x + sd * noise(); });
    }
    g = next; hist.push(ev(g, D.test).acc);
  }
  return hist;
}

function v(n){return getComputedStyle(document.documentElement).getPropertyValue(n)}
function f2(x){return(x>=0?'+':'−')+Math.abs(x).toFixed(2)}

/* ---------- section 5: step-by-step demo ---------- */
var S={K:4,E:5,sched:false,lr:.5,m:4,round:0,phase:0,g:[1.2,-1.4,.3],cl:[],hist:[],test:[],timer:null,rs:null};
function init(){var D=mkData(S.K,7);S.test=D.test;S.cl=D.cl;S.g=[1.2,-1.4,.3];S.round=0;S.phase=0;S.rs=rng(99);S.hist=[ev(S.g,S.test).acc]}
/* The demo's three phases. Each press of Next step runs one of them. */
function step() {
  var p = S.phase;
  if (p == 0 || p == 3) {                                  // 1 Send global: pick m satellites, copy the global weights to them
    var m = Math.min(S.m, S.cl.length), sel = pickSel(S.cl.length, m, S.rs);
    S.cl.forEach(function (c, i) { c.on = sel.indexOf(i) >= 0; c.w = c.on ? S.g.slice() : null; });
    S.phase = 1;
  } else if (p == 1) {                                     // 2 Train locally: each picked satellite trains on its own points
    var E = epochsFor(S, S.round);
    S.cl.forEach(function (c) { if (c.on) c.w = train(S.g, c.d, E, S.lr); });
    S.phase = 2;
  } else {                                                 // 3 Average: the server combines the returned weights
    var parts = S.cl.filter(function (c) { return c.on; });
    S.g = aggregate(S.g, parts, null, null);
    S.round++; S.hist.push(ev(S.g, S.test).acc);
    S.phase = 3;
  }
  draw();
}
function X(x){return(x+3)/6*360}function Y(y){return 360-(y+3)/6*360}
function line(w,st,dash,sw,op){var a=w[0],b=w[1],c=w[2],x1,y1,x2,y2;
if(Math.abs(b)>1e-4){x1=-3;x2=3;y1=-(a*x1+c)/b;y2=-(a*x2+c)/b}else{x1=x2=-c/(a||1e-4);y1=-3;y2=3}
return'<line x1="'+X(x1)+'" y1="'+Y(y1)+'" x2="'+X(x2)+'" y2="'+Y(y2)+'" stroke="'+st+'" stroke-width="'+sw+'"'+(dash?' stroke-dasharray="6 5"':'')+' opacity="'+op+'" stroke-linecap="round"/>'}
function msg(){var K=S.cl.length,on=S.cl.filter(function(c){return c.on}).length,E=epochsFor(S,S.round);
if(S.phase==0)return'Ready. The global model is a straight line that separates the two classes badly. Press Next step to begin a round.';
if(S.phase==1)return'The server picked '+on+' of '+K+' satellites and sent them the global weights.'+(on<K?' The faded ones sit this round out.':' All dashed lines now sit exactly on the global line.');
if(S.phase==2)return'Each picked satellite runs '+E+' local epoch'+(E>1?'s':'')+' of gradient descent on its own data only. Its line moves toward what its local data prefers. Only the weights leave the satellite, never the data.';
return'The server averages the weights of the '+on+' picked satellite'+(on>1?'s':'')+', giving those with more data more say. The new global line sits between their local ones. Press Next step to start another round.'}
function draw(){
var h='<rect width="360" height="360" fill="none"/><line x1="180" y1="0" x2="180" y2="360" stroke="'+v('--line')+'"/><line x1="0" y1="180" x2="360" y2="180" stroke="'+v('--line')+'"/>';
S.cl.forEach(function(c,i){var col=v(COL[i]),op=(S.phase>=1&&!c.on)?.18:.75;c.d.forEach(function(p){var x=X(Math.max(-2.95,Math.min(2.95,p.x))),y=Y(Math.max(-2.95,Math.min(2.95,p.y)));
h+=p.c?'<path d="M'+x+' '+(y-5)+'L'+(x+5)+' '+y+'L'+x+' '+(y+5)+'L'+(x-5)+' '+y+'Z" fill="'+col+'" opacity="'+op+'"/>':'<circle cx="'+x+'" cy="'+y+'" r="4" fill="'+col+'" opacity="'+op+'"/>'})});
if(S.phase>=1)S.cl.forEach(function(c,i){if(c.w)h+=line(c.w,v(COL[i]),1,2,S.phase==3?.45:.95)});
h+=line(S.g,v('--ink'),0,3.5,1);$('plot').innerHTML=h;
var m=ev(S.g,S.test);$('sRound').textContent=S.round;$('sAcc').textContent=(m.acc*100).toFixed(0)+'%';$('sLoss').textContent=m.loss.toFixed(2);
$('say').textContent=msg();
var st=$('steps').children,i;for(i=0;i<3;i++)st[i].className='st'+((S.phase==i+1)?' on':'');
var parts=S.cl.filter(function(c){return c.on}),n=0,nAll=0;parts.forEach(function(c){n+=c.d.length});S.cl.forEach(function(c){nAll+=c.d.length});
var t='<tr><th>Satellite</th><th>Images n<sub>k</sub></th><th>Share n<sub>k</sub>/n</th><th>Weights sent (w₁, w₂, bias)</th><th>Local loss</th></tr>';
S.cl.forEach(function(c,i){var w=c.w&&S.phase>=2?c.w:null;
t+='<tr><td><span class="dot" style="background:'+v(COL[i])+'"></span>Sat '+(i+1)+'</td><td>'+c.d.length+'</td><td>'+(c.on?(c.d.length/n*100).toFixed(0)+'%':'idle')+'</td><td>'+(w?w.map(f2).join(', '):'–')+'</td><td>'+(w?ev(w,c.d).loss.toFixed(2):'–')+'</td></tr>'});
t+='<tr><td><b>Global</b></td><td>'+nAll+'</td><td>100%</td><td>'+S.g.map(f2).join(', ')+'</td><td>'+m.loss.toFixed(2)+'</td></tr>';$('tbl').innerHTML=t;
var F='w_global = Σ (n_k / n) · w_k'+(parts.length<S.cl.length?'   over the '+parts.length+' picked satellites':'')+'\n';
if(S.phase>=2){for(var k=0;k<3;k++){F+=['w₁','w₂','bias'][k]+'  = '+parts.map(function(c){return(c.d.length/n).toFixed(2)+'×'+(c.w[k]).toFixed(2)}).join(' + ')+'\n'}}
else F+='(train locally first to see the numbers)';
$('formula').textContent=F;
lines('chart',[{col:'--acc',vals:S.hist,w:2.5,dots:1}],Math.max(S.hist.length-1,5));devDemo()}
function lines(id,series,N){var W=360,Ht=200,px=36,py=14,iw=W-px-12,ih=Ht-py-28,a='',i,yy;
for(i=0;i<=4;i++){yy=py+ih-ih*i/4;a+='<line x1="'+px+'" x2="'+(W-12)+'" y1="'+yy+'" y2="'+yy+'" stroke="'+v('--line')+'"/><text x="'+(px-6)+'" y="'+(yy+4)+'" font-size="11" text-anchor="end" fill="'+v('--mute')+'">'+(i*25)+'%</text>'}
var sp=N>20?5:(N>10?2:1);
for(i=0;i<=N;i+=sp)a+='<text x="'+(px+iw*i/N)+'" y="'+(Ht-16)+'" font-size="11" text-anchor="middle" fill="'+v('--mute')+'">'+i+'</text>';
series.forEach(function(s){var d='';s.vals.forEach(function(q,i){d+=(i?'L':'M')+(px+iw*i/N).toFixed(1)+' '+(py+ih-ih*q).toFixed(1)+' '});
a+='<path d="'+d+'" fill="none" stroke="'+v(s.col)+'" stroke-width="'+(s.w||2)+'"'+(s.dash?' stroke-dasharray="5 4"':'')+' stroke-linejoin="round"/>';
if(s.dots)s.vals.forEach(function(q,i){a+='<circle cx="'+(px+iw*i/N)+'" cy="'+(py+ih-ih*q)+'" r="3.5" fill="'+v(s.col)+'"/>'})});
a+='<text x="'+(px+iw/2)+'" y="'+(Ht-3)+'" font-size="12" text-anchor="middle" fill="'+v('--mute')+'">communication round</text>';
$(id).innerHTML=a}
function legend(id,series){$(id).innerHTML=series.map(function(s){return'<span><i style="background:'+v(s.col)+'"></i>'+s.name+'</span>'}).join('')}
function stop(){if(S.timer){clearInterval(S.timer);S.timer=null;$('auto').textContent='Auto-play'}}
function full(){do step();while(S.phase!=3)}
$('next').onclick=function(){stop();step()};
$('round').onclick=function(){stop();full()};
$('auto').onclick=function(){if(S.timer){stop();return}$('auto').textContent='Pause';S.timer=setInterval(function(){if(S.round>=25){stop();return}step()},1100)};
$('reset').onclick=function(){stop();init();draw()};
$('K').oninput=function(){var K=+this.value;$('Ko').textContent=K;S.K=K;S.m=K;$('M').max=K;$('M').value=K;$('Mo').textContent=K;stop();init();draw()};
$('M').oninput=function(){S.m=+this.value;$('Mo').textContent=this.value};
$('SC').onchange=function(){S.sched=this.checked;$('SCo').textContent=this.checked?'on':'off';$('E').disabled=this.checked};
$('E').oninput=function(){$('Eo').textContent=this.value;S.E=+this.value};
$('L').oninput=function(){S.lr=this.value/10;$('Lo').textContent=(this.value/10).toFixed(1)};

/* ---------- labs (sections 6 and 7) ---------- */
var BASE={K:6,m:6,E:5,sched:false,lr:.5,rounds:15,mode:'fedavg'};
function o(x){var r={},k;for(k in BASE)r[k]=BASE[k];for(k in x)r[k]=x[k];return r}
var nseed=123,base30=sim(o({rounds:30}));
function draw7(){var C=+$('C7').value/10,sgm=+$('S7').value/2;$('C7o').textContent=C.toFixed(1);$('S7o').textContent=sgm.toFixed(1);
var d=sim(o({rounds:30,dp:{C:C,sigma:sgm},nseed:nseed})),runs=[],i,t;
for(i=0;i<20;i++)runs.push(sim(o({rounds:30,dp:{C:C,sigma:sgm},nseed:5000+i*37})));
var avg=[];for(t=0;t<=30;t++){var sm=0;runs.forEach(function(h){sm+=h[t]});avg.push(sm/runs.length)}
var fin=runs.map(function(h){return h[30]}),lo=Math.min.apply(null,fin),hi=Math.max.apply(null,fin),f=firstAt(avg,.8);
var ser=[{name:'No noise',col:'--mute',vals:base30},{name:'Clip + noise, average of 20 draws',col:'--acc',vals:avg,w:2.5},{name:'Clip + noise, this one draw',col:'--c0',vals:d,dash:1}];
lines('c7',ser,30);legend('l7',ser);
$('a7').textContent=(base30[30]*100).toFixed(0)+'%';$('m7').textContent=(avg[30]*100).toFixed(0)+'% ('+(lo*100).toFixed(0)+'–'+(hi*100).toFixed(0)+'%)';$('d7').textContent=(d[30]*100).toFixed(0)+'%';$('n7').textContent=(sgm*C/6).toFixed(2);$('r7').textContent=f===null?'not reached':f;devDP({clipNormC:C,noiseMultiplier:sgm,clientsPerRound:6,rounds:30,noiseSdPerRound:sgm*C/6,finalNoNoise:base30[30],finalAverageOf20:avg[30],finalThisDraw:d[30],roundsTo80:f})}
$('C7').oninput=draw7;$('S7').oninput=draw7;$('nd').onclick=function(){nseed+=17;draw7()};

/* ---------- section 8: bandwidth calculator ---------- */
function fmt(mb){if(mb<1e3&&mb.toFixed(mb<10?1:0)==='1000')mb=1e3;return mb>=1e6?(mb/1e6).toFixed(2)+' TB':mb>=1e3?(mb/1e3).toFixed(mb>=1e5?0:1)+' GB':(mb<10?mb.toFixed(1):mb.toFixed(0))+' MB'}
function fmtT(s){return s<90?s.toFixed(1)+' s':(s/60).toFixed(1)+' min'}
function nn(x){return String(+x.toFixed(1))}
function calc(){var MS=Math.max(1,+$('MS').value||1),N=+$('N8').value,FR=+$('FR').value/100,RD=+$('RD').value,LY=+$('LY').value/100,RT=+$('RT').value/100;
$('N8o').textContent=N;$('FRo').textContent=Math.round(FR*100)+'%';$('RDo').textContent=RD;$('LYo').textContent=Math.round(LY*100)+'%';$('RTo').textContent=Math.round(RT*100)+'%';
var T=traffic(MS,N,FR,RD,LY,RT),out=T.out,back=T.back,per=T.per,tot=T.total;
$('calc').textContent='('+nn(out)+' MB sent + '+nn(back)+' MB returned)\n× '+N+' clients × '+Math.round(FR*100)+'% chosen per round\n× '+RD+' round'+(RD>1?'s':'')+'\n= '+fmt(tot);
$('tot8').textContent=fmt(tot);$('per8').textContent=fmt(per);$('tm8').textContent=fmtT(out*8/15)+' in, '+fmtT(back*8/111)+' out';devBW({modelMB:MS,clients:N,fractionChosen:FR,rounds:RD,layersCommunicated:LY,returnedUpdateSize:RT},T)}
Array.prototype.forEach.call(document.querySelectorAll('[data-ms]'),function(b){b.onclick=function(){$('MS').value=b.getAttribute('data-ms');calc()}});
Array.prototype.forEach.call(document.querySelectorAll('[data-p]'),function(b){b.onclick=function(){var p=b.getAttribute('data-p').split(',');['MS','N8','FR','RD','LY','RT'].forEach(function(id,i){$(id).value=p[i]});calc()}});
['MS','N8','FR','RD','LY','RT'].forEach(function(id){$(id).oninput=calc});

/* ---------- quiz ---------- */
(function(){var qs=document.querySelectorAll('.q2'),tot=qs.length,ans=0,ok=0,sc=document.getElementById('qscore');function upd(){sc.textContent=ans?('Answered '+ans+' of '+tot+' · '+ok+' right on the first try'):('Choose an answer for each of the '+tot+' questions. You get feedback straight away.')}Array.prototype.forEach.call(qs,function(q){var fb=q.querySelector('.fb'),done=false;Array.prototype.forEach.call(q.querySelectorAll('button'),function(b){b.onclick=function(){var m=b.getAttribute('data-m');fb.textContent=m;if(!done){done=true;ans++;if(/^Right/.test(m))ok++;upd()}}})});upd()})();

/* ---------- levels, activities, design studio and developer view ---------- */
function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function pct(x) { return (x * 100).toFixed(1) + '%'; }
function r3(x) { return x === null ? null : Math.round(x * 1000) / 1000; }
function pts(x) { return x === null ? 'too few rounds' : (x * 100).toFixed(1) + ' points'; }

var LV = 1,
    NAVS = {
      1: [['#intro', 'Start here'], ['#s1', '1 The data problem'], ['#s2', '2 The idea'], ['#s3', '3 Why not centralize'], ['#s4', '4 Silos and devices'], ['#bact', 'Recall and explain']],
      2: [['#s5', '5 Try a round'], ['#s5b', 'Symbols and controls'], ['#s6', '6 Tuning'], ['#lab', 'Guided experiments'], ['#s7', '7 Privacy'], ['#s8', '8 Bandwidth']],
      3: [['#studio', 'Design studio'], ['#st-eval', 'Evaluate your design'], ['#st-code', 'Write your own rule']]
    },
    TAIL = [['#keypoints', 'Key points'], ['#quiz', 'Quiz']],
    NEED = { 1: ['match', 'order', 'contrast'], 2: ['calc', 'exp', 'bill'], 3: ['run', 'own', 'why'] },
    DONE = { 1: {}, 2: {}, 3: {} };

function setLevel(n, jump) {
  LV = n;
  each('[data-lv]', function (e) { e.hidden = !(n === 0 || +e.getAttribute('data-lv') === n); });
  each('.lv button', function (b) { b.setAttribute('aria-selected', +b.getAttribute('data-go') === n ? 'true' : 'false'); });
  var items = (n ? NAVS[n] : NAVS[1].concat(NAVS[2], NAVS[3])).concat(TAIL);
  $('nav').innerHTML = items.map(function (a) { return '<a href="' + a[0] + '">' + a[1] + '</a>'; }).join('');
  if (jump) $('lvtop').scrollIntoView();
}
function mark(l, k) {
  DONE[l][k] = 1;
  var have = NEED[l].filter(function (x) { return DONE[l][x]; }).length;
  $('lvd' + l).textContent = have === NEED[l].length ? '✓ activities complete' : have + ' of ' + NEED[l].length + ' activities done';
}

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
    if (isNaN(val)) { fb.textContent = 'Type a number first.'; return; }
    var good = Math.abs(val - answer) <= tol;
    fb.textContent = good ? 'Right. ' + right : 'Not quite. ' + hint;
    fb.className = 'cap ' + (good ? 'okc' : 'noc');
    if (good) done();
  };
}

/* ---------- Beginner: remember and understand ---------- */
var DEFS = ['Coordinates the rounds and combines the weights; it never sees raw data',
            'One cycle: send the model, train locally, send weights back, aggregate',
            'The adjustable numbers inside the model; the only thing that travels',
            'A place that holds data and trains on it locally: a phone, a hospital or a satellite',
            'Every client’s data is drawn from the same distribution',
            'Averaging the clients’ weights, each counted by its share of the data, n_k / n'];
function initBeginner() {
  var hintIntro = 'Reread “Start here” at the top of this level, then try again.';
  quizSel('bmatch', [
    { q: '<b>Client</b>', opts: DEFS, a: 3, why: 'In this module the clients are satellites.', hint: hintIntro },
    { q: '<b>Server</b>', opts: DEFS, a: 0, why: 'It coordinates and averages, and holds no training data.', hint: hintIntro },
    { q: '<b>Weights</b>', opts: DEFS, a: 2, why: 'The images stay put; only these numbers are sent.', hint: hintIntro },
    { q: '<b>Round</b>', opts: DEFS, a: 1, why: 'Training repeats this cycle until the model stops improving.', hint: 'Look at the five numbered steps in section 2.' },
    { q: '<b>FedAvg</b> (federated averaging)', opts: DEFS, a: 5, why: 'More data means more say in the average.', hint: 'Look for “federated averaging” in section 2.' },
    { q: '<b>IID</b> data', opts: DEFS, a: 4, why: 'Independent and identically distributed. Module 3 breaks this on purpose.', hint: 'See “The catch” at the end of section 3.' }
  ], function () { mark(1, 'match'); });
  var pos = ['First', 'Second', 'Third', 'Fourth'], hintOrd = 'Reread the four phases in section 2 (“Sending and receiving happen in turns”).';
  quizSel('border', [
    { q: 'The server averages the returned models into a new global model', opts: pos, a: 3, why: 'The new global model exists only once the updates are in.', hint: hintOrd },
    { q: 'Each picked satellite trains on its own images', opts: pos, a: 1, why: 'No communication happens during this phase.', hint: hintOrd },
    { q: 'The server sends the current global model to the picked satellites', opts: pos, a: 0, why: 'Nobody is uploading yet.', hint: hintOrd },
    { q: 'The satellites send their trained weights back', opts: pos, a: 2, why: 'The server cannot aggregate until enough of them have arrived.', hint: hintOrd }
  ], function () { mark(1, 'order'); });
  var kinds = ['Cross-silo', 'Cross-device', 'A satellite constellation'], hintK = 'Compare the columns of the table in section 4.';
  quizSel('bcontrast', [
    { q: 'Up to about 10¹⁰ clients, and usually a fresh sample of them each round', opts: kinds, a: 1, why: 'Phones and IoT devices come and go.', hint: hintK },
    { q: '2 to 100 organizations that are almost always available', opts: kinds, a: 0, why: 'Each organization holds a silo of data.', hint: hintK },
    { q: 'Tens to hundreds of clients with predictable but intermittent contact', opts: kinds, a: 2, why: 'The same satellites return each round, but only during contact windows.', hint: hintK }
  ], function () { mark(1, 'contrast'); });
  $('bshow').onclick = function () { $('bmodel').hidden = false; };
}

/* ---------- Intermediate: apply and analyze ---------- */
var LABBASE = { K: 4, m: 4, E: 5, sched: false, lr: 0.5, rounds: 15, mode: 'fedavg' },
    PRE = {
      E: { key: 'E', vals: [1, 5, 20], lab: function (x) { return 'E = ' + x; }, kind: 'fast',
           q: 'Which setting passes 90% accuracy in the fewest rounds?',
           why: 'Each local epoch is one more gradient step before the satellite reports back, so a round with more epochs moves the global model further and fewer rounds are needed. All three settle near the same accuracy, close to the ceiling of about 93% for a straight line on this data. The data here is IID, so long local training costs nothing. Module 3 shows the drift that appears when the satellites’ data differs.' },
      lr: { key: 'lr', vals: [0.1, 0.5, 2], lab: function (x) { return 'η = ' + x.toFixed(1); }, kind: 'fast',
            q: 'Which setting passes 90% accuracy in the fewest rounds?',
            why: 'A larger step covers more ground per update, so the model reaches the plateau in fewer rounds. This toy problem is gentle, so even η = 2.0 does not overshoot. On a real network a step that large would usually make the loss bounce.' },
      m: { key: 'm', vals: [1, 2, 4], lab: function (x) { return 'm = ' + x + ' of 4'; }, kind: 'jumpy',
           q: 'Which setting gives the jumpiest curve from round to round?',
           why: 'All three settle at about the same accuracy, because every satellite draws from the same distribution. With m below K, each round follows only the satellites that were picked, and their small datasets pull the line in slightly different directions, so the curve moves more between rounds. Fewer picked satellites also means fewer model transfers per round: 2 × m.' }
    },
    LABRES = null, LABCOL = ['--c0', '--acc', '--c1'];
function labSetup() {
  var p = PRE[$('labp').value];
  $('labq').textContent = p.q;
  $('labopts').innerHTML = p.vals.map(function (x, i) { return '<label><input type="radio" name="labpred" value="' + i + '"> ' + p.lab(x) + '</label>'; }).join('') +
    '<label><input type="radio" name="labpred" value="tie"> No difference</label>';
  $('labout').hidden = true; $('labmsg').textContent = ''; LABRES = null;
}
function labDraw() {
  if (!LABRES) return;
  lines('labc', LABRES.ser, 15); legend('labl', LABRES.ser);
}
function labRun() {
  var key = $('labp').value, p = PRE[key], pick = document.querySelector('input[name=labpred]:checked');
  if (!pick) { $('labmsg').textContent = 'Make a prediction first, then run.'; return; }
  var runs = p.vals.map(function (x, i) {
    var o = {}, k; for (k in LABBASE) o[k] = LABBASE[k]; o[p.key] = x;
    var h = sim(o);
    return { name: p.lab(x), col: LABCOL[i], vals: h, w: 2.5, fin: h[15], r90: firstAt(h, 0.9), jump: jump(h) };
  });
  var score = runs.map(function (r) { return p.kind === 'fast' ? (r.r90 === null ? 99 : r.r90) : -r.jump; }),
      best = Math.min.apply(null, score),
      win = score.map(function (s, i) { return s === best ? i : -1; }).filter(function (i) { return i >= 0; }),
      tie = win.length === runs.length,
      right = tie ? pick.value === 'tie' : win.indexOf(+pick.value) >= 0,
      names = win.map(function (i) { return runs[i].name; }).join(' and ');
  LABRES = { key: key, ser: runs };
  $('labmsg').textContent = '';
  $('labtbl').innerHTML = '<tr><th>Setting</th><th>Accuracy at round 15</th><th>Rounds to 90%</th><th>Change between rounds</th><th>Model transfers</th></tr>' +
    runs.map(function (r, i) {
      return '<tr><td><span class="dot" style="background:' + v(r.col) + '"></span>' + r.name + '</td><td>' + pct(r.fin) + '</td><td>' + (r.r90 === null ? 'not reached' : r.r90) +
        '</td><td>' + pts(r.jump) + '</td><td>' + 2 * (p.key === 'm' ? p.vals[i] : 4) * 15 + '</td></tr>';
    }).join('');
  $('labver').textContent = (right ? 'Your prediction was right. ' : 'Your prediction did not match this run. ') +
    (tie ? 'All three settings tied.' : p.kind === 'fast' ? names + ' passed 90% first.' : names + ' moved the most between rounds.');
  $('labver').className = right ? 'okc' : 'noc';
  $('labwhy').textContent = p.why;
  $('labout').hidden = false;
  labDraw(); mark(2, 'exp'); devLab();
}
function initLab() {
  numQ('q1', 39, 1, '60 ÷ (40 + 24 + 60 + 30) = 60 ÷ 154 = 39%. This is the share shown in the table under the demo.',
       'Divide Satellite 3’s points by the total of all four: 60 ÷ (40 + 24 + 60 + 30).', function () { DONE[2].c1 = 1; if (DONE[2].c2) mark(2, 'calc'); });
  numQ('q2', 1.75, 0.011, '(60 × 2.0 + 20 × 1.0) ÷ 80 = 1.75. The larger satellite pulls the average toward its own value.',
       'Weight each value by its share: (60 ÷ 80) × 2.0 + (20 ÷ 80) × 1.0.', function () { DONE[2].c2 = 1; if (DONE[2].c1) mark(2, 'calc'); });
  $('labp').onchange = labSetup; $('labrun').onclick = labRun; labSetup();
  var hb = 'Use the formula in section 8: (model sent + update returned) × clients × fraction chosen × rounds.';
  quizSel('bill', [
    { q: 'Plan A: 100 clients, 20% chosen, 10 rounds. Plan B: 100 clients, 10% chosen, 30 rounds. Same model. Which moves more data?',
      opts: ['Plan A, by 2×', 'Plan B, by 1.5×', 'They are equal'], a: 1, why: 'Traffic is proportional to fraction × rounds: A is 0.2 × 10 = 2 and B is 0.1 × 30 = 3.', hint: hb },
    { q: 'You shrink the returned update from 100% to 50% of what was sent and change nothing else. Total traffic becomes…',
      opts: ['50% of before', '75% of before', 'Unchanged'], a: 1, why: 'Only the return leg shrinks: (1 + 0.5) ÷ (1 + 1) = 75%. Check it with the Returned update size slider.', hint: hb },
    { q: 'In the default demo, Satellite 3 pulls the global line hardest. Which part of the algorithm causes that?',
      opts: ['The random pick of clients', 'The n_k / n weighting in the server’s average', 'Its learning rate'], a: 1, why: 'It holds 60 of the 154 points, so its weights count for 39% of the average.', hint: 'Look at the Share column in the table under the demo.' }
  ], function () { mark(2, 'bill'); });
}

/* ---------- Advanced: evaluate and create ---------- */
var BASECFG = { K: 4, sizes: [40, 24, 60, 30], m: 4, E: 5, lr: 0.5, rounds: 15, dp: null },
    RUNS = [], RUNCOL = ['--c0', '--c1', '--c2', '--c3', '--c4'], NRUN = 0,
    EX = {
      fedavg: '// updates: one entry per picked satellite, { w: [w1, w2, b], n: points }\n// globalW: the weights the server sent out this round\n// return the new global weights [w1, w2, b]\nvar total = 0, out = [0, 0, 0];\nupdates.forEach(function (u) { total += u.n; });\nupdates.forEach(function (u) {\n  for (var k = 0; k < 3; k++) out[k] += (u.n / total) * u.w[k];\n});\nreturn out;',
      half: '// FedAvg, but the server moves only halfway toward the average\n// (a server learning rate of 0.5)\nvar total = 0, avg = [0, 0, 0];\nupdates.forEach(function (u) { total += u.n; });\nupdates.forEach(function (u) {\n  for (var k = 0; k < 3; k++) avg[k] += (u.n / total) * u.w[k];\n});\nreturn globalW.map(function (g, k) { return g + 0.5 * (avg[k] - g); });',
      big: '// Trust only the satellite with the most data this round\nvar best = updates[0];\nupdates.forEach(function (u) { if (u.n > best.n) best = u; });\nreturn best.w.slice();'
    };
function stSizes() {
  var K = +$('stK').value, old = [];
  each('#stSizes input', function (i) { old.push(+i.value); });
  $('stSizes').innerHTML = SZ.slice(0, K).map(function (n, i) {
    return '<label><span class="dot" style="background:' + v(COL[i]) + '"></span>Sat ' + (i + 1) + ' <input type="number" min="5" max="200" value="' + (old[i] || n) + '" aria-label="Points held by satellite ' + (i + 1) + '"></label>';
  }).join('');
  $('stKo').textContent = K; $('stM').max = K; if (+$('stM').value > K) $('stM').value = K; $('stMo').textContent = $('stM').value;
}
function stRead() {
  var sizes = [];
  each('#stSizes input', function (i) { sizes.push(Math.max(5, Math.min(200, Math.round(+i.value) || 5))); });
  return { K: +$('stK').value, sizes: sizes, m: +$('stM').value, E: +$('stE').value, lr: +$('stL').value / 10, rounds: +$('stR').value,
           dp: $('stDP').checked ? { C: +$('stC').value / 10, sigma: +$('stS').value / 2 } : null };
}
function stMeasure(cfg, rule) {
  var h, lo = null, hi = null, jp;
  if (cfg.dp) {                                            // noisy runs: report the average of 20 noise draws
    var all = [], i, t, c, k;
    for (i = 0; i < 20; i++) { c = {}; for (k in cfg) c[k] = cfg[k]; c.nseed = 5000 + i * 37; all.push(runDesign(c, rule)); }
    h = []; for (t = 0; t <= cfg.rounds; t++) { var s = 0; all.forEach(function (a) { s += a[t]; }); h.push(s / 20); }
    var fin = all.map(function (a) { return a[cfg.rounds]; });
    lo = Math.min.apply(null, fin); hi = Math.max.apply(null, fin);
    jp = cfg.rounds < 7 ? null : all.map(jump).reduce(function (a, b) { return a + b; }) / 20;
  } else { h = runDesign(cfg, rule); jp = jump(h); }
  return { h: h, fin: h[cfg.rounds], lo: lo, hi: hi, r90: firstAt(h, 0.9), jump: jp, tx: 2 * cfg.m * cfg.rounds };
}
function stDiff(cfg, ruleName) {
  var d = [], B = BASECFG;
  if (cfg.K !== B.K) d.push('K = ' + cfg.K);
  if (cfg.sizes.join() !== SZ.slice(0, cfg.K).join()) d.push('points ' + cfg.sizes.join('/'));
  if (cfg.m !== cfg.K) d.push('m = ' + cfg.m + ' of ' + cfg.K);
  if (cfg.E !== B.E) d.push('E = ' + cfg.E);
  if (cfg.lr !== B.lr) d.push('η = ' + cfg.lr.toFixed(1));
  if (cfg.rounds !== B.rounds) d.push(cfg.rounds + (cfg.rounds === 1 ? ' round' : ' rounds'));
  if (cfg.dp) d.push('clip C = ' + cfg.dp.C.toFixed(1) + ', noise σ = ' + cfg.dp.sigma.toFixed(1));
  if (ruleName !== 'fedavg') d.push({ mean: 'unweighted mean', median: 'median', custom: 'your own rule' }[ruleName]);
  return d.length ? d.join('; ') : 'nothing (same as baseline)';
}
function stGoalMet(r) {
  return $('stGoal').value === 'cheap' ? r.fin >= 0.9 : !!(r.cfg.dp && r.cfg.dp.sigma >= 5 && r.fin >= 0.9);
}
function stNotes(r) {
  var B = RUNS[0], c = r.cfg, n = [], d = (r.fin - B.fin) * 100;
  n.push('Accuracy: ' + pct(r.fin) + ' at the last round' + (c.dp ? ' (the average of 20 noise draws, which ranged from ' + pct(r.lo) + ' to ' + pct(r.hi) + ')' : '') + '. ' +
    (Math.abs(d) < 1.5 ? 'That is within about ±1.5 points of test-set sampling noise of the baseline (' + pct(B.fin) + '), so treat the two as equal.' :
      'That is ' + Math.abs(d).toFixed(1) + ' points ' + (d > 0 ? 'above' : 'below') + ' the baseline (' + pct(B.fin) + ').'));
  n.push('Speed: ' + (r.r90 === null ? 'it never reached 90%' : 'it passed 90% at round ' + r.r90) + ' (baseline: round ' + B.r90 + ').');
  n.push('Cost: ' + r.tx + ' model transfers (2 × m × rounds = 2 × ' + c.m + ' × ' + c.rounds + '), ' +
    (r.tx === B.tx ? 'the same as the baseline.' : (r.tx < B.tx ? (B.tx / r.tx).toFixed(1) + ' times fewer than' : (r.tx / B.tx).toFixed(1) + ' times more than') + ' the baseline’s ' + B.tx + '.'));
  if (!c.dp && r.fin >= 0.92) n.push('Ceiling: a straight line can be right only about 93% of the time on this data, so no setting can add much accuracy. Judge designs on speed and cost instead.');
  if (c.m * c.rounds < c.K) n.push('Coverage: only ' + c.m * c.rounds + ' satellite visit' + (c.m * c.rounds > 1 ? 's' : '') + ' happened, so most of the ' + c.K + ' satellites never contributed. That works here only because every satellite’s data comes from the same distribution. With non-IID data (Module 3) the model would miss whatever the unvisited satellites hold.');
  else if (c.m < c.K) n.push('Participation: with m = ' + c.m + ' of ' + c.K + ', each round follows only the picked satellites, and their small datasets pull the line in slightly different directions.' + (r.jump === null ? '' : ' The curve moved ' + (r.jump * 100).toFixed(1) + ' points between rounds on average, against ' + (B.jump * 100).toFixed(1) + ' for the baseline.'));
  if (c.E >= 15) n.push('Local training: E = ' + c.E + ' replaces communication with onboard compute. It is free here because the data is IID. When each satellite’s data differs, long local training makes the local models drift apart.');
  if (c.dp) n.push('Privacy noise: each round adds noise with standard deviation σ × C ÷ m = ' + (c.dp.sigma * c.dp.C / c.m).toFixed(2) + '. More picked satellites or a smaller C lowers it. A smaller C also clips more of each update, which slows learning, so more rounds may be needed.');
  var mn = Math.min.apply(null, c.sizes), mx = Math.max.apply(null, c.sizes);
  if (r.rule === 'mean') n.push('Rule: the unweighted mean gives the smallest satellite (' + mn + ' points) the same say as the largest (' + mx + '). With IID data both estimate the same model, so little changes. The n_k / n weighting matters more when the data differs or when a small satellite is noisy.');
  if (r.rule === 'median') n.push('Rule: the median ignores the most extreme satellites on each weight. With IID data it lands close to the mean.' + (c.m < 3 ? ' With fewer than 3 satellites picked it is the same as the unweighted mean.' : ''));
  if (r.rule === 'custom') n.push('Rule: your own code ran in every round. Compare its row with the baseline row to judge whether it helped.');
  return n;
}
function stDraw() {
  if (!RUNS.length) return;
  var N = Math.max.apply(null, RUNS.map(function (r) { return r.cfg.rounds; })),
      ser = RUNS.map(function (r) { return { name: r.name, col: r.col, vals: r.h, w: r.base ? 2 : 2.5, dash: r.base ? 1 : 0 }; });
  lines('stc', ser, N); legend('stl', ser);
  var met = RUNS.filter(stGoalMet), best = null;
  met.forEach(function (r) { if (!best || r.tx < best.tx) best = r; });
  $('sttbl').innerHTML = '<tr><th>Run</th><th>What changed</th><th>Final accuracy</th><th>Rounds to 90%</th><th>Change between rounds</th><th>Model transfers</th><th>Goal</th></tr>' +
    RUNS.map(function (r) {
      return '<tr><td><span class="dot" style="background:' + v(r.col) + '"></span>' + esc(r.name) + '</td><td>' + esc(r.diff) + '</td><td>' + pct(r.fin) + (r.lo === null ? '' : ' (' + (r.lo * 100).toFixed(0) + '–' + (r.hi * 100).toFixed(0) + '%)') +
        '</td><td>' + (r.r90 === null ? 'not reached' : r.r90) + '</td><td>' + pts(r.jump) + '</td><td>' + r.tx + '</td><td>' + (stGoalMet(r) ? (r === best ? '✓ best so far' : '✓ met') : '✗ not met') + '</td></tr>';
    }).join('');
  $('stbest').textContent = best ? 'Goal met by ' + met.length + ' of ' + RUNS.length + ' runs. Cheapest so far: ' + best.name + ' with ' + best.tx + ' model transfers.' : 'No run meets this goal yet.';
}
function stRun() {
  var cfg = stRead(), ruleName = $('stRule').value, rule, code = null, msg = $('stmsg');
  msg.textContent = ''; msg.className = 'cap';
  try {
    if (ruleName === 'custom') { code = $('stCode').value; rule = new Function('globalW', 'updates', code); }
    else rule = RULES[ruleName];
    var M = stMeasure(cfg, rule);
  } catch (e) { msg.textContent = 'Your rule did not run: ' + e.message; msg.className = 'cap noc'; return; }
  NRUN++;
  var r = { name: $('stName').value.trim() || 'Design ' + NRUN, cfg: cfg, rule: ruleName, code: code, diff: stDiff(cfg, ruleName), col: RUNCOL[(NRUN - 1) % RUNCOL.length] }, k;
  for (k in M) r[k] = M[k];
  RUNS.push(r); if (RUNS.length > 6) RUNS.splice(1, 1);
  $('stName').value = '';
  $('stnotes').innerHTML = '<b>' + esc(r.name) + ', judged against the baseline</b><ul>' + stNotes(r).map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
  stDraw(); mark(3, 'run'); if (ruleName !== 'fedavg') mark(3, 'own'); devStudio();
}
function stSummary() {
  var t = 'Goal: ' + $('stGoal').options[$('stGoal').selectedIndex].text + '\n\n';
  RUNS.forEach(function (r) {
    t += r.name + ' | changed: ' + r.diff + ' | final accuracy ' + pct(r.fin) + ' | rounds to 90%: ' + (r.r90 === null ? 'not reached' : r.r90) + ' | transfers: ' + r.tx + ' | goal: ' + (stGoalMet(r) ? 'met' : 'not met') + '\n';
  });
  t += '\nClaim: ' + $('stW1').value + '\nEvidence: ' + $('stW2').value + '\nReasoning: ' + $('stW3').value + '\n';
  $('stSumOut').value = t; $('stSumOut').hidden = false; $('stSumOut').select();
}
function initStudio() {
  stSizes();
  $('stK').oninput = stSizes;
  [['stM', 'stMo', function (x) { return x; }], ['stE', 'stEo', function (x) { return x; }], ['stL', 'stLo', function (x) { return (x / 10).toFixed(1); }],
   ['stR', 'stRo', function (x) { return x; }], ['stC', 'stCo', function (x) { return (x / 10).toFixed(1); }], ['stS', 'stSo', function (x) { return (x / 2).toFixed(1); }]
  ].forEach(function (a) { $(a[0]).oninput = function () { $(a[1]).textContent = a[2](+this.value); }; });
  $('stDP').onchange = function () { $('stC').disabled = $('stS').disabled = !this.checked; };
  $('stRule').onchange = function () { $('st-code').hidden = false; if (this.value === 'custom') $('stCode').focus(); };
  $('stCode').value = EX.fedavg;
  each('[data-ex]', function (b) { b.onclick = function () { $('stCode').value = EX[b.getAttribute('data-ex')]; $('stRule').value = 'custom'; }; });
  $('stRun').onclick = stRun;
  $('stClear').onclick = function () { RUNS.splice(1); NRUN = 0; $('stnotes').textContent = 'Run a design to see how it compares.'; stDraw(); devStudio(); };
  $('stGoal').onchange = stDraw;
  $('stSum').onclick = stSummary;
  ['stW1', 'stW2', 'stW3'].forEach(function (id) { $(id).oninput = function () { if ($('stW1').value.trim() && $('stW2').value.trim() && $('stW3').value.trim()) mark(3, 'why'); }; });
  var M = stMeasure(BASECFG, RULES.fedavg), b = { name: 'Baseline (FedAvg defaults)', cfg: BASECFG, rule: 'fedavg', code: null, diff: 'the starting point', col: '--mute', base: true }, k;
  for (k in M) b[k] = M[k];
  RUNS.push(b); stDraw();
}

/* ---------- developer view: the real source of each visualization, plus its live values ---------- */
function srcOf() { return Array.prototype.map.call(arguments, function (f) { return f.toString(); }).join('\n\n'); }
function show(id, obj) { $(id).textContent = typeof obj === 'string' ? obj : JSON.stringify(obj, null, 2); }
function devDemo() {
  show('dv-demo-state', {
    round: S.round, phase: ['ready', 'global model sent', 'trained locally', 'averaged'][S.phase],
    K: S.cl.length, clientsPerRound: S.m, localEpochs: epochsFor(S, S.round), learningRate: S.lr,
    globalWeights: S.g.map(r3),
    satellites: S.cl.map(function (c, i) { return { satellite: i + 1, points: c.d.length, picked: !!c.on, weights: c.w ? c.w.map(r3) : null }; }),
    accuracyByRound: S.hist.map(r3)
  });
}
function devDP(o) { for (var k in o) if (typeof o[k] === 'number') o[k] = r3(o[k]); show('dv-dp-state', o); }
function devBW(inp, out) { show('dv-bw-state', { inputs: inp, megabytes: { sentPerClient: r3(out.out), returnedPerClient: r3(out.back), perClientPerRound: r3(out.per), total: r3(out.total) } }); }
function devLab() {
  show('dv-lab-state', LABRES ? { base: LABBASE, varied: LABRES.key, runs: LABRES.ser.map(function (r) { return { setting: r.name, accuracyByRound: r.vals.map(r3), roundsTo90: r.r90, averageChange: r3(r.jump) }; }) } : 'Run an experiment to see its values here.');
}
function devStudio() {
  var r = RUNS[RUNS.length - 1];
  show('dv-st-state', { run: r.name, config: r.cfg, rule: r.rule, finalAccuracy: r3(r.fin), roundsTo90: r.r90, averageChange: r3(r.jump), modelTransfers: r.tx, accuracyByRound: r.h.map(r3) });
  show('dv-st-rule', r.rule === 'custom' ? 'function (globalW, updates) {\n' + r.code + '\n}' : RULES[r.rule].toString());
}
function initDev() {
  show('dv-demo-code', srcOf(train, aggregate, pickSel, step, ev));
  show('dv-dp-code', srcOf(aggregate, sim));
  show('dv-bw-code', srcOf(traffic));
  show('dv-lab-code', srcOf(sim, firstAt, jump));
  show('dv-st-code', srcOf(runDesign, stMeasure));
  $('dev').onchange = function () { document.body.classList.toggle('dev', this.checked); };
  devLab(); devStudio();
}

function initNew() {
  initBeginner(); initLab(); initStudio(); initDev();
  each('[data-go]', function (b) { b.addEventListener('click', function () { setLevel(+b.getAttribute('data-go'), b.hasAttribute('data-jump')); }); });
  $('nav').addEventListener('click', function (e) {          // a chip may point at a section of another level
    var a = e.target.closest ? e.target.closest('a') : null; if (!a) return;
    var t = document.querySelector(a.getAttribute('href')), host = t && t.closest('[data-lv]');
    if (host && host.hidden) setLevel(+host.getAttribute('data-lv'));
  });
  setLevel(1);
}
function redrawNew() { labDraw(); stDraw(); }

function drawAll(){draw();draw7();redrawNew()}

/* ----- Section 7, integrity: one weight, three ways to combine it ----- */
var BZH = null;
function bzHonest() {
  /* w1 from each of six satellites after one round of section 5 (K = 6, E = 5, lr = 0.5). */
  if (BZH) return BZH;
  var D = mkData(6, 7);
  BZH = D.cl.map(function (c) { return train([1.2, -1.4, .3], c.d, 5, .5)[0]; });
  return BZH;
}
function bzReported(bad, val) {
  /* The last `bad` satellites send `val` instead of their honest w1. */
  var h = bzHonest(), out = h.slice(0, 6 - bad);
  for (var i = 0; i < bad; i++) out.push(val);
  return out;
}
function bzRules(v, n, trim) {
  /* Combine one weight reported by every satellite in three ways. */
  var N = 0, avg = 0, i;
  for (i = 0; i < n.length; i++) N += n[i];
  for (i = 0; i < v.length; i++) avg += n[i] / N * v[i];            // FedAvg: weighted by n_k / n
  var s = v.slice().sort(function (a, b) { return a - b; }), m = s.length >> 1;
  var med = s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;           // even count: mean of the middle two
  var kept = s.slice(trim, s.length - trim), tm = 0;
  for (i = 0; i < kept.length; i++) tm += kept[i] / kept.length;   // drop `trim` values at each end
  return { fedavg: avg, median: med, trimmed: tm };
}
function bzDraw() {
  var bad = +$('bz1').value, val = +$('bz2').value;
  $('bz1o').textContent = bad; $('bz2o').textContent = val;
  var h = bzHonest(), v = bzReported(bad, val), r = bzRules(v, SZ, 1);
  var lo = Math.min.apply(null, h.slice(0, 6 - bad)), hi = Math.max.apply(null, h.slice(0, 6 - bad));
  var X0 = 125, X1 = 545, A = -1, B = 5;
  function X(x) { return X0 + (x - A) / (B - A) * (X1 - X0); }
  function T(x, y, s, o) { o = o || {}; return '<text x="' + x + '" y="' + y + '" style="font-size:' + (o.s || 12) + 'px;fill:var(' + (o.c || '--mute') + ')' + (o.b ? ';font-weight:700' : '') + '" text-anchor="' + (o.a || 'start') + '">' + s + '</text>'; }
  function mark(x, y, col, txt) {
    if (x < A || x > B) {                                           // off the scale: an arrow at the edge
      var e = x > B ? X1 : X0, d = x > B ? 1 : -1;
      return '<path d="M' + (e - 9 * d) + ' ' + (y - 6) + ' L' + e + ' ' + y + ' L' + (e - 9 * d) + ' ' + (y + 6) + ' Z" style="fill:var(' + col + ')"/>' +
        T(e - 13 * d, y - 9, txt + ' ' + x.toFixed(2), { a: d > 0 ? 'end' : 'start', c: col, b: 1 });
    }
    var px = X(x);
    return '<path d="M' + px + ' ' + (y - 7) + ' L' + (px + 7) + ' ' + y + ' L' + px + ' ' + (y + 7) + ' L' + (px - 7) + ' ' + y + ' Z" style="fill:var(' + col + ')"/>' +
      T(px, y - 11, x.toFixed(2), { a: 'middle', c: col, b: 1 });
  }
  var g = '<rect x="' + X(lo) + '" y="22" width="' + Math.max(2, X(hi) - X(lo)) + '" height="156" style="fill:var(--acc);opacity:.13"/>';
  g += T(8, 50, 'Sent by each', { s: 12 }) + T(8, 63, 'satellite', { s: 12 });
  h.forEach(function (x, k) {
    var y = 44 + (k % 3) * 8;
    if (k < 6 - bad) g += '<circle cx="' + X(x) + '" cy="' + y + '" r="5" style="fill:var(' + COL[k] + ');stroke:var(--surf);stroke-width:1"/>';
  });
  if (bad > 0) {
    if (val < A || val > B) {
      var e = val > B ? X1 : X0, d = val > B ? 1 : -1;
      g += '<path d="M' + (e - 9 * d) + ' 48 L' + e + ' 54 L' + (e - 9 * d) + ' 60 Z" style="fill:var(--ink)"/>' + T(e - 13 * d, 40, bad + ' bad: ' + val, { a: d > 0 ? 'end' : 'start', c: '--ink', b: 1 });
    } else {
      var bx = X(val);
      g += '<path d="M' + (bx - 6) + ' 48 L' + (bx + 6) + ' 60 M' + (bx + 6) + ' 48 L' + (bx - 6) + ' 60" style="stroke:var(--ink);stroke-width:2.5"/>' + T(bx, 40, bad + ' bad', { a: 'middle', c: '--ink', b: 1 });
    }
  }
  var rows = [['FedAvg (nₖ/n)', r.fedavg, '--c4', 98], ['Median', r.median, '--c2', 131], ['Trimmed mean', r.trimmed, '--c3', 164]];
  rows.forEach(function (q) { g += T(8, q[3] + 4, q[0], { s: 12, c: '--ink' }) + '<line x1="' + X0 + '" x2="' + X1 + '" y1="' + q[3] + '" y2="' + q[3] + '" style="stroke:var(--line);stroke-dasharray:2 4"/>' + mark(q[1], q[3], q[2], ''); });
  g += '<line x1="' + X0 + '" x2="' + X1 + '" y1="184" y2="184" style="stroke:var(--mute)"/>';
  for (var t = A; t <= B; t++) g += '<line x1="' + X(t) + '" x2="' + X(t) + '" y1="184" y2="188" style="stroke:var(--mute)"/>' + T(X(t), 200, String(t), { a: 'middle', s: 11 });
  $('bzfig').innerHTML = g;
  function f2(x) { return x.toFixed(2); }
  function inside(x) { return x >= lo - 1e-9 && x <= hi + 1e-9; }
  var share = 0; for (var k = 6 - bad; k < 6; k++) share += SZ[k] / 220;
  var s = 'The honest satellites send w₁ between ' + f2(lo) + ' and ' + f2(hi) + '. ';
  if (bad === 0) s += 'Nobody misbehaves, so all three rules land inside that range: FedAvg at ' + f2(r.fedavg) + ', the median at ' + f2(r.median) + ' and the trimmed mean at ' + f2(r.trimmed) + '.';
  else if (val >= lo && val <= hi) s += 'The bad value, ' + val + ', sits inside that range, so no rule can tell it apart from an honest one and all three land inside it. A robust rule only catches values that look unusual.';
  else {
    s += (bad === 1 ? 'One bad satellite holds ' : 'The ' + bad + ' bad satellites hold ') + Math.round(share * 100) + '% of the data, so FedAvg moves ' + Math.round(share * 100) + '% of the way toward ' + val + ' and lands at ' + f2(r.fedavg) + (inside(r.fedavg) ? ', still inside the range.' : ', outside the range.');
    s += bad < 3 ? ' The median stays at ' + f2(r.median) + ', because the middle two of the six values are still honest.' : ' With 3 of 6 bad, one of the middle two values is a bad one, so the median moves halfway to it: ' + f2(r.median) + '.';
    s += bad < 2 ? ' The trimmed mean drops the bad value and stays at ' + f2(r.trimmed) + '.' : ' The trimmed mean drops only one value at each end, so ' + (bad - 1) + ' bad value' + (bad > 2 ? 's stay' : ' stays') + ' in its average, which moves to ' + f2(r.trimmed) + '.';
  }
  $('bzv').innerHTML = s;
  show('dv-bz-state', { badSatellites: bad, valueTheySend: val, honestW1: h.map(r3), reportedW1: v.map(r3), sizes: SZ,
    honestRange: [r3(lo), r3(hi)], fedavg: r3(r.fedavg), median: r3(r.median), trimmedMean: r3(r.trimmed) });
}
if ($('bzfig')) {
  show('dv-bz-code', srcOf(bzHonest, bzReported, bzRules));
  ['bz1', 'bz2'].forEach(function (i) { $(i).addEventListener('input', bzDraw); });
  bzDraw();
}

init();initNew();drawAll();calc();
if(window.matchMedia)matchMedia('(prefers-color-scheme:dark)').addEventListener&&matchMedia('(prefers-color-scheme:dark)').addEventListener('change',drawAll);
})();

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


function mb(x){if(x<1e3&&x.toFixed(x<10?1:0)==='1000')x=1e3;return x>=1e6?(x/1e6).toFixed(2)+' TB':x>=1e3?(x/1e3).toFixed(x>=1e5?0:1)+' GB':(x<10?x.toFixed(1):x.toFixed(0))+' MB'}
function sec(x){return x<90?x.toFixed(1)+' s':(x/60).toFixed(1)+' min'}
function nn(x){return Math.abs(x-Math.round(x))<1e-9?String(Math.round(x)):x.toFixed(1)}
LC('lc-m1round',['dv-demo-state'],function(){var s=J('dv-demo-state');if(!s)return null;
 var a=s.accuracyByRound,r=s.round,acc=a[a.length-1],K=s.K,m=s.clientsPerRound,sc=el('SC')&&el('SC').checked,t;
 if(r===0)return 'Round 0: the global line is the server’s starting guess. It gets '+pc(acc)+' of the test points right, no better than a coin toss.';
 t='After '+r+' round'+(r>1?'s':'')+' the global line gets '+pc(acc)+' of the test points right';
 if(acc>=0.92)t+=', about as good as a straight line can do on these overlapping clouds (the best possible line is right about 93% of the time). More rounds now change it very little.';
 else if(acc>=0.85)t+=', close to the limit of about 93%. A few more rounds should close the gap.';
 else t+=' and is still climbing toward the limit of about 93%.';
 if(r===1&&acc>=0.92)t+=' One round is enough here because every satellite’s data comes from the same two clouds; Module 3 shows that long local training stops being safe once the satellites’ data differs.';
 if(acc<0.9&&r>=2&&((!sc&&s.localEpochs<=2)||s.learningRate<=0.2))t+=' Local training is short (E = '+s.localEpochs+', η = '+s.learningRate+'), so each round moves the line only a little and it needs more rounds.';
 if(sc&&r<=2)t+=' The epoch schedule gives rounds 1 and 2 only 2 local epochs, so they gain less than the later rounds with 5.';
 if(m<K)t+=' Only '+m+' of the '+K+' satellites '+(m===1?'trains':'train')+' each round. Every satellite draws from the same two clouds (IID data), so any of them pulls the line the same way, and the curve looks much like the run with all of them.';
 return t;});
LC('lc-m1dp',['dv-dp-state'],function(){var s=J('dv-dp-state');if(!s)return null;
 var C=s.clipNormC,sg=s.noiseMultiplier,sd=s.noiseSdPerRound,b=s.finalNoNoise,a=s.finalAverageOf20,r=s.roundsTo80;
 var mt=(el('m7').textContent.match(/\((\d+)\D+(\d+)%\)/)||[]),lo=mt[1],hi=mt[2],cost=Math.round((b-a)*100),t;
 if(sg===0){t='No noise is added (σ = 0), so only clipping acts. ';
  t+=(r!==null&&r>2)?'With C = '+C+' every update is cut down to a short step, so the model needs '+r+' rounds to reach 80% instead of 1 for plain FedAvg, though it gets there.':'Clipping at C = '+C+' barely holds the updates back, so the curve matches plain FedAvg.';
  return t+' Clipping alone hides nothing: without noise there is no privacy guarantee.';}
 t='The noise added each round has standard deviation σ·C/6 = '+sd.toFixed(2)+', which is '+(sg/6).toFixed(sg/6<10?2:1)+' times the largest update one satellite may send (C). ';
 if(r===null)t+='That swamps the six clipped updates: the average of 20 draws ends at '+pc(a)+' against '+pc(b)+' without noise, never reaches 80%, and single draws range from '+lo+'% to '+hi+'%.';
 else if(cost>=3)t+='It costs about '+cost+' points on average ('+pc(a)+' against '+pc(b)+' without noise), and single draws range from '+lo+'% to '+hi+'%, so one run can land far from the average.';
 else if(r>6)t+='The final accuracy holds up ('+pc(a)+' against '+pc(b)+' without noise), but learning is slower: the average needs '+r+' rounds to reach 80%'+(C<=0.2?', because a small clip (C = '+C+') allows only short steps.':'.');
 else t+='That is small next to the updates themselves: the average of 20 draws ends at '+pc(a)+', close to '+pc(b)+' without noise, and single draws stay between '+lo+'% and '+hi+'%.';
 return t;});
LC('lc-m1bw',['dv-bw-state'],function(){var s=J('dv-bw-state');if(!s)return null;var i=s.inputs,m=s.megabytes;
 var ch=i.clients*i.fractionChosen,t='Each round, '+nn(ch)+' chosen client'+(Math.abs(ch-1)<1e-9?'':'s')+' each receive '+mb(m.sentPerClient)+' and return '+mb(m.returnedPerClient)+'. Over '+i.rounds+' round'+(i.rounds>1?'s':'')+' that adds up to '+mb(m.total)+'.';
 var f=i.layersCommunicated*(1+i.returnedUpdateSize)/2;
 if(f<0.999)t+=' Sending '+pc(i.layersCommunicated)+' of the layers and returning '+pc(i.returnedUpdateSize)+' of what went out cuts the total to '+pc(f)+' of the full-model figure.';
 var up=m.sentPerClient*8/15,dn=m.returnedPerClient*8/111;
 t+=' For one satellite on Module 2’s links, that is '+sec(up)+' to receive the model on the 15 Mbps uplink and '+sec(dn)+' to send its update down at 111 Mbps.';
 if(up>300)t+=' Receiving alone takes longer than a whole 5-minute pass, so the model has to be spread over several passes.';
 return t;});

})();
</script>
</body>
</html>
'''
