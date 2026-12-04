#!/usr/bin/env python3
"""Builds compositions/s1..s7.html for the DoubleTick Customer Lifecycle demo.

The app screens are rebuilt from the screen recording on its own layout grid
(2000x1125 "display" px, scaled 0.96 to 1920x1080). Every name and number is dummy data.
Re-run after editing: python3 build_scenes.py
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compositions")
os.makedirs(OUT, exist_ok=True)
K = 0.96  # display px -> frame px

LIFECYCLE = "Skyline Homes - Enquiry to Possession"
LIFECYCLE_SHORT = "Skyline Homes - Enquiry to Posses..."
# name, in stage now, reached; card bg, card border, accent
STAGES = [
    ("New Enquiry", 3, 18, "#edf1fa", "#c6d4ef", "#4a7bd0"),
    ("Site Visit Scheduled", 3, 15, "#fbf2ea", "#ecc9ad", "#c27a3a"),
    ("Site Visit Done", 3, 12, "#f3eefc", "#d2c2f2", "#7b4fd6"),
    ("Negotiation", 2, 9, "#fbeef3", "#efc0d3", "#c54b7c"),
    ("Token Paid", 2, 7, "#edf6f0", "#b9d9c6", "#3a8a5f"),
    ("Agreement Signed", 1, 5, "#ecf6f7", "#b5dde2", "#2e93a0"),
    ("Possession Handed Over", 4, 4, "#fbeceb", "#eebcb6", "#c0473a"),
]
TOTAL = 18
# name (None = number only), current stage index, assigned to
CUSTOMERS = [
    ("Ananya Iyer", 2, "Neha Sharma"),
    ("Rohan Mehta", 2, "Skyline Bot"),
    ("Kavya Nair", 2, "Amit Verma"),
    ("Vikram Shah", 3, "Neha Sharma"),
    ("Priya Desai", 3, "Ritu Das"),
    ("Arjun Kapoor", 4, "Amit Verma"),
    ("Sneha Kulkarni", 4, "Skyline Bot"),
    (None, 5, None),
    ("Meera Joshi", 6, "Neha Sharma"),
    ("Aditya Rao", 6, "Ritu Das"),
]
LIFECYCLES = [
    ("Apex Motors - Lead to Delivery", "New Lead → Delivered", 7, 18, None, "Nov 26, 2026"),
    ("Northstar Finance - Loan Journey", "Lead Captured → Loan Disbursed", 7, 18, None, "Nov 26, 2026"),
    (LIFECYCLE, "New Enquiry → Possession Handed Over", 7, 18, None, "Nov 26, 2026"),
    ("Brightpath HR Onboarding", "Contacted → Dropped", 7, 1, None, "Nov 25, 2026"),
    ("Support Ticket", "Ticket Raised → Closed", 5, 7, None, "Nov 20, 2026"),
    ("Sales Pipeline", "New Enquiry → Lost", 7, 97, None, "Nov 20, 2026"),
    ("Branch Location Validation", "Branch Contacted → Escalation List", 28, 1, "9 running", "Nov 18, 2026"),
    ("RE Lifecycle", "New Enquiry → On Hold", 15, 3, "8 running", "Nov 17, 2026"),
    ("Recruiting Lifecycle", "New → Documents collected", 8, 0, None, "Sep 20, 2026"),
    ("Loan Agent", "New inquiry → Disqualified", 7, 0, None, "Sep 20, 2026"),
    ("Lead Stage Lifecycle", "Not contacted → Junk", 9, 501, None, "Sep 10, 2026"),
    ("Retention", "Not contacted → Closed lost", 6, 0, None, "Sep 9, 2026"),
]
AGENT_USER = "Neha Sharma"


def phone(i):
    return f"9190000{(i * 4127 + 3301) % 100000:05d}"


def pct(a, b):
    return round(a / b * 100)


# ─────────────────────────── primitives ───────────────────────────
def T(x, cy, text, size, weight=400, color="#1f1f1f", extra="", id_=""):
    h = round(size * 1.5)
    i = f' id="{id_}"' if id_ else ""
    return (f'<div class="t"{i} style="left:{x}px;top:{cy - h / 2:.0f}px;height:{h}px;font-size:{size}px;'
            f'font-weight:{weight};color:{color};{extra}">{text}</div>')


def A(x, y, w, h, inner="", style="", id_="", cls="a"):
    i = f' id="{id_}"' if id_ else ""
    return f'<div class="{cls}"{i} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>'


ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "chat": '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l1.9-5.7A8.5 8.5 0 1 1 21 11.5z"/><circle cx="12" cy="11.5" r="3"/><path d="m14.2 13.7 2 2"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "send": '<path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/>',
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    "chart": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 17v-5M12 17V8M16 17v-3"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 9 19.4a1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1A1.7 1.7 0 0 0 4.6 9a1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    "wallet": '<path d="M20 12V8H6a2 2 0 0 1 0-4h12v4"/><path d="M4 6v12a2 2 0 0 0 2 2h14v-4"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>',
    "ai": '<circle cx="12" cy="12" r="10"/><path d="M8 15.5 10.2 8.5h.6L13 15.5M8.8 13h3.4M15.5 8.5v7"/>',
    "bell": '<path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/>',
    "gift": '<path d="M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/>',
    "headset": '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "up": '<path d="m18 15-6-6-6 6"/>',
    "left": '<path d="M19 12H5M12 19l-7-7 7-7"/>',
    "pencil": '<path d="M17 3a2.8 2.8 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5z"/>',
    "bot": '<path d="M12 8V4H8"/><rect x="4" y="8" width="16" height="12" rx="2"/><path d="M2 14h2M20 14h2M15 13v2M9 13v2"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "fit": '<path d="M8 3H5a2 2 0 0 0-2 2v3M21 8V5a2 2 0 0 0-2-2h-3M16 21h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"/>',
    "lang": '<path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1M22 22l-5-10-5 10M14 18h6"/>',
    "kebab": '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    "msgchk": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="m8 10 2.5 2.5L16 7"/>',
    "msgarrow": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 10h8M13 7l3 3-3 3"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M12 18v-6M9 15l3-3 3 3"/>',
    "branch": '<path d="M3 12h6l6-6h6M9 12l6 6h6M18 3l3 3-3 3M18 15l3 3-3 3"/>',
    "spark": '<circle cx="12" cy="12" r="10"/><path d="M12 7l1.4 3.6L17 12l-3.6 1.4L12 17l-1.4-3.6L7 12l3.6-1.4z"/>',
    "tool": '<circle cx="7" cy="17" r="3"/><circle cx="17" cy="17" r="3"/><circle cx="12" cy="7" r="3"/>',
    "openchat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/><path d="M15 9h-4M15 9v4M15 9l-5 5"/>',
    "wa": '<path d="M3 21l1.7-4.9A9 9 0 1 1 8 19.6z"/><path d="M9 8.5c0 3.6 2.9 6.5 6.5 6.5l1-1.6-2.3-1-1 1a4.4 4.4 0 0 1-2.6-2.6l1-1-1-2.3z"/>',
    "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20 15 15 0 0 1 0-20"/>',
    "repeat": '<path d="m17 2 4 4-4 4M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4M21 13v1a4 4 0 0 1-4 4H3"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "radio": '<circle cx="12" cy="12" r="2"/><path d="M16.2 7.8a6 6 0 0 1 0 8.4M7.8 16.2a6 6 0 0 1 0-8.4M19.1 4.9a10 10 0 0 1 0 14.2M4.9 19.1a10 10 0 0 1 0-14.2"/>',
}


def I(name, size=24, color="#555", sw=1.8, extra=""):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="{extra}">{ICONS[name]}</svg>')


def IA(name, x, cy, size=24, color="#555", sw=1.8):
    return f'<div class="a" style="left:{x}px;top:{cy - size / 2:.0f}px;width:{size}px;height:{size}px">{I(name, size, color, sw)}</div>'


LOGO = ('<svg width="38" height="24" viewBox="0 0 38 24"><path d="M2 13 L9 20 L22 4" stroke="#2e9b63" stroke-width="3.6" '
        'fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 18 L17 20 L33 4" stroke="#2e9b63" '
        'stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CURSOR_SVG = ('<svg viewBox="0 0 24 24" width="34" height="34"><path d="M3 2 L3 20 L8 15.5 L11.5 22.5 L14.5 21 L11 14 L18 14 Z" '
              'fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>')


def cursor(p):
    return f'<div class="cursor" id="{p}-cur">{CURSOR_SVG}<div class="ring" id="{p}-ring"></div></div>'


def F(x, y):
    """display coords -> frame coords (cursor tip offset)"""
    return round(x * K) - 4, round(y * K) - 3


def click(p, t):
    return (f'      tl.fromTo("#{p}-ring", {{opacity: 0.9, scale: 0.3}}, {{opacity: 0, scale: 1.4, duration: 0.45, ease: "power2.out", immediateRender: false}}, {t});\n'
            f'      tl.fromTo("#{p}-cur svg", {{scale: 1}}, {{scale: 0.82, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false}}, {t - 0.04:.2f});\n')


# ─────────────────────────── chrome ───────────────────────────
def topbar():
    return ('<div class="tb">'
            + A(25, 21, 38, 24, LOGO)
            + T(80, 29, "DoubleTick", 28, 700, "#1d1d1d")
            + IA("bell", 1622, 31, 22, "#444")
            + '<div class="pill" style="left:1636px;top:7px;width:46px;height:20px;background:#2e7d57;color:#fff;font-size:13px;border-radius:10px">99+</div>'
            + IA("gift", 1702, 29, 22, "#2e9b63") + T(1735, 29, "What's New", 20, 500, "#2e9b63")
            + IA("headset", 1869, 29, 22, "#333") + T(1898, 29, "Support", 20, 500, "#222")
            + "</div>")


def rail():
    s = '<div class="rail">'
    s += '<div class="pill" style="left:9px;top:12px;width:46px;height:46px;border-radius:23px;background:#efe2f6;color:#9b59b6;font-size:20px">A</div>'
    for name, cy in [("home", 172), ("chat", 218), ("phone", 262), ("send", 306), ("zap", 350), ("chart", 394), ("gear", 439)]:
        cy -= 65
        if name == "send":
            s += A(12, cy - 20, 42, 40, "", "background:#dcefe3;border-radius:8px")
            s += IA(name, 21, cy, 23, "#2e7d57")
        else:
            s += IA(name, 21, cy, 23, "#555")
    s += IA("wallet", 22, 991 - 65, 23, "#555") + IA("ai", 22, 1033 - 65, 23, "#555")
    s += '<div class="pill" style="left:9px;top:1015px;width:46px;height:46px;border-radius:23px;background:#f6d9de;color:#b03a55;font-size:18px">M<span style="position:absolute;right:-2px;bottom:-2px;width:13px;height:13px;border-radius:50%;background:#2e9b63;border:2px solid #fff"></span></div>'
    return s + "</div>"


def select(x, y, w, label, h=41, size=17):
    return (f'<div class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 12px;font-size:{size}px;color:#333;justify-content:space-between">'
            f'<span>{label}</span>{I("down", 20, "#444")}</div>')


def detail_header(p):
    s = A(69, 65, 1931, 71, "", "background:#fff;border-bottom:1px solid #e8e8e8")
    s += IA("left", 102, 100, 22, "#555")
    s += T(147, 100, LIFECYCLE, 22, 600)
    s += '<div class="pill" style="left:611px;top:85px;width:70px;height:31px;background:#e3f3ea;color:#2e7d57;font-size:16px">Active</div>'
    s += f'<div class="pill" id="{p}-testpill" style="left:698px;top:85px;width:103px;height:31px;background:#e5effb;color:#2f6fd6;font-size:16px">Test mode</div>'
    s += T(1679, 100, "Active", 20, 500)
    s += '<div class="a" style="left:1759px;top:90px;width:39px;height:21px;border-radius:11px;background:#2e7d57"><div class="a" style="left:20px;top:2px;width:17px;height:17px;border-radius:50%;background:#fff"></div></div>'
    s += f'<div class="box" style="left:1818px;top:81px;width:155px;height:39px;gap:8px;padding:0 12px;font-size:18px;color:#2e7d57;border-color:#d6d6d6">{I("pencil", 16, "#2e7d57")}Edit lifecycle</div>'
    # banner
    s += (f'<div class="a" id="{p}-banner" style="left:69px;top:137px;width:1931px;height:78px;background:#eef0fb;border-left:5px solid #3b5bdb">'
          f'<div id="{p}-bantxt">'
          + T(31, 25, "This lifecycle is in <b style=\"margin:0 6px\">test mode</b> — stages can still be deleted while you get the shape right.", 20, 500, "#1f1f1f")
          + T(31, 53, "Customer movements are recorded either way. Going live freezes the stages and cannot be undone.", 18, 400, "#555")
          + "</div>"
          f'<div id="{p}-livetxt" style="opacity:0">'
          + T(31, 25, "This lifecycle is <b style=\"margin:0 6px\">live</b> — stages are frozen, and every customer move is tracked.", 20, 500, "#1f1f1f")
          + T(31, 53, "Customers keep moving through stages as your team, bots, AI agents and API update the field.", 18, 400, "#555")
          + "</div>"
          f'<div class="btn-g" id="{p}-golive" style="left:1793px;top:17px;width:102px;height:44px;font-size:18px">Go live</div></div>')
    return s


def tabs(p, funnel=False):
    a_c, b_c = ("#666", "#1f1f1f") if funnel else ("#1f1f1f", "#666")
    s = T(118, 267, "Stage map", 20, 500, a_c, id_=f"{p}-tmap") + T(247, 267, "Funnel", 20, 500, b_c, id_=f"{p}-tfun")
    s += A(100, 293, 220, 1, "", "background:#e6e6e6")
    s += A(100 if not funnel else 229, 291, 128 if not funnel else 91, 3, "", "background:#2e7d57", id_=f"{p}-ul")
    s += select(1385, 248, 181, "Last 30 days") + select(1581, 248, 181, "All channels") + select(1777, 248, 181, "All tags")
    return s


def journey_head(title="Customer journey by stage", sub=True):
    s = T(132, 362, title, 22, 600)
    if sub:
        s += T(132, 395, "Cards are stages, arrows are the moves DoubleTick observed. Hover a card to trace its flow, click it for raw data.", 18, 400, "#555")
        s += A(101, 424, 1856, 1, "", "background:#ededed")
    s += A(132, 444, 395, 72, "", "background:#f3f4f3;border-radius:3px")
    s += T(153, 468, "18", 21, 600) + T(153, 493, "customers in the lifecycle", 16, 400, "#555")
    s += T(365, 468, "0", 21, 600) + T(365, 493, f'stalled in a stage&nbsp;{I("info", 18, "#555")}', 16, 400, "#555")
    s += T(132, 547, "Following the <b style=\"margin:0 5px\">18</b> customers who reached New Enquiry in this period, wherever they have got to since. Someone who arrived earlier is not counted — widen to All time to include everyone.", 17, 400, "#555")
    return s


# map canvas inside the page: box at page y 565, height 715; cards in canvas coords
MAP_Y, MAP_H = 565, 715


def card_top(i):
    return 95 + i * 338


def map_canvas(p):
    cx = 1029 - 101  # canvas is inside container x 101..1957
    s = ""
    # entry
    s += A(cx, 5, 1.5, 80, "", "background:#c9c9c9")
    s += f'<div class="flowpill" style="left:{cx - 20}px;top:31px;border-color:#c6d4ef;color:#4a7bd0">18</div>'
    for i, (nm, n, r, bg, bd, ac) in enumerate(STAGES):
        y = card_top(i)
        s += (f'<div class="sc {p}-card" id="{p}-card{i}" style="left:{cx - 139}px;top:{y}px;background:{bg};border-color:{bd}">'
              + T(17, 37, nm, 19, 600)
              + T(17, 80, str(n), 24, 600, ac, extra="", id_=f"{p}-n{i}")
              + T(17, 104, "in this stage", 17, 400, "#555")
              + f'<div class="box" style="left:17px;top:128px;width:244px;height:38px;padding:0 10px;gap:8px;font-size:17px;border-color:#e3e3e3">'
              + I("bot", 19, "#444") + '<span style="font-weight:500">Automation</span><span style="flex:1"></span>' + I("zap", 17, "#666") + '<span style="color:#555">Off</span></div>'
              + "</div>")
        if i < len(STAGES) - 1:
            nb = y + 191
            nx = STAGES[i + 1][2]
            s += A(cx, nb + 6, 1.5, 132, "", "background:#c9c9c9")
            s += f'<div class="a" style="left:{cx - 5}px;top:{nb + 135}px;width:0;height:0;border-left:6px solid transparent;border-right:6px solid transparent;border-top:7px solid #999"></div>'
            label = f"{nx} ({pct(nx, r)}%)"
            w = 22 + len(label) * 8.6
            s += (f'<div class="flowpill {p}-pill" id="{p}-pill{i}" style="left:{cx - w / 2:.0f}px;top:{nb + 59}px;'
                  f'border-color:{bd};color:{ac}">{label}</div>')
    return s


def strip():
    s = T(129, 957, "WHERE EVERYONE IS TODAY", 16, 600, "#555", "letter-spacing:.06em")
    s += T(1766, 957, '<b style="font-size:20px;color:#222;margin-right:6px">18</b> customers tracked', 16, 400, "#555")
    x = 129
    for nm, n, _r, _bg, _bd, ac in STAGES:
        w = 1800 * n / TOTAL
        s += A(round(x), 986, round(w) - 4, 7, "", f"background:{ac};border-radius:4px")
        s += T(round(x), 1017, nm if n > 1 else "Agreement…", 16, 400, "#555")
        s += T(round(x), 1044, f'<b style="font-weight:600;color:#333">{n} · {pct(n, TOTAL)}%</b>', 18)
        x += w
    return s


def zoomctl(x, y):
    return (f'<div class="a" style="left:{x}px;top:{y}px;width:34px;height:105px;display:flex;flex-direction:column;align-items:center;gap:11px">'
            f'{I("plus", 22, "#333")}{I("minus", 22, "#333")}{I("fit", 20, "#333")}</div>')


def stage_page(p, with_tabs=True):
    """Detail page content for the Stage map tab (scrolls under the fixed header + banner)."""
    content = tabs(p) if with_tabs else ""
    content += A(101, 320, 1856, 1110, "", "background:#fff;border:1px solid #ececec;border-radius:4px")
    content += journey_head()
    content += (f'<div class="a" id="{p}-mapbox" style="left:101px;top:{MAP_Y}px;width:1856px;height:{MAP_H}px;overflow:hidden" data-layout-allow-overflow>'
                f'<div class="a" id="{p}-mapcan" style="left:0;top:0;width:1856px;height:2400px">{map_canvas(p)}</div></div>')
    content += f'<div class="a" style="left:0;top:350px;width:2000px;height:1125px">{zoomctl(120, 814)}{strip()}</div>'
    return content


def app_frame(p, page_content, scroll=0, overlay="", rail_html=None):
    """Full app: topbar, rail, fixed detail header + banner, scrolling content clipped below the banner."""
    ign = " data-layout-ignore" if overlay else ""
    return (f'<div class="app" id="{p}-app"><div class="a" style="left:0;top:0;width:2000px;height:1125px"{ign}>'
            + f'<div class="a" style="left:69px;top:215px;width:1931px;height:910px;overflow:hidden" data-layout-allow-overflow>'
            + f'<div class="a" id="{p}-scroll" style="left:-69px;top:{-215 - scroll}px;width:2000px;height:1500px">{page_content}</div></div>'
            + detail_header(p) + topbar() + (rail_html if rail_html is not None else rail()) + "</div>" + overlay + "</div>")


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


def write(name, text):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(text)


# ─────────────────────────── S1: hook (motion design) ───────────────────────────
track_x0, track_x1, track_y = 230, 1690, 620
step = (track_x1 - track_x0) / 6
dots, labels, avatars = [], [], []
for i, st in enumerate(STAGES):
    x = track_x0 + i * step
    ac = st[5]
    dots.append(f'<div id="s1-dot{i}" style="position:absolute;left:{x - 17:.0f}px;top:{track_y - 17}px;width:34px;height:34px;border-radius:50%;background:#fff;border:6px solid rgba(0,122,90,.25)"></div>')
    ty = track_y - 92 if i % 2 else track_y + 40
    labels.append(f'<div id="s1-lab{i}" style="position:absolute;left:{x - 150:.0f}px;top:{ty}px;width:300px;text-align:center;font-size:28px;font-weight:700;color:#1f1f1f">{st[0]}</div>')
AV = [("NV", 0, -1), ("RS", 1, 1), ("AI", 2, -1), ("VS", 3, 1), ("AK", 4, -1), ("IQ", 5, 1), ("MJ", 6, -1), ("KM", 0, 1)]
for k, (ini, si, side) in enumerate(AV):
    x = track_x0 + si * step + side * 46 - 26
    y = track_y - 26 + (-150 if side < 0 else 120) + (k % 2) * 10
    avatars.append(f'<div id="s1-av{k}" style="position:absolute;left:{x:.0f}px;top:{y}px;width:56px;height:56px;border-radius:50%;background:#fff;border:2px solid #cfe3d7;box-shadow:0 8px 20px rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center;font:700 19px Inter,sans-serif;color:#444">{ini}<span style="position:absolute;right:-8px;top:-10px;width:26px;height:26px;border-radius:50%;background:#2e9b63;color:#fff;font-size:16px;display:flex;align-items:center;justify-content:center">?</span></div>')
s1_body = f"""
    <div style="position:absolute;inset:0;background:radial-gradient(1200px 700px at 20% 10%,#fff 0%,#eef4f0 55%,#e2ebe6 100%)"></div>
    <div id="s1-stage" style="position:absolute;inset:0;font-family:Inter,sans-serif;color:#1f1f1f">
      <div id="s1-h1" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-size:88px;font-weight:800;letter-spacing:-0.03em">Every lead takes a journey.</div>
      <div id="s1-h2" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-size:88px;font-weight:800;letter-spacing:-0.03em;opacity:0">Where is each one <span style="color:#2e9b63">right now?</span></div>
      <div id="s1-track" style="position:absolute;left:{track_x0}px;top:{track_y - 3}px;width:{track_x1 - track_x0}px;height:6px;border-radius:3px;background:rgba(0,122,90,.18)"></div>
      <div id="s1-line" style="position:absolute;left:{track_x0}px;top:{track_y - 3}px;width:{track_x1 - track_x0}px;height:6px;border-radius:3px;background:#007a5a"></div>
      {''.join(dots)}{''.join(labels)}{''.join(avatars)}
    </div>"""
s1_script = """      tl.fromTo("#s1-h1", {scale: 1.04}, {scale: 1, duration: 1.2, ease: "power2.out"}, 0);
      tl.fromTo("#s1-track", {opacity: 0}, {opacity: 1, duration: 0.4, ease: "power2.out"}, 1.5);
      tl.fromTo("#s1-line", {scaleX: 0, transformOrigin: "0% 50%"}, {scaleX: 1, duration: 3.0, ease: "none"}, 2.0);
"""
for i in range(7):
    t = 2.0 + i * 0.5
    t0 = 1.55 + i * 0.05
    s1_script += f'      tl.fromTo("#s1-dot{i}", {{scale: 0}}, {{scale: 1, duration: 0.35, ease: "back.out(2.4)"}}, {t0:.2f});\n'
    s1_script += f'      tl.fromTo("#s1-lab{i}", {{opacity: 0, y: 12}}, {{opacity: 0.3, y: 0, duration: 0.4, ease: "power2.out"}}, {t0 + 0.05:.2f});\n'
    s1_script += f'      tl.to("#s1-dot{i}", {{backgroundColor: "#007a5a", borderColor: "#007a5a", scale: 1.15, duration: 0.2, ease: "power2.out"}}, {t - 0.05:.2f});\n'
    s1_script += f'      tl.to("#s1-dot{i}", {{scale: 1, duration: 0.2, ease: "power2.inOut"}}, {t + 0.15:.2f});\n'
    s1_script += f'      tl.to("#s1-lab{i}", {{opacity: 1, duration: 0.25, ease: "power2.out"}}, {t - 0.05:.2f});\n'
s1_script += """      tl.to("#s1-h1", {opacity: 0, y: -24, duration: 0.35, ease: "power2.in"}, 5.5);
      tl.fromTo("#s1-h2", {opacity: 0, y: 24}, {opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}, 5.85);
"""
for k in range(len(AV)):
    s1_script += f'      tl.fromTo("#s1-av{k}", {{opacity: 0, scale: 0.4}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}}, {6.1 + k * 0.08:.2f});\n'
s1_script += '      tl.to("#s1-stage", {opacity: 0, scale: 0.97, duration: 0.35, ease: "power2.in"}, 7.6);\n'
write("s1.html", scene("s1", s1_body, s1_script))

# ─────────────────────────── S2: lifecycle list ───────────────────────────
cols = [111, 794, 1050, 1263, 1477, 1733]
rows = ""
for i, (nm, sub, st, cu, au, up) in enumerate(LIFECYCLES):
    cy = 304 + i * 62.6
    rows += A(90, round(cy - 31), 1874, 62, "", "border-bottom:1px solid #ececec;background:transparent", id_=f"s2-r{i}")
    rows += T(cols[0], round(cy - 11), nm, 18, 600) + T(cols[0], round(cy + 13), sub, 16, 400, "#555")
    rows += f'<div class="pill" style="left:{cols[1]}px;top:{cy - 15:.0f}px;width:72px;height:30px;background:#e3f3ea;color:#2e7d57;font-size:16px">Active</div>'
    rows += T(cols[2], round(cy), str(st), 18, 400, "#333", id_=f"s2-st{i}") + T(cols[3], round(cy), str(cu), 18, 400, "#333")
    if au:
        rows += f'<div class="pill" style="left:{cols[4]}px;top:{cy - 15:.0f}px;width:96px;height:30px;background:#e3f3ea;color:#2e7d57;font-size:16px">{au}</div>'
    else:
        rows += T(cols[4], round(cy), "None", 16, 400, "#666")
    rows += T(cols[5], round(cy), up, 18, 400, "#444")
s2_page = (A(69, 65, 1931, 71, "", "background:#fff;border-bottom:1px solid #e8e8e8")
           + T(89, 100, "Lifecycle", 22, 600, id_="s2-title")
           + f'<div class="btn-g" style="left:1742px;top:79px;width:208px;height:43px;font-size:17px;gap:8px">{I("plus", 18, "#fff")}New customer lifecycle</div>'
           + f'<div class="box" style="left:90px;top:152px;width:416px;height:53px;gap:12px;padding:0 18px;font-size:19px;color:#777">{I("search", 22, "#444")}Search lifecycles</div>'
           + select(517, 152, 208, "All fields", 53, 19)
           + A(90, 220, 1888, 53, "", "background:#efefef;border-radius:5px 5px 0 0")
           + "".join(T(x, 246, h, 16, 500, "#555") for x, h in zip(cols, ["Lifecycle", "Status", "Stages", "Customers", "Automations", "Updated"]))
           + A(90, round(304 + 2 * 62.6 - 31), 1874, 62, "", "background:#e9f6ee;opacity:0", id_="s2-rowhl")
           + rows
           + f'<div class="a" id="s2-info" style="left:90px;top:1031px;width:833px;height:82px;background:#eef0fb;border:1px solid #d6dbf5;border-radius:5px">'
           + IA("info", 20, 30, 20, "#3b6fd8")
           + T(57, 29, 'Create a customer lifecycle from any customer-level <b style="margin:0 5px">list custom field</b> — an existing one', 19, 400, "#222")
           + T(57, 54, "or a new one. The stage view is built and kept up to date automatically.", 19, 400, "#222")
           + "</div>")
s2_body = f"""    <div class="cam" id="s2-cam"><div class="app" id="s2-app">{s2_page}{topbar()}{rail()}</div></div>
    <div class="callout" id="s2-call" style="left:910px;top:1000px">List field values <em>→ lifecycle stages</em></div>
    {cursor("s2")}"""
rx, ry = F(330, 304 + 2 * 62.6 - 8)
s2_script = f"""      tl.fromTo("#s2-cam", {{opacity: 0}}, {{opacity: 1, duration: 0.5, ease: "power2.out"}}, 0);
      tl.fromTo("#s2-title", {{color: "#1f1f1f"}}, {{color: "#2e9b63", duration: 0.3, yoyo: true, repeat: 1, ease: "power1.inOut"}}, 0.8);
      tl.fromTo("#s2-info", {{borderColor: "#d6dbf5"}}, {{borderColor: "#2e9b63", duration: 0.4, ease: "power2.out"}}, 2.8);
      tl.fromTo("#s2-call", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 3.0);
      tl.fromTo("[id^='s2-st']", {{color: "#333333"}}, {{color: "#2e9b63", duration: 0.25, stagger: 0.04, yoyo: true, repeat: 1}}, 4.9);
      tl.to("#s2-call", {{opacity: 0, duration: 0.3}}, 5.4);
      tl.fromTo("#s2-cur", {{x: 1500, y: 900, opacity: 0}}, {{x: 1500, y: 900, opacity: 1, duration: 0.2}}, 5.3);
      tl.to("#s2-cur", {{x: {rx}, y: {ry}, duration: 0.9, ease: "power2.inOut"}}, 5.5);
{click("s2", 6.5)}      tl.fromTo("#s2-rowhl", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, 6.5);
      tl.to("#s2-cam", {{scale: 1.06, transformOrigin: "20% 40%", duration: 1.9, ease: "power2.inOut"}}, 6.7);
      tl.to("#s2-cur", {{opacity: 0, duration: 0.3}}, 7.2);
"""
write("s2.html", scene("s2", s2_body, s2_script))

# ─────────────────────────── S3: stage map ───────────────────────────
SCROLL3, PAN3 = 350, 1500
s3_body = f"""    <div class="cam" id="s3-cam">{app_frame("s3", stage_page("s3"))}</div>
    <div class="callout" id="s3-c1" style="left:1220px;top:420px">Each card is a stage · <em>who's in it now</em></div>
    <div class="callout" id="s3-c2" style="left:1220px;top:500px">Arrows count the moves · <em>how many moved on</em></div>
    <div class="callout" id="s3-c3" style="left:1060px;top:830px">Biggest drop-off: <em>Token Paid → Agreement Signed (71%)</em></div>"""
s3_script = f"""      tl.fromTo("#s3-scroll", {{y: 0}}, {{y: -{SCROLL3}, duration: 0.9, ease: "power2.inOut"}}, 0.6);
      tl.fromTo("#s3-mapcan", {{y: 0}}, {{y: -{PAN3}, duration: 5.0, ease: "power1.inOut"}}, 1.55);
      tl.fromTo("#s3-c1", {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}}, 2.0);
      tl.fromTo("[id^='s3-n']", {{scale: 1}}, {{scale: 1.25, transformOrigin: "0% 50%", duration: 0.25, yoyo: true, repeat: 1, ease: "power1.inOut"}}, 2.1);
      tl.fromTo("#s3-c2", {{opacity: 0, x: -16}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}}, 4.3);
      tl.fromTo(".s3-pill", {{scale: 1}}, {{scale: 1.18, duration: 0.25, stagger: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut"}}, 4.4);
      tl.fromTo("#s3-pill4", {{backgroundColor: "#ffffff"}}, {{backgroundColor: "#fdecec", borderColor: "#c0473a", color: "#b02f2f", duration: 0.3, ease: "power2.out"}}, 6.0);
      tl.fromTo("#s3-c3", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 6.0);
"""
write("s3.html", scene("s3", s3_body, s3_script))

# ─────────────────────────── S4: stage panel ───────────────────────────
tcols = [369, 441, 724, 916, 1108, 1301]
trs = ""
for i, (nm, si, ag) in enumerate(CUSTOMERS):
    cy = 405 + i * 62.5
    trs += A(351, round(cy - 31), 1283, 62, "", "border-bottom:1px solid #ececec")
    trs += T(tcols[0] - 4, round(cy), str(i + 1), 18, 400, "#444")
    if nm:
        trs += T(tcols[1], round(cy - 12), nm, 18, 400) + T(tcols[1], round(cy + 13), phone(i), 16, 400, "#555")
    else:
        trs += T(tcols[1], round(cy), phone(i), 18)
    trs += T(tcols[2], round(cy), "11 days", 18) + T(tcols[3], round(cy), "First seen here", 18, 400, "#555")
    stn = STAGES[si][0]
    stn = stn if len(stn) < 18 else stn[:15] + "..."
    trs += T(tcols[4], round(cy), f"→ {stn}", 17, 600, "#3a78d8")
    trs += T(tcols[5], round(cy), ag or "—", 18)
    if ag:
        trs += T(1468, round(cy), f'{I("openchat", 19, "#444")}<span style="margin-left:9px;text-decoration:underline">Open chat</span>', 18, 400, "#333")


def colhl(k, x0, x1):
    return A(x0, 320, x1 - x0, 690, "", "border:3px solid #2e9b63;border-radius:8px;background:rgba(46,155,99,.06);opacity:0", id_=f"s4-hl{k}")


def donut(id_, cx, num, label):
    return (f'<div class="a" style="left:{cx - 96}px;top:504px;width:192px;height:192px"><svg width="192" height="192" viewBox="0 0 192 192">'
            f'<circle cx="96" cy="96" r="82" fill="none" stroke="#e6edf9" stroke-width="26"/>'
            f'<circle id="{id_}" cx="96" cy="96" r="82" fill="none" stroke="#4a80d8" stroke-width="26" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-90 96 96)"/></svg>'
            + T(0, 87, str(num), 24, 600, extra="width:192px;justify-content:center")
            + T(0, 114, label, 16, 400, "#444", extra="width:192px;justify-content:center") + "</div>")


ana = (T(351, 274, "18 REACHED THIS STAGE", 16, 600, "#555", "letter-spacing:.05em")
       + A(351, 296, 1293, 36, '<div class="t" style="left:0;top:0;width:220px;height:36px;background:#4a6fe0;color:#fff;font-size:15px;font-weight:600;justify-content:center">17%</div>'
           '<div class="t" style="left:220px;top:0;width:1073px;height:36px;background:#a9bcf5;color:#fff;font-size:15px;font-weight:600;justify-content:center">83%</div>', "border-radius:3px;overflow:hidden")
       + A(351, 353, 10, 10, "", "background:#4a6fe0") + T(369, 358, "3", 18, 700) + T(351, 385, "Still here · 17%", 16, 400, "#555")
       + A(486, 353, 10, 10, "", "background:#e0b050") + T(504, 358, "0", 18, 700) + T(486, 385, "of them stalled", 16, 400, "#555")
       + A(620, 353, 10, 10, "", "background:#a9bcf5") + T(638, 358, "15", 18, 700) + T(620, 385, "Moved on · 83%", 16, 400, "#555")
       + T(764, 358, "1s median", 18, 700) + T(764, 385, "Typical time here · avg 1s over 15", 16, 400, "#555")
       + T(351, 418, "Segments are measured shares of the 18 who reached this stage, so they need not fill the bar — someone who left and came back is counted in more than one.", 16, 400, "#555")
       + T(351, 473, "WHERE THEY CAME FROM", 16, 600, "#555", "letter-spacing:.05em") + T(1013, 473, "WHERE THEY WENT NEXT", 16, 600, "#555", "letter-spacing:.05em")
       + donut("s4-d1", 666, 18, "arrivals") + donut("s4-d2", 1328, 15, "moved out")
       + T(351, 748, "First seen at this stage · WHATSAPP 9, EXCEL 8, PHONEBOOK 1", 17) + T(890, 748, "18 · 100%", 17, 600, extra="width:92px;justify-content:flex-end")
       + A(351, 769, 631, 6, "", "background:#4a80d8;border-radius:3px")
       + T(1013, 748, "Site Visit Scheduled", 18) + T(1540, 748, "15 · 100%", 18, 600, extra="width:104px;justify-content:flex-end")
       + A(1013, 769, 631, 6, "", "background:#4a80d8;border-radius:3px")
       + T(351, 829, "WHAT MOVED THEM HERE", 16, 600, "#555", "letter-spacing:.05em")
       + T(351, 855, "18 moves into this stage. Counted as moves, not customers.", 16, 400, "#555")
       + A(351, 881, 1293, 8, "", "background:#2e8b57;border-radius:4px")
       + T(351, 916, 'An agent <b style="margin:0 5px">18</b> · 100%', 18))

modal = (f'<div class="a" id="s4-dim" style="left:0;top:0;width:2000px;height:1125px;background:rgba(0,0,0,.5)"></div>'
         f'<div class="a" id="s4-modal" style="left:320px;top:96px;width:1355px;height:937px;background:#fff;border-radius:8px;box-shadow:0 20px 60px rgba(0,0,0,.3)">'
         f'<div class="a" style="left:-320px;top:-96px;width:2000px;height:1125px">'
         + A(351, 133, 18, 18, "", "border-radius:50%;background:#4a7bd0")
         + T(385, 142, "New Enquiry", 22, 600)
         + f'<div class="box" style="left:1388px;top:121px;width:204px;height:42px;gap:8px;padding:0 12px;font-size:16px;border-color:#e2e2e2">{I("bot", 18, "#444")}<span style="font-weight:500">New Enquiry</span>{I("zap", 16, "#666")}<span style="color:#555">Off</span></div>'
         + IA("x", 1614, 142, 22, "#444")
         + A(320, 184, 1355, 1, "", "background:#ececec")
         + T(370, 210, "Customers", 19, 500, "#1f1f1f", id_="s4-tc") + T(501, 210, "Analytics", 19, 500, "#555", id_="s4-ta")
         + A(351, 235, 245, 1, "", "background:#e6e6e6")
         + A(351, 233, 132, 3, "", "background:#2e7d57", id_="s4-mul")
         + '<div id="s4-cust">'
         + T(364, 282, "All 18", 18, 600) + T(432, 282, "In this stage 3", 18, 400, "#333") + T(566, 282, "Stalled 0", 18, 400, "#333")
         + T(660, 282, "Moved on 15", 18, 400, "#333") + T(783, 282, "Left 0", 18, 400, "#333")
         + A(351, 300, 68, 3, "", "background:#2e7d57") + A(351, 303, 490, 1, "", "background:#e6e6e6")
         + A(351, 320, 1283, 50, "", "background:#f4f4f4")
         + "".join(T(x, 345, h, 17, 500, "#444") for x, h in zip(tcols, ["#", "Customer", "Time in stage", "Came from", "Status", "Assigned to"]))
         + trs + colhl(1, 428, 708) + colhl(2, 712, 900) + colhl(3, 1290, 1456)
         + "</div>"
         + f'<div id="s4-ana" style="opacity:0">{ana}</div>'
         + "</div></div>")
cx0, cy0 = F(1029, 740)
tabx, taby = F(539, 210)
s4_body = f"""    <div class="cam" id="s4-cam">{app_frame("s4", stage_page("s4"), overlay=modal)}</div>
    {cursor("s4")}"""
s4_script = f"""      tl.fromTo("#s4-cur", {{x: {cx0 + 120}, y: {cy0 + 140}}}, {{x: {cx0}, y: {cy0}, duration: 0.25, ease: "power2.out"}}, 0);
{click("s4", 0.25)}      tl.fromTo("#s4-dim", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0.3);
      tl.fromTo("#s4-modal", {{opacity: 0, scale: 0.97}}, {{opacity: 1, scale: 1, duration: 0.35, ease: "power2.out"}}, 0.3);
      tl.to("#s4-cur", {{x: 1500, y: 980, duration: 0.6, ease: "power2.in"}}, 0.5);
      tl.fromTo("#s4-hl1", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 1.95);
      tl.to("#s4-hl1", {{opacity: 0, duration: 0.25}}, 2.6);
      tl.fromTo("#s4-hl2", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 2.7);
      tl.to("#s4-hl2", {{opacity: 0, duration: 0.25}}, 4.3);
      tl.fromTo("#s4-hl3", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 4.45);
      tl.to("#s4-hl3", {{opacity: 0, duration: 0.25}}, 5.2);
      tl.to("#s4-cur", {{x: {tabx}, y: {taby}, duration: 0.6, ease: "power2.inOut"}}, 4.65);
{click("s4", 5.3)}      tl.to("#s4-mul", {{x: 127, width: 117, duration: 0.3, ease: "power2.inOut"}}, 5.32);
      tl.to("#s4-ta", {{color: "#1f1f1f", duration: 0.2}}, 5.32);
      tl.to("#s4-tc", {{color: "#555555", duration: 0.2}}, 5.32);
      tl.to("#s4-cust", {{opacity: 0, duration: 0.15}}, 5.35);
      tl.fromTo("#s4-ana", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out"}}, 5.5);
      tl.to("#s4-cur", {{opacity: 0, duration: 0.3}}, 5.8);
      tl.fromTo("#s4-d1", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.8, ease: "power2.out"}}, 6.7);
      tl.fromTo("#s4-d2", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.8, ease: "power2.out"}}, 7.8);
"""
write("s4.html", scene("s4", s4_body, s4_script))

# ─────────────────────────── S5: Bot Builder (stage automation) ───────────────────────────
SIDE = [
    ("MESSAGING", 442, [("Send Catalogue", "msgchk", "#3a6fd8"), ("Send Interactive List Message", "msgarrow", "#3a6fd8"),
                        ("Send Interactive Message", "msgarrow", "#3a6fd8"), ("Send Location", None, "#3a6fd8"),
                        ("Send Message", "msgchk", "#3a6fd8"), ("Send Template", "file", "#3a6fd8")]),
    ("AI", 842, [("Generate AI Response", "spark", "#8e44ad"), ("Pass Tool Call Response", "tool", "#8e44ad")]),
    ("LOGIC &amp; FLOW", 1018, [("Condition", "branch", "#e0662f")]),
]
side = (T(77, 114, "Actions", 21, 700) + A(46, 145, 429, 2, "", "background:#2e8b57")
        + T(66, 175, f'CHANNEL&nbsp;&nbsp;{I("info", 15, "#888")}&nbsp;{I("lock", 15, "#888")}', 16, 600, "#666", "letter-spacing:.04em")
        + f'<div class="box" style="left:67px;top:200px;width:150px;height:46px;border-radius:23px;gap:8px;padding:0 16px;font-size:20px;font-weight:500;color:#2e8b57;background:#e5f4ea;border-color:#9dd3b0">{I("wa", 20, "#2e9b63")}WhatsApp</div>'
        + f'<div class="box" style="left:229px;top:200px;width:144px;height:46px;border-radius:23px;gap:8px;padding:0 16px;font-size:20px;color:#333">{I("insta", 20, "#e1306c")}Instagram</div>'
        + f'<div class="box" style="left:67px;top:258px;width:195px;height:46px;border-radius:23px;gap:8px;padding:0 16px;font-size:20px;color:#333">{I("globe", 18, "#e0a030")}Website Widget</div>'
        + A(46, 325, 429, 1, "", "background:#e6e6e6")
        + f'<div class="box" style="left:67px;top:348px;width:386px;height:50px;gap:14px;padding:0 20px;font-size:21px;color:#888">{I("search", 24, "#444")}Search Action</div>')
for grp, gy, items in SIDE:
    side += T(66, gy, grp, 16, 600, "#555", "letter-spacing:.05em") + IA("up", 433, gy, 18, "#555")
    if gy > 500:
        side += A(46, gy - 25, 429, 1, "", "background:#e6e6e6")
    for k, (nm, ic, col) in enumerate(items):
        y = gy + 30 + k * 56
        icon = (I(ic, 24, col) if ic else
                '<svg class="ic" width="26" height="24" viewBox="0 0 26 24"><rect x="1" y="2" width="24" height="18" rx="3" fill="#2a5bd7"/><path d="M5 20l-2 4 7-4z" fill="#2a5bd7"/><circle cx="8" cy="11" r="1.6" fill="#fff"/><circle cx="13" cy="11" r="1.6" fill="#fff"/><circle cx="18" cy="11" r="1.6" fill="#fff"/></svg>')
        side += f'<div class="box" style="left:67px;top:{y}px;width:386px;height:48px;gap:14px;padding:0 22px;font-size:20px;font-weight:500;color:#222;border-color:#e3e3e3">{icon}{nm}</div>'


def chk(x, y):
    return (f'<div class="chk" style="left:{x}px;top:{y}px"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#fff" '
            f'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div>')


def send_msg(id_, x, y, body, count, out_dot=True):
    lines = body
    s = f'<div class="nd" id="{id_}" style="left:{x}px;top:{y}px;height:358px">'
    s += '<div class="h">Send Message</div>' + A(240, 10, 20, 20, I("kebab", 18, "#777"))
    s += chk(10, 47) + T(39, 47 + 9, "Continue on the Channel on which", 14.5, 400, "#222") + T(39, 66 + 9, "customer responds", 14.5, 400, "#222")
    s += (f'<div class="box" style="left:10px;top:94px;width:250px;height:34px;padding:0 10px;gap:8px;font-size:15px;border-color:#e2e2e2">'
          f'{I("lang", 17, "#555")}<b style="font-weight:600">English</b><span style="flex:1"></span><span style="color:#2e9b63;font-size:12px;font-weight:700">+ Add language</span>{I("down", 15, "#555")}</div>')
    s += T(10, 149, "Upload image, audio, video or PDF", 16, 400, "#222")
    s += f'<div class="box" style="left:10px;top:162px;width:77px;height:31px;gap:5px;padding:0 8px;font-size:13px;border-color:#e2e2e2">{I("plus", 14, "#333")}Upload</div>'
    s += T(95, 178, "or", 13, 400, "#444") + T(113, 178, "Enter url", 14, 400, "#2e9b63", "text-decoration:underline")
    s += T(10, 213, "Body", 14, 500, "#555")
    s += (f'<div class="a" id="{id_}-body" style="left:10px;top:228px;width:250px;height:100px;border:1px solid #e2e2e2;border-radius:4px">'
          f'<div class="a" style="left:8px;top:6px;width:196px;font-size:15px;line-height:22px;letter-spacing:-0.02em;color:#222">{lines}</div>'
          f'<div class="box" style="left:211px;top:34px;width:32px;height:32px;justify-content:center;color:#2e9b63;border-color:#b8e0c8;font-size:13px;font-weight:700">{{ }}</div></div>')
    s += T(186, 339, f"({count}/1024)", 12, 400, "#777", "width:74px;justify-content:flex-end")
    s += "</div>"
    if out_dot:
        s += A(x + 268, y + 86, 9, 9, "", "", cls="dot")
    return s


# node positions in canvas coords (= display coords in the "flow" view)
N_START = (54, 358)
N_SM1 = (609, 418)
N_AI = (1037, 418)
N_SM2 = (1465, 85)
N_SM3 = (1465, 704)
sx, sy = N_START
start = (f'<div class="a" style="left:{sx}px;top:{sy - 30}px;height:28px;padding:0 10px;background:#111;color:#fff;font-size:13px;font-weight:600;border-radius:4px;display:flex;align-items:center">Starting point</div>'
         f'<div class="nd" id="s5-start" style="left:{sx}px;top:{sy}px;height:264px">'
         + T(10, 17, "Customer lifecycle field set", 14, 600, "#6a6a6a")
         + '<div class="pill" style="left:222px;top:8px;width:38px;height:19px;border-radius:3px;background:#efefef;color:#777;font-size:11px;font-weight:500">Fixed</div>'
         + T(10, 40, "LIFECYCLE FIELD", 14, 500, "#444")
         + f'<div class="box" style="left:10px;top:52px;width:250px;height:35px;padding:0 10px;font-size:16px;border-color:#e2e2e2">{LIFECYCLE_SHORT}</div>'
         + T(10, 104, "IS SET TO", 14, 500, "#444")
         + '<div class="box" id="s5-isset" style="left:10px;top:116px;width:250px;height:35px;padding:0 10px;font-size:16px;border-color:#e2e2e2">Site Visit Scheduled</div>'
         + '<div class="a" style="left:10px;top:160px;width:252px;font-size:16px;line-height:22px;color:#222">Runs the moment a customer\'s Customer Lifecycle becomes "Signed up" — whether a bot, an agent, or your API set it.</div>'
         + "</div>" + A(sx + 267, sy + 127, 9, 9, "", "", cls="dot"))
ax, ay = N_AI
ai = (f'<div class="nd" id="s5-ai" style="left:{ax}px;top:{ay}px;height:387px">'
      + '<div class="h">AI Call</div>' + A(240, 10, 20, 20, I("kebab", 18, "#777"))
      + T(10, 47, "Initiate an AI voice call to the customer", 14.5, 400, "#222") + T(10, 66, "and route based on call outcomes", 14.5, 400, "#222")
      + '<div class="a" style="left:10px;top:94px;width:188px;height:34px;background:#f1f1f1;border-radius:5px">'
      + f'<div class="box" style="left:3px;top:3px;width:104px;height:28px;gap:6px;padding:0 8px;font-size:14px;color:#2e8b57;font-weight:500;border-color:#e6e6e6">{I("wa", 15, "#2e9b63")}WhatsApp</div>'
      + T(120, 17, f'{I("phone", 14, "#777")}<span style="margin-left:6px">PSTN</span>', 14, 500, "#666") + "</div>"
      + T(10, 147, "Channel", 14.5, 400, "#555")
      + chk(10, 160) + T(39, 169, "Continue with channel on which", 14.5, 400, "#222") + T(39, 189, "customer responds", 14.5, 400, "#222")
      + T(10, 218, "AI agent", 14.5, 400, "#555")
      + f'<div class="box" style="left:10px;top:228px;width:251px;height:38px;gap:10px;padding:0 10px;font-size:16.5px;border-color:#e2e2e2">{I("spark", 17, "#8e44ad")}Skyline Sales Agent<span style="flex:1"></span>{I("down", 16, "#444")}</div>'
      + '<div class="box" id="s5-done" style="left:10px;top:273px;width:251px;height:41px;justify-content:center;font-size:14.5px;color:#2e8b57;background:#e8f5ee;border-color:#a5d6b8">Call completed</div>'
      + '<div class="box" id="s5-miss" style="left:10px;top:325px;width:251px;height:41px;justify-content:center;font-size:14.5px;color:#2e8b57;background:#e8f5ee;border-color:#a5d6b8">Call not answered</div>'
      + "</div>" + A(ax + 257, ay + 289, 9, 9, "", "", cls="dot") + A(ax + 257, ay + 341, 9, 9, "", "", cls="dot"))
nodes = (start
         + send_msg("s5-sm1", *N_SM1, "Hi! Your site visit is scheduled. Our property advisor will share the location and timing shortly.", 98)
         + ai
         + send_msg("s5-sm2", *N_SM2, "Thanks for the chat! Sharing the floor plans and pricing for the units we discussed.", 84)
         + send_msg("s5-sm3", *N_SM3, "Sorry we missed you! Reply here with a time that works and we will call you back about your site visit.", 103))
EDGES = [("e0", (sx + 271, sy + 131), (N_SM1[0] - 4, N_SM1[1] + 179)),
         ("e1", (N_SM1[0] + 272, N_SM1[1] + 90), (N_AI[0] - 4, N_AI[1] + 193)),
         ("e2", (ax + 261, ay + 294), (N_SM2[0] - 4, N_SM2[1] + 179)),
         ("e3", (ax + 261, ay + 346), (N_SM3[0] - 4, N_SM3[1] + 179))]
paths = ""
for eid, (x0, y0), (x1, y1) in EDGES:
    mx = (x0 + x1) / 2
    d = f"M{x0} {y0} C{mx} {y0} {mx} {y1} {x1} {y1}"
    paths += f'<path d="{d}" fill="none" stroke="#a8a8a8" stroke-width="1.6"/>'
    paths += f'<path d="M{x1 - 9} {y1 - 5} L{x1} {y1} L{x1 - 9} {y1 + 5} Z" fill="#a8a8a8"/>'
    paths += f'<path id="s5-{eid}" d="{d}" fill="none" stroke="#2e9b63" stroke-width="3.2" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
HL = {  # highlight rings (canvas coords)
    "hl0": (sx + 4, sy + 110, 262, 45),
    "hl1": (N_SM1[0] - 6, N_SM1[1] - 6, 284, 370),
    "hl2": (N_AI[0] - 6, N_AI[1] - 6, 284, 399),
    "hl3": (ax + 4, ay + 267, 263, 105),
}
hls = "".join(f'<div class="hl" id="s5-{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>' for k, (x, y, w, h) in HL.items())
VIEW_A = (1023, 162)  # pan offset that matches the recording's opening view
canvas = (f'<div class="a" style="left:476px;top:147px;width:1474px;height:958px;overflow:hidden;background:#fafafa" data-layout-allow-overflow>'
          f'<div class="a" id="s5-can" style="left:-476px;top:-147px;width:2000px;height:1200px">'
          f'<div class="a" style="left:-1200px;top:-400px;width:4400px;height:2000px;background-image:radial-gradient(#d4d4d4 1.1px,transparent 1.2px);background-size:21px 21px"></div>'
          f'<svg class="a" style="left:0;top:0" width="2000" height="1200" viewBox="0 0 2000 1200">{paths}</svg>{nodes}{hls}</div>'
          + f'<div class="a" style="left:21px;top:803px;width:32px;height:135px;background:#fff;border:1px solid #e3e3e3;border-radius:4px;display:flex;flex-direction:column;align-items:center;justify-content:space-around;padding:4px 0">{I("plus", 20, "#222")}{I("minus", 20, "#222")}{I("fit", 18, "#222")}{I("lock", 16, "#222")}</div>'
          + '<div class="a" style="left:1387px;top:873px;width:67px;height:67px;background:#fff;border:1px solid #e6e6e6;border-radius:10px;box-shadow:0 2px 8px rgba(0,0,0,.08)"><div class="a" style="left:15px;top:15px;width:37px;height:37px;background:#f8d966;border-radius:4px;box-shadow:inset -6px -6px 0 #f3c94a"></div></div>'
          + "</div>")
bb = (f'<div class="a" id="s5-dim" style="left:0;top:0;width:2000px;height:1125px;background:rgba(0,0,0,.5)"></div>'
      f'<div class="a" id="s5-modal" style="left:46px;top:22px;width:1904px;height:1083px;background:#fff;border-radius:8px;overflow:hidden">'
      f'<div class="a" style="left:-46px;top:-22px;width:2000px;height:1125px">'
      + A(46, 22, 1904, 58, "", "background:#f0f1f0")
      + T(77, 50, "Bot Builder", 21, 600) + IA("x", 1880, 50, 26, "#333")
      + A(475, 80, 1, 1025, "", "background:#e3e3e3") + A(476, 146, 1474, 1, "", "background:#e3e3e3")
      + side
      + T(507, 112, "Site Visit Scheduled", 22, 600, id_="s5-title") + IA("pencil", 760, 112, 22, "#222")
      + '<div class="a" id="s5-tg" style="left:1671px;top:97px;width:54px;height:31px;border-radius:16px;background:#e4e4e4"><div class="a" id="s5-knob" style="left:3px;top:3px;width:25px;height:25px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.25)"></div></div>'
      + T(1741, 112, "Disabled", 20, 400, "#222", id_="s5-dis") + T(1741, 112, "Enabled", 20, 500, "#2e7d57", "opacity:0", id_="s5-en")
      + '<div class="box" style="left:1836px;top:93px;width:82px;height:39px;justify-content:center;font-size:18px;font-weight:500;color:#222">Save</div>'
      + canvas
      + "</div></div>"
      + T(123, 1116, f'{I("wa", 18, "#666")}&nbsp;WhatsApp&nbsp;&nbsp;&nbsp;{I("radio", 18, "#666")}&nbsp;All Channels&nbsp;&nbsp;&nbsp;{I("repeat", 18, "#666")}&nbsp;0 runs&nbsp;&nbsp;&nbsp;{I("clock", 18, "#666")}&nbsp;1 hour ago&nbsp;&nbsp;&nbsp;{I("user", 18, "#666")}&nbsp;{AGENT_USER}', 18, 400, "#555"))
s5_bg = detail_header("s5") + topbar() + rail()
s5_body = f"""    <div class="cam" id="s5-cam"><div class="app"><div class="a" style="left:0;top:0;width:2000px;height:1125px" data-layout-ignore>{s5_bg}</div>{bb}</div></div>
    <div class="callout" id="s5-c1" style="left:560px;top:930px">One automation per stage · <em>runs the moment a customer arrives</em></div>
    {cursor("s5")}"""
tgx, tgy = F(1698, 112)
s5_script = f"""      tl.fromTo("#s5-dim", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0);
      tl.fromTo("#s5-modal", {{opacity: 0, scale: 0.98}}, {{opacity: 1, scale: 1, duration: 0.4, ease: "power2.out"}}, 0.05);
      tl.fromTo("#s5-can", {{x: {VIEW_A[0]}, y: {VIEW_A[1]}}}, {{x: {VIEW_A[0]}, y: {VIEW_A[1]}, duration: 0.01}}, 0);
      tl.fromTo("#s5-title", {{color: "#1f1f1f"}}, {{color: "#c27a3a", duration: 0.3, yoyo: true, repeat: 1}}, 1.3);
      tl.fromTo("#s5-c1", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 1.9);
      tl.to("#s5-c1", {{opacity: 0, duration: 0.3}}, 4.4);
      tl.fromTo("#s5-hl0", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 4.75);
      tl.to("#s5-hl0", {{opacity: 0, duration: 0.3}}, 5.9);
      tl.fromTo("#s5-e0", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.6, ease: "power1.inOut"}}, 5.3);
      tl.to("#s5-can", {{x: 0, y: 0, duration: 1.3, ease: "power2.inOut"}}, 5.3);
      tl.fromTo("#s5-hl1", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 6.4);
      tl.to("#s5-hl1", {{opacity: 0, duration: 0.3}}, 8.0);
      tl.fromTo("#s5-e1", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.5, ease: "power1.inOut"}}, 8.1);
      tl.fromTo("#s5-hl2", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 8.6);
      tl.to("#s5-hl2", {{opacity: 0, duration: 0.3}}, 9.6);
      tl.fromTo("#s5-hl3", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 9.7);
      tl.fromTo("#s5-e2", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.5, ease: "power1.inOut"}}, 9.9);
      tl.fromTo("#s5-e3", {{strokeDashoffset: 1}}, {{strokeDashoffset: 0, duration: 0.5, ease: "power1.inOut"}}, 10.0);
      tl.fromTo("#s5-cur", {{x: 1500, y: 700, opacity: 0}}, {{x: 1500, y: 700, opacity: 1, duration: 0.2}}, 10.0);
      tl.to("#s5-cur", {{x: {tgx}, y: {tgy}, duration: 0.7, ease: "power2.inOut"}}, 10.1);
{click("s5", 10.9)}      tl.to("#s5-tg", {{backgroundColor: "#2e7d57", duration: 0.2}}, 10.92);
      tl.to("#s5-knob", {{x: 23, duration: 0.2, ease: "power2.out"}}, 10.92);
      tl.to("#s5-dis", {{opacity: 0, duration: 0.15}}, 10.92);
      tl.fromTo("#s5-en", {{opacity: 0}}, {{opacity: 1, duration: 0.2}}, 11.0);
      tl.to("#s5-hl3", {{opacity: 0, duration: 0.3}}, 11.2);
"""
write("s5.html", scene("s5", s5_body, s5_script))

# ─────────────────────────── S6: funnel ───────────────────────────
BARS_X = [241, 480, 718, 957, 1195, 1434, 1672]
fun = A(101, 320, 1856, 1110, "", "background:#fff;border:1px solid #ececec;border-radius:4px")
fun += journey_head("Stage funnel", sub=False)
fun += T(132, 610, '<span id="s6-num">0.00</span>%', 32, 600)
fun += T(132, 650, "Overall funnel conversion", 24, 600)
fun += T(132, 691, 'From <b style="margin:0 5px">New Enquiry</b> to <b style="margin-left:5px">Possession Handed Over</b>', 18, 400, "#444")
for k, lab in enumerate(["100%", "75%", "50%", "25%", "0%"]):
    y = 827 + k * 91.25
    fun += T(150, round(y), lab, 15, 400, "#888", "width:56px;justify-content:flex-end")
    fun += A(220, round(y), 1665, 1, "", "border-top:1px dashed #e2e2e2")
for i, (nm, _n, r, *_c) in enumerate(STAGES):
    x = BARS_X[i]
    h = 365 * r / TOTAL
    fun += A(x, 827, 190, 365, "", "background:#e3ece7")
    fun += A(x, round(1192 - h), 190, round(h), "", "background:#378660", id_=f"s6-bar{i}")
    sub = "" if i == 0 else f'<div style="font-size:15px;color:#777;margin-top:-2px">{r / TOTAL * 100:.2f}%'.replace(".00%", "%") + ' from start</div>'
    fun += (f'<div class="a" style="left:{x + 95 - 300}px;top:1205px;width:300px;text-align:right;transform:rotate(-45deg);transform-origin:100% 0;'
            f'font-size:18px;color:#222;line-height:22px">{nm}{sub}</div>')
s6_content = (tabs("s6") + f'<div id="s6-map">{stage_page("s6", with_tabs=False)}</div>'
              + f'<div id="s6-fun" style="opacity:0">{fun}</div>')
funx, funy = F(274, 267)
s6_body = f"""    <div class="cam" id="s6-cam">{app_frame("s6", s6_content)}</div>
    <div class="callout" id="s6-c1" style="left:1290px;top:610px">4 customers got their keys</div>
    {cursor("s6")}"""
s6_script = f"""      tl.fromTo("#s6-cur", {{x: 760, y: 560}}, {{x: {funx}, y: {funy}, duration: 0.7, ease: "power2.inOut"}}, 0.05);
{click("s6", 0.8)}      tl.to("#s6-ul", {{x: 129, width: 91, duration: 0.3, ease: "power2.inOut"}}, 0.82);
      tl.to("#s6-tfun", {{color: "#1f1f1f", duration: 0.2}}, 0.82);
      tl.to("#s6-tmap", {{color: "#666666", duration: 0.2}}, 0.82);
      tl.to("#s6-map", {{opacity: 0, duration: 0.2}}, 0.9);
      tl.fromTo("#s6-fun", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out"}}, 1.05);
      tl.to("#s6-cur", {{opacity: 0, duration: 0.3}}, 1.3);
      tl.fromTo("#s6-scroll", {{y: 0}}, {{y: -277, duration: 0.9, ease: "power2.inOut"}}, 1.4);
      tl.fromTo("[id^='s6-bar']", {{scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: 0.6, stagger: 0.16, ease: "power3.out"}}, 1.9);
      const num = {{ v: 0 }};
      tl.fromTo(num, {{v: 0}}, {{v: 22.22, duration: 1.8, ease: "power2.out", onUpdate: () => {{ document.querySelector("#s6-num").textContent = num.v.toFixed(2); }}}}, 2.4);
      tl.fromTo("#s6-num", {{color: "#1f1f1f"}}, {{color: "#2e9b63", duration: 0.25, yoyo: true, repeat: 1}}, 4.2);
      tl.fromTo("#s6-bar6", {{backgroundColor: "#378660"}}, {{backgroundColor: "#2e9b63", duration: 0.3}}, 6.8);
      tl.fromTo("#s6-c1", {{opacity: 0, y: 14}}, {{opacity: 1, y: 0, duration: 0.4, ease: "power3.out"}}, 6.8);
"""
write("s6.html", scene("s6", s6_body, s6_script))

# ─────────────────────────── S7: go live + end card ───────────────────────────
glx, gly = F(1917, 176)
end = f"""
<div id="s7-end" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Inter,sans-serif;color:#1f1f1f;opacity:0;background:radial-gradient(1200px 700px at 20% 10%,#fff 0%,#eef4f0 55%,#e2ebe6 100%)">
  <img src="assets/dt_logo.svg" alt="DoubleTick" style="width:520px;height:66px;display:block" />
  <div id="s7-t1" style="font-size:104px;font-weight:800;letter-spacing:-0.035em;margin-top:30px">Customer Lifecycle</div>
  <div id="s7-t2" style="font-size:44px;font-weight:600;color:#2e7d57;margin-top:18px">Know where every customer stands.</div>
</div>"""
s7_body = f"""    <div class="cam" id="s7-cam">{app_frame("s7", stage_page("s7"))}</div>
    {end}
    {cursor("s7")}"""
s7_script = f"""      tl.fromTo("#s7-cur", {{x: 1200, y: 700}}, {{x: {glx}, y: {gly}, duration: 0.9, ease: "power2.inOut"}}, 0.35);
{click("s7", 1.45)}      tl.to("#s7-bantxt", {{opacity: 0, duration: 0.15}}, 1.5);
      tl.to("#s7-golive", {{opacity: 0, duration: 0.2}}, 1.55);
      tl.to("#s7-testpill", {{opacity: 0, duration: 0.2}}, 1.55);
      tl.to("#s7-banner", {{backgroundColor: "#e6f5ec", borderLeftColor: "#2e7d57", duration: 0.3}}, 1.55);
      tl.fromTo("#s7-livetxt", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 1.65);
      tl.to("#s7-cur", {{opacity: 0, duration: 0.3}}, 2.2);
      tl.to("#s7-cam", {{opacity: 0, scale: 0.96, duration: 0.5, ease: "power2.in"}}, 2.85);
      tl.fromTo("#s7-end", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 3.05);
      tl.fromTo("#s7-t1", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.6, ease: "power3.out"}}, 3.1);
      tl.fromTo("#s7-t2", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, 5.15);
"""
write("s7.html", scene("s7", s7_body, s7_script))
print("ok")
