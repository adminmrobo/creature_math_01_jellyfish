# -*- coding: utf-8 -*-
"""첫 화면 '설계도' 절: 연구실 식구가 서명한 블루프린트 구조도 + 부품 번호와 맞춘 수학 원리 카드(움직이는 아이콘).
python3 build/blueprint.py   (저장소 맨 위에서 실행) — index.html의 <!--BP-->…<!--/BP--> 사이를 바꾼다.

다른 편에 옮길 때 바꿀 것은 맨 위 CONFIG와 drawing()(생물 그림) 두 군데뿐입니다.
- CONFIG["parts"]: 부품 번호마다 (이름, 수식 한 줄, 쉬운 말 한 줄, 장 파일, 아이콘 함수, 도면 위 지시점 x·y, 이름표 x·y)
- 움직임은 SVG 안의 <animate>(SMIL)로 넣고, '움직임 줄이기' 설정이면 스크립트가 모두 멈춘다.
"""
import html, math, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
INK, LINE, AMB, COR, LIL, GRN, CYN = "#ffffff", "#cfe6ff", "#f2b155", "#ff8fab", "#d6c2ff", "#8ef0b8", "#9fe0ff"

# ── 아이콘(96×64, 어두운 바탕 위 움직이는 그림) ─────────────────────────────
def ic_sphere():
    s = '<ellipse cx="48" cy="34" rx="30" ry="24" fill="none" stroke="#9fe0ff" stroke-width="1.2" opacity=".5"/>'
    for ry, y in ((5, 20), (8, 32), (6, 44)):
        s += f'<ellipse cx="48" cy="{y}" rx="{math.sqrt(max(0, 1 - ((y - 34) / 24) ** 2)) * 30:.1f}" ry="{ry}" fill="none" stroke="#9fe0ff" stroke-dasharray="1 4" stroke-linecap="round" stroke-width="2"/>'
    s += f'<circle r="3.5" fill="{AMB}"><animateMotion dur="3s" repeatCount="indefinite" path="M78 32 A30 8 0 1 1 18 32 A30 8 0 1 1 78 32"/></circle>'
    return s

def ic_rim():
    return ('<path d="M18 50 Q48 0 78 50" fill="none" stroke="#9fe0ff" stroke-width="1.5" opacity=".4"/>'
            f'<path d="M18 50 Q48 0 78 50" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 60"><animate attributeName="stroke-dashoffset" values="0;-70" dur="2.4s" repeatCount="indefinite"/></path>'
            '<circle cx="18" cy="50" r="5" fill="#fff"><animate attributeName="opacity" values=".3;1;.3" dur="2.4s" repeatCount="indefinite"/></circle>'
            '<circle cx="78" cy="50" r="5" fill="#fff"><animate attributeName="opacity" values=".3;1;.3" dur="2.4s" repeatCount="indefinite"/></circle>')

def ic_pulse():
    pts = []
    for k in range(81):
        t = k / 80 * 3.0; u = t % 1.5
        v = math.sin(math.pi / 2 * u / 0.18) if u < 0.18 else (math.exp(-(u - 0.18) / 0.6) - math.exp(-2.2)) / (1 - math.exp(-2.2))
        pts.append(f"{8 + k:.0f},{54 - v * 40:.1f}")
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{AMB}" stroke-width="2"/>'
            f'<line x1="8" y1="8" x2="8" y2="58" stroke="#fff" stroke-width="1.5"><animate attributeName="x1" values="8;88" dur="3s" repeatCount="indefinite"/><animate attributeName="x2" values="8;88" dur="3s" repeatCount="indefinite"/></line>')

def ic_swim():
    return ('<g><animateTransform attributeName="transform" type="translate" values="0 18;0 -4;0 -8;0 18" keyTimes="0;.15;.85;1" dur="3s" repeatCount="indefinite"/>'
            '<path d="M34 34 Q48 14 62 34 Z" fill="#9fe0ff"/><path d="M38 34 v10 M44 34 v12 M52 34 v12 M58 34 v10" stroke="#d6c2ff"/></g>'
            f'<path d="M84 52 V14" stroke="{GRN}" stroke-width="2"/><path d="M84 10 l-5 8 h10z" fill="{GRN}"/>')

def ic_tentacle():
    s = '<path d="M14 10 Q48 2 82 10" stroke="#9fe0ff" stroke-width="2.5" fill="none"/>'
    for j, x in enumerate((30, 48, 66)):
        beads = "".join(f'<circle cx="{x + math.sin(i * .6) * i * .5:.1f}" cy="{14 + i * 4.4:.1f}" r="{1.8 if i < 10 else 2.6}" fill="{LIL if i < 10 else COR}"/>' for i in range(11))
        s += f'<g>{beads}<animateTransform attributeName="transform" type="rotate" values="-8 {x} 12;8 {x} 12;-8 {x} 12" dur="2.6s" begin="-{j * .4}s" repeatCount="indefinite"/></g>'
    return s

def ic_persp():
    s = ""
    for j, (x, r) in enumerate(((22, 13), (52, 8), (76, 4.5))):
        s += (f'<g><path d="M{x - r} 36 Q{x} {36 - r * 2} {x + r} 36 Z" fill="#9fe0ff" opacity="{1 - j * .25}"/>'
              f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="1.5s" begin="-{j * .3}s" repeatCount="indefinite"/></g>')
    s += '<line x1="6" y1="52" x2="90" y2="40" stroke="#fff" opacity=".25"/><text x="48" y="60" font-size="8" fill="#cfe6ff" text-anchor="middle">1 ÷ 거리</text>'
    return s

def ic_glow():
    return ('<circle cx="34" cy="32" r="20" fill="url(#bpGlow)"><animate attributeName="r" values="10;22;10" dur="2.4s" repeatCount="indefinite"/></circle><circle cx="34" cy="32" r="3" fill="#fff"/>'
            + "".join(f'<rect x="{60 + i * 6}" y="{50 - h * 70:.1f}" width="4.5" height="{h * 70:.1f}" fill="{AMB}"/>' for i, h in enumerate((0.054, 0.244, 0.403, 0.244, 0.054))))

def ic_vortex():
    def sp(x, d, c):
        return (f'<g><circle cx="{x}" cy="34" r="12" fill="none" stroke="{c}" stroke-width="2.2" stroke-dasharray="56 20"/>'
                f'<circle cx="{x}" cy="34" r="5" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="20 12"/>'
                f'<path d="M{x + 12} 34 l-4 {-6 * d} l8 0z" fill="{c}"/>'
                f'<animateTransform attributeName="transform" type="rotate" values="0 {x} 34;{-360 * d} {x} 34" dur="2s" repeatCount="indefinite"/></g>')
    return (sp(26, -1, COR) + sp(70, 1, AMB) + '<circle cx="70" cy="34" r="19" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 3"/>'
            f'<text x="26" y="60" font-size="8" fill="{COR}" text-anchor="middle">−</text><text x="70" y="61" font-size="8" fill="{AMB}" text-anchor="middle">+</text>')

# ── 해파리 편 설정 ────────────────────────────────────────────────
CONFIG = dict(
    creature="해파리 봇", code="JB-01", view="측면 단면도", scale="1 : 10 (놀이용 값)", date="2026-12-21",
    designer=("시아", "img/cast/sia.webp"), reviewer=("박사", "img/cast/doctor.webp"), helper=("주판봇", "img/cast/jupanbot.webp"),
    note="숫자는 모두 놀이터와 같은 값입니다. 부품 번호를 누르면 아래 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("몸통 점 4,608개", "x = sin θ cos φ,  y = 0.82 cos θ", "두 각도로 점 하나의 자리를 정함", "ch01.html", ic_sphere, (330, 135), (175, 140)),
        ("테두리 빛", "밝기 = 0.12 + 1.5 (1 − 내적)^2.2", "정면은 어둡게, 가장자리는 밝게", "ch02.html", ic_rim, (588, 262), (770, 175)),
        ("박동기 1.5초", "u = t mod 1.5,  펴질 땐 e^(−u/0.6)", "0.18초에 오므리고 천천히 폄", "ch03.html", ic_pulse, (420, 118), (770, 70)),
        ("추진·물의 저항", "v ← (v + 밀기) × 0.98", "1/30초마다 속도의 98%만 남음", "ch04.html", ic_swim, (420, 30), (560, 30)),
        ("촉수 72마디", "다음 = 지금 + (지금 − 지난) × 0.985", "앞 마디를 따라가고 길이 0.044 고정", "ch05.html", ic_tentacle, (318, 420), (150, 455)),
        ("카메라 깊이", "화면 크기 = 1 ÷ 거리", "두 배 멀면 절반 크기", "ch06.html", ic_persp, (800, 452), (770, 395)),
        ("빛 번짐", "몫 e^(−x²/2σ²) ÷ 합", "밝은 점만 골라 은은하게 퍼뜨림", "ch07.html", ic_glow, (252, 262), (150, 260)),
        ("소용돌이 고리 배출", "∮ F·dr = ∬ (∇×F) dS", "둘레 한 바퀴 = 안쪽 회전의 합", "ch08.html", ic_vortex, (608, 330), (770, 295)),
    ],
)

def drawing():
    """해파리 봇 측면 단면(가장자리 가운데가 (420, 262)). 몸통은 1.5초마다 오므리고, 촉수는 흔들리고, 소용돌이 고리가 내려간다."""
    cx, cy = 420, 262
    rows = ""
    for t in (0.08, 0.16, 0.25, 0.34, 0.42):
        w = 180 - 360 * t; h = 295 * 2 * t * (1 - t)
        rows += f'<ellipse cx="0" cy="{-h:.1f}" rx="{w:.1f}" ry="{w * .16:.1f}" fill="none" stroke="{CYN}" stroke-width="2.6" stroke-dasharray="0.1 9" stroke-linecap="round" opacity=".9"/>'
    ribs = "".join(f'<path d="M0 -147 Q{x * .55:.0f} -120 {x} 0" fill="none" stroke="{AMB}" stroke-width="1" opacity=".6"/>' for x in (-150, -90, -30, 30, 90, 150))
    bell = (f'<path d="M-180 0 Q0 -295 180 0" fill="rgba(159,224,255,.10)" stroke="{INK}" stroke-width="2.4"/>{rows}{ribs}'
            + "".join(f'<path d="M{a} -{b} a7 5 0 1 1 14 0" fill="none" stroke="{COR}" stroke-width="2.5"/>' for a, b in ((-60, 110), (-20, 122), (20, 122), (60, 110)))
            + "".join(f'<circle cx="{x}" cy="1" r="3.2" fill="#fff"/>' for x in range(-176, 181, 16)))
    pulse = ('<animateTransform attributeName="transform" type="scale" values="1 1;0.86 1.07;1 1" keyTimes="0;0.12;1" '
             'calcMode="spline" keySplines=".3 0 .5 1;.2 0 .4 1" dur="1.5s" repeatCount="indefinite"/>')
    tent = ""
    for j, x in enumerate(range(-150, 151, 43)):
        beads = "".join(f'<circle cx="{x + math.sin(i * .35 + j) * i * .9:.1f}" cy="{8 + i * 9:.0f}" r="{2.3 if i < 27 else 3.4}" fill="{LIL if i < 27 else COR}"/>' for i in range(28))
        tent += f'<g>{beads}<animateTransform attributeName="transform" type="rotate" values="-4 {x} 0;4 {x} 0;-4 {x} 0" dur="3s" begin="-{j * .35:.2f}s" repeatCount="indefinite"/></g>'
    arms = "".join(f'<path d="M{x} 4 q12 30 -4 60 q-14 30 6 70" fill="none" stroke="{LIL}" stroke-width="5" stroke-linecap="round" opacity=".65"/>' for x in (-30, -10, 10, 30))
    def ring(x, d):
        return (f'<g opacity="0"><path d="M{x - 14} 40 A14 14 0 1 {d} {x} 54 A9 9 0 1 {d} {x + 7} 43" fill="none" stroke="{AMB if d else COR}" stroke-width="2.4"/>'
                f'<animateTransform attributeName="transform" type="translate" values="0 0;0 70" dur="1.5s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;.2;1" dur="1.5s" repeatCount="indefinite"/></g>')
    glow = f'<ellipse cx="0" cy="0" rx="200" ry="26" fill="url(#bpGlow)" opacity=".55"><animate attributeName="opacity" values=".25;.7;.25" dur="1.5s" repeatCount="indefinite"/></ellipse>'
    body = f'<g transform="translate({cx} {cy})">{glow}<g>{bell}{pulse}</g>{arms}{tent}{ring(-188, 0)}{ring(188, 1)}</g>'
    # 치수선
    dim = f'<g stroke="{LINE}" fill="{LINE}" font-size="15">'
    dim += f'<line x1="240" y1="300" x2="600" y2="300"/><path d="M240 300 l10 -5 v10z M600 300 l-10 -5 v10z"/><rect x="345" y="306" width="150" height="20" rx="4" fill="#0d3b66" stroke="none"/><text x="420" y="321" text-anchor="middle" stroke="none">지름 2.00 (반지름 1)</text>'
    dim += f'<line x1="640" y1="115" x2="640" y2="262" stroke-dasharray="5 4"/><path d="M640 115 l-5 10 h10z M640 262 l-5 -10 h10z"/><text x="648" y="196" stroke="none">높이 0.82</text>'
    dim += f'<line x1="205" y1="270" x2="205" y2="520"/><path d="M205 270 l-5 10 h10z M205 520 l-5 -10 h10z"/><text x="196" y="400" stroke="none" text-anchor="end">촉수 3.2</text><text x="196" y="418" stroke="none" text-anchor="end" font-size="12">72마디 × 0.044</text>'
    dim += '</g>'
    thrust = f'<path d="M420 92 V40" stroke="{GRN}" stroke-width="3"/><path d="M420 30 l-8 13 h16z" fill="{GRN}"/>'
    cam = (f'<g transform="translate(800 452)"><rect x="-22" y="-14" width="40" height="28" rx="4" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="-2" cy="0" r="8" fill="none" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M18 -8 l14 -8 v32 l-14 -8z" fill="none" stroke="{INK}" stroke-width="2"/></g>'
           f'<path d="M776 446 L610 300 M776 460 L610 520" stroke="{LINE}" stroke-dasharray="3 5" opacity=".6"/>')
    return body + dim + thrust + cam

def title_block(c):
    x, y, w, h = 610, 474, 330, 112
    d, r, hp = c["designer"], c["reviewer"], c["helper"]
    s = f'<g font-size="13" fill="{LINE}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0a2f52" stroke="{INK}" stroke-width="1.6"/>'
    s += f'<line x1="{x}" y1="{y + 34}" x2="{x + w}" y2="{y + 34}" stroke="{INK}"/><line x1="{x}" y1="{y + 74}" x2="{x + w}" y2="{y + 74}" stroke="{INK}"/><line x1="{x + 165}" y1="{y + 34}" x2="{x + 165}" y2="{y + h}" stroke="{INK}"/>'
    s += f'<text x="{x + 10}" y="{y + 23}" font-size="16" fill="#fff" font-weight="700">{E(c["creature"])} {E(c["code"])} · {E(c["view"])}</text>'
    s += f'<clipPath id="bpC1"><circle cx="{x + 24}" cy="{y + 54}" r="15"/></clipPath><image href="{d[1]}" x="{x + 9}" y="{y + 39}" width="30" height="30" clip-path="url(#bpC1)"/>'
    s += f'<text x="{x + 46}" y="{y + 50}">설계</text><text x="{x + 46}" y="{y + 68}" font-size="17" fill="#fff" font-style="italic" font-family="cursive">{E(d[0])}</text>'
    s += f'<clipPath id="bpC2"><circle cx="{x + 189}" cy="{y + 54}" r="15"/></clipPath><image href="{r[1]}" x="{x + 174}" y="{y + 39}" width="30" height="30" clip-path="url(#bpC2)"/>'
    s += f'<text x="{x + 211}" y="{y + 50}">검토</text><text x="{x + 211}" y="{y + 68}" font-size="17" fill="#fff" font-style="italic" font-family="cursive">{E(r[0])}</text>'
    s += f'<text x="{x + 10}" y="{y + 98}">척도 {E(c["scale"])}</text><text x="{x + 175}" y="{y + 92}">계산 {E(hp[0])}</text><text x="{x + 175}" y="{y + 106}">{E(c["date"])} · 부품 {len(c["parts"])}</text></g>'
    return s

def blueprint(c):
    grid = ('<defs><pattern id="bpS" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#ffffff" stroke-opacity=".06"/></pattern>'
            '<pattern id="bpL" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="url(#bpS)"/><path d="M100 0H0V100" fill="none" stroke="#ffffff" stroke-opacity=".13"/></pattern>'
            '<radialGradient id="bpGlow"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/><stop offset=".35" stop-color="#9fe0ff" stop-opacity=".5"/><stop offset="1" stop-color="#9fe0ff" stop-opacity="0"/></radialGradient></defs>')
    s = f'<rect width="960" height="600" fill="#0d3b66"/><rect width="960" height="600" fill="url(#bpL)"/><rect x="10" y="10" width="940" height="580" fill="none" stroke="{INK}" stroke-width="2"/><rect x="16" y="16" width="928" height="568" fill="none" stroke="{INK}" stroke-opacity=".4"/>'
    s += f'<text x="30" y="44" font-size="20" fill="#fff" font-weight="700">{E(c["creature"])} 설계도</text><text x="30" y="64" font-size="13" fill="{LINE}">도면 번호 {E(c["code"])} · {E(c["view"])}</text>'
    s += drawing()
    for k, (name, *_rest) in enumerate(c["parts"], 1):
        (px, py), (lx, ly) = _rest[-2], _rest[-1]
        s += (f'<a href="#part-{k}"><line x1="{px}" y1="{py}" x2="{lx}" y2="{ly}" stroke="{AMB}" stroke-width="1.4"/><circle cx="{px}" cy="{py}" r="4" fill="{AMB}"/>'
              f'<circle cx="{lx}" cy="{ly}" r="15" fill="#0d3b66" stroke="{AMB}" stroke-width="2"/><text x="{lx}" y="{ly + 5}" font-size="15" fill="#fff" text-anchor="middle" font-weight="700">{k}</text>'
              f'<text x="{lx + (21 if lx > 420 else -21)}" y="{ly + 5}" font-size="15" fill="#fff" text-anchor="{"start" if lx > 420 else "end"}">{E(name)}</text></a>')
    s += title_block(c)
    return f'<svg class="bp-draw" viewBox="0 0 960 600" role="img" aria-label="{E(c["creature"])} 설계도: 부품 {len(c["parts"])}개와 치수, 설계자 서명란">{grid}{s}</svg>'

def cards(c):
    out = []
    for k, (name, formula, easy, href, icon, *_r) in enumerate(c["parts"], 1):
        out.append(f'''<a class="bp-card" id="part-{k}" href="{href}"><svg viewBox="0 0 96 64" aria-hidden="true"><rect width="96" height="64" rx="8" fill="#0d3b66"/>{icon()}</svg>
<div><span class="bp-no">{k}</span><b>{E(name)}</b><code>{E(formula)}</code><small>{E(easy)} · {href[2:4].lstrip("0")}장 →</small></div></a>''')
    return "\n".join(out)

def section(c):
    d = c["designer"]
    return f'''<!--BP-->
  <h2 id="blueprint">{E(c["creature"])} 설계도 — {E(d[0])}가 그렸습니다</h2>
  <div class="bp-sign"><img src="{d[1]}" alt="{E(d[0])}" width="40" height="40"><p>{E(c["note"])}</p></div>
  <div class="bp-wrap">{blueprint(c)}</div>
  <p class="bp-swipe">← 폰에서는 도면을 옆으로 밀어 보세요 →</p>
  <h3 class="bp-h">부품별 수학 원리</h3>
  <div class="bp-cards">
{cards(c)}
  </div>
<!--/BP-->'''

CSS = '''<!--BPCSS--><style>
  .bp-sign { display:flex; gap:10px; align-items:center; margin:-2px 0 10px; } .bp-sign img { width:40px; height:40px; border-radius:50%; border:2px solid var(--line); object-fit:cover; }
  .bp-sign p { margin:0; font-size:13.5px; color:var(--sub); line-height:1.5; }
  .bp-wrap { overflow-x:auto; border-radius:14px; border:1px solid #0d3b66; background:#0d3b66; }
  .bp-draw { display:block; width:100%; min-width:900px; height:auto; font-family:'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif; }
  .bp-draw a:hover circle { fill:#f2b155; }
  .bp-swipe { display:none; font-size:12px; color:var(--sub); text-align:center; margin:6px 0 0; }
  @media (max-width:700px){ .bp-swipe { display:block; } }
  .bp-h { font-size:16px; margin:20px 0 10px; }
  .bp-cards { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; }
  @media (max-width:760px){ .bp-cards { grid-template-columns:repeat(2,minmax(0,1fr)); } }
  .bp-card { display:flex; flex-direction:column; gap:8px; border:1px solid var(--line); border-radius:12px; padding:10px; color:inherit; text-decoration:none; background:#fff; scroll-margin-top:20px; }
  .bp-card:target { border-color:#f2b155; box-shadow:0 0 0 3px #fdeedb; }
  .bp-card svg { width:100%; height:auto; display:block; border-radius:8px; }
  .bp-card div { display:flex; flex-direction:column; gap:3px; }
  .bp-no { align-self:flex-start; background:#0d3b66; color:#fff; border-radius:999px; font-size:11px; font-weight:700; padding:1px 8px; }
  .bp-card b { font-size:14px; } .bp-card code { font-size:11.5px; color:#2f6f9f; background:#eef5fb; border-radius:6px; padding:3px 6px; white-space:normal; }
  .bp-card small { font-size:12px; color:var(--sub); line-height:1.45; }
</style><!--/BPCSS-->'''

JS = '''<!--BPJS--><script>if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('.bp-draw, .bp-card svg').forEach(s => s.pauseAnimations && s.pauseAnimations());
document.querySelectorAll('.bp-wrap').forEach(w => { w.scrollLeft = (w.scrollWidth - w.clientWidth) / 2; });  // 폰: 도면 가운데(생물 그림)부터 보이게</script><!--/BPJS-->'''

if __name__ == "__main__":
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    if "<!--BP-->" not in s:   # 처음 한 번: 3줄 소개 상자 바로 다음, 목차 앞에 자리를 만든다
        s = s.replace("<!--TOC-->", "<!--BP--><!--/BP-->\n<!--TOC-->", 1)
    s = re.sub(r"<!--BP-->.*?<!--/BP-->", lambda m: section(CONFIG), s, flags=re.S)
    s = re.sub(r"<!--BPCSS-->.*?<!--/BPCSS-->\n?", "", s, flags=re.S)
    s = re.sub(r"<!--BPJS-->.*?<!--/BPJS-->\n?", "", s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1).replace("</body>", JS + "\n</body>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("wrote index.html 설계도 + 부품", len(CONFIG["parts"]))
