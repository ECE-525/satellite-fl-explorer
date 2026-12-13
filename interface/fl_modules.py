"""Interactive learning modules 1-8, shown on the Learn page.

render_learn_hub() is the whole Learn page: a switch between these interactive
modules and a tab of additional resources. app.py only needs
this one import, which replaces `from interface.learn import render_learn`:
    from interface.fl_modules import render_learn_hub as render_learn_page
render_modules() is the module picker on its own.

Each lesson is one self-contained HTML document, kept in module1.py to module8.py
next to this file, and shown with streamlit.components.v1.html, so it needs no extra
package and no data file.

Two small things are added to every lesson when it is shown:
  * the lesson is forced to its light theme, because this app is light-themed
    (change THEME to None to follow the visitor's device setting instead);
  * a script makes the frame as tall as the lesson, so the page scrolls once,
    and makes the lesson's "#section" links scroll the page.
"""
from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components

from interface import module1, module2, module3, module4, module5, module6, module7, module8

MODULES = {
    "Module 1 · FL basics": module1.HTML,
    "Module 2 · Satellite application": module2.HTML,
    "Module 3 · IID vs non-IID": module3.HTML,
    "Module 4 · Intermittent contact": module4.HTML,
    "Module 5 · Staleness and scheduling": module5.HTML,
    "Module 6 · Resource heterogeneity": module6.HTML,
    "Module 7 · Inter-satellite links": module7.HTML,
    "Module 8 · Split federated learning": module8.HTML,
}

THEME = "light"  # "light", "dark", or None to follow the visitor's device setting

_FRAME_SCRIPT = """
<script>
(function () {
  function fit() {
    try {
      var b = document.body, cs = getComputedStyle(b);
      var h = Math.ceil(b.getBoundingClientRect().height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom));
      var f = window.frameElement;
      if (!f || h <= 0) return;
      if (Math.abs(f.getBoundingClientRect().height - h) > 2) f.style.height = h + "px";
      // Streamlit keeps the frame's wrapper at the height we asked for; make it follow, or the
      // page footer is drawn on top of the lesson.
      var c = f.parentElement;
      if (c && Math.abs(c.getBoundingClientRect().height - h) > 2) c.style.height = h + "px";
    } catch (e) {}
  }
  window.addEventListener("load", fit);
  window.addEventListener("resize", fit);
  if (window.ResizeObserver) new ResizeObserver(fit).observe(document.body);
  setTimeout(fit, 300);
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    var t = document.getElementById(a.getAttribute("href").slice(1));
    if (!t) return;
    e.preventDefault();
    t.scrollIntoView({ behavior: "smooth", block: "start" });
  });
})();
</script>
<style>section[id]{scroll-margin-top:72px}</style>
"""


def _frame_html(html: str) -> str:
    if THEME:
        html = html.replace(
            "<head>",
            "<head><script>document.documentElement.setAttribute('data-theme','%s');</script>" % THEME,
            1,
        )
    head, sep, tail = html.rpartition("</body>")
    return head + _FRAME_SCRIPT + sep + tail


def render_modules() -> None:
    choice = st.radio(
        "Module", list(MODULES), horizontal=True, key="learn_module", label_visibility="collapsed"
    )
    components.html(_frame_html(MODULES[choice]), height=1400, scrolling=True)


# Background reading, listed under the module it goes with. To add a source, add one line to a list
# below: _src(title, where it is published, link, one sentence on what it covers).
def _src(title: str, where: str, url: str, about: str) -> dict:
    return {"title": title, "where": where, "url": url, "about": about}


IBM_BLOG = _src(
    "What is federated learning?", "IBM Research blog",
    "https://research.ibm.com/blog/what-is-federated-learning",
    "A plain-language overview: why training moves to where the data is, how that fits privacy rules, "
    "and how it applies to data streaming from sensors, including those on satellites.",
)
DLAI_COURSE = _src(
    "Intro to Federated Learning (short course)", "DeepLearning.AI",
    "https://learn.deeplearning.ai/courses/intro-to-federated-learning",
    "A beginner course on why federated learning is used, how a training round works, which settings can be "
    "tuned (such as how clients are chosen each round), and how privacy techniques such as differential privacy fit in. "
    "Its exercises use the Flower framework.",
)
KAIROUZ = _src(
    "Advances and Open Problems in Federated Learning", "arXiv survey (1912.04977)",
    "https://arxiv.org/abs/1912.04977",
    "A long survey of the field: how federated learning works, and open problems such as non-IID data, "
    "communication cost and privacy.",
)
MEDIUM_NONIID = _src(
    "Federated Learning and the Non-IID Challenge", "Medium",
    "https://medium.com/@manansrivastava01/federated-learning-and-the-non-iid-challenge-850a27d5ac4d",
    "A short article on how clients holding different kinds of data affects how well and how fast the shared "
    "model converges, and what can be done about it.",
)
SAT_FL = _src(
    "Federated Learning in Satellite Constellations", "arXiv (2206.00307)",
    "https://arxiv.org/abs/2206.00307",
    "An article on the new context satellite constellations bring to federated learning, where connectivity "
    "is limited and intermittent.",
)

MCMAHAN = _src(
    "Communication-Efficient Learning of Deep Networks from Decentralized Data", "arXiv (1602.05629)",
    "https://arxiv.org/abs/1602.05629",
    "The paper that introduced federated averaging (FedAvg), the method Modules 1 to 4 use, and showed it "
    "needs far fewer communication rounds than sending every update to the server.",
)
FEDPROX = _src(
    "Federated Optimization in Heterogeneous Networks", "arXiv (1812.06127)",
    "https://arxiv.org/abs/1812.06127",
    "The paper that introduced FedProx, the proximal term behind the strength slider in Module 3 and the partial-work "
    "rule of Module 6, for clients whose data and computing power differ.",
)
ZHAO_NONIID = _src(
    "Federated Learning with Non-IID Data", "arXiv (1806.00582)",
    "https://arxiv.org/abs/1806.00582",
    "An early study showing that accuracy drops when clients hold different kinds of data, and a fix that "
    "shares a small dataset among the clients.",
)
SHOKRI = _src(
    "Membership Inference Attacks Against Machine Learning Models", "arXiv (1610.05820)",
    "https://arxiv.org/abs/1610.05820",
    "The study of attacks that tell whether a particular record was in a model's training data, one of the "
    "privacy risks in Module 1.",
)
MELIS = _src(
    "Exploiting Unintended Feature Leakage in Collaborative Learning", "arXiv (1805.04049)",
    "https://arxiv.org/abs/1805.04049",
    "Shows that the updates shared in collaborative and federated learning can reveal facts about other "
    "participants' data, such as properties the model was never trained to predict.",
)
ZHU_DLG = _src(
    "Deep Leakage from Gradients", "arXiv (1906.08935)",
    "https://arxiv.org/abs/1906.08935",
    "Shows that training images and text can be rebuilt from the gradients that clients share.",
)
RAZMI = _src(
    "On-board Federated Learning for Satellite Clusters with Inter-Satellite Links", "arXiv (2307.08346)",
    "https://arxiv.org/abs/2307.08346",
    "A follow-up on satellites in one orbit that link to their neighbours, so that updates reach the ground "
    "faster even though each satellite sees the station only briefly.",
)

SAT_FL_IEEE = _src(
    "Federated Learning in Satellite Constellations", "IEEE Network, vol. 38, issue 2 (may need a library login)",
    "https://ieeexplore.ieee.org/abstract/document/10121575",
    "The published IEEE Network version of the article above, by the same authors.",
)
TENG_INTERMITTENT = _src(
    "Communication-Efficient Satellite-Ground Federated Learning Over Intermittent LEO Satellite Networks",
    "IEEE Transactions on Mobile Computing, early access (may need a library login)",
    "https://ieeexplore.ieee.org/abstract/document/11667224",
    "A federated learning paper for low-Earth-orbit satellite imagery that targets the communication limits "
    "caused by satellites moving fast and being in contact only intermittently.",
)

STALE_ASYNC = _src(
    "Ground-Assisted Federated Learning in LEO Satellite Constellations", "IEEE Wireless Communications Letters, vol. 11, no. 4, 2022 (arXiv 2109.01348)",
    "https://arxiv.org/abs/2109.01348",
    "Introduces FedSat, an asynchronous version of FedAvg for satellites in which each satellite's newest model replaces its "
    "previous share of the average, and compares it with FedAvg and FedAsync (Module 5).",
)
SCHEDULING = _src(
    "Scheduling for Ground-Assisted Federated Learning in LEO Satellite Constellations", "EUSIPCO 2022 (arXiv 2206.01952)",
    "https://arxiv.org/abs/2206.01952",
    "Uses the predictable passes of satellites to decide when each one should take the model, so that its update is "
    "less stale (Module 5).",
)
FEDASYNC = _src(
    "Asynchronous Federated Optimization", "arXiv (1903.03934)",
    "https://arxiv.org/abs/1903.03934",
    "FedAsync: the server mixes each arriving model into the global one, with a weight that can shrink for stale updates (Module 5).",
)
FEDBUFF = _src(
    "Federated Learning with Buffered Asynchronous Aggregation", "AISTATS 2022, PMLR 151",
    "https://proceedings.mlr.press/v151/nguyen22b.html",
    "FedBuff: the server collects several updates before it changes the model, which keeps it compatible with secure aggregation (Module 5).",
)
FEDNOVA = _src(
    "Tackling the Objective Inconsistency Problem in Heterogeneous Federated Optimization", "NeurIPS 2020 (arXiv 2007.07481)",
    "https://arxiv.org/abs/2007.07481",
    "Shows that averaging clients that took different numbers of local steps favors the ones that took more, and proposes "
    "FedNova's normalized averaging (Module 6).",
)

FEDLEO = _src(
    "Optimizing Federated Learning in LEO Satellite Constellations via Intra-Plane Model Propagation and Sink Satellite Scheduling",
    "arXiv (2302.13447)", "https://arxiv.org/abs/2302.13447",
    "FedLEO: passing the model along each orbit and scheduling sink satellites from predicted visibility (Module 7).",
)
FEDSPACE = _src(
    "FedSpace: An Efficient Federated Learning Framework at Satellites and Ground Stations", "arXiv (2202.01267)",
    "https://arxiv.org/abs/2202.01267",
    "Uses predicted contacts with many ground stations to decide when to aggregate, balancing idle satellites "
    "against stale updates (Modules 5 and 7).",
)
SPLITFED = _src(
    "SplitFed: When Federated Learning Meets Split Learning", "AAAI 2022 (arXiv 2004.12088)",
    "https://arxiv.org/abs/2004.12088",
    "Combines split learning, where the network is cut between client and server, with federated averaging, and "
    "compares the communication of the approaches (Module 8).",
)
FL_VS_SL = _src(
    "End-to-End Evaluation of Federated Learning and Split Learning for Internet of Things", "arXiv (2003.13376)",
    "https://arxiv.org/abs/2003.13376",
    "Compares the two on imbalanced and non-IID data; split learning was very sensitive to non-IID data (Module 8).",
)
SFL_LEO = _src(
    "SFL-LEO: Asynchronous Split-Federated Learning Design for LEO Satellite-Ground Network Framework", "arXiv (2504.13479)",
    "https://arxiv.org/abs/2504.13479",
    "Split-federated learning for satellites that keep training between passes with a small local loss (Module 8).",
)
LEO_SPLIT = _src(
    "LEO-Split: A Semi-Supervised Split Learning Framework over LEO Satellite Networks", "arXiv (2501.01293)",
    "https://arxiv.org/abs/2501.01293",
    "Split learning for satellites; notes Planet's onboard Jetson has 1/10 of an RTX 3090's GPU cores and that "
    "intermittent contact made convergence roughly ten times slower (Modules 2 and 8).",
)
FEDSN = _src(
    "FedSN: A Federated Learning Framework over Heterogeneous LEO Satellite Networks", "arXiv (2311.01483)",
    "https://arxiv.org/abs/2311.01483",
    "Gives each satellite a sub-model sized to its computing budget, and handles stale updates (Modules 6 and 8).",
)
EUROSAT = _src(
    "EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification", "arXiv (1709.00029)",
    "https://arxiv.org/abs/1709.00029",
    "The 27,000 labelled Sentinel-2 images in 10 classes used for Module 8's cost calculations.",
)

# ---- Added to match the report's reference list (references.bib)
LI_SURVEY = _src(
    "Federated Learning: Challenges, Methods, and Future Directions", "IEEE Signal Processing Magazine, 2020 (arXiv 1908.07873)",
    "https://arxiv.org/abs/1908.07873",
    "A short survey of what makes federated learning hard: costly communication, devices that differ, data that "
    "differs between clients, and privacy.",
)
DP_FEDAVG = _src(
    "Learning Differentially Private Recurrent Language Models", "ICLR 2018 (arXiv 1710.06963)",
    "https://arxiv.org/abs/1710.06963",
    "Adds user-level differential privacy to federated averaging, the idea behind the clipping and noise steps in "
    "Module 1's privacy section.",
)
NEURIPS_TUTORIAL = _src(
    "Federated Learning and Analytics: Industry Meets Academia", "NeurIPS 2020 tutorial (Kairouz, McMahan, Smith)",
    "https://sites.google.com/view/fl-tutorial/",
    "A tutorial introduction to federated learning, with deep dives on federated optimization and differential "
    "privacy, and examples of compressing updates.",
)
COURSE_LECTURE = _src(
    "Lecture L4: Introduction to Federated Learning", "ECE 425/525 lecture slides, University of Arizona",
    "",
    "The course lecture that introduced federated learning, including the LoRA arithmetic used in Module 1.",
)
YUAN_FEDPROX = _src(
    "On Convergence of FedProx: Local Dissimilarity Invariant Bounds, Non-smoothness and Beyond", "NeurIPS 2022 (arXiv 2206.05187)",
    "https://arxiv.org/abs/2206.05187",
    "A newer analysis showing FedProx can converge without strict assumptions on how different the clients' data are (Module 3).",
)
ZENG_ADAPTIVE = _src(
    "On the Power of Adaptive Weighted Aggregation in Heterogeneous Federated Learning and Beyond", "arXiv (2310.02702)",
    "https://arxiv.org/abs/2310.02702",
    "A study of giving clients adaptive weights, instead of fixed ones, when the server averages updates from "
    "clients whose data differ (Module 3).",
)
WANG_TSP = _src(
    "A Novel Framework for the Analysis and Design of Heterogeneous Federated Learning", "IEEE Transactions on Signal Processing, vol. 69, 2021 (may need a library login)",
    "https://doi.org/10.1109/TSP.2021.3106104",
    "The journal version of the FedNova work: why plain weighted averaging goes wrong when clients do different "
    "numbers of local steps, and FedNova's normalized averaging as the fix (Module 6).",
)
JIA_ASYNC = _src(
    "Asynchronous Federated Caching Strategy for Multi-Satellite Collaboration Based on Deep Reinforcement Learning",
    "IEEE Transactions on Network and Service Management, vol. 22, no. 3, 2025 (may need a library login)",
    "https://doi.org/10.1109/TNSM.2025.3560833",
    "Uses asynchronous federated learning among satellites to predict which content users will want, without "
    "clients uploading their data (Module 5).",
)
HAN_COOPERATIVE = _src(
    "Cooperative Federated Learning Over Ground-to-Satellite Integrated Networks: Joint Local Computation and Data Offloading",
    "IEEE Journal on Selected Areas in Communications, vol. 42, no. 5, 2024 (may need a library login)",
    "https://doi.org/10.1109/JSAC.2024.3365901",
    "Satellites help ground devices in remote areas train a model, and hand the model and data to the next "
    "satellite over inter-satellite links when their coverage time runs out (Module 7).",
)
WANG_LISL = _src(
    "Dynamic Laser Inter-Satellite Link Scheduling Based on Federated Reinforcement Learning: An Asynchronous Hierarchical Architecture",
    "IEEE Transactions on Wireless Communications, vol. 23, no. 10, 2024 (may need a library login)",
    "https://doi.org/10.1109/TWC.2024.3411169",
    "Schedules laser links between satellites with federated reinforcement learning, using asynchronous "
    "aggregation between LEO and GEO satellites (Module 7).",
)
FEDRINGS = _src(
    "FedRings: A Scalable and Topology-Aware Federated Learning Framework for LEO Satellite Constellations", "arXiv (2608.03436)",
    "https://arxiv.org/abs/2608.03436",
    "Uses the ring shape of each orbital plane, with links inside and between planes, to organize federated "
    "learning across a constellation (Module 7).",
)
SATSFL = _src(
    "Towards Fast and Robust Split Federated Learning over Satellite-Based Computing Networks", "TechRxiv preprint, 2026",
    "https://www.techrxiv.org/doi/10.36227/techrxiv.177222970.07456158/v1",
    "SatSFL: split federated learning for satellites that keeps training during disconnections and compresses "
    "the slow ground-to-satellite link (Modules 2 and 8).",
)

SOURCES_BY_MODULE = {
    "Module 1 · FL basics": [IBM_BLOG, DLAI_COURSE, KAIROUZ, LI_SURVEY, NEURIPS_TUTORIAL, COURSE_LECTURE, MCMAHAN, SHOKRI, MELIS, ZHU_DLG, DP_FEDAVG],
    "Module 2 · Satellite application": [SAT_FL, SAT_FL_IEEE, RAZMI, LEO_SPLIT, SATSFL],
    "Module 3 · IID vs non-IID": [MEDIUM_NONIID, KAIROUZ, ZHAO_NONIID, FEDPROX, YUAN_FEDPROX, ZENG_ADAPTIVE],
    "Module 4 · Intermittent contact": [SAT_FL, SAT_FL_IEEE, RAZMI, SCHEDULING, FEDSPACE, TENG_INTERMITTENT, DLAI_COURSE],
    "Module 5 · Staleness and scheduling": [SAT_FL, SAT_FL_IEEE, STALE_ASYNC, SCHEDULING, FEDASYNC, FEDBUFF, JIA_ASYNC, KAIROUZ],
    "Module 6 · Resource heterogeneity": [FEDPROX, FEDNOVA, WANG_TSP, KAIROUZ, SAT_FL, DLAI_COURSE],
    "Module 7 · Inter-satellite links": [SAT_FL, SAT_FL_IEEE, RAZMI, FEDLEO, FEDSPACE, HAN_COOPERATIVE, WANG_LISL, FEDRINGS],
    "Module 8 · Split federated learning": [KAIROUZ, SPLITFED, FL_VS_SL, SFL_LEO, FEDSN, SATSFL, EUROSAT],
}

# Reading that goes beyond Modules 1 to 8, in groups. Add the sources for the later modules here.
# Each group is a heading and a list of _src(...) entries.
MORE_RESOURCES = {
    "Computing in orbit: companies and announcements": [
        _src(
            "NVIDIA Launches Space Computing, Rocketing AI Into Orbit", "NVIDIA press release (PDF)",
            "https://nvidianews.nvidia.com/_gallery/download_pdf/69b862883d633209022fb394/",
            "NVIDIA's announcement of computing platforms for orbital data centers, satellite imagery analysis and "
            "spacecraft, with Planet and Starcloud among the partners named.",
        ),
        _src(
            "Nvidia-backed Starcloud trains first AI model in space", "CNBC, December 10, 2025",
            "https://www.cnbc.com/2025/12/10/nvidia-backed-starcloud-trains-first-ai-model-in-space-orbital-data-centers.html",
            "A news report on Starcloud's satellite, which carries an NVIDIA GPU, training an AI model in orbit.",
        ),
        _src(
            "Why we should train AI in space", "Starcloud white paper (September 2024, then Lumen Orbit)",
            "https://starcloudinc.github.io/wp.pdf",
            "Argues that data centers in orbit could avoid the power limits on Earth by using nearly continuous "
            "sunlight and radiating heat away into space.",
        ),
        _src(
            "Starcloud-1", "Starcloud",
            "https://www.starcloud.com/starcloud-1",
            "The satellite that carried the first NVIDIA H100 GPU into orbit, launched in November 2025.",
        ),
        _src(
            "Starcloud-2", "Starcloud",
            "https://www.starcloud.com/starcloud-2",
            "The company's first commercial mission: a small satellite with a GPU cluster and storage for running "
            "AI in orbit, planned to be operating in a sun-synchronous orbit by 2027.",
        ),
        _src(
            "Starcloud-3", "Starcloud",
            "https://www.starcloud.com/starcloud-3",
            "A third-generation satellite for processing data sent directly from devices, described as a step "
            "toward data centers in space. The page gives no launch date.",
        ),
        _src(
            "Starcloud-4", "Starcloud",
            "https://www.starcloud.com/starcloud-4",
            "The fourth step on Starcloud's roadmap. The page points to the white paper and gives no hardware or "
            "dates.",
        ),
        _src(
            "Planet", "Planet Labs",
            "https://www.planet.com/",
            "The company that operates daily Earth-imaging satellites and sells imagery and analytics. Module 2 "
            "mentions the NVIDIA Jetson computer on its satellites.",
        ),
        _src(
            "At TED, Robbie Schingler explores the promise of planetary intelligence", "Planet, August 2026",
            "https://www.planet.com/pulse/at-ted-robbie-schingler-explores-the-promise-of-planetary-intelligence/",
            "A recap of a TED talk on using satellite imagery and AI to track change worldwide, and of Planet's "
            "beta AI app.",
        ),
        _src(
            "Planet constellations and capabilities", "Planet Labs",
            "https://www.planet.com/constellations/#capabilities",
            "Planet's satellite lineup (SuperDove, Pelican, Tanager and others). It says the newest satellites carry "
            "an NVIDIA Jetson for on-orbit edge computing; the page does not mention federated learning.",
        ),
    ],
    "Research papers": [
        _src(
            "Age-Aware and Energy-Constrained Optimization for Routing and Computation Offloading in LEO Satellite Networks",
            "IEEE Transactions on Mobile Computing (may need a library login)",
            "https://ieeexplore.ieee.org/abstract/document/11593089",
            "A paper on routing data and offloading computation in low-Earth-orbit networks when energy is limited.",
        ),
        _src(
            "OSGS: A Framework for Online Scheduling of Satellite-Ground Collaborative Inference With Space Edge Computing",
            "IEEE Transactions on Services Computing, vol. 19, issue 4 (may need a library login)",
            "https://ieeexplore.ieee.org/abstract/document/11498484",
            "A paper on scheduling inference work between satellites and the ground using computing on the satellites.",
        ),
        SATSFL,
    ],
    "How this site was designed": [
        _src(
            "Transformer Explainer: Learning LLM Transformers with Interactive Visual Explanation and Experimentation",
            "CHI 2026", "https://doi.org/10.1145/3772318.3791725",
            "An interactive explainer whose linked views, from overview to detail, shaped how these lessons are laid out.",
        ),
        _src(
            "Diffusion Explainer: Visual Explanation for Text-to-image Stable Diffusion", "arXiv (2305.03509)",
            "https://arxiv.org/abs/2305.03509",
            "Another interactive explainer that connects a simple view of a model to its inner steps.",
        ),
        _src(
            "A Taxonomy for Learning, Teaching, and Assessing: A Revision of Bloom's Taxonomy of Educational Objectives",
            "Anderson and Krathwohl (eds.), Longman, 2001", "",
            "The revised Bloom's taxonomy behind the Beginner, Intermediate and Advanced levels and the tags on every activity.",
        ),
        _src(
            "Classroom Demonstrations: Learning Tools or Entertainment?", "American Journal of Physics, vol. 72, no. 6, 2004",
            "https://doi.org/10.1119/1.1707018",
            "Found that students who predict a demonstration's outcome first understand it better, the reason the "
            "experiments ask for a prediction before they run.",
        ),
    ],
    "Software used to build the site": [
        _src("Streamlit", "Streamlit Inc.", "https://streamlit.io",
             "The Python framework the whole site runs on."),
        _src("PyTorch: An Imperative Style, High-Performance Deep Learning Library", "NeurIPS 2019 (arXiv 1912.01703)",
             "https://arxiv.org/abs/1912.01703",
             "The deep learning library used for the recorded EuroSAT studies and the Live EuroSAT Lab."),
        _src("Plotly for Python", "Plotly Technologies Inc.", "https://plotly.com/python/",
             "The charting library behind the interactive plots on the Explore & Results page."),
    ],
}


def _source_list(sources: list[dict]) -> None:
    for s in sources:
        title = f"[{s['title']}]({s['url']})" if s["url"] else s["title"]
        st.markdown(f"- **{title}**  \n  {s['where']}. {s['about']}")


def render_sources() -> None:
    """The 'Additional resources' tab: background reading for each module, then more resources."""
    st.subheader("Additional resources")
    st.caption("Background reading for each lesson. Each link opens the original page.")
    for name, sources in SOURCES_BY_MODULE.items():
        st.markdown(f"#### {name}")
        _source_list(sources)
    st.markdown("#### More resources")
    st.caption("Reading that goes beyond Modules 1 to 8: computing in orbit, further research papers, how this site was designed, and the software it runs on.")
    if MORE_RESOURCES:
        for group, sources in MORE_RESOURCES.items():
            st.markdown(f"##### {group}")
            _source_list(sources)
    else:
        st.write("More resources will be added here as new modules are released.")


def _view_box(key: str):
    """A container with its own identity (the key argument needs Streamlit 1.43 or newer)."""
    try:
        return st.container(key=key)
    except TypeError:
        return st.container()


LEARN_VIEWS = ["Interactive modules", "Additional resources"]


def render_learn_hub() -> None:
    """The Learn page: the interactive modules, and a tab of additional resources."""
    view = st.radio(
        "Learn view", LEARN_VIEWS, horizontal=True, key="learn_view", label_visibility="collapsed"
    )
    # Each view sits in its own keyed container. Without that, Streamlit reuses the lesson
    # frame's wrapper for the sources list and the wrapper keeps the lesson's tall height.
    if view == LEARN_VIEWS[0]:
        with _view_box("learn_view_modules"):
            render_modules()
    else:
        with _view_box("learn_view_sources"):
            render_sources()
