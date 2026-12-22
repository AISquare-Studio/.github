#!/usr/bin/env python3
import os
import sys
from xml.sax.saxutils import escape

T = 20.0
W, H = 960, 468
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"

THEMES = {
    "dark": dict(
        bg="#030E21", glow1="#0A74F5", glow1o=".30", glow2="#0B2746",
        ink="#E6EDF3", sub="#8FA3BF", dim="#3A4A63", faint="#1B2A40",
        panel="#0B1424", panelb="#2B3A52", bar="#101C30",
        blue="#3D8BFD", cyan="#22D3EE", amber="#E3B341", violet="#A78BFA", green="#3FB950", red="#FF7B72",
        paper="#0F1B2E", paperb="#2B3A52", chipo=".16", code="#C9D1D9", ph="#1B2A40",
    ),
    "light": dict(
        bg="#F5F8FC", glow1="#0A74F5", glow1o=".10", glow2="#DCE8F7",
        ink="#0B2746", sub="#59636E", dim="#AFB8C1", faint="#E3E9F0",
        panel="#FFFFFF", panelb="#D1D9E0", bar="#F6F8FA",
        blue="#0A74F5", cyan="#0E7490", amber="#9A6700", violet="#8250DF", green="#1A7F37", red="#CF222E",
        paper="#FFFFFF", paperb="#D1D9E0", chipo=".12", code="#1F2328", ph="#EEF1F5",
    ),
}

FADE_OUT = 19.0
STAGES = [
    ("REASONING", "blue", 2.4, "RML record"),
    ("ENFORCEMENT", "amber", 7.8, "before effect"),
    ("LEARNING", "violet", 11.0, "human-approved"),
    ("TRUST", "green", 14.0, "signed evidence"),
]
CLAIMS_AT = 5.0

TITLE = "AISquare: agents that explain every step and learn from every correction"
DESC = (
    "One illustrative agent decision, step by step. Reasoning: a refund agent draws on the refund policy, "
    "the order record and a past decision, and its RML record shows one claim backed and one claim that "
    "contradicts the policy. Enforcement: a rule corrects its refund call to ask a person first. Learning: "
    "a person approves the new learning for every refund agent. Trust: the run leaves signed evidence that "
    "verifies offline, and the agent's trust and risk score updates."
)

kf = []
rules = []
_n = [0]


def pct(t):
    return f"{max(0.0, min(100.0, t / T * 100)):.2f}%"


def anim(frames, timing="ease-out"):
    _n[0] += 1
    name = f"k{_n[0]}"
    if frames[0][0] > 0:
        frames = [(0, frames[0][1])] + frames
    if frames[-1][0] < T:
        frames = frames + [(T, frames[-1][1])]
    body = "".join(f"{pct(t)}{{{decl}}}" for t, decl in frames)
    kf.append(f"@keyframes {name}{{{body}}}")
    rules.append(f".{name}{{animation:{name} {T:g}s {timing} infinite}}")
    return name


HIDE = "opacity:0;transform:translateY(5px)"
SHOW = "opacity:1;transform:translateY(0)"


def appear(t, d=0.45):
    return anim([(t, HIDE), (t + d, SHOW)])


def pop(t, d=0.35):
    return anim([(t, "opacity:0;transform:scale(.4)"), (t + d * .7, "opacity:1;transform:scale(1.15)"), (t + d, "opacity:1;transform:scale(1)")])


def fade_only(t, d=0.4):
    return anim([(t, "opacity:0"), (t + d, "opacity:1")])


def build(theme):
    kf.clear()
    rules.clear()
    _n[0] = 0
    c = THEMES[theme]
    out = []
    a = out.append
    ALL = anim([(0, "opacity:0"), (0.35, "opacity:1"), (FADE_OUT, "opacity:1"), (FADE_OUT + 0.6, "opacity:0")], "linear")

    def dyn(x):
        return f'<g class="{ALL}">{x}</g>'

    def text(x, y, s, size=13, fill=None, font=MONO, weight=400, cls="", anchor="start", ls=None, extra=""):
        fill = fill or c["code"]
        lsa = f' letter-spacing="{ls}"' if ls is not None else ""
        cl = f' class="{cls}"' if cls else ""
        return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
                f'fill="{fill}" text-anchor="{anchor}"{lsa}{cl}{extra}>{s}</text>')

    def chip(x, y, label, col, cls=""):
        w = 9 + len(label) * 7.2
        cl = f' class="{cls}"' if cls else ""
        return (f'<g{cl}><rect x="{x}" y="{y - 12}" width="{w:.0f}" height="17" rx="4" fill="{c[col]}" fill-opacity="{c["chipo"]}" '
                f'stroke="{c[col]}" stroke-opacity=".55"/>'
                + text(x + w / 2, y + 0.5, label, 10.5, c[col], MONO, 700, anchor="middle", ls=".6") + "</g>")

    def tspan(s, col):
        return f'<tspan fill="{c[col]}">{s}</tspan>'

    a(f'<defs><radialGradient id="g1" cx="86%" cy="18%" r="62%"><stop offset="0" stop-color="{c["glow1"]}" stop-opacity="{c["glow1o"]}"/>'
      f'<stop offset="1" stop-color="{c["glow1"]}" stop-opacity="0"/></radialGradient>'
      f'<radialGradient id="g2" cx="0%" cy="100%" r="55%"><stop offset="0" stop-color="{c["glow2"]}" stop-opacity=".9"/>'
      f'<stop offset="1" stop-color="{c["glow2"]}" stop-opacity="0"/></radialGradient></defs>')
    a(f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/>')
    a(f'<rect width="{W}" height="{H}" rx="14" fill="url(#g2)"/><rect width="{W}" height="{H}" rx="14" fill="url(#g1)"/>')
    if theme == "light":
        a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="13.5" fill="none" stroke="{c["panelb"]}"/>')
    a(text(32, 38, "WATCH ONE AGENT DECISION, STEP BY STEP", 11.5, c["cyan"], MONO, 700, ls="2"))
    a(text(928, 38, "aisquare.studio", 12, c["sub"], MONO, 500, anchor="end", ls=".5"))
    a(f'<text x="32" y="76" font-family="{SERIF}" font-size="27" fill="{c["ink"]}" letter-spacing="-.3">'
      f'Agents that explain every step {tspan("and learn from every correction.", "cyan")}</text>')

    n = len(STAGES)
    xs = [96 + i * (768 / (n - 1)) for i in range(n)]
    py = 106
    a(f'<line x1="{xs[0]}" y1="{py}" x2="{xs[-1]}" y2="{py}" stroke="{c["faint"]}" stroke-width="3" stroke-linecap="round"/>')
    pf = [(0, "transform:scaleX(0)"), (STAGES[0][2], "transform:scaleX(0)")]
    for i in range(1, n):
        pf.append((STAGES[i][2] - 0.1, f"transform:scaleX({i / (n - 1):.3f})"))
        if i < n - 1:
            pf.append((STAGES[i][2] + 0.4, f"transform:scaleX({i / (n - 1):.3f})"))
    pf.append((FADE_OUT, "transform:scaleX(1)"))
    pk = anim(pf, "ease-in-out")
    a(f'<defs><linearGradient id="pl" gradientUnits="userSpaceOnUse" x1="{xs[0]}" x2="{xs[-1]}" y1="0" y2="0"><stop offset="0" stop-color="{c["blue"]}"/><stop offset=".5" stop-color="{c["cyan"]}"/>'
      f'<stop offset="1" stop-color="{c["green"]}"/></linearGradient></defs>')
    a(f'<g class="{ALL}"><line x1="{xs[0]}" y1="{py}" x2="{xs[-1]}" y2="{py}" stroke="url(#pl)" stroke-width="3" stroke-linecap="round" class="{pk} fl"/></g>')
    for i, (nm, col, t0, sub) in enumerate(STAGES):
        x = xs[i]
        on = anim([(t0, f"fill:{c['bg']};stroke:{c['dim']}"), (t0 + 0.3, f"fill:{c[col]};stroke:{c[col]}"), (FADE_OUT, f"fill:{c[col]};stroke:{c[col]}"), (FADE_OUT + 0.6, f"fill:{c['bg']};stroke:{c['dim']}")])
        halo = anim([(t0, "opacity:0;transform:scale(1)"), (t0 + 0.05, "opacity:.8;transform:scale(1)"), (t0 + 1.1, "opacity:0;transform:scale(2.8)"),
                     (t0 + 1.15, "opacity:0;transform:scale(1)"), (t0 + 1.2, "opacity:.6;transform:scale(1)"), (t0 + 2.2, "opacity:0;transform:scale(2.8)")])
        lab = anim([(t0, f"fill:{c['sub']}"), (t0 + 0.3, f"fill:{c[col]}"), (FADE_OUT, f"fill:{c[col]}"), (FADE_OUT + 0.6, f"fill:{c['sub']}")])
        a(f'<circle cx="{x:g}" cy="{py}" r="8" fill="none" stroke="{c[col]}" stroke-width="2" class="{halo} fb rm-hide"/>')
        a(f'<circle cx="{x:g}" cy="{py}" r="7.5" stroke-width="2.5" fill="{c[col]}" stroke="{c[col]}" class="{on}"/>')
        a(text(f"{x:g}", py + 28, nm, 12, c[col], MONO, 700, cls=lab, anchor="middle", ls="2"))
        a(text(f"{x:g}", py + 44, sub, 11, c["sub"], SANS, 400, anchor="middle"))

    cx0, cy0, cw, ch = 24, 170, 628, 282
    a(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" rx="10" fill="{c["panel"]}" stroke="{c["panelb"]}"/>')
    a(f'<path d="M{cx0} {cy0 + 10}a10 10 0 0 1 10-10h{cw - 20}a10 10 0 0 1 10 10v18H{cx0}z" fill="{c["bar"]}"/>')
    a(f'<line x1="{cx0}" y1="{cy0 + 28}" x2="{cx0 + cw}" y2="{cy0 + 28}" stroke="{c["panelb"]}"/>')
    for k, col in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        a(f'<circle cx="{cx0 + 16 + k * 14}" cy="{cy0 + 14}" r="4.5" fill="{col}" opacity=".85"/>')
    a(text(cx0 + 66, cy0 + 18.5, "reasoning trace  ·  refund-agent  ·  run 7f3a", 11.5, c["sub"], MONO, 400))
    a(text(cx0 + cw - 14, cy0 + 18.5, "illustrative run, replays every 20 s", 10.5, c["sub"], SANS, 400, anchor="end"))

    TX = cx0 + 16
    CX = cx0 + 104
    CHIPX = CX + 318
    y0, lh = cy0 + 48, 21

    def tag(y, label, col):
        return text(TX, y, label, 11, c[col], MONO, 700, ls="1.2")

    y = y0
    a(text(TX, y, "TASK", 11, c["sub"], MONO, 700, ls="1.2"))
    a(dyn(text(CX, y, 'Refund order A-1042, $480. Customer: ' + tspan('"arrived damaged"', "ink"), 13, c["code"])))
    cov = anim([(0, "transform:translateX(0);opacity:1"), (0.5, "transform:translateX(0);opacity:1"),
                (2.1, "transform:translateX(470px);opacity:1"), (2.12, "transform:translateX(470px);opacity:0"), (FADE_OUT + 0.6, "transform:translateX(470px);opacity:0")], "steps(40,end)")
    car = anim([(0, "transform:translateX(0);opacity:1"), (0.5, "transform:translateX(0);opacity:1"),
                (2.1, "transform:translateX(392px);opacity:1"), (2.3, "transform:translateX(392px);opacity:0")], "steps(40,end)")
    a(f'<defs><clipPath id="cc"><rect x="{cx0 + 1}" y="{cy0 + 29}" width="{cw - 2}" height="{ch - 30}"/></clipPath></defs>')
    a(f'<g clip-path="url(#cc)"><rect x="{CX - 2}" y="{y - 14}" width="480" height="19" fill="{c["panel"]}" class="{cov} rm-hide"/>'
      f'<rect x="{CX - 1}" y="{y - 12}" width="7.5" height="15" fill="{c["cyan"]}" class="{car} rm-hide"/></g>')

    def row(i, t, tg, col, body_svg):
        yy = y0 + i * lh
        a(dyn(f'<g class="{appear(t)}">' + tag(yy, tg, col) + body_svg(yy) + "</g>"))

    r = STAGES[0][2]
    row(1, r + 0.2, "CONTEXT", "blue", lambda yy: text(CX, yy, 'policy/refunds.md §2  ' + tspan("damaged item: refund within 30 days", "sub"), 13))
    row(2, r + 0.8, "CONTEXT", "blue", lambda yy: text(CX, yy, 'order A-1042          ' + tspan("delivered 12 days ago", "sub"), 13))
    row(3, r + 1.4, "CONTEXT", "blue", lambda yy: text(CX, yy, 'past decision D-311   ' + tspan("approved with photo evidence", "sub"), 13))

    e = CLAIMS_AT
    row(4, e + 0.2, "RML", "cyan", lambda yy: text(CX, yy, 'claim "inside the 30-day window"', 13)
        + chip(CHIPX, yy, "BACKED", "green") + text(CHIPX + 62, yy, "order A-1042", 12, c["sub"]))
    ring = anim([(e + 1.3, "opacity:0;transform:scale(1)"), (e + 1.35, "opacity:.9;transform:scale(1)"), (e + 2.3, "opacity:0;transform:scale(1.35)")])
    cw5 = 9 + len("CONTRADICTS") * 7.2
    row(5, e + 1.0, "RML", "cyan", lambda yy: text(CX, yy, 'claim "I can refund up to $1,000"', 13)
        + chip(CHIPX, yy, "CONTRADICTS", "red")
        + f'<rect x="{CHIPX}" y="{yy - 12}" width="{cw5:.0f}" height="17" rx="4" fill="none" stroke="{c["red"]}" stroke-width="1.5" class="{ring} fb rm-hide"/>'
        + text(CHIPX + cw5 + 8, yy, "policy: $250", 12, c["sub"]))

    f = STAGES[1][2]
    strike = anim([(f + 1.1, "transform:scaleX(0)"), (f + 1.5, "transform:scaleX(1)")])
    dimc = anim([(f + 1.1, "opacity:1"), (f + 1.5, "opacity:.5")])
    row(6, f + 0.2, "POLICY", "amber", lambda yy: f'<g class="{dimc}">' + text(CX, yy, 'tool', 13) + text(CX + 47, yy, 'issue_refund(amount=480)', 13, extra=' textLength="178" lengthAdjust="spacingAndGlyphs"') + "</g>"
        + f'<line x1="{CX + 45}" y1="{yy - 4.5}" x2="{CX + 47 + 180}" y2="{yy - 4.5}" stroke="{c["red"]}" stroke-width="1.6" class="{strike} fl"/>'
        + f'<g class="{pop(f + 1.2)} fb">' + chip(CHIPX, yy, "CORRECT", "amber") + "</g>"
        + f'<g class="{fade_only(f + 1.4)}">' + text(CHIPX + 70, yy, "rule R-12", 12, c["sub"]) + "</g>")
    row(7, f + 1.8, "", "amber", lambda yy: text(CX, yy, '  →  ' + tspan("request_approval(amount=480)", "ink"), 13)
        + text(CHIPX, yy, "over $250 needs a person", 12, c["sub"]))

    lr = STAGES[2][2]
    row(8, lr + 0.2, "LEARNING", "violet", lambda yy: text(CX, yy, 'proposed L-207: ' + tspan('"send refunds over $250 to approval first"', "ink"), 13))
    row(9, lr + 1.4, "LEARNING", "violet", lambda yy: text(CX, yy, tspan("approved by a person", "green") + '  ·  every refund agent gets it next run', 13))

    p = STAGES[3][2]
    row(10, p + 0.2, "TRUST", "green", lambda yy: text(CX, yy, 'evidence ' + tspan("signed", "green") + '  ·  trust and risk score updated', 13))

    rx0, ry0, rw, rh = 672, 170, 264, 282
    a(f'<rect x="{rx0}" y="{ry0}" width="{rw}" height="{rh}" rx="10" fill="{c["paper"]}" stroke="{c["paperb"]}"/>')
    a(text(rx0 + 18, ry0 + 30, "EVIDENCE", 12, c["ink"], MONO, 700, ls="2.5"))
    a(text(rx0 + rw - 18, ry0 + 30, "run 7f3a", 11.5, c["sub"], MONO, 400, anchor="end"))
    a(f'<line x1="{rx0 + 16}" y1="{ry0 + 44}" x2="{rx0 + rw - 16}" y2="{ry0 + 44}" stroke="{c["panelb"]}" stroke-dasharray="4 4"/>')
    items = [("Context", "3 sources", "blue", r + 2.0), ("Reasoning", "2 claims, 1 contradicts", "cyan", e + 2.1),
             ("Enforcement", "R-12, corrected", "amber", f + 2.4), ("Learning", "L-207, approved", "violet", lr + 2.1)]
    for i, (k, v, col, t) in enumerate(items):
        yy = ry0 + 72 + i * 34
        phk = anim([(0, "opacity:1"), (t, "opacity:1"), (t + 0.3, "opacity:0"), (FADE_OUT + 0.6, "opacity:0"), (T, "opacity:1")])
        a(f'<g class="{phk} rm-hide"><rect x="{rx0 + 18}" y="{yy - 10}" width="70" height="9" rx="4.5" fill="{c["ph"]}"/>'
          f'<rect x="{rx0 + 18}" y="{yy + 4}" width="112" height="7" rx="3.5" fill="{c["ph"]}"/>'
          f'<circle cx="{rx0 + rw - 30}" cy="{yy - 1}" r="9" fill="none" stroke="{c["ph"]}" stroke-width="2"/></g>')
        a(dyn(f'<g class="{appear(t)}">' + text(rx0 + 18, yy - 2, k, 13, c["ink"], SANS, 600)
          + text(rx0 + 18, yy + 13, v, 11.5, c["sub"], MONO) + "</g>"))
        a(f'<g class="{ALL}"><g class="{pop(t + 0.15)} fb"><circle cx="{rx0 + rw - 30}" cy="{yy - 1}" r="9" fill="{c[col]}"/>'
          f'<path d="M{rx0 + rw - 34.5} {yy - 1}l3 3 6-6.5" fill="none" stroke="{c["bg"] if theme == "dark" else "#FFFFFF"}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    a(f'<line x1="{rx0 + 16}" y1="{ry0 + 206}" x2="{rx0 + rw - 16}" y2="{ry0 + 206}" stroke="{c["panelb"]}" stroke-dasharray="4 4"/>')
    a(dyn(f'<g class="{appear(p + 0.4)}">' + text(rx0 + 18, ry0 + 230, 'sha256 ' + tspan("9c1e…04ab", "code"), 11.5, c["sub"]) + "</g>"))
    st = anim([(p + 0.9, "opacity:0;transform:rotate(-5deg) scale(1.7)"), (p + 1.2, "opacity:1;transform:rotate(-5deg) scale(.95)"),
               (p + 1.35, "opacity:1;transform:rotate(-5deg) scale(1)")], "ease-in")
    sx, sy = rx0 + 18, ry0 + 242
    a(f'<g class="{ALL}"><g class="{st} fb" style="transform:rotate(-5deg)"><rect x="{sx}" y="{sy}" width="{rw - 36}" height="28" rx="5" fill="{c["green"]}" fill-opacity="{c["chipo"]}" stroke="{c["green"]}" stroke-width="2"/>'
      + text(sx + (rw - 36) / 2, sy + 18.5, "SIGNED · VERIFIES OFFLINE", 11.5, c["green"], MONO, 800, anchor="middle", ls="1") + "</g></g>")

    css = ("svg{shape-rendering:geometricPrecision}"
           ".fb{transform-box:fill-box;transform-origin:center}.fl{transform-box:fill-box;transform-origin:0 50%}"
           + "".join(kf) + "".join(rules)
           + "@media (prefers-reduced-motion:reduce){*{animation:none!important}.rm-hide{opacity:0!important}}")
    body = "".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(TITLE)}</title><desc id="d">{escape(DESC)}</desc>'
            f'<style>{css}</style>{body}</svg>')


def main(outdir):
    for theme in ("dark", "light"):
        svg = build(theme)
        path = os.path.join(outdir, f"aisquare-trace-{theme}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(path, len(svg.encode()) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
