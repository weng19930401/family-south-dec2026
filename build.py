#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""北海、西双版纳两份亲子自驾手册。结构对齐河西九日手册。"""
import html
import os
import re

OUT = os.path.dirname(os.path.abspath(__file__))

def e(s):
    return html.escape(str(s), quote=True)

ROAD = re.compile(r"^(G|S)\d")

def css(t):
    bar = "".join(f".bar i:nth-child({i+1}){{background:{c}}}" for i, c in enumerate(t["bar"]))
    return f"""
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; }}
body {{
  font-family: "Songti SC", "Noto Serif SC", "Source Han Serif SC", serif;
  color: {t["ink"]}; background: {t["paper"]};
  font-size: 10.2pt; line-height: 1.48;
}}
h1, h2, h3, .sans, time, .stat b, .metrics b, .kicker, footer.ft, th, .chips span {{
  font-family: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", sans-serif;
}}
.sheet {{
  width: 210mm; height: 297mm; overflow: hidden;
  padding: 13mm 15mm 11mm;
  display: flex; flex-direction: column;
  break-after: page; page-break-after: always;
  background: {t["paper"]}; color: {t["ink"]};
  position: relative;
}}
.sheet:last-child {{ break-after: auto; }}
.kicker {{ letter-spacing: .18em; font-size: 8pt; color: {t["muted"]}; margin: 0 0 6px; }}
h2 {{ font-size: 18pt; line-height: 1.25; margin: 0 0 2px; font-weight: 650; letter-spacing: .01em; }}
.sub {{ margin: 0 0 8px; color: {t["muted"]}; font-size: 10pt; }}
h3 {{ font-size: 11pt; margin: 9px 0 3px; font-weight: 650; }}
p {{ margin: 0 0 5px; }}
.cover {{
  background: {t["ink"]}; color: {t["paper"]};
  padding: 16mm 16mm 12mm;
}}
.cover .kicker {{ color: rgba(244,240,230,.72); }}
.cover h1 {{ font-size: 32pt; line-height: 1.12; margin: 10px 0 8px; font-weight: 640; color: {t["paper"]}; }}
.cover .lede {{ font-size: 13pt; line-height: 1.45; margin: 0 0 14px; color: rgba(244,240,230,.92); }}
.when {{ color: {t["gold"]}; font-family: "PingFang SC", sans-serif; font-weight: 650; font-size: 12.5pt; letter-spacing: .04em; margin: 0 0 10px; }}
.bar {{ display: flex; height: 7px; gap: 3px; margin: 0 0 14px; }}
.bar i {{ flex: 1; display: block; }}
{bar}
.stats {{ display: grid; grid-template-columns: repeat(4, 1fr); margin: 4px 0 14px; border-top: 1px solid rgba(244,240,230,.28); border-bottom: 1px solid rgba(244,240,230,.28); }}
.stat {{ padding: 10px 8px 10px 0; }}
.stat + .stat {{ border-left: 1px solid rgba(244,240,230,.22); padding-left: 12px; }}
.stat b {{ display: block; font-size: 16pt; font-weight: 650; line-height: 1.15; }}
.stat span {{ display: block; margin-top: 3px; font-size: 8pt; color: rgba(244,240,230,.78); font-family: "PingFang SC", sans-serif; }}
.band {{ background: {t["band"]}; color: #fffaf6; padding: 9px 12px; font-size: 10pt; line-height: 1.5; margin: 0 0 12px; }}
.band b {{ display: block; font-family: "PingFang SC", sans-serif; letter-spacing: .12em; font-size: 8pt; margin-bottom: 3px; }}
.cover .meta {{ margin: 0; font-size: 9.5pt; color: rgba(244,240,230,.84); line-height: 1.55; }}
.spacer {{ flex: 1; }}
.tocline {{ margin: 0; font-family: "PingFang SC", sans-serif; font-size: 8pt; letter-spacing: .04em; color: rgba(244,240,230,.78); line-height: 1.7; }}
table {{ width: 100%; border-collapse: collapse; font-size: 9pt; margin: 6px 0 8px; }}
th, td {{ text-align: left; vertical-align: top; padding: 5px 6px; }}
thead th {{ background: {t["ink"]}; color: {t["paper"]}; font-weight: 600; }}
td {{ border-bottom: 1px solid {t["rule"]}; }}
tbody tr:nth-child(odd) td {{ background: rgba(255,253,248,.55); }}
.timeline {{ list-style: none; padding: 2px 2px 2px 0; margin: 0; }}
.timeline li {{ display: grid; grid-template-columns: 58px 1fr; gap: 8px; padding: 4px 0; border-top: 1px solid {t["rule"]}; }}
.timeline li:first-child {{ border-top: 0; }}
.timeline time {{ font-weight: 650; color: {t["accent"]}; font-variant-numeric: tabular-nums; }}
.card {{ background: {t["card"]}; border: 1px solid {t["rule"]}; padding: 4px 10px 6px; margin: 0 0 8px; }}
.cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px 16px; }}
.box {{ background: {t["card"]}; border: 1px solid {t["rule"]}; padding: 8px 10px; }}
.warn {{ background: {t["card"]}; border-left: 3.5px solid {t["band"]}; padding: 7px 10px; margin-top: 6px; font-size: 9.6pt; }}
.warn b {{ color: {t["band"]}; font-family: "PingFang SC", sans-serif; }}
.metrics {{ display: flex; gap: 0; margin: 2px 0 8px; font-family: "PingFang SC", sans-serif; }}
.metrics div {{ padding: 0 14px 0 0; margin-right: 14px; border-right: 1px solid {t["rule"]}; }}
.metrics div:last-child {{ border-right: 0; }}
.metrics b {{ font-size: 15pt; display: block; line-height: 1.1; font-weight: 650; }}
.metrics span {{ font-size: 8pt; color: {t["muted"]}; }}
.route {{ width: 100%; height: 24mm; margin: 1px 0 3px; background: {t["card"]}; border: 1px solid {t["rule"]}; }}
.dayhead {{ display: grid; grid-template-columns: auto 1fr auto; gap: 10px; align-items: end; border-bottom: 2px solid {t["ink"]}; padding-bottom: 6px; margin-bottom: 2px; }}
.badge {{ background: {t["accent"]}; color: #fffdf8; padding: 6px 8px 5px; min-width: 58px; }}
.badge b {{ display: block; font-size: 15pt; line-height: 1; font-weight: 650; }}
.badge small {{ display: block; margin-top: 3px; font-size: 7.5pt; letter-spacing: .02em; }}
.daytitle h2 {{ font-size: 16pt; }}
.dayhead .metrics {{ margin: 0; }}
.dayhead .metrics b {{ font-size: 13pt; }}
.split {{ flex: 1; display: grid; grid-template-columns: 1.12fr .88fr; gap: 10px 14px; min-height: 0; margin-top: 4px; }}
.side {{ display: flex; flex-direction: column; gap: 7px; }}
.note {{ flex: 0 0 auto; background: {t["card"]}; border: 1px solid {t["rule"]}; padding: 7px 9px 5px; }}
.note:last-child:not(:first-child) {{ margin-top: auto; }}
.note h3 {{ margin: 0 0 3px; font-size: 10.5pt; }}
.note p {{ font-size: 9.4pt; }}
.day .timeline {{ border-left: 2px solid {t["accent"]}; margin: 0; padding-left: 8px; height: 100%; display: flex; flex-direction: column; justify-content: space-between; }}
.day .card {{ flex: 1; display: flex; flex-direction: column; padding: 6px 8px 6px 4px; margin: 0; }}
.sched {{ margin-top: 8px; }}
.srow {{ display: grid; grid-template-columns: 8px 28px 78px 1fr auto; gap: 8px; align-items: center; padding: 4.5px 0; border-top: 1px solid rgba(244,240,230,.16); font-family: "PingFang SC", sans-serif; font-size: 9pt; }}
.srow i {{ width: 8px; height: 8px; display: block; }}
.srow b {{ color: {t["gold"]}; font-weight: 650; }}
.srow em {{ font-style: normal; }}
.srow small {{ color: rgba(244,240,230,.72); }}
.sheet > h2 {{ padding-bottom: 4px; border-bottom: 1px solid {t["rule"]}; margin-bottom: 8px; }}
.daysheet {{ margin-top: 8px; }}
.daysheet .srow {{ border-top: 1px solid {t["rule"]}; color: {t["ink"]}; font-size: 8.6pt; padding: 3.5px 0; }}
.daysheet .srow b {{ color: {t["accent"]}; }}
.daysheet .srow small {{ color: {t["muted"]}; }}
footer.ft {{
  margin-top: auto; display: flex; justify-content: space-between;
  font-size: 8pt; color: {t["muted"]}; border-top: 1px solid {t["rule"]}; padding-top: 4px;
}}
.cover footer.ft {{ display: none; }}
svg.map {{ width: 100%; height: auto; background: {t["card"]}; border: 1px solid {t["rule"]}; }}
.legend {{ font-family: "PingFang SC", sans-serif; font-size: 8pt; color: {t["muted"]}; margin: 4px 0 8px; }}
.legend i {{ display: inline-block; width: 18px; height: 3px; background: {t["accent"]}; margin: 0 4px 2px 8px; vertical-align: middle; }}
.legend i.ice {{ background: transparent; border-top: 2px dashed {t["band"]}; height: 0; }}
ul.clean {{ margin: 4px 0 8px; padding-left: 1.1em; }}
ul.clean li {{ margin: 0 0 3px; }}
.check {{ font-size: 9.2pt; }}
a {{ color: inherit; }}
@media screen {{
  html {{ background: #cfc6b8; }}
  body {{ background: transparent; }}
  .sheet {{ margin: 16px auto; box-shadow: 0 12px 32px rgba(40, 32, 24, .18); }}
}}
@media screen and (max-width: 840px) {{
  html {{ background: {t["paper"]}; }}
  .sheet {{
    width: auto; height: auto; min-height: 0; overflow: visible;
    margin: 0; box-shadow: none; padding: 18px 16px 22px;
  }}
  .cover {{ padding: 22px 16px 18px; }}
  .cover h1 {{ font-size: 26pt; }}
  .split {{ grid-template-columns: 1fr; }}
  .day .timeline {{ height: auto; justify-content: flex-start; gap: 2px; }}
  .stats {{ grid-template-columns: 1fr 1fr; }}
}}
@media print {{
  html, body {{ background: #fff; }}
  .sheet {{ margin: 0; box-shadow: none; }}
}}
"""

def sheet(book, kicker, title, body, num):
    return f'''<section class="sheet">
<p class="kicker">{e(kicker)}</p>
<h2>{title}</h2>
<div class="body">{body}</div>
<footer class="ft"><span>{e(book)}</span><span>{e(kicker)}</span><span>{num:02d}</span></footer>
</section>'''

def timeline(rows):
    lis = []
    for t, txt in rows:
        lis.append(f"<li><time>{e(t)}</time><span>{txt}</span></li>")
    return '<ol class="timeline">' + "".join(lis) + "</ol>"

def table(headers, rows):
    th = "".join(f"<th>{e(h)}</th>" for h in headers)
    body = []
    for r in rows:
        body.append("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
    return "<table><thead><tr>" + th + "</tr></thead><tbody>" + "".join(body) + "</tbody></table>"

def chips(names):
    return '<div class="chips">' + "".join(f"<span>{e(n)}</span>" for n in names) + "</div>"

def metrics(items):
    # items: (value, label)
    return '<div class="metrics">' + "".join(
        f"<div><b>{e(v)}</b><span>{e(lb)}</span></div>" for v, lb in items
    ) + "</div>"

def is_edge(item):
    return bool(ROAD.match(item) or item in ("渝湘复线",) or item.endswith("km") or item.endswith("公里"))

def route_svg(strip, accent, ink, muted):
    nodes = []
    edges = []
    for item in strip:
        if is_edge(item):
            edges.append(item)
            continue
        nodes.append((item, " · ".join(edges)))
        edges = []
    if edges and nodes:
        name, prev = nodes[-1]
        nodes[-1] = (name, " · ".join(x for x in (prev, " · ".join(edges)) if x))
    if len(nodes) < 2:
        nodes = [(item, "") for item in strip if not is_edge(item)] or [("本日", "")]
    n = len(nodes)
    left, right, y = 28, 672, 28
    span = (right - left) / (n - 1) if n > 1 else 1
    parts = [f'<line x1="{left}" y1="{y}" x2="{right if n > 1 else left + 1}" y2="{y}" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>']
    for i, (name, road) in enumerate(nodes):
        x = left + i * span
        if i and road:
            mx = left + (i - 0.5) * span
            parts.append(f'<text x="{mx:.1f}" y="{y + 16}" text-anchor="middle" font-size="10" font-family="PingFang SC, sans-serif" fill="{muted}">{e(road)}</text>')
        parts.append(f'<circle cx="{x:.1f}" cy="{y}" r="5.5" fill="{accent}" stroke="#fffdf8" stroke-width="2"/>')
        anchor = "start" if i == 0 else "end" if i == n - 1 else "middle"
        dx = 0 if anchor == "middle" else (2 if anchor == "start" else -2)
        parts.append(f'<text x="{x + dx:.1f}" y="{y - 12}" text-anchor="{anchor}" font-size="11" font-family="PingFang SC, sans-serif" fill="{ink}">{e(name)}</text>')
    return f'<svg class="route" viewBox="0 0 700 52" role="img">{"".join(parts)}</svg>'

def day_page(book, d, num):
    t = book["theme"]
    notes = []
    for title, paras in d["blocks"]:
        ps = "".join(f"<p>{p}</p>" for p in paras)
        notes.append(f'<div class="note"><h3>{e(title)}</h3>{ps}</div>')
    main, _, sub = d["title"].partition(" · ")
    code, _, when = d["kicker"].partition(" · ")
    warn = f'<div class="warn"><b>今天的停法</b> {d["warn"]}</div>' if d.get("warn") else ""
    return f'''<section class="sheet day">
<header class="dayhead">
<div class="badge"><b>{e(code)}</b><small>{e(when)}</small></div>
<div class="daytitle"><h2>{e(main)}</h2>{f'<p class="sub">{e(sub)}</p>' if sub else ''}</div>
{metrics(d["metrics"])}
</header>
{route_svg(d["strip"], t["accent"], t["ink"], t["muted"])}
<div class="split">
<div class="card">{timeline(d["time"])}{warn}</div>
<div class="side">{"".join(notes)}</div>
</div>
<footer class="ft"><span>{e(book["short"])}</span><span>{e(d["kicker"])}</span><span>{num:02d}</span></footer>
</section>'''

def map_svg(nodes, segs, ice_pairs, accent, band, ink):
    lons = [n[2] for n in nodes]
    lats = [n[3] for n in nodes]
    minx, maxx = min(lons) - 0.55, max(lons) + 0.7
    miny, maxy = min(lats) - 0.45, max(lats) + 0.55
    W, H = 680, 390
    def xy(lon, lat):
        x = 36 + (lon - minx) / (maxx - minx) * (W - 72)
        y = 28 + (maxy - lat) / (maxy - miny) * (H - 56)
        return x, y
    pos = {n[0]: xy(n[2], n[3]) for n in nodes}
    parts = []
    for i in range(1, 5):
        yy = 28 + i * (H - 56) / 5
        parts.append(f'<line x1="24" y1="{yy:.1f}" x2="{W - 16}" y2="{yy:.1f}" stroke="#e7e0d2" stroke-width="1"/>')
    for a, b in segs:
        x1, y1 = pos[a]
        x2, y2 = pos[b]
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fffdf8" stroke-width="7" stroke-linecap="round"/>')
    for a, b in segs:
        x1, y1 = pos[a]
        x2, y2 = pos[b]
        ice = (a, b) in ice_pairs or (b, a) in ice_pairs
        color = band if ice else accent
        dash = ' stroke-dasharray="7 5"' if ice else ""
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="2.6" stroke-linecap="round"{dash}/>')
    for _i, name, lon, lat, dx, dy in nodes:
        x, y = pos[_i]
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{accent}" stroke="#fffdf8" stroke-width="2"/>')
        tx, ty = x + dx * 0.72, y + dy
        tw = max(36, len(name) * 13 + 8)
        parts.append(f'<rect x="{tx - 2:.1f}" y="{ty - 13:.1f}" width="{tw}" height="16" fill="#fffdf8" opacity="0.92"/>')
        parts.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="12" font-family="PingFang SC, sans-serif" fill="{ink}">{e(name)}</text>')
    parts.append(f'<text x="{W - 28}" y="22" text-anchor="middle" font-size="11" font-family="PingFang SC, sans-serif" fill="{ink}">北</text>')
    return f'<svg class="map" viewBox="0 0 {W} {H}" role="img">{"".join(parts)}</svg>'

def day_rows(days, bar, klass):
    rows = []
    for i, d in enumerate(days):
        code, _, when = d["kicker"].partition(" · ")
        place = d["title"].split(" · ")[0]
        value, unit = d["metrics"][0]
        alt = d["metrics"][2][0]
        if value == "0":
            km = "当地"
        elif "公里" in unit and str(alt).startswith("或"):
            km = f"{value} {alt} 公里"
        elif "公里" in unit:
            km = f"{value} 公里"
        else:
            km = f"{value} {unit}"
        color = bar[i % len(bar)]
        rows.append(
            f'<div class="srow"><i style="background:{color}"></i><b>{e(code)}</b><span>{e(when)}</span><em>{e(place)}</em><small>{e(km)}</small></div>'
        )
    return f'<div class="{klass}">{"".join(rows)}</div>'

def cover(book):
    t = book["theme"]
    stats = "".join(
        f'<div class="stat"><b>{e(v)}</b><span>{e(lb)}</span></div>' for v, lb in book["stats"]
    )
    bar = "".join("<i></i>" for _ in t["bar"])
    toc = "　".join(e(x) for x in book["toc"])
    rows_html = day_rows(book["days"], t["bar"], "sched")
    return f'''<section class="sheet cover">
<p class="kicker">FAMILY TRIP HANDBOOK · 2026 WINTER · 2026.12.10 核对</p>
<h1>{e(book["title"])}</h1>
<p class="lede">{book["lede"]}</p>
<p class="when">{e(book["dates"])}</p>
<div class="bar">{bar}</div>
<div class="stats">{stats}</div>
<div class="band"><b>三条前提</b>{e(book["premise"])}</div>
<p class="meta">{e(book["meta"])}</p>
{rows_html}
<div class="spacer"></div>
<p class="tocline">{toc}</p>
</section>'''

def render(book):
    t = book["theme"]
    parts = [cover(book)]
    n = 2
    parts.append(sheet(book["short"], "行前必读 01", "先读这一页", book["preread"], n)); n += 1
    legend = '<p class="legend"><i></i>行车　　<i class="ice"></i>结冰风险，不是封路令</p>'
    map_body = map_svg(book["nodes"], book["segs"], book["ice"], t["accent"], t["band"], t["ink"]) + legend + book["master"]
    parts.append(sheet(book["short"], "地图与总表 02", "全程怎么走", map_body, n)); n += 1
    for d in book["days"]:
        parts.append(day_page(book, d, n)); n += 1
    for kicker, title, body in book["tail"]:
        parts.append(sheet(book["short"], kicker, title, body, n)); n += 1
    html_doc = f'''<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{e(book["title"])}</title>
<style>{css(t)}</style>
</head><body>
{"".join(parts)}
</body></html>'''
    path = os.path.join(OUT, book["file"])
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print(path)

COMMON_ASK = """
<div class="box"><b>到店五问，不提前锁死酒店。</b>
<p>1. 暖气是地暖、暖气管，还是只有空调。贵阳和昆明的夜里接近 0℃，优先暖气。北海和景洪用空调即可。</p>
<p>2. 热水是否全天都有，用来给宝宝冲奶和洗手。</p>
<p>3. 能不能停车，附近有没有快充。纯停车价和房费分开问。</p>
<p>4. 能不能加婴儿床。很多连锁明确不加床，就选家庭房或自带便携床围。</p>
<p>5. 今晚是否营业，小功率电煮锅能不能用。不能煮就改吃清汤面、蒸蛋或粥。</p></div>
"""

def beihai():
    days = []
    def add(**kw):
        days.append(kw)
    add(
        kicker="D1 · 12/19 周六",
        title="重庆城区 → 贵阳 · 纯过夜",
        strip=["重庆城区", "G75", "239 km", "遵义补电", "142 km", "贵阳南"],
        metrics=[("381", "公里"), ("4 h 20", "净驾驶"), ("约 1100", "贵阳海拔 m")],
        time=[
            ("07:00", "家里煮面、换尿布。检查胎压、玻璃水、防滑链是否在车上。两位司机商量第一段谁开。"),
            ("07:30", "从重庆城区上 G75 兰海高速。周六出城，早点上高速。"),
            ("11:00", "遵义补电 40–70 分钟，目标回到 85%。同时午饭、换尿布、宝宝下车活动、换司机。遵义距城区约 239 公里，电量先到 40% 就进服务区。"),
            ("16:00", "到贵阳南侧酒店，靠近第二天往都匀的入口。入住后问暖气和电煮锅。"),
            ("18:30", "粥或青菜蛋面，早睡。不排景点。"),
        ],
        blocks=[
            ("怎么走", ["重庆城区道路接入 G75，之后是高速主线。没有查到 12 月 19 日这段的既定施工分流，早上再看 12122。"]),
            ("充电", ["主充点是遵义。桩满了就在遵义城区补，不要硬撑到贵阳。到贵阳留下 30% 以上。空桩待核验。这一天按平原七五折，规划间隔 200–240 公里。"]),
            ("住和吃", ["住贵阳南侧能停车的连锁家庭房，预算 200–350 元，到店再核。晚饭自己煮，或酒店清淡简餐。宝宝吃粥、蒸蛋、软面。贵州辣菜只给成人。"]),
            ("天气", ["中国天气网 2026-12-10 抓取，第 8–15 天客观预报、未经订正：重庆城区阴 9/3℃，贵阳阴 9/0℃。城市 0℃ 不等于高速已经结冰。"]),
        ],
        warn="遵义之前电量不够，停遵义。贵阳方向封闭，就住已经到达的城区，不绕山路。",
    )
    add(
        kicker="D2 · 12/20 周日",
        title="贵阳 → 河池 · 过凝冻风险段",
        strip=["贵阳", "约 100 km", "都匀必充", "约 247 km", "河池"],
        metrics=[("338", "公里"), ("3 h 50", "净驾驶"), ("约 200", "河池海拔 m")],
        time=[
            ("07:30", "先看贵州交警和 12122，再决定 8:00 是否出发。贵阳预报是阴转雨夹雪。"),
            ("09:30", "都匀补电、换尿布、换司机。都匀距贵阳约 100 公里。"),
            ("11:30", "都匀到河池约 247 公里，电量到 40% 再进下一个服务区。过独山、南丹时只走高速，不绕景区。"),
            ("16:00", "到河池金城江，靠近 G75 出口的酒店。煮面，早睡。"),
        ],
        blocks=[
            ("怎么走", ["全程 G75 往南。必须下高速的地方只有都匀补电，以及管制时停在都匀。"]),
            ("充电", ["都匀是主充点，河池城区是备选。到河池留下 30%。不要把“服务区有桩”当成现在有空位。"]),
            ("住和吃", ["河池连锁家庭房，预算 180–320 元。河池比贵阳暖，这一晚可以少穿一件。晚饭清汤面或粥。"]),
            ("天气和冰", ["贵阳 12 月 20 日阴转雨夹雪，7/0℃。河池多云转雨，16/7℃。没有查到当天封路令。按预报和地形，风险在贵阳—都匀—独山，以及南丹、六寨的桥面和长下坡。中国天气网曾列出兰海高速黔南段易凝冻点；2024 年 2 月把 G75 龙里—都匀列入冻雨影响；2022 年 2 月广西日报报道过南丹六寨桥面结冰。这些是历史风险，不是今天的命令。"]),
        ],
        warn="下午 2 点还在都匀以北，或前方管制：住都匀，不摸黑下独山。链在城里装。",
    )
    add(
        kicker="D3 · 12/21 周一",
        title="河池 → 北海银滩 · 只入住",
        strip=["河池", "约 239 km", "南宁必充", "约 116 km", "钦州再补", "约 98 km", "银滩"],
        metrics=[("448", "公里"), ("5 h 10", "净驾驶"), ("约 20", "银滩海拔 m")],
        time=[
            ("07:30", "满电出发。两位司机按充电站换手。"),
            ("11:30", "南宁补电、午饭、换尿布。距河池约 239 公里。宝宝午睡放在午饭后的车上。"),
            ("14:30", "钦州再补一次。南宁到钦州约 116 公里，钦州到北海约 98 公里。"),
            ("17:00", "到银海区银滩酒店。办入住、换尿布、买熟食。不去红树林，不去老街。"),
        ],
        blocks=[
            ("怎么走", ["G75 经南宁、钦州到北海，再走市区路到银滩。银滩靠近柳北高速北铁互通，但今天从 G75 进城。"]),
            ("住", ["住银滩、步行到平沙滩约 10 分钟、能停车的酒店。不住北海老城，否则 25 日还要横穿市区。预算 280–480 元。"]),
            ("天气", ["河池雨转阴 11/5℃，南宁雨转阴 14/7℃，北海雨 20/9℃、北风 5–6 级。海边没有结冰预报，风大。"]),
        ],
        warn="南宁充不上电就住南宁，22 日上午再去银滩。红树林仍可放在 23 日。",
    )
    add(
        kicker="D4 · 12/22 周二",
        title="银滩 · 最冷的海滩日",
        strip=["酒店", "平沙滩", "回酒店午睡", "城区充电"],
        metrics=[("0", "城际公里"), ("步行", "20–30 分"), ("12/8℃", "趋势预报")],
        time=[
            ("08:30", "睡到自然醒。煮面或粥，换尿布。"),
            ("10:00", "雨势小，就在酒店外的平沙滩走 20–30 分钟，可以推车。不下水。"),
            ("12:00", "回酒店午饭、午睡。"),
            ("15:30", "银海区城区桩充到 80% 以上。晚饭自己煮。"),
        ],
        blocks=[
            ("玩", ["只留银滩。老街、海洋馆、冠头岭、涠洲岛全部去掉。涠洲岛要坐船，风浪会打乱后面的出发。"]),
            ("吃", ["宝宝吃面条、蒸蛋、白粥。海鲜和生腌不给宝宝。猪脚粉、沙蟹汁给成人，先确认不辣。"]),
            ("天气", ["中国天气网北海：雨，12/8℃，北风 4–5 级。气候平均大约白天 20℃、夜里 15℃（Climate-Data 1991–2021），这次趋势更冷。海水大约 20℃，仍然不下水。"]),
        ],
        warn="风大到推车不稳，就停在酒店。今天没有需要改线的路。",
    )
    add(
        kicker="D5 · 12/23 周三",
        title="金海湾红树林 · 上午一处",
        strip=["银滩酒店", "东行 6 公里", "观光车", "栈道", "回酒店"],
        metrics=[("6", "公里"), ("15", "分钟车程"), ("13/11℃", "趋势预报")],
        time=[
            ("09:00", "出门。导航金海湾红树林，银滩往东约 6 公里。"),
            ("09:30", "入园。主干道坐观光车，只在栈道下车。赶海不去。"),
            ("12:00", "回到车上。回酒店午饭、换尿布、午睡。"),
            ("15:00", "雨小可以再去沙滩，否则留在房间。"),
        ],
        blocks=[
            ("景区", ["携程页写 7:30–19:00 开放、18:00 停售。电话 0779-3992600、0779-3992601。同程注明约 10 公里主干道不让徒步。1.2 米以下门票优惠、观光车是否另收费、栈道能否全程推婴儿车，门口再确认，标为待核验。"]),
            ("为什么放在今天", ["22 日预报风更大、更冷。23 日北风 3–4 级，雨，13/11℃，仍然带雨衣。"]),
        ],
        warn="风大、雨大或宝宝不肯坐车，取消红树林，改成酒店休息。不去不影响 25 日返程。",
    )
    add(
        kicker="D6 · 12/24 周四",
        title="银滩休整 · 把电充满",
        strip=["短走沙滩", "午睡", "充到 90%", "买回程食物"],
        metrics=[("0", "城际公里"), ("85–90%", "出发电量"), ("17/11℃", "趋势预报")],
        time=[
            ("09:00", "雨小时短走沙滩，然后午睡。"),
            ("14:00", "城区桩充到 85%–90%。这是返程前的主充。"),
            ("16:30", "买回程三天的面条、鸡蛋、牛奶、熟食。纸尿裤不够也在这里补。"),
            ("19:00", "早吃晚饭，收好行李。明天从北铁互通直接上高速。"),
        ],
        blocks=[
            ("不要加的行程", ["不上涠洲岛。渡船和往返会吃掉明天早上的出发。15 天预报到今天为止，25 日起要看短期预报。"]),
        ],
        warn="充不满就 25 日早起先充，最晚 8:30 走。不要为了找桩开回老城。",
    )
    add(
        kicker="D7 · 12/25 周五",
        title="银滩 → 桂林 · 不走回头路",
        strip=["北铁互通", "G7212", "217 km", "贵港", "173 km", "柳州", "G72", "166 km", "桂林"],
        metrics=[("556", "公里"), ("6 h 50", "净驾驶"), ("约 150", "桂林海拔 m")],
        time=[
            ("07:30", "从银滩北铁互通往北上 G7212 柳北高速。电没充满可推迟，不要晚于 8:30。"),
            ("11:00", "贵港补电、午饭、换尿布、换司机。距银滩约 217 公里。"),
            ("14:30", "柳州再补一次。贵港到柳州约 173 公里，柳州到桂林约 166 公里。"),
            ("17:00", "到桂林市区。住两江四湖或象山附近。雨小就沿江走 20 分钟。不进阳朔。"),
        ],
        blocks=[
            ("怎么走", ["G7212 经浦北、贵港、桂平、武宣到柳州，再走 G72 桂柳高速。S40 只在石龙枢纽附近与柳北共线，按导航走，不绕梧州。不进钦州、南宁、河池、贵阳。未查到这段既定施工分流。"]),
            ("充电", ["贵港必充，柳州再充。线路资料里的贵港南、浦北、象州服务区是停车位置，不是已经确认的空闲充电桩。桩不可用就下到贵港或柳州城区。"]),
            ("住和玩", ["连锁家庭房，预算 220–400 元。象鼻山、伏波山、叠彩山有台阶，不上。阳朔、漓江船、龙脊都不排。"]),
            ("天气", ["25 日超出 15 天页，雨雪待定。24 日桂林雨 8/7℃，柳州雨 9/8℃。出发前一晚看短期预报。"]),
        ],
        warn="贵港或柳州充不上电，就住该城。26 日只能到怀化，27 日变成约 535 公里。",
    )
    add(
        kicker="D8 · 12/26 周六",
        title="桂林 → 酉阳 · 返程关键日",
        strip=["桂林", "G65", "331 km", "怀化", "渝湘复线", "243 km", "酉阳"],
        metrics=[("574", "公里"), ("6 h 40", "净驾驶"), ("约 660", "酉阳县城海拔 m")],
        time=[
            ("07:30", "出发前看湖南高速和重庆交警。桂林以北有雨夹雪管制，就住桂林。"),
            ("11:30", "中途服务区补电、午饭、换司机。宝宝午睡放在直路上，不放在雾区。"),
            ("14:30", "这是分界。已经到怀化，才继续去酉阳。还没到，就住怀化。"),
            ("17:30", "最晚在这个时间下高速。目标是酉阳县城，能停车，晚饭煮面。"),
        ],
        blocks=[
            ("怎么走", ["桂林北上进入 G65 包茂。怀化以后导航走上渝湘复线，不回贵阳。桂林到怀化约 331 公里，怀化到酉阳约 243 公里。"]),
            ("充电", ["桂林满电出发。桂林到怀化中间必充一次，怀化再确认电量，然后才走酉阳。到酉阳留下 30%。备选是怀化城区和酉阳城区。"]),
            ("天气和冰", ["26 日没有正式预报。怀化 19–24 日连续雨夹雪或夜间接近 0℃，24 日雨转阴 3/0℃。桂林 24 日是雨 8/7℃。山区比城区冷。重庆 12 月 6 日公路通知说的是海拔 1800 米以上，不是这条高速全程。交警要求或桥面发亮再装链。"]),
        ],
        warn="住桂林：28 日才到家。只到怀化：27 日还有约 535 公里，两位司机傍晚能到，当天没有余量。",
    )
    add(
        kicker="D9 · 12/27 周日",
        title="回重庆城区",
        strip=["酉阳或怀化", "渝湘复线", "黔江备选", "重庆城区"],
        metrics=[("310", "酉阳出发公里"), ("3 h 40", "净驾驶"), ("或 535", "从怀化出发")],
        time=[
            ("08:30", "如果睡在酉阳：出发，中途补一次电、换尿布。310 公里仍超过 240 公里间隔。"),
            ("07:00", "如果睡在怀化：更早出发，中途两次充电和午饭。约 535 公里，傍晚到家。"),
            ("下午", "进重庆城区。最后一段用自己的导航回家。到家后看宝宝精神、食欲和睡眠。"),
        ],
        blocks=[
            ("充电", ["备选是黔江城区。从怀化走，则怀化后和黔江各留一次。到家不必卡 30%，城区有桩即可。"]),
            ("天气", ["27 日超出 15 天页。重庆 24 日阴 11/5℃，只作城区邻近参考。山区以 26 日晚的短期预报为准。"]),
        ],
        warn="早上高速有冰雪管制，停在怀化、酉阳或黔江，28 日再进重庆。不在管制路段上装链。",
    )
    nodes = [
        ("cq", "重庆城区", 106.55, 29.56, -62, -8),
        ("gy", "贵阳", 106.71, 26.58, -36, 14),
        ("dy", "都匀", 107.52, 26.26, 8, 12),
        ("hc", "河池", 108.09, 24.69, -40, 4),
        ("nn", "南宁", 108.37, 22.82, -38, 12),
        ("qz", "钦州", 108.62, 21.96, -36, 12),
        ("bh", "银滩", 109.15, 21.41, 8, 14),
        ("gg", "贵港", 109.60, 23.11, 8, -6),
        ("lz", "柳州", 109.42, 24.33, 8, -8),
        ("gl", "桂林", 110.30, 25.27, 8, -8),
        ("hh", "怀化", 109.98, 27.55, 8, -8),
        ("yy", "酉阳", 108.77, 28.84, 8, -6),
    ]
    segs = [("cq","gy"),("gy","dy"),("dy","hc"),("hc","nn"),("nn","qz"),("qz","bh"),
            ("bh","gg"),("gg","lz"),("lz","gl"),("gl","hh"),("hh","yy"),("yy","cq")]
    ice = {("gy","dy"),("dy","hc"),("gl","hh"),("hh","yy")}
    master = table(
        ["日", "日期", "方式", "路线", "里程", "过夜"],
        [
            ["D1", "12/19 六", "自驾", "重庆城区 → 贵阳，遵义补电", "381 km", "贵阳南"],
            ["D2", "12/20 日", "自驾", "贵阳 → 河池，都匀必充", "338 km", "河池"],
            ["D3", "12/21 一", "自驾", "河池 → 银滩，南宁、钦州补电", "448 km", "银滩"],
            ["D4", "12/22 二", "当地", "银滩平地，雨大就留酒店", "步行", "银滩"],
            ["D5", "12/23 三", "当地", "红树林上午，观光车+栈道", "6 km", "银滩"],
            ["D6", "12/24 四", "当地", "休整，电充到 85–90%", "0", "银滩"],
            ["D7", "12/25 五", "自驾", "银滩 → 桂林，不走 G75", "556 km", "桂林"],
            ["D8", "12/26 六", "自驾", "桂林 → 酉阳，14:30 看怀化", "574 km", "酉阳"],
            ["D9", "12/27 日", "自驾", "酉阳或怀化 → 重庆城区", "310 或 535", "家"],
        ],
    ) + "<p>图上的虚线是按地形和趋势预报判断的易结冰路：去程贵阳—河池，返程桂林—酉阳。不是已发布的封路。公开地图只标重庆城区。</p>"
    preread = """
<p>两位司机，2 岁宝宝，纯电车。自测最高续航约 430 公里。冬天不按满电跑满来排：广西和平原按七五折，间隔 200–240 公里；贵阳到河池、桂林以北再保守。出发 85%–90%，长途到站留下 30%。这是测算假设，不是这辆车的实测。空桩出发前一晚用充电 App 看。</p>
<div class="box"><b>三条已经定下的事。</b>
<p>1. 去程走 G75，返程从银滩北铁互通上 G7212，经贵港、柳州、桂林、怀化、酉阳回家，不进钦州、南宁、河池、都匀、贵阳。</p>
<p>2. 北海完整能玩的是 22、23、24 日。25 日早上必须离开。红树林可以删，返程不能删。</p>
<p>3. 不住 3000 米以上。贵阳约 1100 米只住两晚当过路，河池、北海、桂林都不高。</p></div>
<h3>出发前倒计时</h3>
""" + table(["时间", "要做的事"], [
        ["12/12 前", "确认两位司机都能开。防滑链在家试装一次。查 ETC、胎压、玻璃水。"],
        ["12/16 前", "用 App 看 G75、G7212 沿途服务区有没有桩。银滩酒店问停车和电煮锅，不预付锁死。"],
        ["12/17 早", "重看中国天气网短期预报和贵州交警。19–24 日现在还是第 8–15 天客观预报。"],
        ["每天早上", "看 12122。宝宝没有发热咳嗽再出发。长途日 7:30 前吃完、换完尿布。"],
    ]) + "<p class='check'>□ 防滑链试装　□ 身份证、户口本、驾照、行驶证离线　□ 纸尿裤 60 片　□ 雨衣两件　□ 小功率电煮锅和插线板　□ 安全座椅，车上不穿厚羽绒</p>"
    tail = []
    tail.append(("装备 12", "行李按场景分", """
<div class="cols"><div><h3>车上</h3><ul class="clean">
<li>防滑链，出发前试装。装哪根轴以车辆手册为准。</li>
<li>玻璃水、胎压、搭电宝、拖车绳。</li>
<li>充电 App：e 充电、特来电、高德。离线地图。</li>
<li>安全座椅、保温杯、尿布、湿巾、安抚玩具。</li>
<li>便携床围。很多酒店不加婴儿床。</li>
</ul></div><div><h3>宝宝和证件</h3><ul class="clean">
<li>身份证、宝宝户口本、驾照、行驶证、保险单离线保存。</li>
<li>退热药、口服补液盐、蒙脱石散、体温计、创可贴。</li>
<li>熟悉的奶粉或辅食、软勺、围兜。整粒坚果不带。</li>
<li>雨衣两件，银滩风大。抓绒一件，贵阳那晚厚外套。</li>
</ul></div></div>
<p>安全座椅里不穿厚羽绒，上车脱外套、盖毯子，安全带才贴得住。</p>"""))
    tail.append(("衣物 13", "按这一次的预报穿", table(
        ["日", "地点", "预报或参考", "怎么穿"],
        [
            ["D1", "重庆 / 贵阳", "阴 9/3，贵阳 9/0", "抓绒加薄羽绒。贵阳室内问暖气。"],
            ["D2", "贵阳 → 河池", "贵阳雨夹雪 7/0，河池 16/7", "上午厚，到河池可以减。"],
            ["D3", "到银滩", "雨 20/9，北风 5–6 级", "下车加防风。车里穿中层。"],
            ["D4", "银滩", "雨 12/8，北风 4–5 级", "这是海边最冷的一天。抓绒加防风，雨衣。"],
            ["D5–D6", "红树林 / 休整", "13/11 到 17/11，有雨", "薄外套加雨衣。不下水。"],
            ["D7", "到桂林", "24 日桂林雨 8/7，25 日待定", "薄羽绒备上。沿江风大就缩短。"],
            ["D8", "桂林 → 酉阳", "怀化趋势夜间接近 0℃", "羽绒加防风。桥面发亮就停。"],
            ["D9", "回家", "重庆 24 日阴 11/5，27 日待定", "抓绒即可。山区仍看当天预报。"],
        ],
    ) + "<p>9 天成人速干内衣 3 套、抓绒 2、薄羽绒 1、防风外套 1、裤子 2。宝宝按每天 2 套换洗。北海紫外线弱，仍带帽子。贵阳和怀化的衣服不要提前寄运。</p>"))
    tail.append(("充电 14", "哪一段必须有备选", table(
        ["段", "里程", "主充", "备选"],
        [
            ["D1 重庆→贵阳", "381", "遵义，约 239 km", "遵义城区"],
            ["D2 贵阳→河池", "338", "都匀，约 100 km", "都匀后再一站；河池城区"],
            ["D3 河池→银滩", "448", "南宁约 239 km", "钦州再补；南宁桩满就住下"],
            ["D4–D6 银滩", "当地", "城区桩，24 日充到 85–90%", "银海区另一处，不开回老城"],
            ["D7 银滩→桂林", "556", "贵港约 217 km", "柳州再补；贵港或柳州城区"],
            ["D8 桂林→酉阳", "574", "桂林—怀化中间一次", "怀化确认后再走；怀化、酉阳城区"],
            ["D9 回家", "310 或 535", "中途一次或两次", "黔江城区"],
        ],
    ) + "<p>硬规则：单日净里程超过 400 公里，必须有两个补电点，不能赌一个服务区。服务区有桩，和此刻有空桩，不是一回事。低温时快充会变慢，把充电和午饭、换尿布放在一起，按 40–70 分钟留。</p>"))
    tail.append(("住宿 15", "八晚候选，到店再定", table(
        ["晚", "城市", "住哪里", "预算"],
        [
            ["D1", "贵阳", "南侧，靠近往都匀上高速", "200–350"],
            ["D2", "河池", "金城江，靠近 G75 出口。若被堵则都匀", "180–320"],
            ["D3–D6", "银滩", "同一家，步行到沙滩，能停车。连住四晚", "280–480"],
            ["D7", "桂林", "两江四湖或象山。充不上电则贵港或柳州", "220–400"],
            ["D8", "酉阳", "县城能停车。来不及则怀化", "180–320"],
        ],
    ) + COMMON_ASK + "<p>预算是档位，不是报价。12 月淡季到店问当日价格，再比手机上的价格。不选景区门口没有电梯、没有暖气的民宿。</p>"))
    tail.append(("餐饮 16", "宝宝吃清淡，成人再点当地", """
<p>自己做的顿：出发当天早餐 1 次，途中早餐约 8 次，晚饭约 6 次（贵阳、河池、银滩两晚、桂林、酉阳）。21 日晚和 23 日中午买熟食。</p>
""" + table(["站", "成人可以点", "宝宝", "人均预算"], [
        ["贵阳、河池", "清汤面、蛋炒饭，辣的分开", "粥、蒸蛋、软面", "30–60"],
        ["银滩", "白灼菜、清蒸鱼给成人", "面条、蒸蛋、白粥。不吃生腌和海鲜", "40–80"],
        ["桂林", "米粉汤底先尝，辣的不加", "白粥、软面", "25–50"],
        ["怀化、酉阳", "热汤面", "同一锅先盛不辣的一份", "25–45"],
    ]) + """
<h3>采购</h3>
<ul class="clean">
<li>出发前：干面条 2 公斤，小米 400 克，大米 300 克，鸡蛋 12 个。</li>
<li>冷冻馄饨 1 袋，只有酒店有冷冻室才带，19–20 日吃完。车里不跨天放生肉。</li>
<li>纸尿裤 60 片，湿巾 6 包。24 日在银滩超市再看要不要补。</li>
<li>途中按餐买牛奶、包子、青菜、服务区热食。</li>
</ul>
<p>熟食室温超过两小时就丢掉。电煮锅只在酒店允许的房间用，不在服务区充电车位上煮。</p>"""))
    tail.append(("费用 17", "两成人一小孩，九天", table(
        ["分项", "计算", "低", "高"],
        [
            ["电费", "2610 km × 18–24 度/百公里 × 1.0–1.6 元/度", "470", "1002"],
            ["过路费", "2610 km × 0.45–0.55 元/公里", "1175", "1436"],
            ["门票", "红树林两位成人，观光车可能另计；不去则为 0", "0", "250"],
            ["住宿 8 晚", "银滩四晚按中档，其余按连锁", "2000", "3400"],
            ["吃饭 9 天", "每天 180–280 元，含自炊和买熟食", "1620", "2520"],
            ["预留", "保险、防滑链、临时药品、停车", "400", "800"],
            ["合计", "不含购物", "5665", "9408"],
        ],
    ) + "<p>大约 5700–9400 元。最大的变量是银滩连住的房价，和 26 日如果改住怀化、27 日多一天油电路费。红树林门票以门口为准。电费是假设，不是账单。</p>"))
    tail.append(("应急 18", "出发前再核一遍", """
<div class="cols"><div><h3>电话</h3><ul class="clean">
<li>急救 120，报警 110，交警 122。</li>
<li>高速 12122，路况 12328。</li>
<li>红树林 0779-3992600。</li>
</ul></div><div><h3>什么情况停</h3><ul class="clean">
<li>交警封路、桥面发亮、前车开双闪：停在贵阳、都匀、河池、怀化或酉阳城里。</li>
<li>宝宝发热、精神差：当天不再上高速，先就医。</li>
<li>26 日过不了桂林以北：接受 28 日到家。</li>
</ul></div></div>
<p class="check">□ 12/17 重看贵州、湖南短期预报　□ G75 / G7212 空桩　□ 银滩酒店停车　□ 红树林当天是否开放　□ 防滑链在车上　□ 宝宝没有感冒</p>
<p>里程是 2026-12-10 的路线测算，从重庆城区西侧算起。天气是中国天气网 15 天，同一天抓取：重庆 101040100，贵阳 101260101，河池 101301201，南宁 101300101，北海 101301301，柳州 101300301，桂林 101300501，怀化 101251201。查不到的空桩、票价、封路，标为待核验。公开版不写家庭住址。</p>"""))
    bar = ["#1d7392", "#2a8fa3", "#3aa8a4", "#e2b15c", "#d39a45", "#c47d3a", "#3d6f90", "#4e5d86", "#6a4e6d"]
    sched = "<h3>九日路线</h3>" + day_rows(days, bar, "daysheet")
    preread += sched
    ek, et, eb = tail[-1]
    tail[-1] = (ek, et, eb + sched)
    return dict(
        title="北海 九日手册",
        short="北海九日手册",
        file="beihai.html",
        lede="自驾到银滩 · 返程经桂林<br>红树林可删 · 25 日必须北返",
        premise="本方案三条前提：① 两位司机轮流开，宝宝午睡放在直路上；② 去程 G75，返程改走柳北高速和桂柳高速，不走已经去过的钦州、南宁、河池、贵阳；③ 北海这趟的温暖是相对的，22–24 日趋势预报是下雨、大约 12–17℃，不是晴天赶海。",
        meta="出发：重庆城区 · 纯电约 430 km，冬季按七五折 · 2 大 1 小（2 岁）· 2026.12.19–12.27 · 住宿到店筛选",
        dates="2026.12.19 周六 — 12.27 周日（9 天）",
        toc=["02 行前必读", "03 地图与总表", "04–12 每日", "13 装备", "14 衣物", "15 充电", "16 住宿", "17 餐饮", "18 费用", "19 应急"],
        theme={
            "ink": "#10293a", "paper": "#f4f0e6", "gold": "#e2b15c", "accent": "#1d7392",
            "band": "#a33b32", "muted": "#5c6b76", "card": "#fffdf8", "rule": "#e4d9c6",
            "bar": bar,
        },
        stats=[("9 天", "12/19–12/27"), ("2610 km", "来回自驾"), ("两位", "轮流驾驶"), ("3 天", "银滩可玩")],
        preread=preread, master=master, days=days, nodes=nodes, segs=segs, ice=ice, tail=tail,
    )

def banna():
    days = []
    def add(**kw):
        days.append(kw)
    add(
        kicker="D1 · 12/19 周六",
        title="重庆城区 → 贵阳 · 纯过夜",
        strip=["重庆城区", "G75", "239 km", "遵义补电", "142 km", "贵阳南"],
        metrics=[("381", "公里"), ("4 h 20", "净驾驶"), ("约 1100", "贵阳海拔 m")],
        time=[
            ("07:00", "家里煮面、换尿布。胎压、玻璃水、防滑链。这一晚贵阳夜间 0℃，厚外套放在随手能拿到的地方。"),
            ("07:30", "上 G75。"),
            ("11:00", "遵义补电到 85%，午饭，换尿布，宝宝活动，换司机。电量 40% 就提前进服务区。"),
            ("16:00", "贵阳南侧入住，要靠近第二天往昆明的 G60，而不是往都匀的出口。"),
            ("18:30", "粥或软面，早睡。不游黔灵山。"),
        ],
        blocks=[
            ("和北海版的差别", ["第一晚同是贵阳，但酒店要靠西边、方便上 G60 去昆明。明天是雨夹雪风险日，今晚就把链放在后备箱最外面。"]),
            ("天气", ["重庆阴 9/3℃，贵阳阴 9/0℃。第 8–15 天客观预报，未经订正。"]),
        ],
        warn="高速没开就在重庆等。不要为了赶昆明连夜开。",
    )
    add(
        kicker="D2 · 12/20 周日",
        title="贵阳 → 昆明 · 高原长日",
        strip=["贵阳", "93 km", "安顺后补电", "再补一次", "曲靖", "142 km", "昆明南"],
        metrics=[("516", "公里"), ("5 h 50", "净驾驶"), ("约 1890", "昆明海拔 m")],
        time=[
            ("07:00", "看贵州交警。贵阳预报阴转雨夹雪就先不要上 G60。确认开放再出发。"),
            ("09:30", "安顺以西大约 160 公里处第一次补电。贵阳到安顺只有约 93 公里，太早，不要在这里把电充满就算完成。"),
            ("12:30", "第二次补电，同时午饭、换尿布、换司机。"),
            ("15:00", "曲靖第三次确认电量。贵阳到曲靖约 380 公里，曲靖到昆明约 142 公里。"),
            ("17:30", "到昆明南或呈贡，靠近第二天往玉溪的出口。厚外套下车就穿上。"),
        ],
        blocks=[
            ("怎么走", ["G60 沪昆高速。全程高速，城区只在贵阳出发和昆明到达。没有查到这段既定施工分流。"]),
            ("充电为什么要三次", ["这一段按高原六五折。430 公里的六五折，从 90% 用到 30%，大约只够 160–170 公里。516 公里需要三次，不能按北海那种 240 公里一充。"]),
            ("住", ["昆明南连锁家庭房，预算 220–400 元。只住一夜。海拔约 1890 米，低于 3000 米，但夜间预报 3℃，宝宝可能睡得浅。房间要暖气。"]),
            ("天气和冰", ["贵阳阴转雨夹雪 7/0℃。曲靖阴 19/4℃，西南风 4–5 级。昆明多云转阴 18/3℃。结冰风险在贵阳这一头，不是昆明城区气温本身。没有查到当天封路令。"]),
        ],
        warn="上午管制或桥面发亮：住贵阳。22 日晚上才到景洪的话，植物园取消，23 日仍出发，27 日还能回家。20 日和 21 日都停在高原，就改 28 日到家。",
    )
    add(
        kicker="D3 · 12/21 周一",
        title="昆明 → 景洪 · 下到热谷",
        strip=["昆明", "约 74 km", "玉溪后补电", "约 132 km", "元江必充", "约 216 km", "普洱再确认", "约 121 km", "景洪"],
        metrics=[("513", "公里"), ("5 h 50", "净驾驶"), ("约 550", "景洪海拔 m")],
        time=[
            ("07:30", "昆明满电出发，上 G8511 昆磨高速。"),
            ("09:30", "玉溪和元江之间补第一次。玉溪距昆明只有约 74 公里，太早，不能当作唯一一充。"),
            ("11:30", "元江必充，午饭，换尿布。昆明到元江约 206 公里，这一段仍按高原折减。"),
            ("14:30", "普洱再确认电量。元江到普洱约 216 公里。普洱之后到景洪约 121 公里，是下坡。"),
            ("17:30", "到景洪。住告庄或澜沧江边，能停车、能推车。当晚只入住。"),
        ],
        blocks=[
            ("怎么走", ["G8511 经玉溪、元江、墨江、普洱到景洪。元江是热谷，过了这里才按七五折。"]),
            ("住和吃", ["告庄是平地步行区，适合推车，不住景洪老城深处。预算 250–450 元。晚饭买清汤米线或自己煮面。酸辣的只给成人。"]),
            ("天气", ["昆明阴 18/5℃。普洱阴 21/10℃。景洪阴 28/14℃。这一天结束时才真正暖和。"]),
        ],
        warn="下午 3 点还在普洱，就住普洱。22 日上午再到景洪，植物园改成江边短走，23 日仍离开。返程不回普洱。",
    )
    add(
        kicker="D4 · 12/22 周二",
        title="景洪 · 植物园西区，当晚充满电",
        strip=["西门", "西区游览车", "江边可删", "充到 90%"],
        metrics=[("134", "植物园来回公里"), ("西区", "不进东区"), ("26/14℃", "趋势预报")],
        time=[
            ("08:00", "导航中国科学院西双版纳热带植物园西门。不要停在还要再换乘的游客中心。"),
            ("09:00", "入园。只买西区游览车。荫生、水生、棕榈、榕树这几段下车短走，累了就回车上。"),
            ("12:30", "出园，回酒店午饭、午睡。"),
            ("16:00", "宝宝有精神，就在告庄或澜沧江边走 20–30 分钟。然后把电充到 85%–90%。"),
            ("19:00", "早睡。明天离开景洪，纸尿裤和面条今天补够。"),
        ],
        blocks=[
            ("景区规则", ["植物园官网写西门 8:00–18:00，吊桥入口 7:30–18:30。官网票价页写成人 80 元、西区游览车 50 元。6 周岁以下或 1.2 米以下免门票。电话 0691-8715914。车费是否也免、园路能否全程推婴儿车，当天核验。"]),
            ("为什么明天就走", ["返程不走昆磨高速，要绕临沧、大理，比原路多一天。23 日早上必须离开，27 日才能到家。江边可以删，植物园不顺就改成江边，也不影响出发。"]),
            ("不排的地方", ["野象谷、原始森林公园、望天树、东区雨林都不去。东区要步行大约两个半小时。"]),
        ],
        warn="宝宝不愿意坐游览车，就看西门附近一段然后返回。今晚必须把电充满。充不满，23 日早起先充，最晚 8:30 走。",
    )
    add(
        kicker="D5 · 12/23 周三",
        title="景洪 → 临沧 · 离开去程那条高速",
        strip=["景洪", "约 51 km", "勐海", "约 113 km", "澜沧补电", "约 229 km", "临沧"],
        metrics=[("391", "公里"), ("4 h 55", "净驾驶"), ("约 1460", "临沧海拔 m")],
        time=[
            ("07:30", "景洪满电出发，先上景洪到勐海的高速。导航若指向绕回普洱，改道。"),
            ("09:00", "勐海补一次电、换尿布、换司机。景洪到勐海约 51 公里，这里只是确认，不当成唯一一充。"),
            ("11:30", "澜沧再补、午饭。勐海到澜沧约 113 公里，走 G219。孟勐高速当天还没通车，不要按高速去搜桩。"),
            ("16:00", "到临沧临翔。澜沧到临沧约 229 公里，后半段才有一段高速。住能停车的连锁房，晚饭煮面。"),
        ],
        blocks=[
            ("怎么走", ["西边出景洪，经勐海、澜沧到临沧。不进普洱、墨江、元江、玉溪、昆明。景洪至勐海高速已通车；勐海至澜沧的孟勐高速，12 月 10 日隧道刚贯通、全线未通，这段按 G219 排。"]),
            ("充电", ["国道电耗更高，大约每 150–180 公里进一次县城桩。主充点是澜沧，临沧城区是备选。空桩待核验。到临沧留下 30%。"]),
            ("住和天气", ["临沧预算 180–320 元。中国天气网 12 月 23 日阴 23/6℃，第 8–15 天客观预报、未经订正。晚上 6℃，抓绒够用，厚羽绒留到大理。"]),
        ],
        warn="下午 2 点还在澜沧，或 G219 起雾：住澜沧。24 日再去临沧，后面每天顺延，到家改 28 日。这段国道不摸黑开。",
    )
    add(
        kicker="D6 · 12/24 周四",
        title="临沧 → 大理 · 未通车的那一段",
        strip=["临沧", "G214", "约 187 km", "南涧上高速", "约 84 km", "大理下关"],
        metrics=[("278", "公里"), ("3 h 20", "净驾驶"), ("约 1980", "下关海拔 m")],
        time=[
            ("07:30", "看云雾和 12122 再出发。这段白天走完，不赶夜路。"),
            ("10:30", "云县或南涧补电、换尿布、换司机。宝宝午睡不要放在翻山这一段。"),
            ("14:30", "南涧南上 G5612，进大理下关。不住古城，不住洱海边。"),
            ("16:00", "入住，问暖气。厚外套下车就穿。海拔约 1980 米，低于 3000 米，只住一夜。"),
        ],
        blocks=[
            ("为什么不是全程高速", ["大临高速大理到南涧已经通车，约 84 公里。云县到南涧还在修，12 月 10 日无量山、大亮山隧道都没通车。这一段约 187 公里走 G214 祥临公路，二级路，弯多。两位司机轮流，只在白天过。"]),
            ("玩", ["不去大理古城、洱海、苍山、丽江、香格里拉。古城有坡，丽江和香格里拉更高。下关城区能停车即可。预算 220–400 元。"]),
            ("天气", ["大理 12 月 24 日阴 16/4℃。临沧同日阴 22/6℃。山梁比城区冷。没有查到当天封路令。交警要求或路面发亮，就在云县或南涧停下装链，不在弯道上装。"]),
        ],
        warn="14:00 还在云县，或无量山有雾：住云县或南涧。这样 25 日到不了西昌，到家改 28 日。",
    )
    add(
        kicker="D7 · 12/25 周五",
        title="大理 → 西昌 · 攀枝花必充",
        strip=["大理下关", "251 km", "攀枝花", "204 km", "西昌"],
        metrics=[("455", "公里"), ("5 h 15", "净驾驶"), ("约 1540", "西昌海拔 m")],
        time=[
            ("07:30", "下关满电上高速。看四川方向有没有管制。"),
            ("10:30", "第一次补电、换司机。大理出来大约 160 公里，不要把攀枝花当成第一充。"),
            ("13:00", "攀枝花必充、午饭、换尿布。大理到攀枝花约 251 公里。"),
            ("16:30", "到西昌市区。攀枝花到西昌约 204 公里，走 G5。住能停车、有暖气的房间。不绕邛海。"),
        ],
        blocks=[
            ("怎么走", ["经攀枝花走已通车的高速主线。导航若要下到村路，就回到国道或高速。没有查到 12 月 25 日这段的既定施工分流，早上再看 12122。"]),
            ("充电", ["455 公里超过 400 公里，必须有两个补电点：攀枝花，再加上出发后大约 160 公里的那一次。西昌城区是备选。空桩待核验。到西昌留下 30%。"]),
            ("住", ["西昌预算 200–360 元。凉山 12 月 24 日阴 18/3℃，25 日超出 15 天页，当晚冷暖待定。房间要暖气。"]),
        ],
        warn="下午 3 点还在攀枝花：住攀枝花，26 日再去西昌，到家改 28 日。不摸黑进凉山。",
    )
    add(
        kicker="D8 · 12/26 周六",
        title="西昌 → 宜宾 · 返程关键日",
        strip=["西昌", "高山段", "两次补电", "宜宾"],
        metrics=[("400", "公里"), ("4 h 40", "净驾驶"), ("约 300", "宜宾海拔 m")],
        time=[
            ("07:00", "先看四川交警。西昌以北高山有冰雪或管制，就住西昌。"),
            ("10:30", "第一次补电、换尿布、换司机。电量到 40% 就进服务区，不等到预设的那一站。"),
            ("14:00", "这是分界。已经过了高山、还在往宜宾走，就继续。还在山里，就退回已经经过的县城。"),
            ("17:00", "到宜宾市区，靠近第二天往重庆的入口。晚饭煮面。"),
        ],
        blocks=[
            ("冰", ["26 日没有正式预报。凉山 24 日阴 18/3℃，宜宾 24 日阴 10/4℃，都是城区。高山比城区冷。链在西昌城里装，不在匝道和弯道上装。重庆 12 月 6 日的公路通知说的是海拔 1800 米以上，不是用来判断这段。"]),
            ("充电", ["400 公里按两次补电。宜宾城区是最后的备选。到宜宾留下 30%。服务区有桩，和此刻有空桩，不是一回事。"]),
            ("住", ["宜宾连锁家庭房，预算 180–320 元。不去景区。"]),
        ],
        warn="早上高山管制：住西昌。27 日宜宾，28 日才到家。下午 2 点还在山里，不继续往宜宾摸黑开。",
    )
    add(
        kicker="D9 · 12/27 周日",
        title="宜宾 → 重庆城区",
        strip=["宜宾", "G85", "泸州可补", "248 km", "重庆城区"],
        metrics=[("248", "公里"), ("2 h 55", "净驾驶"), ("下午", "到家")],
        time=[
            ("08:30", "宜宾出发。电量不到 70%，先补到 85% 再走。"),
            ("11:00", "泸州一带补电、午饭、换尿布。248 公里仍超过一格规划间隔。"),
            ("14:30", "进重庆城区，用自己的导航回家。"),
        ],
        blocks=[
            ("怎么走", ["G85 往重庆，可经泸州。这一段是盆地，按七五折。不回贵阳，也不再上高原。"]),
            ("到家之后", ["第一顿吃清淡的。看宝宝两到三天的精神、食欲和睡眠。留下这次哪些县城有空桩。"]),
            ("天气", ["27 日超出 15 天页。宜宾 24 日阴 10/4℃，重庆 24 日阴 11/5℃，只作邻近参考。当天雨雪待定。"]),
        ],
        warn="宜宾早上高速有冰雪管制，就再住一晚，28 日走。248 公里不要改成夜间连续开。",
    )
    nodes = [
        ("cq", "重庆城区", 106.55, 29.56, -78, -2),
        ("yb", "宜宾", 104.64, 28.75, -20, -10),
        ("xc", "西昌", 102.26, 27.90, -36, 14),
        ("pzh", "攀枝花", 101.72, 26.58, 8, 12),
        ("dl", "大理", 100.27, 25.61, -36, -8),
        ("gy", "贵阳", 106.71, 26.58, 8, 14),
        ("km", "昆明", 102.83, 24.88, 8, -10),
        ("lc", "临沧", 100.09, 23.88, -40, 4),
        ("jh", "景洪", 100.80, 22.01, 8, 14),
        ("mh", "勐海", 100.45, 21.96, -40, 12),
        ("ml", "植物园", 101.26, 21.92, 8, -8),
    ]
    segs = [
        ("cq","gy"),("gy","km"),("km","jh"),("jh","ml"),
        ("jh","mh"),("mh","lc"),("lc","dl"),("dl","pzh"),("pzh","xc"),("xc","yb"),("yb","cq"),
    ]
    ice = {("gy","km"),("xc","yb")}
    master = table(
        ["日", "日期", "方式", "路线", "里程", "过夜"],
        [
            ["D1", "12/19 六", "自驾", "重庆城区 → 贵阳", "381 km", "贵阳南"],
            ["D2", "12/20 日", "自驾", "贵阳 → 昆明，三次补电", "516 km", "昆明南"],
            ["D3", "12/21 一", "自驾", "昆明 → 景洪，元江、普洱补电", "513 km", "景洪"],
            ["D4", "12/22 二", "当地", "植物园西区，晚上充满电", "134 km", "景洪"],
            ["D5", "12/23 三", "自驾", "景洪 → 临沧，不回普洱", "391 km", "临沧"],
            ["D6", "12/24 四", "自驾", "临沧 → 大理，G214 过山", "278 km", "大理下关"],
            ["D7", "12/25 五", "自驾", "大理 → 西昌，攀枝花必充", "455 km", "西昌"],
            ["D8", "12/26 六", "自驾", "西昌 → 宜宾，看高山", "400 km", "宜宾"],
            ["D9", "12/27 日", "自驾", "宜宾 → 重庆城区", "248 km", "家"],
        ],
    ) + "<p>去程是贵阳、昆明、景洪。返程是临沧、大理、西昌、宜宾。图上的虚线是结冰风险：去程贵阳—昆明，返程西昌—宜宾，按预报和地形判断，不是已发布封路。临沧到大理画的是实线，但中间约 187 公里还是 G214，高速没通。公开地图只标重庆城区。</p>"
    preread = """
<p>两位司机，2 岁宝宝，纯电车。景洪 22 日的趋势预报大约 26/14℃。去程仍走 G75、G60、G8511，在贵阳和昆明各住一夜。返程改道，不再进已经去过的城市。</p>
<div class="box"><b>三条已经定下的事。</b>
<p>1. 返程从景洪向西，经勐海、临沧、大理、攀枝花、西昌、宜宾回家。不进普洱、墨江、元江、玉溪、昆明、曲靖、安顺、贵阳、遵义。</p>
<p>2. 景洪完整的一天是 22 日，上午植物园西区。23 日早上离开，27 日到家。若 23 日还想再留一天，到家就改 28 日。</p>
<p>3. 不住 3000 米以上。大理下关约 1980 米，只住一夜。不去古城、洱海、丽江、香格里拉，也不去野象谷和植物园东区。</p></div>
<h3>为什么不原路返回</h3>
<p>景洪往北能在三天内开回重庆的，只有昆磨高速，普洱、元江、玉溪、昆明都在上面。东边绕绿春、文山再进贵州，要经过毕节；中国天气网 12 月 10 日，毕节 24 日是阴转雨夹雪、2/−2℃。西边这几座城市，到 24 日的预报没有雪。难的是路还没修完：勐海到澜沧的孟勐高速未通车，临沧到大理中间约 187 公里仍走 G214。</p>
<h3>出发前倒计时</h3>
""" + table(["时间", "要做的事"], [
        ["12/12 前", "确认两位司机。防滑链试装。贵阳到昆明按六五折，国道按 150–180 公里一充。"],
        ["12/16 前", "App 看贵阳—曲靖、玉溪—普洱、大理—攀枝花、西昌—宜宾有没有桩。景洪酒店问停车。"],
        ["12/17 早", "重看贵阳、昆明短期预报。雨夹雪管制就准备取消植物园。"],
        ["12/23 早", "看临沧到大理的雾。G214 只在白天过。"],
        ["12/26 早", "看西昌以北。高山管制就住西昌，28 日到家。"],
    ]) + "<p class='check'>□ 厚外套给昆明、大理、西昌　□ 景洪薄外套、帽子、驱蚊　□ 纸尿裤 60 片，22 日在景洪补够　□ 安全座椅不穿厚羽绒　□ 身份证和户口本</p>"
    tail = []
    tail.append(("装备 12", "冷的晚上和热谷分开装", """
<div class="cols"><div><h3>贵阳、昆明、大理、西昌</h3><ul class="clean">
<li>防滑链、厚外套、帽子手套。20 日贵阳方向、26 日西昌以北可能用到链。</li>
<li>玻璃水、胎压。昆明夜间大约 3℃，大理 24 日夜间 4℃，下车再套外套。</li>
<li>便携床围、保温杯。</li>
</ul></div><div><h3>景洪、临沧</h3><ul class="clean">
<li>薄外套给景洪 14℃ 的早晨。临沧晚上大约 6℃，抓绒。</li>
<li>帽子、防晒霜、驱蚊、喝水。植物园带身份证。</li>
<li>雨衣。景洪 23 日的旧计划有雨，22 日预报是阴转多云。</li>
</ul></div></div>
<p>药品与北海版相同：退热、补液盐、蒙脱石散、体温计。海拔 1980 米若宝宝异常嗜睡，当天不再往更高处走，先休息。景洪方向是下坡，可以继续。</p>"""))
    tail.append(("衣物 13", "按这一次的预报穿", table(
        ["日", "地点", "预报或参考", "怎么穿"],
        [
            ["D1", "贵阳", "阴 9/0", "抓绒加羽绒。"],
            ["D2", "到昆明", "贵阳雨夹雪 7/0，昆明 18/3", "车里中层，下车羽绒。"],
            ["D3", "到景洪", "景洪阴 28/14", "过元江后减到单层。"],
            ["D4", "景洪", "阴转多云 26/14", "白天单层，早晨薄外套。帽子。"],
            ["D5", "到临沧", "临沧阴 23/6", "白天单层，晚上抓绒。"],
            ["D6", "到大理", "大理阴 16/4", "过山时羽绒。下关室内要暖气。"],
            ["D7", "到西昌", "凉山 24 日阴 18/3，25 日待定", "羽绒放在最上面。"],
            ["D8", "到宜宾", "宜宾 24 日阴 10/4，26 日待定", "高山段防风。进盆地可减。"],
            ["D9", "回家", "重庆 24 日阴 11/5，27 日待定", "抓绒。"],
        ],
    ) + "<p>成人带 3 套速干、2 件抓绒、1 件薄羽绒、1 件单层短袖。宝宝每天 2 套。25 日以后的温度超出 15 天页，当天再看。</p>"))
    tail.append(("充电 14", "哪一段必须有备选", table(
        ["段", "里程", "折减", "补电"],
        [
            ["D1 重庆→贵阳", "381", "七五折", "遵义一次，城区备选"],
            ["D2 贵阳→昆明", "516", "六五折", "约每 160 公里一次，共三次"],
            ["D3 昆明→景洪", "513", "先六五折，过元江后七五折", "玉溪与元江之间、元江、普洱"],
            ["D4 植物园", "134", "七五折", "回酒店后充到 85–90%"],
            ["D5 景洪→临沧", "391", "国道按 150–180 公里", "勐海确认，澜沧主充，临沧备选"],
            ["D6 临沧→大理", "278", "山路保守", "云县或南涧一次，下关再确认"],
            ["D7 大理→西昌", "455", "先高原后干热河谷", "160 公里处一次，攀枝花必充"],
            ["D8 西昌→宜宾", "400", "高山段保守", "两次。宜宾城区备选"],
            ["D9 宜宾→重庆", "248", "七五折", "泸州一带一次"],
        ],
    ) + "<p>六五折：430 × 0.65，从 90% 用到 30%，大约 168 公里。超过 400 公里的日子必须有两个补电点。空桩全部待核验。快充按 40–70 分钟，和午饭、换尿布放在一起。</p>"))
    tail.append(("住宿 15", "八晚，到店再定", table(
        ["晚", "城市", "住哪里", "预算"],
        [
            ["D1", "贵阳", "南侧靠 G60 往昆明。要暖气", "200–350"],
            ["D2", "昆明", "南或呈贡，靠往玉溪。要暖气", "220–400"],
            ["D3–D4", "景洪", "告庄或澜沧江边，连住两晚，能停车", "250–450"],
            ["D5", "临沧", "临翔，能停车。来不及则澜沧", "180–320"],
            ["D6", "大理", "下关，靠高速出口。要暖气。不去古城", "220–400"],
            ["D7", "西昌", "市区能停车、有暖气。来不及则攀枝花", "200–360"],
            ["D8", "宜宾", "靠近往重庆的入口", "180–320"],
        ],
    ) + COMMON_ASK))
    tail.append(("餐饮 16", "辣的和生的分开", """
<p>自己做的顿：出发当天早餐 1 次，途中早餐约 8 次，晚饭约 6 次。22 日中午可以在植物园外吃简餐。</p>
""" + table(["站", "成人", "宝宝", "人均预算"], [
        ["贵阳、昆明", "米线或清汤面，辣的分开", "粥、蒸蛋、软面", "30–60"],
        ["景洪", "清汤米线、蔬菜", "同一份不辣的。不吃烤生肉和虫蛹", "30–70"],
        ["临沧、大理、西昌、宜宾", "热汤面", "先盛不辣的一份", "25–50"],
        ["植物园", "自带软面和水", "不依赖园内餐厅", "自带"],
    ]) + """
<h3>采购</h3>
<ul class="clean">
<li>干面条 2 公斤，小米 400 克，大米 300 克，鸡蛋 12 个。</li>
<li>冷冻馄饨只在 19–20 日、酒店有冷冻室时吃完。</li>
<li>纸尿裤 60 片。22 日在景洪超市补够，不留到澜沧再找。</li>
<li>驱蚊和瓶装水在景洪买。水果当天吃完。</li>
</ul>"""))
    tail.append(("费用 17", "绕路以后的预算", table(
        ["分项", "计算", "低", "高"],
        [
            ["电费", "3316 km × 18–24 度/百公里 × 1.0–1.6 元", "597", "1273"],
            ["过路费", "约 2810 km 高速 × 0.45–0.55 元；约 500 km 国道不按高速费", "1265", "1546"],
            ["植物园", "两位成人门票 80、西区车 50；宝宝门票按官网免，车费待核", "160", "360"],
            ["住宿 8 晚", "景洪两晚，其余按连锁", "1700", "3050"],
            ["吃饭 9 天", "每天 180–280 元", "1620", "2520"],
            ["预留", "保险、防滑链、停车、药品", "400", "800"],
            ["合计", "不含购物", "5742", "9549"],
        ],
    ) + "<p>大约 5700–9500 元。这是预算，不是报价。植物园可以删掉，省门票和 134 公里。26 日若停在西昌，会多一晚，28 日才到家。</p>"))
    tail.append(("应急 18", "哪一天停、停在哪", """
<div class="cols"><div><h3>电话</h3><ul class="clean">
<li>120 / 110 / 122，高速 12122，路况 12328。</li>
<li>植物园 0691-8715914。</li>
</ul></div><div><h3>停在哪</h3><ul class="clean">
<li>20 日：贵阳。不在雨夹雪里硬闯昆明。</li>
<li>23 日：澜沧。G219 不摸黑。</li>
<li>24 日：云县或南涧。不过无量山的雾。</li>
<li>25 日：攀枝花。不摸黑进西昌。</li>
<li>26 日：西昌。高山管制就接受 28 日到家。</li>
</ul></div></div>
<p class="check">□ 12/17 贵阳短期预报　□ 12/23 早 G214 雾　□ 12/26 早西昌以北　□ 沿途县城空桩　□ 植物园西门停车　□ 宝宝没有发热</p>
<p>里程是 2026-12-10 的路线测算，从重庆城区西侧算起。景洪到临沧 391 公里、临沧到大理 278 公里、大理经攀枝花到西昌 455 公里、西昌到宜宾 400 公里、宜宾到重庆城区 248 公里。孟勐高速、大临高速云县至南涧段，截至这一天未按通车排进行程。天气来自中国天气网同一天抓取：景洪 101291601，昆明 101290101，贵阳 101260101，临沧 101291101，大理 101290201，攀枝花 101270201，凉山 101271601，宜宾 101271101，毕节 101260701。25–27 日超出 15 天页，当天雨雪待定。空桩、封路、车费是否免，待核验。公开版只写重庆城区。</p>"""))
    bar = ["#2c6b4a", "#3d7d52", "#6d8f45", "#d08a3a", "#3e7268", "#3a6278", "#3e5670", "#4a4e68", "#6a5348"]
    sched = "<h3>九日路线</h3>" + day_rows(days, bar, "daysheet")
    preread += sched
    ek, et, eb = tail[-1]
    tail[-1] = (ek, et, eb + sched)
    return dict(
        title="西双版纳 九日手册",
        short="西双版纳九日手册",
        file="banna.html",
        lede="自驾到景洪 · 返程经临沧、宜宾<br>植物园只玩 22 日 · 不走去过的城市",
        premise="本方案三条前提：① 返程经临沧、大理、西昌、宜宾，不进普洱、玉溪、昆明、贵阳；② 景洪只完整玩 22 日，23 日离开，27 日到家；③ 不去 3000 米以上。大理约 1980 米只住一夜。",
        meta="出发：重庆城区 · 纯电约 430 km · 2 大 1 小（2 岁）· 2026.12.19–12.27 · 住宿到店筛选",
        dates="2026.12.19 周六 — 12.27 周日（9 天）",
        toc=["02 行前必读", "03 地图与总表", "04–12 每日", "13 装备", "14 衣物", "15 充电", "16 住宿", "17 餐饮", "18 费用", "19 应急"],
        theme={
            "ink": "#162824", "paper": "#f3efe4", "gold": "#d7a15a", "accent": "#2c6b4a",
            "band": "#8d4034", "muted": "#5c675f", "card": "#fffdf8", "rule": "#e3d9c6",
            "bar": bar,
        },
        stats=[("9 天", "12/19–12/27"), ("3316 km", "含植物园来回"), ("约 1980 m", "大理只住一夜"), ("26/14℃", "景洪 22 日趋势")],
        preread=preread, master=master, days=days, nodes=nodes, segs=segs, ice=ice, tail=tail,
    )

def index():
    page = """<!DOCTYPE html>
<html lang="zh-CN"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>2026年12月南线亲子自驾</title>
<style>
body { font-family: "PingFang SC", "Noto Sans SC", sans-serif; margin: 0; background: #cfc6b8; color: #1c1915; }
main { max-width: 760px; margin: 0 auto; padding: 36px 18px 56px; }
.kicker { letter-spacing: .18em; font-size: 12px; color: #5c564c; }
h1 { font-size: 34px; margin: 8px 0 8px; font-weight: 650; }
p { line-height: 1.55; }
.row { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 18px; }
a.card { display: block; text-decoration: none; color: #f4f0e6; padding: 18px 16px 16px; min-height: 168px; }
a.card b { display: block; font-size: 22px; margin: 10px 0 6px; }
a.card span { display: block; font-size: 13px; line-height: 1.45; color: rgba(244,240,230,.86); }
.sea { background: #10293a; }
.forest { background: #162824; }
.bar { display: flex; height: 6px; gap: 3px; }
.bar i { flex: 1; display: block; }
.links { margin-top: 16px; font-size: 14px; }
.links a { color: #10293a; }
small { color: #5c564c; }
@media (max-width: 680px) { .row { grid-template-columns: 1fr; } }
</style>
</head><body><main>
<p class="kicker">2026.12.19–12.27 · 两位司机 · 2 岁 · 纯电 · 重庆城区出发</p>
<h1>南线两份九日手册</h1>
<p>行前、总表、每天的路线和时间、装备、衣物、充电、住宿、餐饮、费用、应急。公开版只写重庆城区。</p>
<div class="row">
<a class="card sea" href="beihai.html"><div class="bar"><i style="background:#1d7392"></i><i style="background:#3aa8a4"></i><i style="background:#e2b15c"></i><i style="background:#c47d3a"></i><i style="background:#3d6f90"></i></div><b>北海</b><span>去程 G75，返程经桂林、酉阳。银滩大约 12–17℃，有雨。</span></a>
<a class="card forest" href="banna.html"><div class="bar"><i style="background:#2c6b4a"></i><i style="background:#6d8f45"></i><i style="background:#d08a3a"></i><i style="background:#3a6278"></i><i style="background:#6a5348"></i></div><b>西双版纳</b><span>去程经贵阳、昆明。返程经临沧、大理、宜宾。景洪只玩 22 日。</span></a>
</div>
<p class="links"><a href="北海亲子9日手册.pdf">北海 PDF</a> · <a href="西双版纳亲子9日手册.pdf">西双版纳 PDF</a></p>
<p><small>天气与里程核对日 2026-12-10。空桩、封路、门票以出发当天为准。</small></p>
</main></body></html>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)

if __name__ == "__main__":
    render(beihai())
    render(banna())
    index()
