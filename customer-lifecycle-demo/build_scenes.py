#!/usr/bin/env python3
"""Generates the scene files for the Customer Lifecycle demo. All data is dummy."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compositions")
os.makedirs(OUT, exist_ok=True)

LIFECYCLE = "Skyline Homes – Enquiry to Possession"
# name, in stage now, reached, color index
STAGES = [
    ("New Enquiry", 3, 18),
    ("Site Visit Scheduled", 3, 15),
    ("Site Visit Done", 3, 12),
    ("Negotiation", 2, 9),
    ("Token Paid", 2, 7),
    ("Agreement Signed", 1, 5),
    ("Possession Handed Over", 4, 4),
]
TOTAL = 18
# customer, current stage index, assigned to, days
CUSTOMERS = [
    ("Ananya Iyer", 2, "Neha Sharma", 9),
    ("Rohan Mehta", 2, "Skyline AI Agent", 8),
    ("Kavya Nair", 2, "Amit Verma", 8),
    ("Vikram Shah", 3, "Neha Sharma", 7),
    ("Priya Desai", 3, "Ritu Das", 7),
    ("Arjun Kapoor", 4, "Amit Verma", 6),
    ("Sneha Kulkarni", 4, "Skyline AI Agent", 6),
    ("Imran Qureshi", 5, "Ritu Das", 5),
    ("Meera Joshi", 6, "Neha Sharma", 11),
    ("Aditya Rao", 6, "Amit Verma", 11),
    ("Pooja Bhatt", 6, "Ritu Das", 10),
    ("Siddharth Menon", 6, "Skyline AI Agent", 10),
    ("Nisha Verma", 0, "Skyline AI Agent", 2),
    ("Karan Malhotra", 0, "Neha Sharma", 1),
    ("Tanvi Patil", 0, "Amit Verma", 1),
    ("Rahul Saxena", 1, "Ritu Das", 3),
    ("Divya Pillai", 1, "Skyline AI Agent", 3),
    ("Farhan Ali", 1, "Neha Sharma", 4),
]

# Frame geometry (see assets/ui.css): window at (100,60); main at window + (68,60)
MAIN_X, MAIN_Y = 168, 120

LOGO = (
    '<svg width="34" height="24" viewBox="0 0 34 24"><path d="M2 13 L9 20 L22 4" stroke="#1f9d57" '
    'stroke-width="4.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 17 '
    'L17 20 L31 4" stroke="#1f9d57" stroke-width="4.2" fill="none" stroke-linecap="round" '
    'stroke-linejoin="round"/></svg>'
)
CURSOR_SVG = (
    '<svg viewBox="0 0 24 24" width="34" height="34"><path d="M3 2 L3 20 L8 15.5 L11.5 22.5 L14.5 21 '
    'L11 14 L18 14 Z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
)


def pct(a, b):
    return round(a / b * 100)


def cursor(p):
    return f'<div class="cursor" id="{p}-cur">{CURSOR_SVG}<div class="ring" id="{p}-ring"></div></div>'


def chrome(p, main, rail_on=4, extra=""):
    icons = "".join(f'<i class="{"on" if i == rail_on else ""}"></i>' for i in range(9))
    return (
        f'<div class="win" id="{p}-win"><div class="topbar"><div class="logo">{LOGO}DoubleTick</div>'
        f'<div class="sp"></div><span class="tl"><b>What\'s New</b></span><span class="tl">Support</span>'
        f'<div class="avatar">NS</div></div><div class="rail">{icons}</div>'
        f'<div class="main" id="{p}-main">{main}</div>{extra}</div>'
    )


def detail_header(p, funnel_tab=False):
    map_cls, fun_cls = ("t", "t on") if funnel_tab else ("t on", "t")
    return f"""
<div class="ph"><span class="back">&#8592;</span><h2>{LIFECYCLE}</h2><span class="badge g">Active</span>
<span class="badge b" id="{p}-testbadge">Test mode</span><div class="sp"></div>
<div class="toggle">Active <span class="tg"></span></div><span class="btn">Edit lifecycle</span></div>
<div class="banner" id="{p}-banner"><span id="{p}-livetxt" data-layout-allow-overlap style="position:absolute;left:22px;top:21px;opacity:0;color:#155a35">This lifecycle is <b>live</b> &#8212; stages are locked in, and every customer move is tracked.</span><span id="{p}-bantxt" data-layout-allow-overlap>This lifecycle is in <b>test mode</b> &#8212; stages can still be edited while you get the shape right. Customer moves are recorded either way.</span>
<div class="sp"></div><span class="btn pri" id="{p}-golive">Go live</span></div>
<div class="tabs"><span class="{map_cls}" id="{p}-tmap">Stage map</span><span class="{fun_cls}" id="{p}-tfun">Funnel</span>
<div class="sp"></div><span class="chip">Last 30 days &#9662;</span><span class="chip">All channels &#9662;</span><span class="chip">All tags &#9662;</span></div>"""


CARD_X, CARD_W, CARD_H, GAP = 614, 360, 140, 80


def card_top(i):
    return 30 + i * (CARD_H + GAP)


def map_view(p):
    cards = []
    for i, (nm, n, _r) in enumerate(STAGES):
        c = i + 1
        y = card_top(i)
        on = i == 1
        auto = '<span style="color:var(--dt-green);font-weight:700">On</span>' if on else "<span>Off</span>"
        cards.append(
            f'<div class="scard {p}-card" id="{p}-card{i}" style="left:{CARD_X}px;top:{y}px;'
            f'border-color:var(--c{c});background:var(--b{c})"><div class="nm">{nm}</div>'
            f'<div class="ct" style="color:var(--c{c})">{n}<small>in this stage</small></div>'
            f'<div class="ft"><span>&#9889; Automation</span>{auto}</div></div>'
        )
        if i < len(STAGES) - 1:
            nxt = STAGES[i + 1][2]
            ay = y + CARD_H
            cards.append(
                f'<div class="arrow" style="left:{CARD_X + CARD_W // 2 - 1}px;top:{ay}px;height:{GAP}px"></div>'
            )
            cards.append(
                f'<div class="pill {p}-pill" id="{p}-pill{i}" style="left:{CARD_X + CARD_W // 2 + 18}px;'
                f'top:{ay + GAP // 2 - 15}px">{nxt} moved on &#183; {pct(nxt, STAGES[i][2])}%</div>'
            )
    segs = "".join(
        f'<div style="flex:1"><div style="height:7px;border-radius:4px;background:var(--c{i + 1})"></div>'
        f'<div style="font-size:14px;color:var(--ink-2);margin-top:7px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{nm}</div>'
        f'<div style="font-size:15px;font-weight:700;margin-top:2px">{n} &#183; {pct(n, TOTAL)}%</div></div>'
        for i, (nm, n, _r) in enumerate(STAGES)
    )
    return f"""
<div id="{p}-vp" style="position:absolute;left:32px;right:32px;top:250px;height:530px;overflow:hidden" data-layout-allow-overflow>
  <div style="position:absolute;left:0;top:24px;width:440px">
    <div style="font-size:22px;font-weight:700">Customer journey by stage</div>
    <div style="font-size:16px;color:var(--ink-3);margin-top:8px;line-height:1.45">Cards are stages; arrows are the moves DoubleTick observed.</div>
    <div style="display:flex;gap:14px;margin-top:20px">
      <div style="background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px"><div style="font-size:30px;font-weight:800">18</div><div style="font-size:14px;color:var(--ink-3)">customers in the lifecycle</div></div>
      <div style="background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px"><div style="font-size:30px;font-weight:800">0</div><div style="font-size:14px;color:var(--ink-3)">stalled in a stage</div></div>
    </div>
  </div>
  <div id="{p}-mapcol" style="position:absolute;left:0;top:0;width:1588px;height:1600px">{''.join(cards)}</div>
</div>
<div id="{p}-strip" style="position:absolute;left:32px;right:32px;bottom:22px;height:96px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 20px">
  <div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700;color:var(--ink-3);letter-spacing:.05em"><span>WHERE EVERYONE IS TODAY</span><span>18 CUSTOMERS TRACKED</span></div>
  <div style="display:flex;gap:14px;margin-top:10px">{segs}</div>
</div>"""


def scene(cid, body, script, extra_css=""):
    return f"""<template>
  <link rel="stylesheet" href="assets/ui.css" />
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    {extra_css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
    <div class="bg"></div>
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{script}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


def click(p, t):
    """cursor click ring + press at time t"""
    return (
        f'      tl.fromTo("#{p}-ring", {{opacity: 0.9, scale: 0.3}}, {{opacity: 0, scale: 1.4, duration: 0.45, ease: "power2.out", immediateRender: false}}, {t});\n'
        f'      tl.fromTo("#{p}-cur svg", {{scale: 1}}, {{scale: 0.82, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false}}, {t - 0.04});\n'
    )


def write(name, text):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(text)


# ───────────────────────── S1: hook ─────────────────────────
track_x0, track_x1, track_y = 230, 1690, 620
step = (track_x1 - track_x0) / 6
dots, labels = [], []
for i, (nm, _n, _r) in enumerate(STAGES):
    x = track_x0 + i * step
    c = i + 1
    dots.append(
        f'<div class="s1-dot" id="s1-dot{i}" style="position:absolute;left:{x - 17:.0f}px;top:{track_y - 17}px;width:34px;height:34px;'
        f'border-radius:50%;background:#fff;border:6px solid var(--c{c})"></div>'
    )
    above = i % 2 == 1
    ty = track_y - 92 if above else track_y + 40
    labels.append(
        f'<div class="s1-lab" id="s1-lab{i}" style="position:absolute;left:{x - 150:.0f}px;top:{ty}px;width:300px;text-align:center;'
        f'font-size:26px;font-weight:700;color:var(--c{c})">{nm}</div>'
    )
avatars = []
AV = [("NV", 0, -1), ("RS", 1, 1), ("AI", 2, -1), ("VS", 3, 1), ("AK", 4, -1), ("IQ", 5, 1), ("MJ", 6, -1), ("KM", 0, 1)]
for k, (ini, si, side) in enumerate(AV):
    x = track_x0 + si * step + (side * 46) - 26
    y = track_y - 26 + (-150 if side < 0 else 120) + (k % 2) * 10
    avatars.append(
        f'<div class="s1-av" id="s1-av{k}" style="position:absolute;left:{x:.0f}px;top:{y}px;width:52px;height:52px;border-radius:50%;'
        f'background:#fff;border:2px solid #cfe3d7;box-shadow:0 8px 20px rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center;'
        f'font:700 18px Inter,sans-serif;color:var(--ink-2)">{ini}<span style="position:absolute;right:-8px;top:-10px;width:24px;height:24px;border-radius:50%;'
        f'background:var(--dt-green);color:#fff;font-size:15px;display:flex;align-items:center;justify-content:center">?</span></div>'
    )
s1_body = f"""
    <div id="s1-stage" style="position:absolute;inset:0;font-family:Inter,sans-serif;color:var(--ink)">
      <div id="s1-h1" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-size:88px;font-weight:800;letter-spacing:-0.03em">Every lead takes a journey.</div>
      <div id="s1-h2" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-size:88px;font-weight:800;letter-spacing:-0.03em;opacity:0">Where is each one <span style="color:var(--dt-green)">right now?</span></div>
      <div id="s1-line" style="position:absolute;left:{track_x0}px;top:{track_y - 3}px;width:{track_x1 - track_x0}px;height:6px;border-radius:3px;background:linear-gradient(90deg,var(--c1),var(--c2),var(--c3),var(--c4),var(--c5),var(--c6),var(--c7))"></div>
      {''.join(dots)}
      {''.join(labels)}
      {''.join(avatars)}
    </div>"""
s1_script = """      tl.fromTo("#s1-h1", {scale: 1.04}, {scale: 1, duration: 1.2, ease: "power2.out"}, 0);
      tl.fromTo("#s1-line", {scaleX: 0, transformOrigin: "0% 50%"}, {scaleX: 1, duration: 3.0, ease: "power1.inOut"}, 2.0);
"""
for i in range(7):
    t = 2.0 + i * 0.5
    s1_script += f'      tl.fromTo("#s1-dot{i}", {{scale: 0}}, {{scale: 1, duration: 0.35, ease: "back.out(2.4)"}}, {t:.2f});\n'
    s1_script += f'      tl.fromTo("#s1-lab{i}", {{opacity: 0, y: 12}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, {t + 0.08:.2f});\n'
s1_script += """      tl.to("#s1-h1", {opacity: 0, y: -24, duration: 0.35, ease: "power2.in"}, 5.5);
      tl.fromTo("#s1-h2", {opacity: 0, y: 24}, {opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}, 5.85);
"""
for k in range(len(AV)):
    s1_script += f'      tl.fromTo("#s1-av{k}", {{opacity: 0, scale: 0.4}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}}, {6.1 + k * 0.08:.2f});\n'
s1_script += '      tl.to("#s1-stage", {opacity: 0, scale: 0.97, duration: 0.35, ease: "power2.in"}, 7.6);\n'
write("s1.html", scene("s1", s1_body, s1_script))

# ───────────────────────── S2: lifecycle list ─────────────────────────
LIFECYCLES = [
    ("Apex Motors – Lead to Delivery", "New Lead → Delivered", 7, 42, "None", "Nov 26, 2026"),
    ("Northstar Finance – Loan Journey", "Lead Captured → Loan Disbursed", 7, 31, "None", "Nov 26, 2026"),
    (LIFECYCLE, "New Enquiry → Possession Handed Over", 7, 18, "1 running", "Nov 26, 2026"),
    ("Brightpath HR Onboarding", "Contacted → Joined", 5, 12, "None", "Nov 25, 2026"),
    ("Support Ticket", "Ticket Raised → Closed", 5, 64, "2 running", "Nov 20, 2026"),
    ("Sales Pipeline", "New Enquiry → Won", 7, 97, "None", "Nov 20, 2026"),
    ("Branch Location Validation", "Branch Contacted → Validated", 4, 28, "1 running", "Nov 18, 2026"),
    ("Recruiting Lifecycle", "Applied → Hired", 8, 15, "None", "Sep 20, 2026"),
    ("Retention", "At Risk → Renewed", 6, 210, "None", "Sep 9, 2026"),
]
rows = ""
for i, (nm, sub, st, cu, au, up) in enumerate(LIFECYCLES):
    auto = f'<span class="st act">{au}</span>' if au != "None" else '<span style="color:var(--ink-3)">None</span>'
    rows += (
        f'<tr id="s2-row{i}"><td><b style="font-weight:600">{nm}</b><span class="sub">{sub}</span></td>'
        f'<td><span class="st act">Active</span></td><td class="s2-stg">{st}</td><td>{cu}</td><td>{auto}</td>'
        f'<td style="color:var(--ink-2)">{up}</td></tr>'
    )
s2_main = f"""
<div class="ph"><div><div style="font-size:14px;color:var(--ink-3)">Campaigns /</div><h2 id="s2-title">Lifecycle</h2></div><div class="sp"></div><span class="btn pri">+ New customer lifecycle</span></div>
<div style="position:absolute;left:32px;top:98px;display:flex;gap:12px"><span class="chip" style="width:420px;color:var(--ink-3)">&#9906;&nbsp; Search lifecycles</span><span class="chip">All fields &#9662;</span></div>
<div style="position:absolute;left:32px;right:32px;top:160px;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden">
<div id="s2-rowhl" style="position:absolute;left:0;right:0;top:{44 + 2 * 66}px;height:66px;background:#e9f6ee;opacity:0"></div>
<table class="tbl" style="position:relative"><colgroup><col style="width:560px"><col style="width:170px"><col style="width:150px"><col style="width:170px"><col style="width:220px"><col></colgroup>
<tr><th>Lifecycle</th><th>Status</th><th>Stages</th><th>Customers</th><th>Automations</th><th>Updated</th></tr>{rows}</table></div>
<div id="s2-info" style="position:absolute;left:32px;right:32px;top:{160 + 44 + 9 * 66 + 24}px;height:64px;border-radius:12px;background:#fff;border:2px solid var(--line);display:flex;align-items:center;padding:0 22px;font-size:17px;color:var(--ink-2)">
&#9432;&nbsp;&nbsp;Create a customer lifecycle from any customer-level <b style="color:var(--ink);margin:0 5px">list custom field</b> &#8212; an existing one or a new one. Stages are built automatically.</div>"""
s2_extra = """
    #s2-root-tbl {}
    .tbl tr td { height: 66px; padding-top: 8px; padding-bottom: 8px; }"""
s2_body = f"""    {chrome("s2", s2_main)}
    <div class="callout" id="s2-call" style="left:1340px;top:950px">List field values <em>&#8594; lifecycle stages</em></div>
    {cursor("s2")}"""
row_y = MAIN_Y + 160 + 44 + 2 * 66 + 33  # frame y centre of the Skyline row
s2_script = f"""      tl.fromTo("#s2-win", {{opacity: 0, y: 80, scale: 0.96}}, {{opacity: 1, y: 0, scale: 1, duration: 0.7, ease: "power3.out"}}, 0);
      tl.fromTo("#s2-main tr", {{opacity: 0}}, {{opacity: 1, duration: 0.3, stagger: 0.05, ease: "none"}}, 0.35);
      tl.fromTo("#s2-title", {{color: "#16211b"}}, {{color: "#1f9d57", duration: 0.3, yoyo: true, repeat: 1, ease: "power1.inOut"}}, 0.8);
      tl.fromTo("#s2-info", {{borderColor: "#e4e9e6", backgroundColor: "#ffffff"}}, {{borderColor: "#1f9d57", backgroundColor: "#f0faf4", duration: 0.4, ease: "power2.out"}}, 2.8);
      tl.fromTo("#s2-call", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 3.0);
      tl.fromTo(".s2-stg", {{color: "#16211b"}}, {{color: "#1f9d57", duration: 0.25, stagger: 0.04, yoyo: true, repeat: 1}}, 4.9);
      tl.to("#s2-call", {{opacity: 0, duration: 0.3}}, 5.4);
      tl.fromTo("#s2-cur", {{x: 1500, y: 900, opacity: 0}}, {{x: 1500, y: 900, opacity: 1, duration: 0.2}}, 5.3);
      tl.to("#s2-cur", {{x: 470, y: {row_y - 6}, duration: 0.9, ease: "power2.inOut"}}, 5.5);
{click("s2", 6.5)}      tl.fromTo("#s2-rowhl", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, 6.5);
      tl.to("#s2-win", {{scale: 1.06, transformOrigin: "25% 38%", duration: 1.9, ease: "power2.inOut"}}, 6.7);
      tl.to("#s2-cur", {{opacity: 0, duration: 0.3}}, 7.2);
"""
write("s2.html", scene("s2", s2_body, s2_script, s2_extra))

# ───────────────────────── S3: stage map ─────────────────────────
s3_main = detail_header("s3") + map_view("s3")
s3_body = f"""    {chrome("s3", s3_main)}
    <div class="callout" id="s3-c1" style="left:1240px;top:430px">Each card is a stage &#183; <em>who's in it now</em></div>
    <div class="callout" id="s3-c2" style="left:1240px;top:510px">Arrows count the moves &#183; <em>who moved on</em></div>
    <div class="callout" id="s3-c3" style="left:1100px;top:806px">Biggest drop-off: <em>Token Paid &#8594; Agreement Signed (71%)</em></div>"""
s3_script = """      tl.fromTo("#s3-main", {opacity: 0.4}, {opacity: 1, duration: 0.3, ease: "none"}, 0);
      tl.fromTo(".s3-card", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.4, stagger: 0.08, ease: "power3.out"}, 0.1);
      tl.fromTo("#s3-mapcol", {y: 0}, {y: -880, duration: 5.6, ease: "power1.inOut"}, 1.0);
      tl.fromTo("#s3-c1", {opacity: 0, x: -16}, {opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}, 2.0);
      tl.fromTo(".s3-card .ct", {scale: 1}, {scale: 1.14, transformOrigin: "0% 50%", duration: 0.25, yoyo: true, repeat: 1, ease: "power1.inOut"}, 2.1);
      tl.fromTo("#s3-c2", {opacity: 0, x: -16}, {opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}, 4.3);
      tl.fromTo(".s3-pill", {borderColor: "#cfd8d3", color: "#4a5650"}, {borderColor: "#1f9d57", color: "#157a42", duration: 0.3, stagger: 0.12, ease: "power1.out"}, 4.4);
      tl.fromTo("#s3-pill4", {backgroundColor: "#ffffff"}, {backgroundColor: "#fdecec", borderColor: "#d24444", color: "#b02f2f", duration: 0.3, ease: "power2.out"}, 6.0);
      tl.fromTo("#s3-c3", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}, 6.0);
      tl.fromTo("#s3-strip", {borderColor: "#e4e9e6"}, {borderColor: "#1f9d57", duration: 0.4}, 6.0);
"""
write("s3.html", scene("s3", s3_body, s3_script))

# ───────────────────────── S4: stage panel ─────────────────────────
COLS = [("#", 60), ("Customer", 320), ("Time in stage", 170), ("Came from", 210), ("Status", 290), ("Assigned to", 220), ("", 86)]
colx, acc = [], 0
for _n, w in COLS:
    colx.append(acc)
    acc += w
trs = ""
for i, (nm, si, ag, d) in enumerate(CUSTOMERS[:8]):
    phone = f"+91 98{(i * 7 + 21) % 90 + 10}0 ••{(i * 37) % 90 + 10}{i % 10}"
    if si == 0:
        stc = '<span class="st act">Active</span>'
    else:
        stc = f'<span style="font-size:15px;font-weight:600;color:var(--c{si + 1})">&#8594; {STAGES[si][0]}</span>'
    trs += (
        f'<tr><td style="color:var(--ink-3)">{i + 1}</td><td><b style="font-weight:600">{nm}</b><span class="sub">{phone}</span></td>'
        f'<td>{d} days</td><td style="color:var(--ink-2)">First seen here</td><td>{stc}</td><td>{ag}</td>'
        f'<td style="color:var(--dt-green);font-size:15px">Open chat</td></tr>'
    )
cg = "".join(f'<col style="width:{w}px">' for _n, w in COLS)
ths = "".join(f"<th>{n}</th>" for n, _w in COLS)
hl_top, hl_h = 0, 44 + 8 * 60


def colhl(idx, k):
    return (
        f'<div class="s4-hl" id="s4-hl{k}" style="position:absolute;left:{colx[idx]}px;top:{hl_top}px;width:{COLS[idx][1]}px;'
        f'height:{hl_h}px;border-radius:10px;background:rgba(31,157,87,.08);border:2px solid #1f9d57;opacity:0"></div>'
    )


def donut(p, num, label, r=78):
    return (
        f'<div style="position:relative;width:200px;height:200px"><svg width="200" height="200" viewBox="0 0 200 200">'
        f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#e8eefc" stroke-width="22"/>'
        f'<circle id="{p}" cx="100" cy="100" r="{r}" fill="none" stroke="#4a72f0" stroke-width="22" pathLength="1" '
        f'stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 100 100)"/></svg>'
        f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">'
        f'<div style="font-size:42px;font-weight:800">{num}</div><div style="font-size:15px;color:var(--ink-3)">{label}</div></div></div>'
    )


ana = f"""
<div style="font-size:14px;font-weight:700;color:var(--ink-3);letter-spacing:.05em">18 REACHED THIS STAGE</div>
<div style="display:flex;height:34px;border-radius:8px;overflow:hidden;margin-top:10px;font-size:15px;font-weight:700;color:#fff">
<div style="width:17%;background:#4a72f0;display:flex;align-items:center;justify-content:center">17%</div>
<div style="flex:1;background:#a9bcf7;display:flex;align-items:center;justify-content:center">83%</div></div>
<div style="display:flex;gap:36px;margin-top:12px;font-size:16px;color:var(--ink-2)"><span><b style="color:#4a72f0">&#9679; 3</b> still here</span><span><b style="color:#c4782a">&#9679; 0</b> stalled</span><span><b style="color:#8aa2ef">&#9679; 15</b> moved on</span><span><b>2.4 days</b> median time here</span></div>
<div style="display:flex;gap:60px;margin-top:30px">
  <div id="s4-from" style="flex:1"><div style="font-size:14px;font-weight:700;color:var(--ink-3);letter-spacing:.05em">WHERE THEY CAME FROM</div>
    <div style="display:flex;justify-content:center;margin-top:14px">{donut("s4-d1", 18, "arrivals")}</div>
    <div style="display:flex;justify-content:space-between;font-size:16px;margin-top:14px"><span style="color:var(--ink-2)">First seen here &#183; WhatsApp, Excel import, Phonebook</span><b>18 &#183; 100%</b></div>
    <div style="height:6px;border-radius:3px;background:#4a72f0;margin-top:8px"></div></div>
  <div id="s4-to" style="flex:1"><div style="font-size:14px;font-weight:700;color:var(--ink-3);letter-spacing:.05em">WHERE THEY WENT NEXT</div>
    <div style="display:flex;justify-content:center;margin-top:14px">{donut("s4-d2", 15, "moved out")}</div>
    <div style="display:flex;justify-content:space-between;font-size:16px;margin-top:14px"><span style="color:var(--ink-2)">Site Visit Scheduled</span><b>15 &#183; 100%</b></div>
    <div style="height:6px;border-radius:3px;background:#4a72f0;margin-top:8px"></div></div>
</div>
<div style="font-size:14px;font-weight:700;color:var(--ink-3);letter-spacing:.05em;margin-top:30px">WHAT MOVED THEM HERE</div>
<div style="display:flex;justify-content:space-between;font-size:16px;margin-top:10px"><span>AI agent</span><b>18 &#183; 100%</b></div>
<div style="height:6px;border-radius:3px;background:var(--dt-green);margin-top:8px"></div>"""

panel = f"""
<div id="s4-dim" style="position:absolute;inset:0;background:rgba(18,30,24,.38)"></div>
<div id="s4-panel" style="position:absolute;left:120px;top:36px;width:1412px;height:828px;background:#fff;border-radius:18px;box-shadow:0 30px 80px rgba(0,0,0,.25)">
  <div style="position:absolute;left:28px;top:22px;display:flex;align-items:center;gap:12px;font-size:24px;font-weight:700"><span style="width:14px;height:14px;border-radius:50%;background:var(--c1)"></span>New Enquiry</div>
  <div style="position:absolute;right:28px;top:22px;display:flex;gap:14px;align-items:center"><span class="chip">&#9889; Automation &#183; Off</span><span style="font-size:24px;color:var(--ink-3)">&#215;</span></div>
  <div style="position:absolute;left:28px;right:28px;top:76px;height:50px;display:flex;gap:32px;border-bottom:1px solid var(--line);font-size:18px">
    <span id="s4-tcust" style="height:50px;display:flex;align-items:center;font-weight:600">Customers</span>
    <span id="s4-tana" style="height:50px;display:flex;align-items:center;color:var(--ink-3)">Analytics</span>
    <div id="s4-ul" style="position:absolute;left:0;bottom:-2px;width:100px;height:3px;background:var(--dt-green)"></div>
  </div>
  <div id="s4-cust" style="position:absolute;left:28px;right:28px;top:140px">
    <div style="display:flex;gap:10px;font-size:15px"><span class="chip" style="background:#10241a;color:#fff;border-color:#10241a">All 18</span><span class="chip">In this stage 3</span><span class="chip">Stalled 0</span><span class="chip">Moved on 15</span><span class="chip">Left 0</span></div>
    <div style="position:relative;margin-top:16px">{colhl(1, 1)}{colhl(2, 2)}{colhl(5, 3)}
    <table class="tbl" style="table-layout:fixed;position:relative"><colgroup>{cg}</colgroup><tr>{ths}</tr>{trs}</table></div>
  </div>
  <div id="s4-ana" style="position:absolute;left:28px;right:28px;top:150px;opacity:0">{ana}</div>
</div>"""
s4_main = '<div data-layout-ignore>' + detail_header("s4") + map_view("s4") + "</div>" + panel
s4_extra = ".tbl tr td { height: 60px; padding-top: 6px; padding-bottom: 6px; }"
card0_cx = MAIN_X + 32 + CARD_X + CARD_W // 2
card0_cy = MAIN_Y + 250 + card_top(0) + 60
tab_x = MAIN_X + 120 + 28 + 140
tab_y = MAIN_Y + 36 + 76 + 25
s4_body = f"""    {chrome("s4", s4_main)}
    {cursor("s4")}"""
s4_script = f"""      tl.fromTo("#s4-cur", {{x: {card0_cx + 120}, y: {card0_cy + 140}}}, {{x: {card0_cx - 4}, y: {card0_cy - 4}, duration: 0.25, ease: "power2.out"}}, 0);
{click("s4", 0.25)}      tl.fromTo("#s4-dim", {{opacity: 0}}, {{opacity: 1, duration: 0.35}}, 0.3);
      tl.fromTo("#s4-panel", {{opacity: 0, x: 80}}, {{opacity: 1, x: 0, duration: 0.5, ease: "power3.out"}}, 0.3);
      tl.to("#s4-cur", {{x: 1500, y: 980, duration: 0.6, ease: "power2.in"}}, 0.5);
      tl.fromTo("#s4-cust tr", {{opacity: 0, y: 8}}, {{opacity: 1, y: 0, duration: 0.3, stagger: 0.06, ease: "power2.out"}}, 0.55);
      tl.fromTo("#s4-hl1", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 1.95);
      tl.to("#s4-hl1", {{opacity: 0, duration: 0.25}}, 2.6);
      tl.fromTo("#s4-hl2", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 2.7);
      tl.to("#s4-hl2", {{opacity: 0, duration: 0.25}}, 4.3);
      tl.fromTo("#s4-hl3", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 4.45);
      tl.to("#s4-hl3", {{opacity: 0, duration: 0.25}}, 5.2);
      tl.to("#s4-cur", {{x: {tab_x}, y: {tab_y}, duration: 0.6, ease: "power2.inOut"}}, 4.65);
{click("s4", 5.3)}      tl.to("#s4-ul", {{x: 136, width: 88, duration: 0.3, ease: "power2.inOut"}}, 5.32);
      tl.to("#s4-tana", {{color: "#16211b", fontWeight: 600, duration: 0.2}}, 5.32);
      tl.to("#s4-tcust", {{color: "#8a948f", fontWeight: 400, duration: 0.2}}, 5.32);
      tl.to("#s4-cust", {{opacity: 0, duration: 0.2}}, 5.35);
      tl.fromTo("#s4-ana", {{opacity: 0, y: 10}}, {{opacity: 1, y: 0, duration: 0.35, ease: "power2.out"}}, 5.5);
      tl.to("#s4-cur", {{opacity: 0, duration: 0.3}}, 5.8);
      tl.fromTo("#s4-d1", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.8, ease: "power2.out"}}, 6.7);
      tl.fromTo("#s4-from", {{scale: 1}}, {{scale: 1.03, duration: 0.3, yoyo: true, repeat: 1}}, 6.7);
      tl.fromTo("#s4-d2", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.8, ease: "power2.out"}}, 7.8);
      tl.fromTo("#s4-to", {{scale: 1}}, {{scale: 1.03, duration: 0.3, yoyo: true, repeat: 1}}, 7.8);
"""
write("s4.html", scene("s4", s4_body, s4_script, s4_extra))

# ───────────────────────── S5: stage automation (bot builder) ─────────────────────────
side_items = [
    ("MESSAGING", ["Send Catalogue", "Send Interactive List", "Send Interactive Message", "Send Location", "Send Message", "Send Template"]),
    ("AI", ["Generate AI Response", "AI Call"]),
    ("LOGIC &amp; FLOW", ["Condition", "Time Delay", "Set lifecycle stage"]),
]
side = ""
for grp, items in side_items:
    side += f'<div style="font-size:13px;font-weight:700;color:var(--ink-3);letter-spacing:.05em;margin:18px 0 6px">{grp}</div>'
    for it in items:
        side += f'<div style="font-size:16px;padding:7px 0;color:var(--ink)"><span style="display:inline-block;width:18px;height:18px;border-radius:5px;border:2px solid #b9c3be;vertical-align:-3px;margin-right:10px"></span>{it}</div>'


def node(nid, x, y, w, h, title, inner, tag=None):
    t = (
        f'<div style="position:absolute;left:0;top:-30px;background:#10241a;color:#fff;font-size:13px;font-weight:600;padding:5px 10px;border-radius:7px">{tag}</div>'
        if tag
        else ""
    )
    return (
        f'<div class="s5-node" id="{nid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;'
        f'border:1.5px solid #dbe3de;border-radius:14px;box-shadow:0 10px 26px rgba(20,50,35,.08);padding:16px 18px">{t}'
        f'<div style="font-size:18px;font-weight:700;display:flex;justify-content:space-between;align-items:center">{title}</div>{inner}</div>'
    )


def bubble(text):
    return (
        f'<div style="margin-top:12px;background:#dcf8c6;border-radius:12px 12px 12px 4px;padding:12px 14px;font-size:16px;line-height:1.4;color:#1d2a22">{text}'
        f'<div style="text-align:right;font-size:12px;color:#6b8a76;margin-top:4px">11:02 &#10003;&#10003;</div></div>'
    )


WA = '<span style="font-size:13px;font-weight:600;color:#1f9d57;background:#e6f5ec;padding:3px 9px;border-radius:999px">WhatsApp</span>'
n0 = node(
    "s5-n0", 60, 210, 380, 300, 'Customer lifecycle field set <span class="badge b" style="font-size:12px">Fixed</span>',
    f"""<div style="font-size:13px;font-weight:700;color:var(--ink-3);margin-top:14px;letter-spacing:.04em">LIFECYCLE FIELD</div>
<div style="font-size:16px;margin-top:4px">{LIFECYCLE}</div>
<div style="font-size:13px;font-weight:700;color:var(--ink-3);margin-top:12px;letter-spacing:.04em">IS SET TO</div>
<div id="s5-val" style="font-size:17px;font-weight:700;margin-top:6px;padding:9px 12px;border-radius:9px;border:2px solid #dbe3de;color:var(--c2)">Site Visit Scheduled</div>
<div style="font-size:14px;color:var(--ink-3);margin-top:12px;line-height:1.4">Runs the moment a customer reaches this stage &#8212; set by an agent, a bot, an AI agent or your API.</div>""",
    tag="Starting point",
)
n1 = node("s5-n1", 560, 170, 390, 330, f"Send Message {WA}",
          bubble("Hi Ananya! Your site visit at <b>Skyline Greens</b> is confirmed for Saturday, 11 AM. Our advisor will share the location shortly."))
n2 = node(
    "s5-n2", 1070, 190, 370, 320, "AI Call",
    """<div style="font-size:15px;color:var(--ink-2);margin-top:8px">Initiate an AI voice call and route on the outcome.</div>
<div style="display:flex;gap:8px;margin-top:12px"><span class="chip">WhatsApp</span><span class="chip">PSTN</span></div>
<div style="font-size:13px;font-weight:700;color:var(--ink-3);margin-top:12px;letter-spacing:.04em">AI AGENT</div>
<div style="font-size:16px;margin-top:4px">Skyline Sales Agent</div>
<div style="position:absolute;left:18px;right:18px;top:226px;height:36px;border-radius:9px;background:#e6f5ec;color:#157a42;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center">Call completed</div>
<div style="position:absolute;left:18px;right:18px;top:270px;height:36px;border-radius:9px;background:#fdecec;color:#b02f2f;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center">Call not answered</div>""",
)
n3 = node("s5-n3", 1580, 40, 380, 250, f"Send Message {WA}",
          bubble("Thanks for the chat! Sharing the floor plans and pricing for the units we discussed."))
n4 = node("s5-n4", 1580, 390, 380, 250, f"Send Message {WA}",
          bubble("Sorry we missed you! Reply with a good time and we'll call you back about your visit."))
edges = [
    ("s5-e0", (440, 360), (560, 335)),
    ("s5-e1", (950, 335), (1070, 350)),
    ("s5-e2", (1440, 434), (1580, 165)),
    ("s5-e3", (1440, 478), (1580, 515)),
]
paths = ""
for eid, (x0, y0), (x1, y1) in edges:
    mx = (x0 + x1) / 2
    paths += (
        f'<path id="{eid}" d="M{x0} {y0} C{mx} {y0} {mx} {y1} {x1} {y1}" fill="none" stroke="#1f9d57" stroke-width="3" '
        f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    )
bb = f"""
<div id="s5-bb" style="position:absolute;inset:0;background:#fff;font-family:Inter,sans-serif;color:var(--ink)">
  <div style="position:absolute;left:0;right:0;top:0;height:60px;border-bottom:1px solid var(--line);display:flex;align-items:center;padding:0 28px;font-size:19px;font-weight:700">Bot Builder<div style="flex:1"></div><span style="font-size:24px;color:var(--ink-3);font-weight:400">&#215;</span></div>
  <div style="position:absolute;left:0;top:60px;bottom:0;width:300px;border-right:1px solid var(--line);padding:18px 24px">
    <div style="font-size:19px;font-weight:700">Actions</div>
    <div style="font-size:13px;font-weight:700;color:var(--ink-3);letter-spacing:.05em;margin-top:16px">CHANNEL</div>
    <div style="display:flex;gap:8px;margin-top:8px;flex-wrap:wrap"><span class="chip" style="background:#e6f5ec;color:#157a42;border-color:#bfe3cd">WhatsApp</span><span class="chip">Instagram</span><span class="chip">Website Widget</span></div>
    {side}
  </div>
  <div style="position:absolute;left:300px;right:0;top:60px;height:64px;border-bottom:1px solid var(--line);display:flex;align-items:center;padding:0 26px;gap:16px">
    <span id="s5-title" style="font-size:21px;font-weight:700;color:var(--c2)">Site Visit Scheduled</span><span style="color:var(--ink-3)">&#9998;</span><div style="flex:1"></div>
    <div class="toggle">Enabled <span class="tg"></span></div><span class="btn pri">Save</span></div>
  <div id="s5-view" style="position:absolute;left:300px;right:0;top:124px;bottom:0;overflow:hidden;background-color:#f7f9f8;background-image:radial-gradient(#d5ddd8 1.2px, transparent 1.2px);background-size:22px 22px" data-layout-allow-overflow>
    <div id="s5-canvas" style="position:absolute;left:0;top:40px;width:2100px;height:700px">
      <svg style="position:absolute;left:0;top:0" width="2100" height="700" viewBox="0 0 2100 700">{paths}</svg>
      {n0}{n1}{n2}{n3}{n4}
    </div>
  </div>
</div>"""
s5_body = f"""    <div class="win" id="s5-win">{bb}</div>
    <div class="callout" id="s5-c1" style="left:560px;top:930px">One automation per stage &#183; <em>runs on arrival</em></div>"""
s5_script = """      tl.fromTo("#s5-win", {opacity: 0, scale: 0.97}, {opacity: 1, scale: 1, duration: 0.5, ease: "power3.out"}, 0);
      tl.fromTo("#s5-n0", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "back.out(1.6)"}, 0.6);
      tl.fromTo("#s5-title", {scale: 1}, {scale: 1.08, transformOrigin: "0% 50%", duration: 0.3, yoyo: true, repeat: 1}, 1.4);
      tl.fromTo("#s5-c1", {opacity: 0, y: 14}, {opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}, 2.0);
      tl.to("#s5-c1", {opacity: 0, duration: 0.3}, 4.4);
      tl.fromTo("#s5-val", {borderColor: "#dbe3de", backgroundColor: "#ffffff"}, {borderColor: "#c4782a", backgroundColor: "#fdf3e6", duration: 0.35, ease: "power2.out"}, 4.8);
      tl.fromTo("#s5-e0", {strokeDashoffset: 1}, {strokeDashoffset: 0, duration: 0.4, ease: "power1.inOut"}, 5.9);
      tl.fromTo("#s5-n1", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "back.out(1.6)"}, 6.25);
      tl.fromTo("#s5-canvas", {scale: 1.45, x: 60, y: -40, transformOrigin: "0% 0%"}, {scale: 1, x: 0, y: 0, duration: 1.6, ease: "power2.inOut"}, 4.3);
      tl.to("#s5-canvas", {x: -260, duration: 2.0, ease: "power2.inOut"}, 6.8);
      tl.fromTo("#s5-e1", {strokeDashoffset: 1}, {strokeDashoffset: 0, duration: 0.4, ease: "power1.inOut"}, 8.2);
      tl.fromTo("#s5-n2", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.45, ease: "back.out(1.6)"}, 8.55);
      tl.to("#s5-canvas", {x: -560, duration: 1.4, ease: "power2.inOut"}, 9.1);
      tl.fromTo("#s5-e2", {strokeDashoffset: 1}, {strokeDashoffset: 0, duration: 0.4, ease: "power1.inOut"}, 9.5);
      tl.fromTo("#s5-e3", {strokeDashoffset: 1}, {strokeDashoffset: 0, duration: 0.4, ease: "power1.inOut"}, 9.6);
      tl.fromTo("#s5-n3", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.6)"}, 9.9);
      tl.fromTo("#s5-n4", {opacity: 0, y: 20}, {opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.6)"}, 10.0);
"""
s5_script = s5_script
write("s5.html", scene("s5", s5_body, s5_script))

# ───────────────────────── S6: funnel ─────────────────────────
bars = ""
BAR_W, TRACK_H, BX0, BGAP = 120, 380, 0, 44
for i, (nm, _n, r) in enumerate(STAGES):
    x = BX0 + i * (BAR_W + BGAP)
    h = TRACK_H * r / TOTAL
    p = r / TOTAL * 100
    bars += (
        f'<div style="position:absolute;left:{x}px;top:0;width:{BAR_W}px;height:{TRACK_H}px;background:#e3f2e9;border-radius:6px"></div>'
        f'<div class="s6-bar" id="s6-bar{i}" style="position:absolute;left:{x}px;top:{TRACK_H - h:.1f}px;width:{BAR_W}px;height:{h:.1f}px;background:#2a8a55;border-radius:6px"></div>'
        f'<div style="position:absolute;left:{x - 20}px;top:{TRACK_H + 12}px;width:{BAR_W + 40}px;text-align:center;font-size:15px;font-weight:600;line-height:1.25">{nm}'
        f'<div style="font-weight:400;color:var(--ink-3);font-size:14px;margin-top:2px">{p:.2f}% from start</div></div>'
    )
funnel = f"""
<div id="s6-fun" style="position:absolute;left:32px;right:32px;top:250px;bottom:22px;background:#fff;border:1px solid var(--line);border-radius:16px;opacity:0">
  <div style="position:absolute;left:36px;top:30px;width:380px">
    <div style="font-size:22px;font-weight:700">Stage funnel</div>
    <div style="display:flex;gap:14px;margin-top:18px">
      <div style="border:1px solid var(--line);border-radius:12px;padding:12px 16px"><div style="font-size:26px;font-weight:800">18</div><div style="font-size:14px;color:var(--ink-3)">customers in the lifecycle</div></div>
      <div style="border:1px solid var(--line);border-radius:12px;padding:12px 16px"><div style="font-size:26px;font-weight:800">0</div><div style="font-size:14px;color:var(--ink-3)">stalled in a stage</div></div>
    </div>
    <div style="margin-top:56px;font-size:96px;font-weight:800;letter-spacing:-0.03em;color:var(--dt-green-dark)"><span id="s6-num">0.00</span>%</div>
    <div style="font-size:24px;font-weight:700;margin-top:4px">Overall funnel conversion</div>
    <div style="font-size:17px;color:var(--ink-2);margin-top:8px">From <b>New Enquiry</b> to <b>Possession Handed Over</b></div>
  </div>
  <div style="position:absolute;left:470px;top:60px;width:1100px;height:480px">{bars}</div>
</div>"""
s6_main = detail_header("s6") + f'<div id="s6-mapwrap">{map_view("s6")}</div>' + funnel
s6_extra = "#s6-tfun, #s6-tmap { position: relative; } .tabs .t.on { border-bottom-color: transparent; }"
s6_ul = '<div id="s6-ul" style="position:absolute;left:32px;top:229px;width:95px;height:3px;background:var(--dt-green)"></div>'
fun_x = MAIN_X + 32 + 125 + 30
fun_y = MAIN_Y + 207
poss_x = MAIN_X + 32 + 470 + 6 * (BAR_W + BGAP) + BAR_W // 2
s6_body = f"""    {chrome("s6", s6_main + s6_ul)}
    <div class="callout" id="s6-c1" style="left:{poss_x - 330}px;top:{MAIN_Y + 250 + 60 + 380 - 130}px">4 customers got their keys</div>
    {cursor("s6")}"""
s6_script = f"""      tl.fromTo("#s6-cur", {{x: 760, y: 560}}, {{x: {fun_x}, y: {fun_y}, duration: 0.7, ease: "power2.inOut"}}, 0.05);
{click("s6", 0.8)}      tl.to("#s6-ul", {{x: 124, width: 62, duration: 0.3, ease: "power2.inOut"}}, 0.82);
      tl.to("#s6-tfun", {{color: "#16211b", fontWeight: 600, duration: 0.2}}, 0.82);
      tl.to("#s6-tmap", {{color: "#8a948f", fontWeight: 400, duration: 0.2}}, 0.82);
      tl.to("#s6-mapwrap", {{opacity: 0, duration: 0.25}}, 0.9);
      tl.fromTo("#s6-fun", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power2.out"}}, 1.05);
      tl.to("#s6-cur", {{opacity: 0, duration: 0.3}}, 1.3);
      tl.fromTo(".s6-bar", {{scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: 0.6, stagger: 0.18, ease: "power3.out"}}, 1.9);
      const num = {{ v: 0 }};
      tl.fromTo(num, {{v: 0}}, {{v: 22.22, duration: 1.8, ease: "power2.out", onUpdate: () => {{ document.querySelector("#s6-num").textContent = num.v.toFixed(2); }}}}, 2.4);
      tl.fromTo("#s6-num", {{scale: 1}}, {{scale: 1.08, transformOrigin: "0% 50%", duration: 0.2, yoyo: true, repeat: 1}}, 4.2);
      tl.fromTo("#s6-bar6", {{backgroundColor: "#2a8a55"}}, {{backgroundColor: "#1f9d57", duration: 0.3}}, 6.8);
      tl.fromTo("#s6-c1", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 6.8);
"""
write("s6.html", scene("s6", s6_body, s6_script, s6_extra))

# ───────────────────────── S7: go live + end ─────────────────────────
golive_x = MAIN_X + 1620 - 22 - 55
golive_y = MAIN_Y + 96 + 33
s7_main = detail_header("s7") + map_view("s7")
end = f"""
<div id="s7-end" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Inter,sans-serif;color:var(--ink);opacity:0">
  <div style="display:flex;align-items:center;gap:16px;font-size:44px;font-weight:700"><span style="display:inline-block;transform:scale(1.8);transform-origin:right center;margin-right:30px">{LOGO}</span>DoubleTick</div>
  <div id="s7-t1" style="font-size:104px;font-weight:800;letter-spacing:-0.035em;margin-top:30px">Customer Lifecycle</div>
  <div id="s7-t2" style="font-size:44px;font-weight:600;color:var(--dt-green-dark);margin-top:18px">Know where every customer stands.</div>
  <div id="s7-t3" style="font-size:22px;color:var(--ink-3);margin-top:44px">Campaigns &#8250; Lifecycle &#183; learn.doubletick.io</div>
</div>"""
s7_body = f"""    {chrome("s7", s7_main)}

    {end}
    {cursor("s7")}"""
s7_script = f"""      tl.fromTo("#s7-cur", {{x: 1200, y: 700}}, {{x: {golive_x}, y: {golive_y}, duration: 0.9, ease: "power2.inOut"}}, 0.35);
{click("s7", 1.45)}      tl.to("#s7-bantxt", {{opacity: 0, duration: 0.15}}, 1.5);
      tl.to("#s7-golive", {{opacity: 0, duration: 0.2}}, 1.55);
      tl.to("#s7-banner", {{backgroundColor: "#e6f5ec", borderLeftColor: "#1f9d57", duration: 0.3}}, 1.55);
      tl.fromTo("#s7-livetxt", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 1.65);
      tl.fromTo("#s7-testbadge", {{backgroundColor: "#e8eeff", color: "#3d5fd6"}}, {{backgroundColor: "#e6f5ec", color: "#157a42", duration: 0.3}}, 1.55);
      tl.to("#s7-cur", {{opacity: 0, duration: 0.3}}, 2.2);
      tl.to("#s7-win", {{opacity: 0, scale: 0.94, duration: 0.5, ease: "power2.in"}}, 2.85);
      tl.fromTo("#s7-end", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 3.05);
      tl.fromTo("#s7-t1", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.6, ease: "power3.out"}}, 3.1);
      tl.fromTo("#s7-t2", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, 5.15);
      tl.fromTo("#s7-t3", {{opacity: 0}}, {{opacity: 1, duration: 0.5}}, 5.8);
"""
write("s7.html", scene("s7", s7_body, s7_script))
print("ok")
