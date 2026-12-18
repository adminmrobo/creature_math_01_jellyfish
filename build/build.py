# -*- coding: utf-8 -*-
"""장 페이지 7개(ch01~ch07.html)와 꾸러미(data/ontology.json)를 만든다.
python3 build/build.py   (저장소 맨 위에서 실행)
- 파이썬 코드 본문과 실행 결과(출력)는 python/ 폴더의 스크립트를 실제로 돌려서 넣는다."""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS, MORE_QUIZ

SITE = "https://adminmrobo.github.io/creature_math_01_jellyfish/"
AUTHOR = "안상선"
E = html.escape

def run_py(name):
    d = tempfile.mkdtemp()
    shutil.copy(os.path.join(ROOT, "python", name), d)
    r = subprocess.run([sys.executable, name], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: raise SystemExit(f"{name} 실행 실패\n{r.stderr}")
    return r.stdout.strip()

def say(lines):
    out = []
    for k, t in lines:
        name, img, cls = CAST[k]
        out.append(f'<div class="say {cls}"><img src="{img}" alt="{name}" width="52" height="52"><div class="b"><span class="who">{name}</span>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def nav(cur):
    items = ['<a href="index.html">처음</a>'] + [f'<a href="{c["slug"]}.html"{" class=on" if c["num"] == cur else ""}>{c["num"]} {c["short"]}</a>' for c in CHAPTERS] + ['<a href="practice/">마지막 장 연습장</a>', '<a href="playground.html">놀이터</a>']
    return '<nav class="topnav" aria-label="장 목록">' + "".join(items) + "</nav>"

def chmap(cur):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<span class="{"on" if c["num"] == cur else ""}">{c["num"]} {c["short"]}</span>')
    return '<div class="map" aria-label="전체 지도">' + '<i>→</i>'.join(parts) + "</div>"

def page(c):
    m, w = c["math"], c["why"]
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read()
    out = run_py(c["py"])
    prev_c = next((x for x in CHAPTERS if x["num"] == c["num"] - 1), None)
    next_c = next((x for x in CHAPTERS if x["num"] == c["num"] + 1), None)
    asker = CAST[m["who"]]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": c["title"], "inLanguage": "ko",
          "author": {"@type": "Person", "name": AUTHOR}, "isPartOf": {"@type": "CreativeWorkSeries", "name": "해파리 수학 연구실"},
          "teaches": [k for k, _ in c["kg"]], "url": SITE + c["slug"] + ".html"}
    pager = '<div class="pager">' + (f'<a href="{prev_c["slug"]}.html"><small>← 앞 장</small>{prev_c["num"]}장 {E(prev_c["short"])}</a>' if prev_c else '<a href="index.html"><small>← 처음으로</small>해파리 수학 연구실</a>') \
            + (f'<a class="next" href="{next_c["slug"]}.html"><small>다음 장 →</small>{next_c["num"]}장 {E(next_c["short"])}</a>' if next_c else '<a class="next" href="practice/"><small>마지막 장 →</small>실전 연습장</a>') + "</div>"
    quizzes = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    def qhtml(k, q):
        opts = "".join(f'<button class="opt" data-ok="{1 if ok else 0}">{E(t)}</button>' for t, ok in q["opts"])
        return f'<div class="quiz" data-right="{E(q["right"])}" data-wrong="{E(q["wrong"])}"><b>질문 {k}. {E(q["q"])}</b><div class="opts">{opts}</div><div class="fb" aria-live="polite"></div></div>'
    quiz_html = "".join(qhtml(k + 1, q) for k, q in enumerate(quizzes))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['num']}장 {E(c['title'])} · 해파리 수학 연구실</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="description" content="{E(c['three'][0])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="{c['num']}장 {E(c['title'])}">
<meta property="og:description" content="{E(c['three'][0])}">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<link rel="icon" href="img/favicon.svg">
<meta property="og:type" content="article">
<link rel="stylesheet" href="css/lab.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main>
{nav(c['num'])}
<div class="kicker">해파리 수학 연구실 · {c['num']}장</div>
<h1>{E(c['title'])}</h1>
<figure class="hero"><img src="{c['scene'][0]}" alt="{E(c['scene'][1])}" width="1200" height="675"><figcaption>{E(c['scene'][1])}</figcaption></figure>

<div class="three">
  <h3>처음 오신 분께 — 이 장을 3줄로</h3>
  <ol><li><b>무엇을:</b> {E(c['three'][0])}</li><li><b>왜 중요한가:</b> {E(c['three'][1])}</li><li><b>현장에서는:</b> {E(c['three'][2])}</li></ol>
  <p class="note">코드와 수식을 몰라도 됩니다. 파이썬 코드는 맨 아래 접기 상자에 있습니다.</p>
  {chmap(c['num'])}
</div>

<section class="step" id="situation">
  <h2>① 상황 — 오늘의 질문</h2>
  {say(c['open_talk'])}
</section>

<section class="step" id="why">
  <h2>② 왜 이 방법을 쓰나</h2>
  <div class="pair">
    <div class="box why">
      <h3>왜 이 방법을 쓰나</h3>
      <p><b>문제 상황</b> — {E(w['problem'])}</p>
      <p><b>앞 방법의 한계</b> — {E(w['limit'])}</p>
      <p><b>해법</b> — {E(w['fix'])}</p>
      <div class="easy"><b>쉽게 말하면</b> {E(w['easy'])}</div>
    </div>
    <div class="box math">
      <h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>
      <div class="qa"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['q'])}</div></div>
      <p class="school">{E(m['school'])}</p>
      <div class="formula">{E(m['formula'])}</div>
      <table class="parts"><tr><th>조각</th><th>읽는 법과 뜻</th></tr>{''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in m['parts'])}</table>
      <h3 style="margin-top:12px">숫자로 한 번 해 보기</h3>
      <ul class="calc">{''.join(f'<li>{x}</li>' for x in m['calc'])}</ul>
      <div class="qa" style="margin-top:12px"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['after'])}</div></div>
    </div>
  </div>
  <p class="relax">여기서 한 번 멈춰도 괜찮아요. 위 계산은 아래 실험 패널과 파이썬 코드에서 똑같은 값으로 다시 나옵니다.</p>
</section>

<section class="step" id="diagram">
  <h2>③ 그림으로 보기</h2>
  <figure class="diagram">{c['diagram']}<figcaption>{E(c['diagram_cap'])}</figcaption></figure>
</section>

<section class="step" id="experiment">
  <h2>④ 직접 움직여 보기</h2>
  {say(c['pre_talk'])}
  <div id="anim" data-hint="{E(c['anim_hint'])}" data-alt="{E(c['title'])} 실험 애니메이션"></div>
  <a class="playlink" href="playground.html?{c['playq']}">3D 놀이터에서 이 값 바꿔 보기 →</a>
  <details class="fold"><summary>15초 쇼츠로 다시 보기 <span class="sub">video/shorts/short_ch{c['num']}.mp4</span></summary><div class="in">
    <video src="video/shorts/short_ch{c['num']}.mp4" controls playsinline preload="none" style="width:100%;max-width:300px;display:block;margin:0 auto;border-radius:12px;border:1px solid var(--line)" aria-label="{c['num']}장 15초 쇼츠: 질문, 실험 화면, 숫자 자막 세 개"></video>
  </div></details>
</section>

<section class="step" id="meaning">
  <h2>⑤ 이 숫자가 뜻하는 것</h2>
  <div class="cols"><div><h3>일상으로 치면</h3><p>{E(c['daily'])}</p></div><div><h3>현장에서는</h3><p>{E(c['field'])}</p></div></div>
  <div class="limit"><h3>이 방법의 한계 — 여기서는 단순하게 봤어요</h3><p>{E(c['limit'])}</p></div>
</section>

<section class="step" id="python">
  <h2>⑥ 파이썬으로 같은 값 확인하기</h2>
  <p>아래 코드는 이 장의 계산을 그대로 옮긴 것입니다. 실제로 실행한 출력과 그림을 함께 실었습니다.</p>
  <details class="fold"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다) <span class="sub">python/{c['py']}</span></summary><div class="in">
    <table class="parts"><tr><th>코드 한 줄</th><th>뜻</th></tr>{''.join(f'<tr><td><code>{E(a)}</code></td><td>{E(b)}</td></tr>' for a, b in c['pyline'])}</table>
    <pre class="code"><code>{E(code)}</code></pre>
    <h3>실행하면 나오는 출력</h3>
    <div class="out">{E(out)}</div>
  </div></details>
  <figure class="result"><img src="{c['pyimg']}" alt="{E(c['title'])} 파이썬 실행 결과 그래프" loading="lazy"><figcaption class="kicker">python/{c['py']} 실행 결과</figcaption></figure>
</section>

<section class="step" id="prompt">
  <h2>⑦ 이 코드를 AI에게 만들게 하려면</h2>
  <div class="prompt"><h3>코드를 만드는 프롬프트</h3><button class="btn copy">프롬프트 복사</button><pre>{E(c['prompt'])}</pre></div>
  <div class="aicheck"><h3>AI 판단 코너 — AI가 낸 코드에서 이것부터 확인하세요</h3><ol>{''.join(f'<li>{E(x)}</li>' for x in c['aicheck'])}</ol>
  <p class="kicker" style="margin:8px 0 0">AI가 낸 결과도 같은 숫자가 나오는지 위 '숫자로 한 번 해 보기'와 맞춰 보세요.</p></div>
</section>

<section class="step" id="quiz">
  <h2>⑧ 확인 질문</h2>
  {quiz_html}
  {say([('doctor', c['close'])])}
</section>

{pager}

<section id="kg" aria-label="지식 색인">
  <h3>지식 색인</h3>
  <dl>{''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in c['kg'])}</dl>
  <p class="kicker">모든 장의 개념과 관계는 <a href="index.html#export">처음 페이지의 꾸러미</a>에서 받을 수 있습니다.</p>
</section>

<footer class="foot">글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · 그림: GPT 이미지 · 엔진 <a href="js/jelly-core.js">jelly-core.js</a></footer>
</main>
<script type="module">
import {{ initPage }} from './js/chapter.js';
import {{ mount }} from './js/anim/{c['slug']}.js';
initPage(); mount(document.getElementById('anim'));
</script>
</body>
</html>
"""

def ontology():
    nodes, edges = [], []
    for c in CHAPTERS:
        cid = f"ch{c['num']:02d}"
        nodes.append({"id": cid, "type": "Chapter", "label": f"{c['num']}장 {c['title']}", "url": SITE + c["slug"] + ".html"})
        for k, d in c["kg"]:
            nodes.append({"id": k, "type": "Concept", "label": k, "definition": d})
            edges.append({"from": cid, "to": k, "rel": "teaches"})
        if c["num"] > 1: edges.append({"from": f"ch{c['num']-1:02d}", "to": cid, "rel": "leadsTo"})
    edges += [{"from": "주기 함수", "to": "감쇠 운동", "rel": "drives"}, {"from": "감쇠 운동", "to": "베를레 적분", "rel": "drives"},
              {"from": "구면좌표", "to": "내적", "rel": "providesNormalFor"}, {"from": "원근 투영", "to": "연무", "rel": "distinctFrom"}]
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen: seen.add(n["id"]); uniq.append(n)
    return {"series": "해파리 수학 연구실 (creature_math_01_jellyfish)", "author": AUTHOR, "url": SITE, "language": "ko",
            "nodes": uniq, "edges": edges,
            "bibliography": [
                {"title": "Computer \"Experiments\" on Classical Fluids. I. Thermodynamical Properties of Lennard-Jones Molecules", "note": "Verlet, L. (1967), Physical Review 159, 98–103 — 베를레 적분"},
                {"title": "Three.js UnrealBloomPass", "note": "빛 번짐 구현, MIT License"},
                {"title": "영감", "note": "volkhv glyphs 크리에이티브 코딩 영상(점으로 된 해파리). 원리만 참고, 코드·디자인은 새로 작성"}]}

if __name__ == "__main__":
    for c in CHAPTERS:
        with open(os.path.join(ROOT, c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(page(c))
        print("wrote", c["slug"] + ".html")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "ontology.json"), "w", encoding="utf-8") as f: json.dump(ontology(), f, ensure_ascii=False, indent=1)
    print("wrote data/ontology.json")
