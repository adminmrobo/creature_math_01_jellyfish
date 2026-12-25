**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_01_jellyfish · 해파리 수학 연구실

> 숫자와 한글 자모로 만든 해파리가 헤엄칩니다. 코드 한 줄마다 어떤 수학이 들어 있는지, 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

![연구실 식구 표지](img/cover_jellyfish.webp)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## 지금 들어 있는 것 (1단계)

| 파일 | 하는 일 |
|---|---|
| `playground.html` | 3D 놀이터 — 마우스로 돌려 보고, 오른쪽 값으로 박동·헤엄·촉수·빛을 바꿔 보기 |
| `js/jelly-core.js` | 해파리 엔진 — 계산만 담당 (그리기와 분리되어 해설 페이지·영상이 같은 식을 씀) |
| `js/jelly-render.js` | Three.js로 점마다 글자를 찍고, 가장자리 빛과 빛 번짐을 입힘 |
| `js/vendor/three/` | Three.js r187 (MIT) — 인터넷 연결 없이도 열리도록 함께 넣음 |

몸통은 숫자 0~9, 촉수는 자음, 입팔은 모음으로 되어 있습니다. 가까이 가 보면 보입니다.

![가까이 보기](img/preview_zoom.webp)

## 해파리 속 수학 (해설 페이지의 7개 장 + 보너스 1장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `rings`, `ribs` | 위에서 아래 36줄 × 둘레 128개 = 4,608개의 점 자리 | 구면좌표 |
| 2 | `fresnel` | 가장자리일수록 밝게 | 내적, 거듭제곱 |
| 3 | `period`, `fast`, `slow` | 1.5초마다 0.18초 만에 오므리고 천천히 폄 | 나머지 연산, 지수 감쇠 |
| 4 | `thrust`, `water` | 오므릴 때 밀고, 1/30초마다 속도의 98%만 남음 | 감쇠 운동 |
| 5 | `tentSegs`, `drag` | 점 72개 촉수가 앞 점을 따라감 | 베를레 적분, 거리 고정 |
| 6 | `depth` | 멀수록 작고 흐리게 | 원근 투영 |
| 7 | `glow` | 은은한 빛 번짐 | 가우시안 흐림 |
| 8 (보너스) | (실험 패널) | 오므릴 때 갓 가장자리에 남는 소용돌이 고리의 세기 | 순환, 회전도, 스토크스 정리 |

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

주소 뒤에 `?n=40`을 붙이면 40마리 군무로 시작합니다.

## 구성

1. ✅ 엔진 + 3D 놀이터 (`playground.html`, 주소로 값 미리 정하기 `?drag=0.9`)
2. ✅ 해설 7개 장 (`ch01.html` ~ `ch07.html`)과 보너스 8장 소용돌이 고리·스토크스 정리 (`ch08.html`) — 다이어그램·실험 애니메이션·숫자로 한 번·파이썬 코드(`python/`)·코드를 만드는 프롬프트·AI 판단 코너
3. ✅ 마지막 장 실전 연습장 (`practice/`) — 수족관 연출실·케이블 공장·관람창 설계실, 미션 9개
4. ✅ 영상
   - `video/jelly_build.mp4` — 40초 세로, 코드 한 줄마다 완성되는 해파리 (`video/render.html`)
   - `video/shorts/short_ch1~8.mp4` — 장별 15초 쇼츠 (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 초파리의 NG 모음 30초 (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — 가로 30초 시네마틱 (`video/cinematic.html`)
   - `video/en/` — 위 영상 10편의 영어판 (영상 페이지 주소에 `&lang=en` / `?lang=en`)
5. ✅ 수업 자료
   - `worksheet/ch01~08.html` — 인쇄용 활동지(질문 3개, 실험 기록표, AI 결과 확인표, 교사용 답)
   - `python/notebooks/*.ipynb` — Colab에서 설치 없이 실행 (장 페이지 ⑥의 링크). 그래프 제목·축·범례는 한글 글꼴 없이도 보이도록 영어
   - `python/check_ai.py` — 프롬프트로 AI가 만든 코드를 실행해 기준값과 대조: `python check_ai.py ch03 ai.py`
6. 지식 색인·꾸러미 `data/ontology.json`(서지 포함), 페이지 빌드 `python3 build/build.py`

영감: volkhv glyphs의 크리에이티브 코딩 영상(점으로 된 해파리가 코드 한 줄마다 완성되는 구성). 원리만 참고했고, 코드·디자인·글자 구성(숫자·한글 자모)은 이 저장소에서 새로 만들었습니다.

## 그림

`img/`의 표지와 장면 그림 4장은 GPT 이미지 API로 만들었습니다(요청 목록 `img/jobs/gpt_jobs_r1.jsonl`, 해파리 봇 설정 시트 `img/refs/ref_jellybot_sheet.png`). 연구실 공통 수위 기준을 따랐습니다.

---

<a id="en"></a>

# creature_math_01_jellyfish · Jellyfish Math Lab

> A jellyfish made of numbers and Korean jamo swims about. This is lab content where you check, while changing the values yourself, what math is in each line of code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · Ahn Sangsun

![Lab crew cover](img/cover_jellyfish.webp)

## Language

This series is available in the original Korean and 6 foreign-language editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Append `?lang=en` to the address to open it directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## What's included now (stage 1)

| Files | What it does |
|---|---|
| `playground.html` | 3D playground — rotate with the mouse and change beat, swimming, tentacles, and light with the values on the right |
| `js/jelly-core.js` | Jellyfish engine — handles only the calculation (separate from drawing, so explanation pages and videos use the same formulas) |
| `js/jelly-render.js` | Draws letters per point with Three.js, and applies edge glow and light bleed |
| `js/vendor/three/` | Three.js r187 (MIT) — bundled so it opens even without an internet connection |

The body is made of digits 0–9, the tentacles of consonants, and the mouth arms of vowels. Look closely and you'll see them.

![Close-up view](img/preview_zoom.webp)

## The math inside the jellyfish (7 chapters on the explanation pages + 1 bonus chapter)

| Ch. | Name inside the engine | What it does | Math |
|---|---|---|---|
| 1 | `rings`, `ribs` | From the top down, 36 rings × 128 around = 4,608 point positions | Spherical coordinates |
| 2 | `fresnel` | Brighter toward the edge | Dot product, exponent |
| 3 | `period`, `fast`, `slow` | Contracts in 0.18 s every 1.5 s, then slowly reopens | Modulo, exponential decay |
| 4 | `thrust`, `water` | Pushed upward when contracting, only 98% of speed remains every 1/30 s | Damped motion |
| 5 | `tentSegs`, `drag` | The 72-point tentacle, each point follows the one before it | Verlet integration, fixed distance |
| 6 | `depth` | Smaller and fainter with distance | Perspective projection |
| 7 | `glow` | Soft light bleed | Gaussian blur |
| 8 (bonus) | (experiment panel) | The strength of the vortex ring left at the bell's edge when it contracts | Circulation, vorticity, Stokes' theorem |

## Open it directly

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

Add `?n=40` to the address to start with a 40-jellyfish swarm.

## Contents

1. ✅ Engine + 3D playground (`playground.html`; preset values by address, e.g. `?drag=0.9`)
2. ✅ 7 explanation chapters (`ch01.html` to `ch07.html`) and bonus chapter 8 on vortex rings and Stokes' theorem (`ch08.html`) — diagrams, experiment animations, one-time calculations by number, Python code (`python/`), prompts for writing code, and an AI judgment corner
3. ✅ Final practice room (`practice/`) — aquarium staging room, cable factory, viewing window design room, 9 missions
4. ✅ Videos
   - `video/jelly_build.mp4` — 40 s vertical, the jellyfish is completed one line of code at a time (`video/render.html`)
   - `video/shorts/short_ch1~8.mp4` — 15 s shorts per chapter (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — 30 s fruit fly NG collection (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — 30 s landscape cinematic (`video/cinematic.html`)
   - `video/en/` — English editions of the 10 videos above (add `&lang=en` / `?lang=en` to the video page address)
5. ✅ Class materials
   - `worksheet/ch01~08.html` — printable worksheets (3 questions, experiment log table, AI result check table, teacher's answers)
   - `python/notebooks/*.ipynb` — run in Colab with no installation (links on chapter page ⑥). Graph titles, axes, and legends are in English so they display without a Korean font
   - `python/check_ai.py` — runs code an AI wrote from the prompt and checks it against reference values: `python check_ai.py ch03 ai.py`
6. Knowledge index and bundle `data/ontology.json` (with bibliography), page build `python3 build/build.py`

Inspiration: the creative-coding video from volkhv glyphs (a jellyfish made of dots, completed one line of code at a time). Only the principle was referenced; the code, design, and character composition (digits and Korean jamo) were newly made for this repository.

## Figure

The cover and 4 scene images in `img/` were made with the GPT Image API (request list `img/jobs/gpt_jobs_r1.jsonl`, jellybot reference sheet `img/refs/ref_jellybot_sheet.png`). The lab's common safety standards were followed.

---

<a id="zh"></a>

# creature_math_01_jellyfish · 水母数学研究室

> 由数字和韩文字母组成的水母在游动。每一行代码里藏着什么数学，可以亲自改动数值来确认的研究室内容。

文：安相善（(株)M-Robo 代表） · Ahn Sangsun

![研究室封面](img/cover_jellyfish.webp)

## 语言

本系列提供韩语原版与 6 种外语版本。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言会记在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为受支持的语言，会自动切换到该语言版本。通过译文地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 这样的参数，即可直接以该语言打开。
- 语言版文件的命名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## 目前包含的内容（第 1 阶段）

| 文件 | 功能 |
|---|---|
| `playground.html` | 3D 游乐场 — 用鼠标旋转查看，并用右侧数值调整搏动、游动、触须与光线 |
| `js/jelly-core.js` | 水母引擎 — 只负责计算（与绘制分离，讲解页和视频使用相同的公式） |
| `js/jelly-render.js` | 用 Three.js 在每个点上绘制字符，并加入边缘光与光晕效果 |
| `js/vendor/three/` | Three.js r187（MIT）— 为了无需联网也能打开，已一并附带 |

伞体由数字 0~9 构成，触须由子音构成，口腕由元音构成。靠近看就能发现。

![近距离观察](img/preview_zoom.webp)

## 水母里的数学（讲解页的 7 章 + 1 章附加内容）

| 章 | 引擎中的名称 | 功能 | 数学 |
|---|---|---|---|
| 1 | `rings`, `ribs` | 从上到下 36 行 × 周长 128 个 = 4,608 个点的位置 | 球面坐标 |
| 2 | `fresnel` | 越靠边缘越亮 | 点积、幂 |
| 3 | `period`, `fast`, `slow` | 每 1.5 秒用 0.18 秒收拢后缓缓张开 | 取余、指数衰减 |
| 4 | `thrust`, `water` | 收拢时推进，每 1/30 秒只保留 98% 的速度 | 阻尼运动 |
| 5 | `tentSegs`, `drag` | 72 个点组成的触须跟随前一个点 | Verlet 积分、固定距离 |
| 6 | `depth` | 越远越小、越淡 | 透视投影 |
| 7 | `glow` | 柔和的光晕 | 高斯模糊 |
| 8（附加内容） | （实验面板） | 水母收拢时在伞缘留下的漩涡环的强度 | 环量、涡量、斯托克斯定理 |

## 直接打开体验

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

在地址后加上 `?n=40`，即可以 40 只水母的群游开始。

## 构成

1. ✅ 引擎 + 3D 游乐场（`playground.html`，地址参数预设数值 `?drag=0.9`）
2. ✅ 7 个讲解章节（`ch01.html` ~ `ch07.html`）以及附加第 8 章漩涡环与斯托克斯定理（`ch08.html`）— 图解、实验动画、用数字走一遍、Python 代码（`python/`）、让 AI 写代码的提示词、AI 判断角落
3. ✅ 最后一章实战练习室（`practice/`）— 水族馆演出室、缆线工厂、观景窗设计室，共 9 项任务
4. ✅ 视频
   - `video/jelly_build.mp4` — 40 秒竖版，每执行一行代码，水母就完成一部分（`video/render.html`）
   - `video/shorts/short_ch1~8.mp4` — 分章 15 秒短视频（`video/short.html?ch=N`）
   - `video/ng_fruitfly.mp4` — 果蝇的 NG 合集 30 秒（`video/short.html?ng=1`）
   - `video/cinematic_16x9.mp4` — 横版 30 秒电影式片段（`video/cinematic.html`）
   - `video/en/` — 以上 10 个视频的英文版（视频页地址加 `&lang=en` / `?lang=en`）
5. ✅ 教学资料
   - `worksheet/ch01~08.html` — 可打印活动单（3 个思考题、实验记录表、AI 结果核对表、教师参考答案）
   - `python/notebooks/*.ipynb` — 可在 Colab 中无需安装直接运行（见章节页 ⑥ 的链接）。图表的标题、坐标轴和图例使用英文，即使没有中文字体也能正常显示
   - `python/check_ai.py` — 用提示词让 AI 写的代码运行后，与基准值进行比对：`python check_ai.py ch03 ai.py`
6. 知识索引与数据包 `data/ontology.json`（含文献信息），页面构建 `python3 build/build.py`

灵感来源：volkhv glyphs 的创意编码视频（点组成的水母随每一行代码逐步完成的构图）。仅参考了原理，代码、设计与字符构成（数字和韩文字母）均为本仓库新制作。

## 图

`img/` 中的封面与 4 张场景图由 GPT 图像 API 制作（请求清单 `img/jobs/gpt_jobs_r1.jsonl`，水母机器人设定表 `img/refs/ref_jellybot_sheet.png`）。遵循了研究室的统一分级标准。

---

<a id="ja"></a>

# creature_math_01_jellyfish · クラゲ数学研究室

> 数字と韓国語の字母で作ったクラゲが泳ぎます。コード一行ごとにどんな数学が入っているか、値を直接変えて確かめる研究室のコンテンツです。

文 · アン・サンスン（M-Robo株式会社 代表） · Ahn Sangsun

![研究室の表紙](img/cover_jellyfish.webp)

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語のページに初めて入ると、ブラウザの言語が対応言語のときその言語版に移ります。翻訳版のアドレスから入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイル名は `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## 今入っているもの（第1段階）

| ファイル | する役割 |
|---|---|
| `playground.html` | 3Dあそび場 — マウスで回して見て、右の値で拍動・泳ぎ・触手・光を変える |
| `js/jelly-core.js` | クラゲエンジン — 計算だけを担当（描画と分けてあるので、解説ページ・映像が同じ式を使う） |
| `js/jelly-render.js` | Three.jsで点ごとに文字を打ち、縁の光と光のにじみを加える |
| `js/vendor/three/` | Three.js r187（MIT） — インターネット接続なしでも開けるように同梱 |

胴体は数字0〜9、触手は子音、口腕は母音でできています。近づいて見ると見えます。

![近くで見る](img/preview_zoom.webp)

## クラゲの中の数学（解説ページの7章＋ボーナス1章）

| 章 | エンジン内の名前 | する役割 | 数学 |
|---|---|---|---|
| 1 | `rings`, `ribs` | 上から下へ36本 × 周り128個 = 4,608個の点の位置 | 球面座標 |
| 2 | `fresnel` | 縁ほど明るく | 内積、累乗 |
| 3 | `period`, `fast`, `slow` | 1.5秒ごとに0.18秒で すぼめ、ゆっくり広げる | 剰余演算、指数減衰 |
| 4 | `thrust`, `water` | すぼめるときに押し、1/30秒ごとに速さの98%だけ残す | 減衰運動 |
| 5 | `tentSegs`, `drag` | 点72個の触手が前の点についていく | ベルレ積分、距離の固定 |
| 6 | `depth` | 遠いほど小さく薄く | 遠近投影 |
| 7 | `glow` | ほんのりした光のにじみ | ガウシアンぼかし |
| 8（ボーナス） | （実験パネル） | すぼめるとき縁に残る渦の輪の強さ | 循環、回転度、ストークスの定理 |

## 直接開いてみる

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

アドレスの後ろに `?n=40` を付けると、40匹の群れから始まります。

## 構成

1. ✅ エンジン＋3Dあそび場（`playground.html`、アドレスで値を先に決める `?drag=0.9`）
2. ✅ 解説の7章（`ch01.html`〜`ch07.html`）とボーナス8章 渦の輪・ストークスの定理（`ch08.html`） — 図・実験アニメーション・数字で一度・Pythonコード（`python/`）・コードを作るプロンプト・AIの判断コーナー
3. ✅ 最後の章 実践の練習場（`practice/`） — 水族館の演出室・ケーブル工場・観覧窓の設計室、ミッション9つ
4. ✅ 映像
   - `video/jelly_build.mp4` — 40秒の縦型、コード一行ごとに完成するクラゲ（`video/render.html`）
   - `video/shorts/short_ch1~8.mp4` — 章ごとの15秒ショート（`video/short.html?ch=N`）
   - `video/ng_fruitfly.mp4` — ショウジョウバエのNG集30秒（`video/short.html?ng=1`）
   - `video/cinematic_16x9.mp4` — 横向き30秒シネマティック（`video/cinematic.html`）
   - `video/en/` — 上の映像10本の英語版（映像ページのアドレスに `&lang=en` / `?lang=en`）
5. ✅ 授業資料
   - `worksheet/ch01~08.html` — 印刷用のワークシート（質問3つ、実験記録表、AI結果確認表、教師用の答え）
   - `python/notebooks/*.ipynb` — Colabでインストールなしに実行（章ページ⑥のリンク）。グラフのタイトル・軸・凡例は、韓国語フォントがなくても見えるように英語
   - `python/check_ai.py` — プロンプトでAIが作ったコードを実行し、基準値と照合: `python check_ai.py ch03 ai.py`
6. 知識索引・まとめ `data/ontology.json`（書誌を含む）、ページのビルド `python3 build/build.py`

着想元：volkhv glyphsのクリエイティブコーディング映像（点でできたクラゲがコード一行ごとに完成する構成）。原理だけを参考にし、コード・デザイン・文字の構成（数字・韓国語の字母）はこのリポジトリで新たに作りました。

## 図

`img/`の表紙と場面の絵4枚はGPT画像APIで作りました（依頼リスト `img/jobs/gpt_jobs_r1.jsonl`、クラゲボットの設定シート `img/refs/ref_jellybot_sheet.png`）。研究室共通の品質基準に従いました。

---

<a id="uz"></a>

# creature_math_01_jellyfish · Medüza matematikasi laboratoriyasi

> Raqam va koreys undosh-unlilaridan yasalgan medüza suzadi. Har bir kod qatorida qanday matematika borligini, qiymatlarni o'zingiz o'zgartirib tekshiradigan laboratoriya kontenti.

Matn · Ahn Sangsun ((주)M-Robo rahbari) · Ahn Sangsun

![Laboratoriya a'zolari muqovasi](img/cover_jellyfish.webp)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet el tilida ko'rilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o'tish: koreyscha sahifaga birinchi marta kirilganda, brauzer tili qo'llab-quvvatlanadigan bo'lsa, o'sha tilga o'tadi. Tarjima manzili bilan kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shilsa, o'sha tilda darhol ochiladi.
- Til fayllari `nom.til_kodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## Hozir nimalar bor (1-bosqich)

| Fayllar | Nima qiladi |
|---|---|
| `playground.html` | 3D o'yin maydoni — sichqoncha bilan aylantirib ko'rish, o'ngdagi qiymatlar bilan puls, suzish, tentakl va yorug'likni o'zgartirish |
| `js/jelly-core.js` | Medüza dvigateli — faqat hisoblash (chizishdan ajratilgan, sharh sahifasi va videolar bir xil formulani ishlatadi) |
| `js/jelly-render.js` | Three.js bilan har bir nuqtaga harf chizish, chekka nuri va nur tarqalishini qo'shish |
| `js/vendor/three/` | Three.js r187 (MIT) — internetsiz ham ochilishi uchun birga joylangan |

Tana raqamlar 0–9 dan, tentakllar undoshlardan, og'iz-qo'llar unlilardan iborat. Yaqinroq qarasangiz ko'rinadi.

![Yaqindan ko'rish](img/preview_zoom.webp)

## Medüza ichidagi matematika (sharh sahifasidagi 7 bob + bonus 1 bob)

| Bob | Dvigatel ichidagi nom | Nima qiladi | Matematika |
|---|---|---|---|
| 1 | `rings`, `ribs` | Yuqoridan pastga 36 qator × aylana bo'ylab 128 ta = 4 608 ta nuqta joyi | Sferik koordinatalar |
| 2 | `fresnel` | Chekkasi ko'proq yorqin | Skalyar ko'paytma, darajalar |
| 3 | `period`, `fast`, `slow` | Har 1,5 soniyada 0,18 s da yig'ilib, sekin yoyiladi | Qoldiqli bo'lish, eksponensial so'nish |
| 4 | `thrust`, `water` | Yig'ilganda itaradi, har 1/30 s da tezlikning 98% qoladi | So'nuvchi harakat |
| 5 | `tentSegs`, `drag` | 72 nuqtali tentakl oldingi nuqtani kuzatadi | Verle integrali, masofani belgilash |
| 6 | `depth` | Uzoqdagilar kichik va xira | Perspektiva proyeksiyasi |
| 7 | `glow` | Yumshoq nur tarqalishi | Gauss xiralashuvi |
| 8 (bonus) | (tajriba paneli) | Yig'ilganda chekka atrofida qoladigan girdob halqasining kuchi | Sirkulyatsiya, girdoblik, Stoks teoremasi |

## Bevosita ochib ko'rish

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

Manzil oxiriga `?n=40` qo'shilsa, 40 ta medüza to'dasi bilan boshlanadi.

## Tarkib

1. ✅ Dvigatel + 3D o'yin maydoni (`playground.html`, manzil bilan qiymatni oldindan belgilash `?drag=0.9`)
2. ✅ 7 ta sharh bobi (`ch01.html` ~ `ch07.html`) va bonus 8-bob girdob halqasi va Stoks teoremasi (`ch08.html`) — diagrammalar, tajriba animatsiyalari, raqamlar bilan bir martalik ko'rsatma, Python kodi (`python/`), kod yozish so'rovi va AI hukm bo'limi
3. ✅ Oxirgi bob amaliy mashg'ulot maydoni (`practice/`) — akvarium studiyasi, kabel fabrikasi, kuzatuv oynasi loyihasi, 9 ta vazifa
4. ✅ Videolar
   - `video/jelly_build.mp4` — 40 soniyali vertikal, har bir kod qatori bilan medüza yakunlanadi (`video/render.html`)
   - `video/shorts/short_ch1~8.mp4` — bo'limlar bo'yicha 15 soniyalik shortlar (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — meva pashshasining NG to'plami, 30 soniya (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — gorizontal 30 soniyali kinematografik ko'rinish (`video/cinematic.html`)
   - `video/en/` — yuqoridagi 10 ta videoning ingliz tilidagi varianti (video sahifa manzilida `&lang=en` / `?lang=en`)
5. ✅ Dars materiallari
   - `worksheet/ch01~08.html` — chop etish uchun ish varaqlari (3 ta savol, tajriba yozuv jadvali, AI natijasini tekshirish jadvali, o'qituvchi javoblari)
   - `python/notebooks/*.ipynb` — Colab'da hech narsa o'rnatmasdan ishga tushadi (bob sahifasi ⑥ dagi havola). Grafik sarlavhalari, o'qlar va izohlar koreyscha shriftsiz ham ko'rinishi uchun ingliz tilida
   - `python/check_ai.py` — AI yaratgan kodni prompt orqali ishga tushirib, etalon qiymatlar bilan solishtiradi: `python check_ai.py ch03 ai.py`
6. Bilimlar indeksi va to'plam `data/ontology.json` (bibliografiya bilan), sahifa qurish `python3 build/build.py`

Ilhom: volkhv glyphs ijodiy kodlash videosi (nuqtalardan yasalgan medüza har bir kod qatori bilan yakunlanadi). Faqat g'oyasidan foydalanilgan; kod, dizayn va harf tuzilmasi (raqamlar va koreys undosh-unlilari) ushbu omborda yangidan yaratilgan.

## Rasm

`img/` dagi muqova va 4 ta sahna rasmi GPT image API bilan yaratilgan (so'rovlar ro'yxati `img/jobs/gpt_jobs_r1.jsonl`, medüza bot dizayn varag'i `img/refs/ref_jellybot_sheet.png`). Laboratoriyaning umumiy tasvir qoidalariga amal qilingan.

---

<a id="ru"></a>

# creature_math_01_jellyfish · Лаборатория медуз

> Медуза из цифр и корейских букв плавает. Это материал лаборатории: к каждой строке кода можно увидеть, какая математика в ней спрятана, и проверить, меняя значения.

Текст · Ан Санссун (генеральный директор M-Robo) · Ahn Sangsun

![Обложка лаборатории](img/cover_jellyfish.webp)

## Язык

Эта серия доступна на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню нажмите 🌐 и выберите язык, или откройте баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, открывается версия на этом языке. Если открыт адрес перевода, он открывается сразу.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## Что уже есть (этап 1)

| Файлы | Что делает |
|---|---|
| `playground.html` | 3D-площадка — крутите мышью и меняйте справа пульс, плавание, щупальца и свет |
| `js/jelly-core.js` | Движок медузы — только расчёты (отдельно от рисования, поэтому страницы разбора и видео используют одни и те же формулы) |
| `js/jelly-render.js` | Three.js рисует буквы в каждой точке и накладывает краевой свет и размытие |
| `js/vendor/three/` | Three.js r187 (MIT) — включён в комплект, чтобы открываться без интернета |

Тело медузы состоит из цифр 0–9, щупальца — из согласных, ротовые лопасти — из гласных. Подойдите ближе, и это станет видно.

![Вид вблизи](img/preview_zoom.webp)

## Математика медузы (7 глав разбора + 1 бонусная глава)

| Глава | Имя в движке | Что делает | Математика |
|---|---|---|---|
| 1 | `rings`, `ribs` | Сверху вниз 36 рядов × 128 точек по окружности = 4 608 точек | Сферические координаты |
| 2 | `fresnel` | Чем ближе к краю, тем ярче | Скалярное произведение, степень |
| 3 | `period`, `fast`, `slow` | Каждые 1,5 с за 0,18 с сжимается и медленно раскрывается | Остаток от деления, затухающая степень |
| 4 | `thrust`, `water` | При сжатии толкается, каждые 1/30 с остаётся 98% скорости | Затухающее движение |
| 5 | `tentSegs`, `drag` | 72 точки щупальца следуют за предыдущей | Интеграл Верле, фиксированная длина |
| 6 | `depth` | Дальше — меньше и бледнее | Перспективная проекция |
| 7 | `glow` | Мягкое свечение | Гауссово размытие |
| 8 (бонус) | (экспериментальная панель) | Сила кольца водоворота, остающегося на краю зонтика при сжатии | Циркуляция, вихрь, теорема Стокса |

## Открыть самостоятельно

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

Добавьте к адресу `?n=40` — начнётся стая из 40 медуз.

## Состав

1. ✅ Движок + 3D-площадка (`playground.html`, предустановка значений через адрес `?drag=0.9`)
2. ✅ 7 глав разбора (`ch01.html` ~ `ch07.html`) и бонусная глава 8, кольцо водоворота и теорема Стокса (`ch08.html`) — диаграммы, анимации опытов, вычисления по шагам, код на Python (`python/`), промпты для написания кода и раздел о решениях ИИ
3. ✅ Практикум в последней главе (`practice/`) — студия аквариума, кабельная фабрика, проектирование окна обзора, 9 заданий
4. ✅ Видео
   - `video/jelly_build.mp4` — 40 с вертикально, медуза собирается по строке кода (`video/render.html`)
   - `video/shorts/short_ch1~8.mp4` — шорты по главам, 15 с (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — сборник NG дрозофилы, 30 с (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — горизонтальный кинороликк 30 с (`video/cinematic.html`)
   - `video/en/` — английские версии 10 видео выше (к адресу видео добавить `&lang=en` / `?lang=en`)
5. ✅ Учебные материалы
   - `worksheet/ch01~08.html` — рабочие листы для печати (3 вопроса, таблица записей опыта, таблица проверки результатов ИИ, ответы для учителя)
   - `python/notebooks/*.ipynb` — запускаются в Colab без установки (ссылки на странице главы ⑥). Подписи графиков на английском, чтобы отображались без корейских шрифтов
   - `python/check_ai.py` — запускает код, написанный ИИ по промпту, и сверяет его с эталоном: `python check_ai.py ch03 ai.py`
6. Индекс знаний и пакет данных `data/ontology.json` (с библиографией), сборка страниц `python3 build/build.py`

Вдохновение: видео креативного кодинга из volkhv glyphs (медуза из точек собирается по строке кода). Заимствован только принцип; код, дизайн и состав букв (цифры и корейские согласные/гласные) созданы в этом репозитории заново.

## Рисунок

Обложка и 4 сцены в `img/` созданы через GPT Image API (список запросов `img/jobs/gpt_jobs_r1.jsonl`, лист настроек медузы-бота `img/refs/ref_jellybot_sheet.png`). Соблюдён общий уровень требований лаборатории.

---

<a id="vi"></a>

# creature_math_01_jellyfish · Phòng thí nghiệm Toán học Sứa

> Con sứa làm từ chữ số và chữ cái tiếng Hàn bơi lượn. Đây là nội dung của phòng thí nghiệm, nơi bạn xem từng dòng mã chứa toán học nào bằng cách tự thay đổi các giá trị.

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

![Ảnh bìa thành viên phòng thí nghiệm](img/cover_jellyfish.webp)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được ghi nhớ trong trình duyệt.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu bạn vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/creature_math_01_jellyfish/index.vi.html) |
<!-- /i18n:langtable -->

## Những gì đang có (giai đoạn 1)

| Tệp | Chức năng |
|---|---|
| `playground.html` | Sân chơi 3D — xoay bằng chuột, dùng các giá trị bên phải để thay đổi nhịp đập, bơi, xúc tu và ánh sáng |
| `js/jelly-core.js` | Động cơ sứa — chỉ phụ trách tính toán (tách khỏi phần vẽ để trang giải thích và video dùng cùng công thức) |
| `js/jelly-render.js` | Dùng Three.js để vẽ chữ tại từng điểm, rồi thêm ánh sáng viền và loang sáng |
| `js/vendor/three/` | Three.js r187 (MIT) — đóng gói sẵn để mở được cả khi không có mạng |

Thân sứa được làm từ chữ số 0~9, xúc tu là phụ âm, miệng và tay là nguyên âm. Đến gần sẽ thấy rõ.

![Xem gần](img/preview_zoom.webp)

## Toán học trong con sứa (7 chương trang giải thích + 1 chương thưởng)

| Chương | Tên trong động cơ | Chức năng | Toán |
|---|---|---|---|
| 1 | `rings`, `ribs` | Vị trí 4.608 điểm: 36 đường từ trên xuống × 128 điểm chu vi | Tọa độ cầu |
| 2 | `fresnel` | Càng gần viền càng sáng | Tích vô hướng, lũy thừa |
| 3 | `period`, `fast`, `slow` | Mỗi 1,5 giây co trong 0,18 giây rồi từ từ giãn ra | Phép chia lấy dư, suy giảm mũ |
| 4 | `thrust`, `water` | Lúc co thì đẩy, mỗi 1/30 giây chỉ giữ 98% tốc độ | Dao động tắt dần |
| 5 | `tentSegs`, `drag` | Xúc tu 72 điểm, điểm sau bám theo điểm trước | Tích phân Verlet, giữ khoảng cách |
| 6 | `depth` | Càng xa càng nhỏ và mờ | Phép chiếu phối cảnh |
| 7 | `glow` | Loang sáng dịu nhẹ | Làm mờ Gauss |
| 8 (thưởng) | (bảng thí nghiệm) | Cường độ vòng xoáy để lại ở mép dù khi sứa co lại | Circulation, độ xoáy, định lý Stokes |

## Mở trực tiếp

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/playground.html
```

Thêm `?n=40` vào địa chỉ để bắt đầu với đàn 40 con.

## Cấu thành

1. ✅ Động cơ + sân chơi 3D (`playground.html`, đặt giá trị trước bằng địa chỉ `?drag=0.9`)
2. ✅ 7 chương giải thích (`ch01.html` ~ `ch07.html`) và chương thưởng 8 vòng xoáy & định lý Stokes (`ch08.html`) — sơ đồ, thí nghiệm hoạt hình, tính một lần bằng số, mã Python (`python/`), lời nhắc để tạo mã và góc phán đoán AI
3. ✅ Phòng luyện tập cuối (`practice/`) — phòng dàn dựng bể cá, xưởng cáp, phòng thiết kế cửa kính xem, 9 nhiệm vụ
4. ✅ Video
   - `video/jelly_build.mp4` — 40 giây dọc, con sứa hoàn thiện dần theo từng dòng mã (`video/render.html`)
   - `video/shorts/short_ch1~8.mp4` — shorts 15 giây theo từng chương (`video/short.html?ch=N`)
   - `video/ng_fruitfly.mp4` — tổng hợp lỗi của ruồi giấm 30 giây (`video/short.html?ng=1`)
   - `video/cinematic_16x9.mp4` — điện ảnh ngang 30 giây (`video/cinematic.html`)
   - `video/en/` — bản tiếng Anh của 10 video trên (thêm `&lang=en` / `?lang=en` vào địa chỉ trang video)
5. ✅ Tài liệu lớp học
   - `worksheet/ch01~08.html` — phiếu hoạt động để in (3 câu hỏi, bảng ghi thí nghiệm, bảng kiểm tra kết quả AI, đáp án cho giáo viên)
   - `python/notebooks/*.ipynb` — chạy trên Colab không cần cài đặt (liên kết ở mục ⑥ của trang chương). Tiêu đề, trục và chú giải biểu đồ viết bằng tiếng Anh để hiển thị được mà không cần phông chữ tiếng Hàn
   - `python/check_ai.py` — dùng lời nhắc để chạy mã do AI tạo ra và đối chiếu với giá trị chuẩn: `python check_ai.py ch03 ai.py`
6. Chỉ mục tri thức và gói dữ liệu `data/ontology.json` (có thư mục tham khảo), xây dựng trang `python3 build/build.py`

Cảm hứng: video creative coding của volkhv glyphs (cấu trúc con sứa làm từ điểm, hoàn thiện theo từng dòng mã). Chỉ tham khảo nguyên lý; mã, thiết kế và cách cấu tạo chữ (chữ số và nguyên âm tiếng Hàn) được làm mới trong kho này.

## Hình

Ảnh bìa và 4 ảnh cảnh trong `img/` được tạo bằng GPT Image API (danh sách yêu cầu `img/jobs/gpt_jobs_r1.jsonl`, bảng thiết lập nhân vật sứa `img/refs/ref_jellybot_sheet.png`). Tuân theo tiêu chuẩn mức độ chung của phòng thí nghiệm.
