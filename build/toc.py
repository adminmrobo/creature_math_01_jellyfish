# -*- coding: utf-8 -*-
"""첫 화면(index.html) 목차를 그림 카드로 만든다: 장마다 미니 인포그래픽 + 질문하는 연구실 식구 얼굴 + 미리보기.
python3 build/toc.py   (저장소 맨 위에서 실행) — index.html의 <!--TOC-->…<!--/TOC--> 사이를 바꾼다."""
import html, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS
from refs import REFS, SHELF
E = html.escape
BG, CY, AM, CO, LI, WH, GR = "#0b1d2b", "#7fd3ff", "#f2b155", "#ff7a9c", "#c7a6ff", "#ffffff", "#7be0a8"

def svg(body, label):
    return f'<svg viewBox="0 0 160 110" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{E(label)}"><rect width="160" height="110" rx="10" fill="{BG}"/>{body}</svg>'

def g1():   # 구면좌표: 종 위 점 줄 + θ
    s = ""
    for i in range(1, 7):
        th = 1.72 * i / 6; r = math.sin(th) * 58; y = 78 - math.cos(th) * 50
        for j in range(16):
            ph = 2 * math.pi * j / 16; x = 80 + r * math.cos(ph); yy = y + r * math.sin(ph) * 0.22
            s += f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="1.6" fill="{CY if i != 4 else AM}" opacity="{0.55 + 0.45 * (math.sin(ph) > 0):.2f}"/>'
    s += f'<line x1="80" y1="28" x2="80" y2="80" stroke="#ffffff33" stroke-dasharray="3 3"/><path d="M80 44 A16 16 0 0 1 93 50" fill="none" stroke="{AM}" stroke-width="1.6"/>'
    s += f'<text x="96" y="46" font-size="11" fill="{AM}">θ</text>'
    return s

def g2():   # 가장자리 빛: 테두리가 밝은 종
    s = '<defs><radialGradient id="rim" cx="50%" cy="80%" r="60%"><stop offset="0" stop-color="#7fd3ff" stop-opacity=".08"/><stop offset=".75" stop-color="#7fd3ff" stop-opacity=".35"/><stop offset="1" stop-color="#ffffff" stop-opacity=".95"/></radialGradient></defs>'
    s += '<path d="M24 82 Q80 -6 136 82 Z" fill="url(#rim)"/><path d="M24 82 Q80 -6 136 82" fill="none" stroke="#fff" stroke-width="2.5"/>'
    s += f'<text x="80" y="100" font-size="10" fill="#8ea6b8" text-anchor="middle">정면 0.12 · 테두리 1.04</text>'
    return s

def g3():   # 박동: 빠르게 오르고 천천히 내려오는 곡선 세 번
    pts = []
    for k in range(141):
        t = k / 140 * 4.5; u = t % 1.5
        v = math.sin(math.pi / 2 * u / 0.18) if u < 0.18 else (math.exp(-(u - 0.18) / 0.6) - math.exp(-1.32 / 0.6)) / (1 - math.exp(-1.32 / 0.6))
        pts.append(f"{12 + k:.1f},{84 - v * 56:.1f}")
    s = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{AM}" stroke-width="2.4"/>'
    s += ''.join(f'<line x1="{12 + 140 * i / 3:.1f}" y1="20" x2="{12 + 140 * i / 3:.1f}" y2="90" stroke="#ffffff22"/>' for i in range(1, 3))
    s += f'<text x="80" y="102" font-size="10" fill="#8ea6b8" text-anchor="middle">1.5초마다 다시</text>'
    return s

def g4():   # 감쇠 운동: 계단처럼 오르는 높이 + 위 화살표
    v = y = 0.0; pts = []
    for i in range(180):
        t = i / 30
        if t % 1.5 < 0.18: v += 2.6 / 30
        v *= 0.98; v -= 0.1 / 30; y += v / 30
        pts.append(f"{14 + i * 0.75:.1f},{90 - y * 30:.1f}")
    s = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CY}" stroke-width="2.4"/>'
    s += f'<path d="M140 30 l-7 10 h14z" fill="{GR}"/><line x1="140" y1="40" x2="140" y2="62" stroke="{GR}" stroke-width="2"/>'
    s += f'<text x="60" y="24" font-size="10" fill="#8ea6b8">밀고 · 깎이고</text>'
    return s

def g5():   # 촉수: 구슬 사슬
    s = f'<path d="M30 20 Q80 4 130 20" fill="none" stroke="{CY}" stroke-width="3"/>'
    for k, x0 in enumerate((48, 80, 112)):
        for i in range(12):
            x = x0 + math.sin(i * 0.55 + k) * (2 + i * 0.9); y = 24 + i * 6.4
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.4 if i < 11 else 3.2}" fill="{LI if i < 11 else CO}"/>'
    return s

def g6():   # 원근: 멀수록 작아지는 해파리 셋
    s = '<line x1="10" y1="92" x2="150" y2="40" stroke="#ffffff22"/><line x1="10" y1="60" x2="150" y2="40" stroke="#ffffff22"/>'
    for x, r, o in ((34, 20, 1), (82, 11, .7), (118, 6, .45)):
        s += f'<path d="M{x - r} {66 - r * 0.2} Q{x} {66 - r * 1.9} {x + r} {66 - r * 0.2} Z" fill="{CY}" opacity="{o}"/>'
        s += ''.join(f'<line x1="{x - r * 0.6 + j * r * 0.4:.1f}" y1="{66 - r * 0.2:.1f}" x2="{x - r * 0.6 + j * r * 0.4:.1f}" y2="{66 + r * 0.9:.1f}" stroke="{LI}" opacity="{o}"/>' for j in range(4))
    s += f'<text x="80" y="102" font-size="10" fill="#8ea6b8" text-anchor="middle">거리 2배 → 크기 절반</text>'
    return s

def g7():   # 빛 번짐: 막대 몫 + 빛 점
    s = '<defs><radialGradient id="glow"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#7fd3ff" stop-opacity=".7"/><stop offset="1" stop-color="#7fd3ff" stop-opacity="0"/></radialGradient></defs>'
    s += '<circle cx="42" cy="50" r="30" fill="url(#glow)"/><circle cx="42" cy="50" r="4" fill="#fff"/>'
    for i, h in enumerate((0.054, 0.244, 0.403, 0.244, 0.054)):
        s += f'<rect x="{88 + i * 12}" y="{80 - h * 140:.1f}" width="9" height="{h * 140:.1f}" fill="{AM}"/>'
    s += f'<text x="113" y="96" font-size="10" fill="#8ea6b8" text-anchor="middle">합 = 1</text>'
    return s

def g8():   # 소용돌이: 반대로 도는 두 심과 고리
    s = f'<path d="M30 40 Q80 -4 130 40" fill="none" stroke="{CY}" stroke-width="3" opacity=".6"/>'
    for x, c, sw in ((40, CO, 0), (120, AM, 1)):
        s += f'<circle cx="{x}" cy="62" r="9" fill="{c}" opacity=".3"/><path d="M{x - 14} 62 A14 14 0 1 {sw} {x} 76" fill="none" stroke="{c}" stroke-width="2"/>'
    s += f'<circle cx="120" cy="62" r="22" fill="none" stroke="#fff" stroke-width="2"/><circle cx="142" cy="62" r="3.5" fill="{GR}"/>'
    s += f'<text x="120" y="100" font-size="10" fill="{AM}" text-anchor="middle">+2.827</text><text x="40" y="100" font-size="10" fill="{CO}" text-anchor="middle">−2.827</text>'
    return s

ART = {1: g1, 2: g2, 3: g3, 4: g4, 5: g5, 6: g6, 7: g7, 8: g8}
CONCEPT = {1: "구면좌표 · 삼각함수", 2: "내적 · 거듭제곱", 3: "나머지 연산 · 지수 감쇠", 4: "감쇠 운동", 5: "베를레 적분 · 거리 고정", 6: "원근 투영", 7: "가우시안 흐림 · 정규화", 8: "순환 · 회전도 · 스토크스 정리"}

def card(c):
    who = CAST[c["math"]["who"]]
    t = c["title"].split(" — ")
    bonus = ' <span class="bonus">보너스</span>' if c["num"] == 8 else ""
    return f'''<a class="toc-card" href="{c['slug']}.html">
  <div class="art">{svg(ART[c['num']](), c['title'] + ' 미리보기 그림')}</div>
  <div class="txt">
    <div class="no">{c['num']}장 · {E(c['short'])}{bonus}</div>
    <h3>{E(t[0])}</h3>
    <div class="chip">{E(CONCEPT[c['num']])}</div>
    <p>{E(c['three'][0])}</p>
    <div class="ask"><img src="{who[1]}" alt="{who[0]}" width="36" height="36" loading="lazy"><span><b>{who[0]}</b> {E(c['math']['q'])}</span></div>
  </div>
</a>'''

def extra(href, img_list, title, sub, thumb=None):
    faces = "".join(f'<img src="{CAST[k][1]}" alt="{CAST[k][0]}" width="36" height="36" loading="lazy">' for k in img_list)
    th = f'<img class="thumb" src="{thumb}" alt="" loading="lazy">' if thumb else ""
    return f'<a class="toc-extra" href="{href}">{th}<div><h3>{E(title)}</h3><p>{E(sub)}</p><div class="faces">{faces}</div></div></a>'

def study():
    rows = "".join(f'<tr><td><a href="{c["slug"]}.html">{c["num"]}장 {E(c["short"])}</a></td><td>' + "<br>".join(f'<a href="{u}">{E(t)}</a> <span class="sub">· <a href="{SHELF[sh]}">ahnboat.xyz</a></span>' for t, u, why, sh in REFS[c["num"]]) + '</td></tr>' for c in CHAPTERS if c["num"] in REFS)
    return f'''  <h3 class="study-h" id="study">참고 학습 — 같이 읽으면 좋은 연구실 해설</h3>
  <p class="toc-lead">장마다 더 깊이 볼 수 있는 adminmrobo.github.io의 다른 해설과, 그 해설이 꽂힌 ahnboat.xyz 연구실 서가입니다.</p>
  <table class="study">{rows}</table>'''

def toc():
    cards = "\n".join(card(c) for c in CHAPTERS)
    ex = extra("practice/", ["doctor", "bot", "fly"], "마지막 장 · 실전 연습장", "수족관 연출실 · 케이블 공장 · 관람창 설계실, 미션 9개", "img/cover_jellyfish.webp") \
       + extra("playground.html", ["haru", "sia", "moa"], "3D 놀이터", "여덟 가지 값을 한꺼번에 바꿔 보기 · 1·10·40마리", "img/preview_swarm.webp")
    ws = " · ".join(f'<a href="worksheet/{c["slug"]}.html">{c["num"]}장</a>' for c in CHAPTERS)
    return f'''<!--TOC-->
  <h2 id="toc">목차 — 해파리 속 수학 일곱 가지 + 보너스</h2>
  <p class="toc-lead">카드를 누르면 그 장으로 갑니다. 그림은 그 장의 실험을 줄인 모습이고, 아래 얼굴은 그 장에서 대신 질문하는 연구실 식구입니다.</p>
  <div class="toc-grid">
{cards}
  </div>
  <div class="toc-extras">{ex}</div>
{study()}
  <p class="toc-ws"><b>수업 자료</b> 인쇄용 활동지 {ws} · <a href="https://github.com/adminmrobo/creature_math_01_jellyfish/tree/main/python/notebooks">Colab 노트북</a> · <a href="python/check_ai.py">AI 코드 검사기</a></p>
<!--/TOC-->'''

CSS = '''<!--TOCCSS--><style>
  .toc-lead { font-size:14px; color:var(--sub); margin:-4px 0 12px; }
  .toc-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; }
  @media (max-width:640px){ .toc-grid { grid-template-columns:1fr; } }
  .toc-card { display:flex; flex-direction:column; border:1px solid var(--line); border-radius:14px; overflow:hidden; color:inherit; text-decoration:none; background:#fff; transition:transform .15s, box-shadow .15s; }
  .toc-card:hover { transform:translateY(-2px); box-shadow:0 6px 18px rgba(27,36,48,.08); }
  .toc-card .art { background:#0b1d2b; height:128px; }
  .toc-card .art svg { display:block; width:100%; height:100%; }
  .toc-card .txt { padding:12px 14px 14px; display:flex; flex-direction:column; gap:6px; flex:1; }
  .toc-card .no { font-size:12px; color:var(--accent); font-weight:700; }
  .toc-card .bonus { background:#fdeedb; color:#b8741b; border-radius:6px; padding:1px 6px; margin-left:4px; }
  .toc-card h3 { font-size:16px; margin:0; line-height:1.4; }
  .toc-card .chip { align-self:flex-start; font-size:12px; background:#eef5fb; color:#2f6f9f; border-radius:999px; padding:2px 10px; }
  .toc-card p { font-size:13px; color:var(--sub); margin:0; line-height:1.55; }
  .toc-card .ask { display:flex; gap:8px; align-items:flex-start; margin-top:auto; padding-top:6px; font-size:12.5px; line-height:1.5; color:var(--ink); }
  .toc-card .ask img, .toc-extra .faces img { width:36px; height:36px; border-radius:50%; border:2px solid var(--line); object-fit:cover; flex:none; background:#fff; }
  .toc-card .ask span { background:#fffaf2; border:1px solid #f1e0c4; border-radius:4px 12px 12px 12px; padding:5px 9px; }
  .toc-extras { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; margin-top:14px; }
  @media (max-width:640px){ .toc-extras { grid-template-columns:1fr; } }
  .toc-extra { display:flex; gap:12px; align-items:center; border:1px solid var(--line); border-radius:14px; padding:10px; color:inherit; text-decoration:none; background:#f6f8fb; }
  .toc-extra .thumb { width:96px; height:72px; object-fit:cover; border-radius:10px; flex:none; }
  .toc-extra h3 { font-size:15px; margin:0 0 2px; } .toc-extra p { font-size:12.5px; color:var(--sub); margin:0 0 6px; }
  .toc-extra .faces { display:flex; gap:4px; }
  .toc-ws { font-size:13px; color:var(--sub); margin-top:12px; }
  .study-h { font-size:16px; margin:26px 0 6px; } table.study td { font-size:13.5px; vertical-align:top; } table.study td:first-child { white-space:nowrap; width:1%; padding-right:14px; } table.study .sub { color:var(--sub); font-size:12px; }
</style><!--/TOCCSS-->'''

if __name__ == "__main__":
    p = os.path.join(ROOT, "index.html"); s = open(p, encoding="utf-8").read()
    if "<!--TOC-->" not in s:   # 처음 한 번: 예전 표 목차를 표식으로 바꾼다
        a = s.index('  <h2 id="toc">'); b = s.index("</table>", a) + len("</table>")
        s = s[:a] + "<!--TOC--><!--/TOC-->" + s[b:]
    s = re.sub(r"<!--TOC-->.*?<!--/TOC-->", lambda m: toc(), s, flags=re.S)
    s = re.sub(r"<!--TOCCSS-->.*?<!--/TOCCSS-->\n?", "", s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("wrote index.html 목차 카드", len(CHAPTERS))
