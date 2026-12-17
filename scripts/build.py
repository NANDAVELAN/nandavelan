"""Draws the cards whose text rarely changes: python scripts/build.py

Edit the words here, run it, and commit the new files in assets/.
"""

from kit import (ASSETS, BG, BLUE, CARD, COPPER, GOLD, GREEN, INK, LINE, LINE2, MUTED, RED, STRIP, TEXT,
                 b64, packet, para, pulse, svg, t, tags)

# ---------------------------------------------------------------- banner parts


def scope(x, y, w, h):
    """Oscilloscope with a moving sine wave (60 px period, so a 60 px shift loops cleanly)."""
    mid = h / 2
    wave = f"M0 {mid}" + "".join(
        f"C{i*60+10} {mid-28} {i*60+20} {mid-28} {i*60+30} {mid}S{i*60+50} {mid+28} {i*60+60} {mid}" for i in range(int(w / 60) + 3))
    grid = "".join(f"M0 {g}H{w}" for g in range(16, int(h), 16)) + "".join(f"M{g} 0V{h}" for g in range(16, int(w), 16))
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="7" fill="{CARD}" stroke="{LINE2}"/>'
            f'<clipPath id="scope"><rect width="{w}" height="{h}" rx="7"/></clipPath><g clip-path="url(#scope)">'
            f'<path d="{grid}" stroke="#141c27"/><g><path d="{wave}" fill="none" stroke="{COPPER}" stroke-width="2.4"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-60 0" dur="2s" repeatCount="indefinite"/></g></g></g>')


def fpga(x, y, w=150, h=74):
    cells = "".join(f'<rect x="{12+c*17}" y="{12+r*17}" width="13" height="13" rx="2" fill="#1b2634"/>' for r in range(3) for c in range(3))
    lit = [(1, 1, COPPER, 1.6, 0), (2, 2, BLUE, 2.2, 0.5), (0, 2, GREEN, 2.8, 1)]
    cells += "".join(f'<rect x="{12+c*17}" y="{12+r*17}" width="13" height="13" rx="2" fill="{f}">{pulse("opacity", "1;.15;1", d, b)}</rect>'
                     for c, r, f, d, b in lit)
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="7" fill="{CARD}" stroke="{LINE2}"/>{cells}'
            + t(max(67, w - 78), 33, "FPGA", 14, INK) + t(max(67, w - 78), 52, "RTL, SoC", 11, MUTED) + "</g>")


def mcu(x, y, w=150, h=74):
    pins = "".join(f"M{20+i*9} 14V22M{20+i*9} 52V60" for i in range(4))
    arcs = "".join(f'<path d="M{w+8+i*7} {h/2-6-i*5}a{9+i*6} {9+i*6} 0 0 1 0 {12+i*10}" fill="none" stroke="{BLUE}" stroke-width="1.8">'
                   f'{pulse("opacity", ".15;1;.15", 1.8, i*0.3)}</path>' for i in range(3))
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="7" fill="{CARD}" stroke="{LINE2}"/>'
            f'<path d="{pins}" stroke="#56647a" stroke-width="3"/><rect x="14" y="22" width="40" height="30" rx="3" fill="#1b2634" stroke="#56647a"/>'
            f'<circle cx="46" cy="30" r="2.6" fill="{GREEN}">{pulse("opacity", "1;.1;1", 1.2)}</circle>'
            + t(max(62, w - 78), 33, "Embedded", 14 if w > 140 else 12, INK) + t(max(62, w - 78), 52, "IoT, MQTT", 11, MUTED) + f"{arcs}</g>")


LAYERS = [("BRONZE", "raw", "#2a1d14", "#8a5f3f", "#d39a6c"), ("SILVER", "clean", "#1c2128", "#66717f", "#bcc5d0"),
          ("GOLD", "ready", "#2a2512", "#a18f3c", GOLD)]


def medallion(x, y, w=132, h=36, gap=18):
    out = []
    for i, (name, note, fill, stroke, ink) in enumerate(LAYERS):
        yy = y + i * (h + gap)
        out.append(f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}"/>' + t(x + 11, yy + 23, name, 12.5, ink)
                   + t(x + w - 10, yy + 23, note, 11, ink, anchor="end", extra='opacity=".75"'))
        if i < 2:
            out.append(f'<path id="lake{i}" d="M{x+w/2} {yy+h}V{yy+h+gap}" stroke="#223040" stroke-width="2.5"/>' + packet(f"lake{i}", ink, 1, i * 0.4, 3))
    return "".join(out)


def bars(x, y, h=96):
    data = [(GREEN, .55, .85, 3), (BLUE, .95, .6, 3.4), (COPPER, .5, .9, 2.6), (GOLD, .8, .5, 3.8)]
    out = ""
    for i, (c, a, b, d) in enumerate(data):
        ha, hb = round(h * a), round(h * b)
        out += (f'<rect x="{x+i*24}" y="{y+h-ha}" width="17" height="{ha}" rx="2" fill="{c}">{pulse("height", f"{ha};{hb};{ha}", d)}'
                f'{pulse("y", f"{y+h-ha};{y+h-hb};{y+h-ha}", d)}</rect>')
    return out + f'<path d="M{x-6} {y+h}H{x+95}" stroke="{LINE2}"/>'


def photo(x, y, size):
    r = round(size * 0.22)
    return (f'<clipPath id="face"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}"/></clipPath>'
            f'<image href="data:image/jpeg;base64,{b64(ASSETS / "avatar.jpg")}" x="{x}" y="{y}" width="{size}" height="{size}" clip-path="url(#face)"/>')


def pill(x, y, text, dot=False):
    w = round(len(text) * 7.5 + (36 if dot else 26), 1)
    d = f'<circle cx="{x+16}" cy="{y+15}" r="4" fill="{GREEN}">{pulse("opacity", "1;.3;1", 2)}</circle>' if dot else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="none" stroke="{LINE2}"/>{d}' + t(x + (26 if dot else 13), y + 19.5, text, 12.5, INK), w


HERO_ALT = ("Nandavelan S P S. From sensors and silicon to AI, cloud and dashboards. A circuit board carries a live sensor signal through an FPGA and an "
            "embedded IoT board into Bronze, Silver and Gold data layers, and out as insight.")


def hero():
    traces = (f'<g stroke="#111925" stroke-width="2" fill="none"><path d="M0 24H190L206 8V0M0 206H150L176 232M860 20H700L680 0M860 214H660L640 232M60 0V36L72 48"/></g>'
              '<g fill="#16202c"><circle cx="190" cy="24" r="4"/><circle cx="150" cy="206" r="4"/><circle cx="700" cy="20" r="4"/><circle cx="660" cy="214" r="4"/></g>')
    wires = ('<g stroke="#223040" stroke-width="2.5" fill="none">'
             '<path id="p1" d="M150 110H178L192 96V65H214"/><path id="p2" d="M150 110H178L192 124V155H214"/>'
             '<path id="p3" d="M364 65H440L452 53V50H486"/><path id="p4" d="M398 155H428L442 141V64L456 50H486"/>'
             '<path id="p5" d="M618 158H664L678 144V110H704"/></g>')
    art = (traces + wires + scope(36, 64, 114, 92) + fpga(214, 28) + mcu(214, 118) + medallion(486, 32) + bars(716, 58)
           + packet("p1", COPPER, 1.4) + packet("p2", COPPER, 1.4, .7) + packet("p3", BLUE, 1.6, .3) + packet("p4", BLUE, 1.8, .9) + packet("p5", GOLD, 1.4, .5)
           + t(93, 212, "SENSORS", 11, MUTED, anchor="middle") + t(289, 212, "CHIPS + IoT", 11, MUTED, anchor="middle")
           + t(552, 212, "DATA", 11, MUTED, anchor="middle") + t(760, 212, "AI + ANALYTICS", 11, MUTED, anchor="middle"))
    p2, w2 = pill(0, 0, "Chennai, class of '27")
    p1, w1 = pill(0, 0, "Open to work", True)
    x2 = 824 - w2
    body = (art + f'<rect y="232" width="860" height="108" fill="{STRIP}"/>' + photo(36, 246, 80)
            + t(134, 288, "Nandavelan S P S", 42, INK, "s") + t(136, 315, "From sensors and silicon to AI, cloud and dashboards.", 13, MUTED)
            + f'<g transform="translate({x2} 254)">{p2}</g><g transform="translate({x2-w1-10} 254)">{p1}</g>')
    svg("hero.svg", 860, 340, body, HERO_ALT)

    wires = ('<g stroke="#223040" stroke-width="2.5" fill="none"><path id="p1" d="M78 92H88L94 86V59H104"/><path id="p2" d="M78 92H88L94 98V149H104"/>'
             '<path id="p3" d="M236 59H262"/><path id="p4" d="M236 149H246L252 143V65L258 59H262"/><path id="p5" d="M321 190V214L311 224H252"/></g>')
    small_mcu = mcu(104, 112, 132).replace("M140 ", "M-400 ").replace("M147 ", "M-400 ").replace("M154 ", "M-400 ")
    art = (wires + scope(16, 62, 62, 62) + fpga(104, 22, 132) + small_mcu + medallion(262, 41, 118, 36, 20) + bars(150, 206, 44)
           + packet("p1", COPPER, 1.4) + packet("p2", COPPER, 1.4, .7) + packet("p3", BLUE, 1, .3) + packet("p4", BLUE, 1.6, .9) + packet("p5", GOLD, 1.4, .5)
           + t(47, 144, "SENSORS", 11, MUTED, anchor="middle") + t(170, 14, "CHIPS + IoT", 11, MUTED, anchor="middle") + t(321, 32, "DATA", 11, MUTED, anchor="middle")
           + t(134, 240, "AI + ANALYTICS", 11, MUTED, anchor="end"))
    body = (art + f'<rect y="270" width="400" height="170" fill="{STRIP}"/>' + photo(16, 288, 72) + t(102, 324, "Nandavelan S P S", 37, INK, "s")
            + t(104, 350, "From sensors and silicon to", 13, MUTED) + t(104, 369, "AI, cloud and dashboards.", 13, MUTED)
            + f'<g transform="translate(16 394)">{p1}</g><g transform="translate({16+w1+8} 394)">{p2}</g>')
    svg("hero-mobile.svg", 400, 440, body, HERO_ALT)


# ---------------------------------------------------------------- stack

STACK = [
    ("Chips", COPPER, ["RTL in Verilog", "RISC-V SoC", "Secure scan", "Zynq, Spartan-7", "Vivado", "Cadence"]),
    ("Devices", BLUE, ["Embedded C", "FreeRTOS", "STM32, ESP32", "LPC1768", "MQTT, IoT", "PID control"]),
    ("Apps", INK, ["FastAPI", "React", "Express", "Firebase", "Android", "Streamlit"]),
    ("Data, cloud", GOLD, ["PySpark", "Databricks", "BigQuery", "Redshift", "Lakehouse ETL", "AWS, Azure, GCP"]),
    ("AI, analytics", GREEN, ["AI agents", "Agent harness", "Guardrails", "LLM evals", "Hybrid RAG", "Forecasting"]),
]
LANGUAGES = "C  ·  C++  ·  Python  ·  Java  ·  SQL  ·  Verilog  ·  TypeScript"
STACK_ALT = "Stack. " + " ".join(f"{n}: {', '.join(i)}." for n, _, i in STACK) + " Languages: C, C++, Python, Java, SQL, Verilog, TypeScript."


def stack():
    body = f'<path id="bus" d="M36 72H824" stroke="#223040" stroke-width="2.5"/>'
    for i, (name, colour, items) in enumerate(STACK):
        x = 36 + i * 166
        body += t(x, 46, name, 24, INK, "s") + f'<circle cx="{x+5}" cy="72" r="5" fill="{BG}" stroke="{colour}" stroke-width="2.5"/>'
        body += "".join(t(x, 106 + k * 23, it, 13.5, TEXT) for k, it in enumerate(items))
    body += packet("bus", COPPER, 5, 0, 4) + packet("bus", GOLD, 5, 2.5, 4)
    body += f'<path d="M36 246H824" stroke="{LINE}"/>' + t(430, 272, LANGUAGES, 13, MUTED, anchor="middle", extra='xml:space="preserve"')
    svg("stack.svg", 860, 294, body, STACK_ALT)

    body, y = "", 42
    for name, colour, items in STACK:
        tg, h = tags(34, y + 14, items, 350, 12.5)
        body += t(34, y, name, 25, INK, "s") + tg + f'<circle cx="18" cy="{y-7}" r="4.5" fill="{BG}" stroke="{colour}" stroke-width="2.5"/>'
        y += h + 52
    tg, h = tags(34, y + 14, ["C", "C++", "Python", "Java", "SQL", "Verilog", "TypeScript"], 350, 12.5)
    body = f'<path id="bus" d="M18 20V{y-7}" stroke="#223040" stroke-width="2.5"/>' + body + t(34, y, "Languages", 25, INK, "s") + tg
    body += f'<circle cx="18" cy="{y-7}" r="4.5" fill="{BG}" stroke="{MUTED}" stroke-width="2.5"/>' + packet("bus", COPPER, 5, 0, 4)
    svg("stack-mobile.svg", 400, y + h + 34, body, STACK_ALT)


# ---------------------------------------------------------------- datasheet

SPECS = [("Academic output", "8.6", "CGPA / 10"), ("Papers accepted", "2", "IDCIoT, ICMSS"), ("Public projects", "15+", "on GitHub"),
         ("Industry exposure", "2", "internships"), ("Cloud rating", "AWS", "Cloud Practitioner"), ("Scan attacks blocked", "4 / 4", "see first build")]
JOKE = "Note 1: performance degrades if CHAI is not applied to pin 4."
SHEET_ALT = "Datasheet for NDV-2027. " + " ".join(f"{a}: {b} {c}." for a, b, c in SPECS) + " " + JOKE


def package(x, y):
    left, right = ["ADC", "RTL", "MQTT", "CHAI"], ["SQL", "ETL", "ML", "OUT"]
    out = f'<g transform="translate({x} {y})"><rect x="60" width="110" height="214" rx="8" fill="{CARD}" stroke="#56647a" stroke-width="2"/><path d="M103 1a12 12 0 0 0 24 0" fill="{BG}" stroke="#56647a" stroke-width="2"/>'
    for i in range(4):
        yy = 38 + i * 46
        out += f'<rect x="44" y="{yy-5}" width="16" height="10" fill="#7a869a"/><rect x="170" y="{yy-5}" width="16" height="10" fill="#7a869a"/>'
        out += t(37, yy + 4, left[i], 12, GOLD if i == 3 else TEXT, anchor="end") + t(193, yy + 4, right[i], 12)
        out += t(67, yy + 4, str(i + 1), 10, MUTED) + t(163, yy + 4, str(8 - i), 10, MUTED, anchor="end")
    out += f'<circle class="mv" cx="52" cy="176" r="11" fill="none" stroke="{GOLD}" stroke-width="1.5">{pulse("opacity", "1;0;1", 1.8)}</circle>'
    return out + f'<g transform="rotate(-90 115 107)">' + t(115, 115, "NDV-2027", 27, INK, "s", "middle") + "</g></g>"


def datasheet():
    body = t(36, 50, "NDV-2027", 32, INK, "s") + t(824, 47, "Full-range ECE and data science part, chip to chart", 13, MUTED, anchor="end")
    body += f'<path d="M36 66H824" stroke="{COPPER}" stroke-width="2"/>' + package(48, 104)
    body += t(332, 104, "Parameter", 12, MUTED) + t(566, 104, "Typ", 12, MUTED) + t(660, 104, "Unit", 12, MUTED)
    for i, (a, b, c) in enumerate(SPECS):
        y = 138 + i * 34
        body += f'<path d="M332 {y-21}H824" stroke="{LINE}"/>' + t(332, y, a, 14, TEXT) + t(566, y, b, 15, COPPER) + t(660, y, c, 13, MUTED)
    body += f'<path d="M332 {138+6*34-21}H824" stroke="{LINE}"/>' + t(332, 350, JOKE, 12, MUTED)
    svg("datasheet.svg", 860, 376, body, SHEET_ALT)

    body = t(16, 44, "NDV-2027", 32, INK, "s") + t(16, 68, "Full-range ECE and data science part", 13, MUTED)
    body += f'<path d="M16 84H384" stroke="{COPPER}" stroke-width="2"/>' + package(85, 108)
    for i, (a, b, c) in enumerate(SPECS):
        y = 368 + i * 34
        c = {"Cloud Practitioner": "CCP"}.get(c, c)
        body += f'<path d="M16 {y-21}H384" stroke="{LINE}"/>' + t(16, y, a, 13, TEXT) + t(196, y, b, 14, COPPER) + t(384, y, c, 12.5, MUTED, anchor="end")
    note, _ = para(16, 586, JOKE, 368, 12)
    svg("datasheet-mobile.svg", 400, 622, body + note, SHEET_ALT)


# ---------------------------------------------------------------- builds


def label(x, y, s, fill=MUTED, size=11, anchor="start"):
    return t(x, y, s, size, fill, anchor=anchor)


def art_pricepulse():
    body = f'<g><path d="M0 0H58V84l-7-6-7 6-7-6-8 6-7-6-7 6-8-6-7 6Z" fill="#d5dbe3"/><path d="M9 14H49M9 26H36M9 38H42M9 50H32" stroke="#76829a" stroke-width="4"/>' + t(9, 70, "Rs 412", 11, BG)
    body += '<animateTransform attributeName="transform" type="translate" values="22 36;22 31;22 36" dur="2.6s" repeatCount="indefinite"/></g>'
    body += '<path id="r1" d="M84 72H114" stroke="#223040" stroke-width="2.5"/>' + packet("r1", COPPER, 1.2)
    for i, (n, _, f, s, k) in enumerate(LAYERS):
        body += f'<rect x="114" y="{36+i*28}" width="98" height="22" rx="4" fill="{f}" stroke="{s}"/>' + t(124, 51 + i * 28, n, 11, k)
    body += f'<path id="r2" d="M212 103H222L230 95V80H242" stroke="#223040" stroke-width="2.5" fill="none"/>' + packet("r2", GOLD, 1.2, .5)
    body += (f'<rect x="242" y="26" width="146" height="112" rx="7" fill="{CARD}" stroke="{LINE2}"/><path d="M254 104 278 94 302 98 326 78 350 82 374 64" fill="none" stroke="{BLUE}" stroke-width="2.4"/>'
             f'<path d="M254 112 278 102 302 108 326 92 350 90 374 80" fill="none" stroke="#66738a" stroke-width="1.8" stroke-dasharray="4 4"/><circle cx="374" cy="64" r="4" fill="{GREEN}">{pulse("r", "3;6;3", 1.8)}</circle>')
    return body + label(254, 46, "us", BLUE) + label(278, 46, "competitor") + label(254, 130, "repriced", GREEN)


def art_deepsafe():
    body = f'<path d="M0 56H112M196 56H400" stroke="#56647a" stroke-width="2.5"/><path d="M112 56V170M196 56V170" stroke="{LINE2}" stroke-width="2.5"/><ellipse cx="154" cy="56" rx="42" ry="7" fill="none" stroke="#56647a" stroke-width="2"/>'
    for x, d, b in ((136, 3, 0), (172, 3.6, 1), (154, 2.8, 1.8)):
        body += f'<circle class="mv" cx="{x}" cy="165" r="3.5" fill="{GREEN}" opacity="0">{pulse("cy", "165;66", d, b)}{pulse("opacity", ".8;0", d, b)}</circle>'
    body += (f'<path d="M134 142a20 18 0 0 1 40 0z" fill="{GOLD}"/><rect x="130" y="140" width="48" height="5" rx="2.5" fill="#b89f43"/><path d="M144 146a10 10 0 0 0 20 0z" fill="#a9785a"/><path d="M128 172a26 16 0 0 1 52 0z" fill="#33415a"/>'
             '<path id="r1" d="M196 100H240" stroke="#223040" stroke-width="2.5"/>')
    body += packet("r1", COPPER, 1) + f'<rect x="240" y="68" width="66" height="64" rx="6" fill="{CARD}" stroke="{LINE2}"/>'
    body += "".join(f'<rect x="{250+c*16}" y="{78+r*16}" width="12" height="12" rx="2" fill="{COPPER if (c, r) == (1, 1) else "#1b2634"}">{pulse("opacity", "1;.2;1", 1.2) if (c, r) == (1, 1) else ""}</rect>' for c in range(3) for r in range(3))
    body += '<path d="M306 100H330" stroke="#223040" stroke-width="2.5"/>'
    body += f'<g transform="translate(352 100)"><circle class="mv" r="14" fill="none" stroke="{RED}">{pulse("r", "14;32", 1.6)}{pulse("opacity", "1;0", 1.6)}</circle><circle r="14" fill="#2a0f16" stroke="{RED}" stroke-width="2"/>' + t(0, 6, "!", 17, RED, anchor="middle") + "</g>"
    return body + label(16, 30, "confined space") + label(273, 152, "PYNQ-Z2", anchor="middle") + label(352, 152, "critical", RED, anchor="middle")


def art_scamshield():
    body = (f'<rect x="28" y="10" width="112" height="176" rx="15" fill="{CARD}" stroke="#56647a" stroke-width="2"/><rect x="68" y="19" width="32" height="5" rx="2.5" fill="{LINE2}"/><rect x="38" y="36" width="92" height="64" rx="9" fill="#232b37"/>')
    body += t(46, 54, "Your KYC", 11, INK) + t(46, 69, "is expiring", 11, INK) + t(46, 87, "bit.ly/kyc8", 11, BLUE)
    body += f'<rect x="38" y="112" width="92" height="26" rx="7" fill="#2a0f16" stroke="{RED}"/>' + t(84, 129, "scam", 12, RED, anchor="middle")
    for i, n in enumerate(("link", "sender", "file")):
        y = 48 + i * 37
        body += f'<path id="r{i}" d="M140 {y}H190" stroke="#223040" stroke-width="2.5"/>' + packet(f"r{i}", BLUE, 1.2, i * .4, 3)
        body += f'<rect x="190" y="{y-14}" width="78" height="28" rx="5" fill="{CARD}" stroke="{LINE2}"/>' + t(229, y + 4, n, 12, TEXT, anchor="middle") + f'<path d="M268 {y}L306 85" stroke="#223040" stroke-width="2.5"/>'
    body += f'<g transform="translate(340 85)"><path d="M0-42 34-28V4C34 26 17 40 0 48-17 40-34 26-34 4V-28Z" fill="#0f1d2a" stroke="{BLUE}" stroke-width="2.5">{pulse("stroke-opacity", "1;.35;1", 2)}</path><path d="M-13 3-3 13 15-8" fill="none" stroke="{GREEN}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return body


def art_agv():
    body = f'<path id="track" d="M40 126C40 26 140 26 170 80S276 142 320 78 372 34 366 112" fill="none" stroke="#d5dbe3" stroke-width="8" stroke-linecap="round"/>'
    body += f'<rect x="160" y="62" width="26" height="24" rx="3" fill="{RED}" opacity=".85" transform="rotate(58 173 74)"/><rect x="280" y="92" width="26" height="24" rx="3" fill="{GREEN}" opacity=".85" transform="rotate(-42 293 104)"/>'
    body += (f'<g><g transform="translate(-19 -13)"><path d="M6-3h10M22-3h10M6 29h10M22 29h10" stroke="#8b98ac" stroke-width="5"/><rect width="38" height="26" rx="6" fill="{CARD}" stroke="{COPPER}" stroke-width="2.2"/><rect x="9" y="7" width="13" height="12" rx="2" fill="{BLUE}"/><path d="M33 5v16" stroke="{GOLD}" stroke-width="3"/></g>'
             '<animateMotion dur="8s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyPoints="0;1;0" keyTimes="0;.5;1"><mpath href="#track"/></animateMotion></g>')
    body += f'<rect x="351" y="122" width="30" height="20" rx="3" fill="{CARD}" stroke="{GOLD}" stroke-width="2"/><path d="M351 142 361 122M361 142 371 122M371 142 381 122" stroke="{GOLD}" stroke-width="2"/>'
    return body + label(16, 162, "red: cross", RED) + label(112, 162, "green: slow", GREEN) + label(384, 162, "15 cm: stop", TEXT, anchor="end")


def art_padhai():
    body = f'<g transform="translate(20 32)"><path d="M0 8Q55-8 105 8V112Q55 96 0 112Z" fill="{CARD}" stroke="#56647a" stroke-width="2"/><path d="M105 8Q155-8 210 8V112Q155 96 105 112Z" fill="{CARD}" stroke="#56647a" stroke-width="2"/><path d="M14 26H90M14 40H78M14 70H86M14 84H66M120 26H194M120 40H182M120 55H190M120 70H170" stroke="{LINE2}" stroke-width="4"/><path d="M14 55H90" stroke="{GOLD}" stroke-width="5">{pulse("opacity", "1;.35;1", 2.4)}</path></g>'
    body += f'<rect x="250" y="20" width="134" height="30" rx="9" fill="#232b37"/>' + t(262, 39, "What is osmosis?", 11.5, INK)
    body += f'<rect x="250" y="60" width="134" height="88" rx="9" fill="#0f1d2a" stroke="{BLUE}"/>' + t(262, 80, "Water moving", 11.5, INK) + t(262, 95, "through a", 11.5, INK) + t(262, 110, "membrane...", 11.5, INK)
    body += f'<rect x="262" y="120" width="84" height="20" rx="4" fill="#2a2512" stroke="#a18f3c"/>' + t(269, 134, "[doc p.12]", 11.5, GOLD)
    return body + f'<path d="M262 130C210 150 170 110 110 88" fill="none" stroke="#a18f3c" stroke-width="1.8" stroke-dasharray="4 4"/>'


def art_classroom():
    desks = "".join(f'<rect x="{34+c*44}" y="{88+r*30}" width="32" height="14" rx="2" fill="#263346"/>' for r in range(2) for c in range(3))
    fan = "".join(f'<path d="M0 0C6-10 16-12 20-4 14 2 6 2 0 0Z" fill="#8b98ac" transform="rotate({a})"/>' for a in (0, 120, 240))
    waves = "".join(f'<path d="M{68+i*8} {42-i*4}a{9+i*6} {9+i*6} 0 0 1 0 {14+i*8}" fill="none" stroke="{BLUE}" stroke-width="2">{pulse("opacity", ".15;1;.15", 1.6, i*.3)}</path>' for i in range(3))
    body = (f'<rect x="18" y="22" width="152" height="130" rx="7" fill="{CARD}" stroke="{LINE2}"/>{desks}<g transform="translate(138 50)"><g>{fan}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1.4s" repeatCount="indefinite"/></g></g>'
            f'<rect x="34" y="36" width="28" height="24" rx="4" fill="#0f1d2a" stroke="{BLUE}" stroke-width="2"/>{waves}<path id="r1" d="M170 86H220" stroke="#223040" stroke-width="2.5"/>')
    body += packet("r1", BLUE, 1) + t(195, 76, "MQTT", 11, MUTED, anchor="middle") + f'<rect x="220" y="22" width="164" height="130" rx="7" fill="{CARD}" stroke="{LINE2}"/>'
    body += f'<path d="M236 92A32 32 0 0 1 300 92" fill="none" stroke="#1b2634" stroke-width="10"/><path d="M236 92A32 32 0 0 1 251 65" fill="none" stroke="{GREEN}" stroke-width="10">{pulse("opacity", "1;.5;1", 2.4)}</path>'
    body += t(268, 90, "low", 18, INK, "s", "middle") + label(268, 113, "fire risk", anchor="middle")
    body += f'<path d="M318 90 328 78 338 82 348 68" fill="none" stroke="{BLUE}" stroke-width="2.4"/><path d="M348 68 358 60 370 54" fill="none" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="4 4"/>' + label(345, 113, "forecast", anchor="middle")
    return body + f'<path d="M236 134H368" stroke="#1b2634" stroke-width="7" stroke-linecap="round"/><path d="M236 134H310" stroke="{COPPER}" stroke-width="7" stroke-linecap="round">{pulse("d", "M236 134H310;M236 134H350;M236 134H310", 3)}</path>'


BUILDS = {
    "pricepulse": ("PricePulse", art_pricepulse, ["AWS Glue", "Redshift", "PySpark", "React"],
                   "Every bill from the till streams into a lakehouse on AWS, and competitor prices reprice the shelf."),
    "deepsafe": ("DeepSafe", art_deepsafe, ["PYNQ-Z2", "Python", "Flask"],
                 "Watches workers in manholes and tunnels. The FPGA reads the sensors; my Python side scores the risk. Team hackathon build."),
    "scamshield": ("ScamShield", art_scamshield, ["Google ADK", "Gemini", "Android"],
                   "Sends a suspicious message to three AI investigators at once, then gives one verdict. Still works offline."),
    "agv": ("AGV Line Follower", art_agv, ["Arduino", "C++", "PID"],
            "A robot that steers with PID, stops for obstacles and reads colour markers on the track."),
    "padhai": ("PadhAI", art_padhai, ["FastAPI", "pgvector", "LangGraph"],
               "Turns your own notes into a tutor that shows the page it got the answer from. Built with a teammate."),
    "smartclassroom": ("Smart Classroom", art_classroom, ["MQTT", "scikit-learn", "Streamlit"],
                       "Live classroom monitoring with fire-risk scoring, anomaly alerts and an air-quality forecast, on simulated sensors."),
}


def builds():
    for key, (title, art, tech, text) in BUILDS.items():
        words, _ = para(18, 243, text, 372, 12.5, TEXT)
        tg, _ = tags(18, 300, tech, 372, 11.5)
        dy = 4 if key == "scamshield" else 8
        body = f'<rect width="410" height="192" fill="#080b10"/><g transform="translate(5 {dy})">{art()}</g><path d="M0 192H410" stroke="{LINE}"/>' + t(18, 221, title, 25, INK, "s") + words + tg
        svg(f"build-{key}.svg", 410, 336, body, f"{title}. {text}", gap=10)


SCAN_TITLE = "Secure Scan Chain"
SCAN_TEXT = ("Chips have a hidden test port that can read or rewrite almost every flip-flop, including an AES key. "
             "We attacked our own RISC-V and AES design through it, then built a lock that stops all four attacks for 58 LUTs.")
SCAN_ALT = f"{SCAN_TITLE}. {SCAN_TEXT} Two papers accepted, IDCIoT 2027 and ICMSS 2026. With Madhavan R."


def chain(x, y, n, step, size):
    """Frozen scan cells behind a lock: attack bits bounce off, only zeros come out."""
    cells = "".join(f'<rect x="{x+i*step}" y="{y}" width="{size}" height="{size}" rx="5" fill="{CARD}" stroke="{GOLD if i in range(n//2-1, n//2+2) else LINE2}" stroke-width="1.8"/>'
                    + t(x + i * step + size / 2, y + size / 2 + 5, "1011010011"[i], 14, GOLD if i in range(n // 2 - 1, n // 2 + 2) else "#66738a", anchor="middle") for i in range(n))
    links = "".join(f"M{x+i*step+size} {y+size/2}H{x+(i+1)*step}" for i in range(n - 1))
    return f'<path d="{links}" stroke="#223040" stroke-width="2.5"/>{cells}' + t(x + ((n - 1) * step + size) / 2, y + size + 24, "AES key, frozen while locked", 12, GOLD, anchor="middle")


def padlock(x, y):
    return f'<g transform="translate({x} {y})"><path d="M-9-6v-8a9 9 0 0 1 18 0v8" fill="none" stroke="{GREEN}" stroke-width="3.5"/><rect x="-15" y="-7" width="30" height="24" rx="5" fill="#0f2418" stroke="{GREEN}" stroke-width="2"/><circle cy="5" r="3" fill="{GREEN}"/></g>'


def attack(x0, x1, y):
    out = ""
    for i, ch in enumerate("101"):
        out += (f'<text class="m mv" y="{y+5}" font-size="17" fill="{RED}" opacity="0">{ch}<animate attributeName="x" values="{x0};{x1};{x1-26}" keyTimes="0;.7;1" dur="2.4s" begin="{i*.8}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.7;1" dur="2.4s" begin="{i*.8}s" repeatCount="indefinite"/></text>')
    return out


def zeros(x0, x1, y):
    return "".join(f'<text class="m mv" y="{y+5}" font-size="17" fill="#8b95a3" opacity="0">0<animate attributeName="x" values="{x0};{x1}" dur="2.4s" begin="{i*.6}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" dur="2.4s" begin="{i*.6}s" repeatCount="indefinite"/></text>' for i in range(4))


def scan():
    body = f'<rect width="860" height="170" fill="#080b10"/><path d="M36 76H180M680 76H824" stroke="#223040" stroke-width="2.5"/>'
    body += chain(214, 56, 9, 48, 40) + padlock(190, 76) + padlock(664, 76) + attack(44, 152, 64) + zeros(690, 800, 64)
    body += t(36, 110, "attacker writes", 12, RED) + t(824, 110, "attacker reads", 12, MUTED, anchor="end") + f'<path d="M0 170H860" stroke="{LINE}"/>'
    body += t(36, 214, SCAN_TITLE, 34, INK, "s")
    words, _ = para(36, 242, SCAN_TEXT, 500, 13, TEXT)
    tg, _ = tags(580, 264, ["Verilog", "RISC-V", "AES-128", "Spartan-7", "Vivado"], 244, 11.5)
    body += words + t(580, 214, "2 papers accepted", 14, GOLD) + t(580, 236, "IDCIoT 2027, ICMSS 2026", 12, MUTED) + t(580, 254, "with Madhavan R", 12, MUTED) + tg
    svg("build-scan.svg", 860, 336, body, SCAN_ALT, gap=10)

    body = '<rect width="400" height="186" fill="#080b10"/><path d="M10 76H84M316 76H390" stroke="#223040" stroke-width="2.5"/>'
    body += chain(112, 60, 5, 37, 32) + padlock(92, 78) + padlock(308, 78) + attack(8, 62, 64) + zeros(328, 378, 64)
    body += t(12, 152, "attacker writes", 12, RED) + t(388, 152, "attacker reads", 12, MUTED, anchor="end") + f'<path d="M0 186H400" stroke="{LINE}"/>'
    words, n = para(16, 254, SCAN_TEXT, 368, 12.5, TEXT)
    y = 254 + n * 18.75 + 8
    tg, h = tags(16, y + 34, ["Verilog", "RISC-V", "AES-128", "Spartan-7", "Vivado"], 368, 11.5)
    body += t(16, 226, SCAN_TITLE, 32, INK, "s") + words + t(16, y, "2 papers accepted", 13.5, GOLD) + t(16, y + 19, "IDCIoT 2027, ICMSS 2026, with Madhavan R", 12, MUTED) + tg
    svg("build-scan-mobile.svg", 400, round(y + 34 + h + 18), body, SCAN_ALT, gap=10)


# ---------------------------------------------------------------- log

LOG = [("Jul 2026, now", "Embedded and product intern", "Coovum (COO24 Technologies)", "Camera-based quality checks on Raspberry Pi, with Python APIs behind them.", GREEN),
       ("Dec 2024", "Industrial exposure", "Chennai Port Trust", "Sensors, networks and automation in port operations.", BLUE),
       ("Jun 2024", "Python developer intern", "VYTCDC Codenatives", "Data pipelines in pandas, and a similarity-scoring app in Streamlit.", GOLD),
       ("2023 to 2027", "B.E. Electronics and Communication", "Saveetha Engineering College", "With a minor in Data Science.", COPPER)]
LOG_ALT = "Log. " + " ".join(f"{a}: {b}, {c}. {d}" for a, b, c, d, _ in LOG)


def log():
    body = f'<path id="line" d="M196 44V{44+3*76}" stroke="#223040" stroke-width="2.5"/>'
    for i, (when, role, where, what, c) in enumerate(LOG):
        y = 48 + i * 76
        body += f'<circle cx="196" cy="{y-5}" r="6" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(172, y, when, 13, MUTED, anchor="end")
        body += t(222, y + 2, role, 23, INK, "s") + t(222, y + 22, where, 13, c) + t(222, y + 41, what, 12.5, MUTED)
    svg("log.svg", 860, 336, body + packet("line", COPPER, 5, 0, 4), LOG_ALT)

    body, y = "", 40
    for when, role, where, what, c in LOG:
        words, n = para(40, y + 61, what, 344, 12.5)
        body += f'<circle cx="18" cy="{y-5}" r="5.5" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(40, y, when, 12.5, MUTED) + t(40, y + 24, role, 22, INK, "s") + t(40, y + 43, where, 13, c) + words
        last, y = y, y + 96 + (n - 1) * 19
    body = f'<path id="line" d="M18 35V{last-5}" stroke="#223040" stroke-width="2.5"/>' + body + packet("line", COPPER, 5, 0, 4)
    svg("log-mobile.svg", 400, y - 12, body, LOG_ALT)


# ---------------------------------------------------------------- road and buttons


def bike():
    """Rider on a sport bike facing right; wheels on y=0."""
    def wheel(x):
        spokes = "".join(f'<path d="M0 0L{a} {b}" stroke="#56647a" stroke-width="2"/>' for a, b in ((0, -13), (11, 6.5), (-11, 6.5)))
        return (f'<g transform="translate({x} -19)"><circle r="19" fill="#0b0e13" stroke="#8b98ac" stroke-width="5"/><g>{spokes}'
                '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur=".7s" repeatCount="indefinite"/></g><circle r="4" fill="#8b98ac"/></g>')
    return (wheel(0) + wheel(104)
            + f'<path d="M0-19 40-24M104-19 88-58" stroke="#8b98ac" stroke-width="5" stroke-linecap="round"/><path d="M30-16H66L72-36H28Z" fill="#33415a"/><path d="M66-14H8" stroke="#8b98ac" stroke-width="5" stroke-linecap="round"/>'
            + f'<path d="M-14-56 22-48 34-36 78-34 98-46 104-58 88-68 62-64 48-50 24-56-8-64Z" fill="{COPPER}"/><path d="M88-68 96-80 104-60Z" fill="#33506b"/><path d="M98-60 107-56 102-49Z" fill="#fff6d8"/>'
            + '<path d="M22-54 44-34 34-18 44-16" fill="none" stroke="#3b4a61" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/><path d="M18-58C26-84 46-92 62-90L66-76C52-74 44-66 38-54Z" fill="#4a5b76"/>'
            + f'<path d="M58-82 70-66 86-66" fill="none" stroke="#4a5b76" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><circle cx="71" cy="-97" r="13.5" fill="{INK}"/><path d="M74-103H85A13.5 13.5 0 0 1 84-92L74-94Z" fill="#16202c"/>')


def road():
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c3cad4" opacity="{o}"/>' for x, y, r, o in
                    ((60, 30, 1.2, .6), (140, 64, 1, .4), (230, 24, 1.4, .7), (330, 52, 1, .5), (430, 20, 1.2, .5), (520, 58, 1, .4), (610, 26, 1.3, .6), (800, 70, 1, .5)))
    hills = f'<path d="M0 118 90 84 170 106 270 70 370 104 480 78 590 108 700 82 790 104 860 90V140H0Z" fill="#0d131c"/>'
    moon = f'<circle cx="742" cy="44" r="19" fill="#e9e2cf"/><circle cx="734" cy="38" r="17" fill="{BG}"/>'
    dashes = "".join(f'<rect x="{i*72}" y="166" width="38" height="4" fill="#56647a"/>' for i in range(14))
    body = (f'{stars}{moon}{hills}<rect y="134" width="860" height="66" fill="#0e131b"/><path d="M0 134H860" stroke="{LINE2}" stroke-width="2"/>'
            f'<g>{dashes}<animateTransform attributeName="transform" type="translate" from="0 0" to="-72 0" dur=".7s" repeatCount="indefinite"/></g>'
            f'<defs><linearGradient id="beam"><stop stop-color="#fff6d8" stop-opacity=".5"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></linearGradient></defs>'
            f'<g><path d="M206 98 470 78V158L206 106Z" fill="url(#beam)"/><g transform="translate(102 156)">{bike()}</g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1.5;0 0;0 1;0 0" dur=".6s" repeatCount="indefinite"/></g>')
    body += t(824, 112, "See you on the road.", 32, INK, "s", "end")
    svg("road.svg", 860, 200, body, "A motorbike rides a night road with its headlight on. See you on the road.")


def button(name, text):
    w = round(len(text) * 8.4 + 40)
    svg(name, w, 40, f'<rect x="1" y="1" width="{w-2}" height="38" rx="19" fill="{CARD}" stroke="#56647a"/>' + t(w / 2, 25, text, 14, INK, anchor="middle"), text, radius=20)


if __name__ == "__main__":
    hero(); stack(); datasheet(); builds(); scan(); log(); road()
    button("btn-linkedin.svg", "LinkedIn"); button("btn-email.svg", "Email"); button("btn-leetcode.svg", "LeetCode")
    print("drew", len(list(ASSETS.glob("*.svg"))), "cards")
