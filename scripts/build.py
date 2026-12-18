"""Draws the cards whose text rarely changes: python scripts/build.py

Edit the words here, run it, and commit the new files in assets/.
"""

from kit import (ASSETS, BG, BLUE, CARD, COPPER, GOLD, GREEN, INK, LINE, LINE2, MUTED, RED, STRIP, TEXT,
                 b64, packet, para, pulse, svg, t, tags, wrap)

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
    svg("hero.svg", 860, 340, body, HERO_ALT, gap=4)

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
    svg("hero-mobile.svg", 400, 440, body, HERO_ALT, gap=4)


# ---------------------------------------------------------------- stack

STACK = [
    ("Chips", COPPER, ["RTL in Verilog", "RISC-V SoC", "Secure scan", "Zynq", "Spartan-7", "Vivado"]),
    ("Devices", BLUE, ["Embedded C", "FreeRTOS", "STM32, ESP32", "LPC1768", "MQTT, IoT", "PID control"]),
    ("Apps", INK, ["FastAPI", "React", "Express", "Firebase", "Android", "Streamlit"]),
    ("Data, cloud", GOLD, ["PySpark", "Databricks", "BigQuery", "Redshift", "Lakehouse", "AWS, Azure, GCP"]),
    ("AI, analytics", GREEN, ["Agents", "Harness", "Guardrails", "LLM evals", "Hybrid RAG", "Forecasting"]),
]
LANGUAGES = ["Python", "C, C++", "Java", "SQL", "Verilog", "TypeScript"]
STACK_ALT = "Stack. " + " ".join(f"{n}: {', '.join(i)}." for n, _, i in STACK) + " Languages: Python, C, C++, Java, SQL, Verilog, TypeScript."


def stack():
    body = '<path id="bus" d="M30 62H830" stroke="#223040" stroke-width="2.2"/>'
    for i, (name, colour, items) in enumerate(STACK + [("Languages", MUTED, LANGUAGES)]):
        x = 30 + i * 137
        body += t(x, 42, name, 21, INK, "s") + f'<circle cx="{x+5}" cy="62" r="4.5" fill="{BG}" stroke="{colour}" stroke-width="2.4"/>'
        body += "".join(t(x, 88 + k * 17.5, it, 12, TEXT) for k, it in enumerate(items))
    svg("stack.svg", 860, 196, body + packet("bus", COPPER, 5, 0, 3.6), STACK_ALT)

    body = t(20, 36, "Stack", 25, INK, "s") + t(380, 34, "chip to chart", 11.5, MUTED, anchor="end")
    for i, (name, colour, items) in enumerate(STACK + [("Languages", MUTED, LANGUAGES)]):
        y = 66 + i * 36
        body += f'<circle cx="25" cy="{y-5}" r="4" fill="{BG}" stroke="{colour}" stroke-width="2.4"/>' + t(39, y, name, 17.5, INK, "s")
        lines = wrap(", ".join(items), 36)
        assert len(lines) <= 2, f"{name}: too long for the card"
        body += "".join(t(134, y - 8 + k * 15 if len(lines) == 2 else y - 1, ln, 11.5, TEXT) for k, ln in enumerate(lines))
    body = f'<path id="bus" d="M25 61V{61+len(STACK)*36}" stroke="#223040" stroke-width="2.2"/>' + body + packet("bus", COPPER, 4, 0, 3.4)
    svg("stack-mobile.svg", 400, 272, body, STACK_ALT, side=6)


# ---------------------------------------------------------------- datasheet

SPECS = [("CGPA", "8.6 / 10"), ("Public projects", "15+"), ("Internships", "2"), ("Cloud", "AWS certified"), ("Scan attacks blocked", "4 / 4")]
JOKE = "Degrades if CHAI is not applied to pin 4."
SHEET_ALT = "Datasheet for SPS-2027, a full-range ECE and data science part. " + " ".join(f"{a}: {b}." for a, b in SPECS) + " Note: " + JOKE


SPEC_NOTES = ["B.E. in ECE, 2027", "on GitHub", "embedded, Python", "Cloud Practitioner", "see Secure Scan Chain"]


def package():
    chip = f'<rect x="58" width="50" height="146" rx="5" fill="{CARD}" stroke="#56647a" stroke-width="1.8"/><path d="M76 1a7 7 0 0 0 14 0" fill="{BG}" stroke="#56647a" stroke-width="1.6"/>'
    for i, (a, c) in enumerate(zip(["ADC", "RTL", "IoT", "CHAI"], ["SQL", "ETL", "ML", "OUT"])):
        y = 28 + i * 31
        chip += f'<path d="M47 {y}H58M108 {y}H119" stroke="#7a869a" stroke-width="6"/>' + t(43, y + 4, a, 11, GOLD if i == 3 else TEXT, anchor="end") + t(123, y + 4, c, 11)
    chip += f'<circle class="mv" cx="52" cy="121" r="8" fill="none" stroke="{GOLD}" stroke-width="1.5">{pulse("opacity", "1;0;1", 1.8)}</circle>'
    chip += '<g transform="rotate(-90 83 76)">' + t(83, 81.5, "SPS-2027", 18, INK, "s", "middle") + "</g>"
    return chip


def datasheet():
    body = t(30, 40, "SPS-2027", 27, INK, "s") + t(830, 38, "full-range ECE and data science part, chip to chart", 12, MUTED, anchor="end") + f'<path d="M30 54H830" stroke="{COPPER}" stroke-width="1.8"/>'
    body += f'<g transform="translate(62 72)">{package()}</g>'
    for i, (a, v) in enumerate(SPECS):
        y = 84 + i * 27
        body += t(330, y, a, 13, TEXT) + t(570, y, v, 13.5, COPPER) + t(830, y, SPEC_NOTES[i], 12, MUTED, anchor="end") + f'<path d="M330 {y+9.5}H830" stroke="{LINE}"/>'
    body += t(330, 219, "Note 1: " + JOKE, 11.5, MUTED)
    svg("datasheet.svg", 860, 236, body, SHEET_ALT)

    body = t(20, 36, "SPS-2027", 25, INK, "s") + t(380, 34, "full-range ECE + DS part", 11.5, MUTED, anchor="end") + f'<path d="M20 49H380" stroke="{COPPER}" stroke-width="1.8"/>'
    body += f'<g transform="translate(8 68)">{package()}</g>'
    for i, (a, v) in enumerate(SPECS):
        y = 84 + i * 31
        body += t(178, y, a, 11.5, TEXT) + t(380, y, v, 12.5, COPPER, anchor="end") + (f'<path d="M178 {y+11}H380" stroke="{LINE}"/>' if i < 4 else "")
    body += t(20, 250, "Note 1: " + JOKE, 11, MUTED)
    svg("datasheet-mobile.svg", 400, 272, body, SHEET_ALT, side=6)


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
    body = (f'<rect x="20" y="10" width="112" height="176" rx="15" fill="{CARD}" stroke="#56647a" stroke-width="2"/><rect x="60" y="19" width="32" height="5" rx="2.5" fill="{LINE2}"/><rect x="30" y="32" width="92" height="60" rx="9" fill="#232b37"/>')
    body += t(38, 50, "Your KYC", 11, INK) + t(38, 65, "is expiring", 11, INK) + t(38, 82, "bit.ly/kyc8", 11, BLUE)
    body += f'<rect x="30" y="100" width="92" height="24" rx="7" fill="#2a0f16" stroke="{RED}"/>' + t(76, 116, "scam", 12, RED, anchor="middle")
    for i in range(3):
        y = 40 + i * 28
        body += f'<path id="r{i}" d="M132 {y}H160L186 68" stroke="#223040" stroke-width="2.5" fill="none"/>' + packet(f"r{i}", BLUE, 1.4, i * .45, 3.2)
    return body + (f'<g transform="translate(222 66)"><path d="M0-42 34-28V4C34 26 17 40 0 48-17 40-34 26-34 4V-28Z" fill="#0f1d2a" stroke="{BLUE}" stroke-width="2.5">{pulse("stroke-opacity", "1;.35;1", 2)}</path>'
                   f'<path d="M-13 3-3 13 15-8" fill="none" stroke="{GREEN}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>')


def art_agv():
    body = f'<path id="track" d="M40 126C40 26 140 26 170 80S276 142 320 78 372 34 366 112" fill="none" stroke="#d5dbe3" stroke-width="8" stroke-linecap="round"/>'
    body += f'<rect x="160" y="62" width="26" height="24" rx="3" fill="{RED}" opacity=".85" transform="rotate(58 173 74)"/><rect x="280" y="92" width="26" height="24" rx="3" fill="{GREEN}" opacity=".85" transform="rotate(-42 293 104)"/>'
    body += (f'<g><g transform="translate(-19 -13)"><path d="M6-3h10M22-3h10M6 29h10M22 29h10" stroke="#8b98ac" stroke-width="5"/><rect width="38" height="26" rx="6" fill="{CARD}" stroke="{COPPER}" stroke-width="2.2"/><rect x="9" y="7" width="13" height="12" rx="2" fill="{BLUE}"/><path d="M33 5v16" stroke="{GOLD}" stroke-width="3"/></g>'
             '<animateMotion dur="8s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyPoints="0;1;0" keyTimes="0;.5;1"><mpath href="#track"/></animateMotion></g>')
    body += f'<rect x="351" y="122" width="30" height="20" rx="3" fill="{CARD}" stroke="{GOLD}" stroke-width="2"/><path d="M351 142 361 122M361 142 371 122M371 142 381 122" stroke="{GOLD}" stroke-width="2"/>'
    return body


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


# title, art, the part of the art to show (x, y, width; height follows), one line, tech
BUILDS = {
    "pricepulse": ("PricePulse", art_pricepulse, (104, 18, 292), "A retail warehouse on AWS that reprices against competitors.", "Redshift, Glue, PySpark, S3"),
    "padhai": ("PadhAI", art_padhai, (82, 14, 314), "Answers from your notes with page citations and live focus tracking.", "FastAPI, pgvector, MediaPipe"),
    "scamshield": ("ScamShield", art_scamshield, (-8, 3, 296), "Three AI agents check a message, one clear verdict returns.", "Google ADK, Gemini, Android"),
    "smartclassroom": ("Smart Classroom", art_classroom, (118, 18, 278), "Live fire-risk and air forecasts from simulated sensors.", "MQTT, scikit-learn, Streamlit"),
    "deepsafe": ("DeepSafe", art_deepsafe, (96, 42, 294), "FPGA safety watch for workers in manholes. Team build.", "PYNQ-Z2, Python, Flask"),
    "agv": ("AGV Line Follower", art_agv, (18, 4, 366), "A PID robot that stops for obstacles and reads colour markers.", "Arduino, C++, PID"),
}
CARD_W, ART_H = 278, 120


def builds():
    for key, (title, art, (x, y, w), text, tech) in BUILDS.items():
        view = f'<svg width="{CARD_W}" height="{ART_H}" viewBox="{x} {y} {w} {round(w * ART_H / CARD_W, 1)}">{art()}</svg>'
        words, n = para(14, 168, text, 252, 11.5, TEXT, 1.45)
        assert n <= 2, f"{title}: the line is too long for the card"
        body = f'<rect width="{CARD_W}" height="{ART_H}" fill="#07090d"/>{view}<path d="M0 {ART_H}H{CARD_W}" stroke="{LINE2}" stroke-width="1.5"/>' + t(14, 147, title, 22, INK, "s") + words + t(14, 208, tech, 11, MUTED)
        svg(f"build-{key}.svg", CARD_W, 222, body, f"{title}. {text} {tech}.", bg="#121a25", gap=13, side=6, border="#43536f")


SCAN_TITLE = "Secure Scan Chain"
SCAN_TEXT = ("We stole an AES key from our own RISC-V design through its hidden test port, "
             "then built the lock that stops all four attacks.")
SCAN_ALT = f"{SCAN_TITLE}. {SCAN_TEXT} Two papers accepted, IDCIoT 2027 and ICMSS 2026."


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
    tech = ["Verilog", "RISC-V", "AES-128", "Spartan-7", "Vivado"]
    words, _ = para(30, 78, SCAN_TEXT, 372, 12.5, TEXT)
    tg, _ = tags(30, 154, tech, 400, 11)
    body = f'<rect x="434" width="426" height="192" fill="#07090d"/><path d="M434 0V192" stroke="{LINE2}" stroke-width="1.5"/>' + t(30, 48, SCAN_TITLE, 31, INK, "s") + words
    body += t(30, 141, "2 papers accepted: IDCIoT 2027, ICMSS 2026", 12, GOLD) + tg
    body += '<g transform="translate(447 2)"><path d="M10 76H84M316 76H390" stroke="#223040" stroke-width="2.5"/>' + chain(112, 60, 5, 37, 32) + padlock(92, 78) + padlock(308, 78)
    body += attack(8, 62, 64) + zeros(328, 378, 64) + t(8, 152, "attacker writes", 12, RED) + t(392, 152, "attacker reads", 12, MUTED, anchor="end") + "</g>"
    svg("build-scan.svg", 860, 192, body, SCAN_ALT, bg="#121a25", gap=13, border="#43536f")

    body = '<rect width="400" height="186" fill="#07090d"/><path d="M10 76H84M316 76H390" stroke="#223040" stroke-width="2.5"/>'
    body += chain(112, 60, 5, 37, 32) + padlock(92, 78) + padlock(308, 78) + attack(8, 62, 64) + zeros(328, 378, 64)
    body += t(12, 152, "attacker writes", 12, RED) + t(388, 152, "attacker reads", 12, MUTED, anchor="end") + f'<path d="M0 186H400" stroke="{LINE}"/>'
    words, n = para(16, 254, SCAN_TEXT, 368, 12.5, TEXT)
    y = 254 + n * 18.75 + 8
    tg, h = tags(16, y + 34, ["Verilog", "RISC-V", "AES-128", "Spartan-7", "Vivado"], 368, 11.5)
    body += t(16, 226, SCAN_TITLE, 32, INK, "s") + words + t(16, y, "2 papers accepted", 13.5, GOLD) + t(16, y + 19, "IDCIoT 2027, ICMSS 2026", 12, MUTED) + tg
    svg("build-scan-mobile.svg", 400, round(y + 34 + h + 18), body, SCAN_ALT, bg="#121a25", gap=13, border="#43536f")


# ---------------------------------------------------------------- log

LOG = [("2023 to 2027", "B.E. ECE, minor in Data Science", "Saveetha Engineering College", COPPER), ("Jun 2024", "Python developer intern", "VYTCDC Codenatives", GOLD),
       ("Dec 2024", "Industrial exposure", "Chennai Port Trust", BLUE), ("Jul 2026, now", "Embedded product intern", "Coovum (COO24 Technologies)", GREEN)]
LOG_ALT = "Log. " + " ".join(f"{a}: {b}, {c}." for a, b, c, _ in LOG)


def log():
    body = '<path id="line" d="M0 28H860" stroke="#223040" stroke-width="2.4"/>'
    for i, (when, role, where, c) in enumerate(LOG):
        x = (30, 268, 462, 640)[i]
        body += f'<circle cx="{x+6}" cy="28" r="6" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(x, 57, when, 11, MUTED) + t(x, 80, role, 19, INK, "s") + t(x, 99, where, 11, c)
    svg("log.svg", 860, 118, body + packet("line", COPPER, 6, 0, 3.6), LOG_ALT)

    body = '<path id="line" d="M24 0V254" stroke="#223040" stroke-width="2.4"/>'
    for i, (when, role, where, c) in enumerate(reversed(LOG)):
        y = 34 + i * 60
        body += f'<circle cx="24" cy="{y-6}" r="5.5" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(46, y, role, 21, INK, "s") + t(380, y - 1, when, 11.5, MUTED, anchor="end") + t(46, y + 19, where, 12, c)
    svg("log-mobile.svg", 400, 250, body + packet("line", COPPER, 5, 0, 3.6), LOG_ALT)


# ---------------------------------------------------------------- about picture


def desk(day=False):
    """Desk seen from behind: the whole chain in one room, plus a cat. Night for dark mode, morning for light mode."""
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#dfe6f0" opacity="{o}"/>' for x, y, o in ((38, 48, .8), (58, 40, .5), (74, 62, .7), (44, 74, .4), (100, 84, .6)))
    towers = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{134-y}" fill="#16223a"/>' for x, y, w in ((26, 104, 16), (44, 92, 13), (59, 108, 18), (79, 96, 12), (93, 106, 23)))
    lit = "".join(f'<rect x="{x}" y="{y}" width="3" height="4" fill="{GOLD}">{pulse("opacity", "1;.25;1", d)}</rect>' for x, y, d in ((31, 110, 5), (48, 100, 7), (84, 104, 6), (101, 112, 8)))
    sky = f'<rect x="24" y="26" width="94" height="108" fill="#0a1430"/>{stars}<circle cx="94" cy="52" r="11" fill="#e9e2cf"/><circle cx="89" cy="48" r="10" fill="#0a1430"/>'
    if day:
        towers = towers.replace('fill="#16223a"', 'fill="#8fa3c2"')
        lit = ""
        sky = ('<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#8ec9f0"/><stop offset=".72" stop-color="#ffe3b0"/><stop offset="1" stop-color="#ffc58a"/></linearGradient></defs>'
               f'<rect x="24" y="26" width="94" height="108" fill="url(#dawn)"/><circle cx="92" cy="62" r="20" fill="#ffd36b" opacity=".35">{pulse("r", "18;23;18", 4)}</circle><circle cx="92" cy="62" r="12" fill="#ffcb52"/>'
               '<path d="M30 44h22M36 40h12M62 96h18M67 92h9" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9"/>')
    window = (f'{sky}{towers}{lit}'
              f'<path d="M24 26H118V134H24ZM71 26V134" fill="none" stroke="#4a5b7a" stroke-width="4"/><path d="M16 136H126" stroke="#4a5b7a" stroke-width="7" stroke-linecap="round"/>')
    cat = (f'<g fill="#05070b"><path d="M34 133C30 112 38 102 48 102S64 112 61 133Z"/><circle cx="48" cy="98" r="10.5"/><path d="M38.5 94 38 82 47 89ZM57.500 94 58 82 49 89Z"/>'
           f'<path d="M60 130C74 132 76 122 71 116" fill="none" stroke="#05070b" stroke-width="4.5" stroke-linecap="round">{pulse("d", "M60 130C74 132 76 122 71 116;M60 130C76 130 80 120 80 113;M60 130C74 132 76 122 71 116", 3)}</path></g>'
           f'<g fill="{GREEN}"><ellipse cx="44" cy="97" rx="1.9" ry="2.6">{pulse("ry", "2.6;2.6;.3;2.6;2.6", 4.5)}</ellipse><ellipse cx="52" cy="97" rx="1.9" ry="2.6">{pulse("ry", "2.6;2.6;.3;2.6;2.6", 4.5)}</ellipse></g>')
    shelf = (f'<path d="M232 88H342" stroke="#7a5a42" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M240 84C236 58 250 48 264 48S290 58 288 74L286 84Z" fill="{COPPER}"/><path d="M262 60H289L288 73H266Q261 67 262 60Z" fill="#121a25"/><path d="M266 63H286" stroke="{BLUE}" stroke-width="2" opacity=".7"/>'
             f'<g transform="translate(296 84)"><path d="M0-6 4-12H14L18-8 30-7 44-3V-1H0Z" fill="{RED}"/><path d="M0-15H6M1-15V-6" stroke="{RED}" stroke-width="2.4"/><path d="M15-13C18-17 23-15 24-9" fill="none" stroke="#c3cad4" stroke-width="1.6"/><circle cx="8" cy="-3.500" r="4.500" fill="#0b0e13" stroke="#8b98ac" stroke-width="1.6"/><circle cx="35" cy="-3.500" r="4.500" fill="#0b0e13" stroke="#8b98ac" stroke-width="1.6"/></g>')
    code = "".join(f'<path d="M{136+o} {118+i*9}H{136+o+w}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>' for i, (o, w, c) in enumerate(((0, 26, BLUE), (6, 34, "#4b5a72"), (6, 22, GOLD), (12, 26, "#4b5a72"), (6, 30, GREEN), (0, 18, BLUE), (0, 30, "#4b5a72"))))
    cols = "".join(f'<rect x="{206+i*13}" y="{176-h}" width="9" height="{h}" rx="1.5" fill="{c}">{pulse("height", f"{h};{g};{h}", d)}{pulse("y", f"{176-h};{176-g};{176-h}", d)}</rect>' for i, (h, g, c, d) in enumerate(((24, 40, GREEN, 3), (44, 28, BLUE, 3.5), (30, 50, COPPER, 2.7), (52, 36, GOLD, 4))))
    screen = (f'<path d="M184 196H206V258H184Z" fill="#2a3648"/><rect x="122" y="102" width="146" height="98" rx="7" fill="#05070b" stroke="#56647a" stroke-width="3"/>{code}<path d="M194 112V190" stroke="{LINE}" stroke-width="1.5"/>{cols}<path d="M202 177H260" stroke="#56647a" stroke-width="1.5"/>'
              f'<path d="M204 124 218 118 232 121 246 112 258 114" fill="none" stroke="{INK}" stroke-width="1.8" opacity=".8"/>')
    wave = "M0 0" + "".join(f"c4-14 8-14 12 0s8 14 12 0" for _ in range(6))
    scope_box = (f'<rect x="24" y="196" width="84" height="64" rx="6" fill="#263347" stroke="#56647a" stroke-width="2"/><rect x="31" y="203" width="52" height="42" rx="3" fill="#06120d"/><clipPath id="tube"><rect x="31" y="203" width="52" height="42" rx="3"/></clipPath>'
                 f'<g clip-path="url(#tube)"><g><path transform="translate(31 224)" d="{wave}" fill="none" stroke="{GREEN}" stroke-width="2"/><animateTransform attributeName="transform" type="translate" from="0 0" to="-24 0" dur="1.2s" repeatCount="indefinite"/></g></g>'
                 f'<circle cx="95" cy="211" r="5" fill="#8b98ac"/><circle cx="95" cy="227" r="5" fill="#8b98ac"/><circle cx="95" cy="241" r="3" fill="{RED}"/><path d="M34 252H80" stroke="#56647a" stroke-width="3"/>')
    leds = "".join(f'<circle cx="{284+i*8}" cy="249" r="2.2" fill="{c}">{pulse("opacity", "1;.1;1", 1.2, i*.3)}</circle>' for i, c in enumerate((GREEN, COPPER, GREEN, BLUE)))
    board = (f'<rect x="276" y="208" width="60" height="48" rx="4" fill="#14432f" stroke="#2f7a57" stroke-width="1.6"/><path d="M276 222H292M276 230H292M316 222H336M316 230H336M300 208V214M308 208V214" stroke="#4fae82" stroke-width="1.4"/><rect x="292" y="214" width="24" height="24" rx="2" fill="#0b0e13" stroke="#8b98ac"/>{leds}'
             f'<path d="M336 232C350 232 350 214 345 200" fill="none" stroke="#56647a" stroke-width="2.4"/>')
    chai = (f'<path d="M248 238H268L265 260H251Z" fill="#b9733f"/><path d="M247 236H269" stroke="#dfe6f0" stroke-width="2.4"/>'
            + "".join(f'<path d="M{x} 231c-4-6 4-8 0-15" fill="none" stroke="#dfe6f0" stroke-width="1.8" stroke-linecap="round" opacity="0">{pulse("opacity", "0;.7;0", 2.6, b)}</path>' for x, b in ((254, 0), (262, 1.2))))
    you = ('<rect x="146" y="300" width="98" height="70" rx="16" fill="#131b28" stroke="#33415a" stroke-width="2"/>'
           '<path d="M120 360C118 308 134 282 168 274L222 274C256 282 272 308 270 360Z" fill="#4c6a91"/><path d="M168 274C176 288 214 288 222 274L214 264H176Z" fill="#3b5475"/><path d="M195 286V360M142 300C148 316 150 336 150 360M248 300C242 316 240 336 240 360" stroke="#3b5475" stroke-width="2.4" fill="none"/>'
           '<rect x="183" y="250" width="24" height="24" rx="8" fill="#a9785a"/><path d="M166 236C160 206 176 192 196 192S230 206 224 236C222 252 210 259 195 259S168 252 166 236Z" fill="#14100f"/><path d="M172 206C176 190 192 184 206 188 220 188 228 200 225 214 214 202 190 200 172 206Z" fill="#1f1917"/>'
           f'<path d="M164 232C158 178 232 178 226 232" fill="none" stroke="{COPPER}" stroke-width="5" stroke-linecap="round"/><rect x="157" y="222" width="13" height="26" rx="6" fill="{COPPER}"/><rect x="220" y="222" width="13" height="26" rx="6" fill="{COPPER}"/>')
    glow = f'<defs><radialGradient id="glow"><stop stop-color="{"#ffd9a0" if day else BLUE}" stop-opacity=".28"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient></defs><circle cx="195" cy="156" r="150" fill="url(#glow)"/>'
    table = f'<rect y="258" width="360" height="13" fill="#7a5a42"/><rect y="271" width="360" height="89" fill="{"#cdd6e2" if day else "#0a0f17"}"/><path d="M0 271H360" stroke="#4d3829" stroke-width="3"/>'
    svg("about-light.svg" if day else "about.svg", 360, 360, glow + window + cat + shelf + screen + scope_box + board + chai + table + you,
        f"Nandavelan at a desk {'on a sunny morning' if day else 'at night'}, seen from behind, with an oscilloscope, an FPGA board, dashboards, chai, a bike helmet and a race car on the shelf, and a black cat in the window.",
        bg="#eef2f7" if day else "#0f1828", gap=6, side=8, night=True, border="#c3ccd8" if day else "#33415a")


# ---------------------------------------------------------------- bench

# name, a few words, colour, icon drawn with strokes on a 24 px grid
BENCH = {
    "lifelink": ("LifeLink+", "volunteers meet NGOs", RED, "M12 20S3 14.5 3 8.5A4.6 4.6 0 0 1 12 7a4.6 4.6 0 0 1 9 1.5C21 14.5 12 20 12 20Z"),
    "medical": ("Medical Records", "patients, staff roles", BLUE, "M6 4H18V21H6ZM9 4V2.5H15V4M12 9V16M8.5 12.5H15.5"),
    "music": ("Music Player", "library and playlists", GOLD, "M9 18V5L20 3V16M9 18A3 3 0 1 1 3 18 3 3 0 0 1 9 18ZM20 16A3 3 0 1 1 14 16 3 3 0 0 1 20 16Z"),
    "port": ("Port Detective", "who took port 8080?", GREEN, "M10 4A6 6 0 1 1 10 16 6 6 0 0 1 10 4ZM14.5 14.5 21 21M8 8.5V11.5M12 8.5V11.5"),
    "arm": ("Embedded ARM", "LPC1768 in C", COPPER, "M7 7H17V17H7ZM10 3V7M14 3V7M10 17V21M14 17V21M3 10H7M3 14H7M17 10H21M17 14H21"),
    "rtos": ("STM32 FreeRTOS", "queues, semaphores", BLUE, "M3 6H13M3 12H9M15 12H21M9 18H21M13 6V18"),
    "air": ("Air Quality", "gas sensors on STM32", GREEN, "M3 9H14A3 3 0 1 0 11 6M3 13H19A3 3 0 1 1 16 16M3 17H10A2.5 2.5 0 1 1 7.5 19.5"),
    "attendance": ("Attendance", "my first build, 2022", GOLD, "M5 3H19V21H5ZM8 8.5 9.5 10 12 7M14 8.5H16.5M8 14.5 9.5 16 12 13M14 14.5H16.5"),
}


def bench():
    for key, (name, note, colour, icon) in BENCH.items():
        body = (f'<rect width="46" height="56" fill="#07090d"/><path d="M46 0V56" stroke="{LINE2}" stroke-width="1.5"/>'
                f'<path transform="translate(12 17) scale(.92)" d="{icon}" fill="none" stroke="{colour}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
                + t(57, 25, name, 17.5, INK, "s") + t(57, 43, note, 10.5, MUTED))
        svg(f"bench-{key}.svg", 200, 56, body, f"{name}: {note}", bg="#121a25", radius=9, gap=9, side=5)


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


def road(day=False):
    """Bike on the road: a night ride for dark mode, sunny mountains for light mode."""
    dashes = "".join(f'<rect x="{i*72}" y="166" width="38" height="4" fill="{"#f5f7fa" if day else "#56647a"}"/>' for i in range(14))
    if day:
        sky = ('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#6fb8ec"/><stop offset="1" stop-color="#d6ecfa"/></linearGradient></defs>'
               '<rect y="38" width="860" height="100" fill="url(#sky)"/>'
               f'<circle cx="420" cy="62" r="30" fill="#ffd96b" opacity=".35">{pulse("r", "28;34;28", 4)}</circle><circle cx="420" cy="62" r="17" fill="#ffcb47"/>'
               '<g fill="#fff" opacity=".9"><path d="M120 70h46a10 10 0 0 0-18-9 13 13 0 0 0-24 3 8 8 0 0 0-4 6Z"/><path d="M700 62h40a9 9 0 0 0-16-8 11 11 0 0 0-21 3 7 7 0 0 0-3 5Z"/></g>')
        land = ('<path d="M0 124 70 84 120 104 210 58 290 100 360 78 450 112 540 66 640 108 720 74 800 100 860 82V140H0Z" fill="#8aa0bf"/>'
                '<path d="M186 72 210 58 232 74 222 70 210 78 198 70ZM516 80 540 66 562 82 551 78 540 86 528 78ZM698 86 720 74 740 88 730 84 720 90 709 84Z" fill="#fff"/>'
                '<path d="M0 132 110 112 230 126 360 106 500 128 640 110 760 126 860 114V140H0Z" fill="#6aa86a"/>')
        ground = '<rect y="134" width="860" height="66" fill="#5c6573"/><path d="M0 134H860" stroke="#3f7d46" stroke-width="3"/>'
        text = t(824, 112, "See you on the road.", 32, "#1f2328", "s", "end", extra='stroke="#ffffff" stroke-width="5" paint-order="stroke"')
        beam = ""
    else:
        stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c3cad4" opacity="{o}"/>' for x, y, r, o in
                        ((60, 30, 1.2, .6), (140, 64, 1, .4), (230, 24, 1.4, .7), (330, 52, 1, .5), (430, 20, 1.2, .5), (520, 58, 1, .4), (610, 26, 1.3, .6), (800, 70, 1, .5)))
        sky = stars + f'<circle cx="560" cy="72" r="15" fill="#e9e2cf"/><circle cx="554" cy="67" r="13.5" fill="{BG}"/>'
        land = '<path d="M0 118 90 84 170 106 270 70 370 104 480 78 590 108 700 82 790 104 860 90V140H0Z" fill="#0d131c"/>'
        ground = f'<rect y="134" width="860" height="66" fill="#0e131b"/><path d="M0 134H860" stroke="{LINE2}" stroke-width="2"/>'
        text = t(824, 112, "See you on the road.", 32, INK, "s", "end")
        beam = ('<defs><linearGradient id="beam"><stop stop-color="#fff6d8" stop-opacity=".5"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></linearGradient></defs>'
                '<path d="M206 98 470 78V158L206 106Z" fill="url(#beam)"/>')
    body = (f'{sky}{land}{ground}<g>{dashes}<animateTransform attributeName="transform" type="translate" from="0 0" to="-72 0" dur=".7s" repeatCount="indefinite"/></g>'
            f'<g>{beam}<g transform="translate(102 156)">{bike()}</g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1.5;0 0;0 1;0 0" dur=".6s" repeatCount="indefinite"/></g>{text}')
    svg("road-light.svg" if day else "road.svg", 860, 156, f'<g transform="translate(0 -38)">{body}</g>',
        f"A motorbike rides {'through sunny mountains' if day else 'a night road with its headlight on'}. See you on the road.",
        bg="#d6ecfa" if day else BG, night=True, border="#c3ccd8" if day else "#33415a")


# Brand icons from Simple Icons (CC0), on a 24 px grid.
ICONS = {
    "linkedin": ("LinkedIn", "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"),
    "leetcode": ("LeetCode", "M13.483 0a1.374 1.374 0 0 0-.961.438L7.116 6.226l-3.854 4.126a5.266 5.266 0 0 0-1.209 2.104 5.35 5.35 0 0 0-.125.513 5.527 5.527 0 0 0 .062 2.362 5.83 5.83 0 0 0 .349 1.017 5.938 5.938 0 0 0 1.271 1.818l4.277 4.193.039.038c2.248 2.165 5.852 2.133 8.063-.074l2.396-2.392c.54-.54.54-1.414.003-1.955a1.378 1.378 0 0 0-1.951-.003l-2.396 2.392a3.021 3.021 0 0 1-4.205.038l-.02-.019-4.276-4.193c-.652-.64-.972-1.469-.948-2.263a2.68 2.68 0 0 1 .066-.523 2.545 2.545 0 0 1 .619-1.164L9.13 8.114c1.058-1.134 3.204-1.27 4.43-.278l3.501 2.831c.593.48 1.461.387 1.94-.207a1.384 1.384 0 0 0-.207-1.943l-3.5-2.831c-.8-.647-1.766-1.045-2.774-1.202l2.015-2.158A1.384 1.384 0 0 0 13.483 0zm-2.866 12.815a1.38 1.38 0 0 0-1.38 1.382 1.38 1.38 0 0 0 1.38 1.382H20.79a1.38 1.38 0 0 0 1.38-1.382 1.38 1.38 0 0 0-1.38-1.382z"),
    "instagram": ("Instagram", "M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 6.162 6.162 3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 1.44-1.44 1.44-.795 0-1.44-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 1.44.645 1.44 1.439z"),
    "email": ("Email", "M2 4h20a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2Zm.6 2.4v11.2h18.8V6.4L12 13.7Zm2.6 0L12 10.9l6.8-4.5Z"),
}


def buttons():
    for key, (text, path) in ICONS.items():
        w = round(len(text) * 8.4 + 62)
        icon = f'<path transform="translate(18 11) scale(.75)" d="{path}" fill="{COPPER}" fill-rule="evenodd"/>'
        svg(f"btn-{key}.svg", w, 40, icon + t(44, 25, text, 14, INK), text, bg=CARD, radius=20, side=0, border="#56647a")


if __name__ == "__main__":
    hero(); stack(); datasheet(); builds(); scan(); desk(); desk(day=True); bench(); log(); road(); road(day=True)
    buttons()
    print("drew", len(list(ASSETS.glob("*.svg"))), "cards")
