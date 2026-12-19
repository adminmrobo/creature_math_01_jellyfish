# creature_math_01_jellyfish · 해파리 수학 연구실

> 숫자와 한글 자모로 만든 해파리가 헤엄칩니다. 코드 한 줄마다 어떤 수학이 들어 있는지, 값을 직접 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

![연구실 식구 표지](img/cover_jellyfish.webp)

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
   - `video/shorts/short_ch1~7.mp4` — 장별 15초 쇼츠 (`video/short.html?ch=N`)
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
