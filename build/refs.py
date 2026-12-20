# -*- coding: utf-8 -*-
# 참고 학습: 장마다 함께 읽으면 좋은 글 (adminmrobo.github.io 연구실 해설)
# ahnboat.xyz 블로그 글 32편은 여행·핀테크 글이라 이어지는 글이 없어 넣지 않는다(2026-12-20 사용자 결정). SHELF는 참고용으로만 남김.
# 서가 주소는 ahnboat_lab_cover_status의 data/catalog.json(랙 번호)과 data/routes.json(영어 이름표)으로 만든 것. 기준 2026-12-19.
G = "https://adminmrobo.github.io/"
SHELF = {
    "space": "https://ahnboat.xyz/#/lab-server/rack05/coordinate-space/coordinate-space",
    "space2": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/coordinate-space",
    "math": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/math-for-ai",
    "calc": "https://ahnboat.xyz/#/lab-server/rack05/mathematics/calculus",
    "draw": "https://ahnboat.xyz/#/lab-server/rack03/character-design/hall1-g-direction",
    "render": "https://ahnboat.xyz/#/lab-server/rack03/generation/ai-rendering",
    "dist": "https://ahnboat.xyz/#/lab-server/rack07/probability-statistics/probability-distribution-dictionary",
}
REFS = {
 1: [("구슬 행성 술래잡기 — 둥근 땅에서 가장 짧은 길 찾기", G + "sphere_tag_lab/", "같은 두 각도(위도·경도)로 공 위의 자리를 정하고 길을 잽니다", "space"),
     ("나는 어디에 있는가? — 좌표계로 본 매핑", G + "hello_space_lab/", "좌표계를 바꿔 같은 자리를 다르게 부르는 법", "space2")],
 2: [("수리 도감 03장 벡터 연산 — 더하기·내적·길이·각도", G + "math_basic_for_ai_dictionary/03_vector_ops.html", "내적이 '얼마나 같은 쪽을 보나'를 재는 이유", "math"),
     ("힐베르트 공간 ① 화살표의 방", G + "hilbert_space_lab/h1_arrow_rooms.html", "내적으로 길이와 각도를 재는 방", "space2")],
 3: [("수리 도감 01장 수학 기초 — 변수·식·함수", G + "math_basic_for_ai_dictionary/01_math_basics.html", "되풀이되는 함수와 지수함수의 모양", "math"),
     ("수리 도감 11장 미적분 기초 — 극한·미분·적분", G + "math_basic_for_ai_dictionary/11_calculus.html", "지수 감쇠가 얼마나 빨리 줄어드는지(변화율)", "math")],
 4: [("수리 도감 11장 미적분 기초 — 극한·미분·적분", G + "math_basic_for_ai_dictionary/11_calculus.html", "속도·높이처럼 조금씩 쌓이는 양", "math"),
     ("∇ 특별편 · ∇ 네 형제 — 언덕·샘·소용돌이·주변과의 차이", G + "vector_calculus_lab/01_differential.html", "힘과 흐름을 화살표로 읽기", "calc")],
 5: [("수리 도감 11장 미적분 기초 — 극한·미분·적분", G + "math_basic_for_ai_dictionary/11_calculus.html", "작은 시간 간격으로 나눠 더하기(적분)의 감각", "math"),
     ("∇ 특별편 · 렌더링 — 빛, 연기, 그리고 그림을 만드는 화살표", G + "vector_calculus_lab/05_rendering.html", "연기·천처럼 움직이는 화면을 만드는 계산", "calc")],
 6: [("구조 먼저 그리기 연구실 15 · 카메라 앵글 편", G + "drawing_lab_15/", "같은 장면을 카메라 위치에 따라 다르게 보기", "draw"),
     ("AI 렌더링 연구실 3부작", G + "ai_rendering/", "3D 장면을 화면 그림으로 바꾸는 렌더링", "render")],
 7: [("수리 도감 09장 확률분포 — 이항·포아송·정규", G + "math_basic_for_ai_dictionary/09_distributions.html", "가우시안 흐림과 같은 종 모양, 정규분포", "math"),
     ("확률분포 딕셔너리와 분포표 연구실", G + "probability_distribution_dictionary/", "σ에 따라 넓어지고 좁아지는 분포를 한눈에", "dist")],
 8: [("하이퍼 파라미터 안전 점검 — 테두리만 돌아도 안이 보인다", G + "stokes_theorem_lab/", "스토크스 정리를 놀이기구 13개와 3차원 실습으로", "space"),
     ("∇ 특별편 · 세 정리 — 한 점의 미분을 넓은 영역으로 더하기", G + "vector_calculus_lab/02_integral.html", "그린·스토크스·발산 정리를 한 줄로 잇기", "calc"),
     ("∇ 특별편 · ∇ 네 형제 — 언덕·샘·소용돌이", G + "vector_calculus_lab/01_differential.html", "회전도(curl)를 '소용돌이'로 먼저 보기", "calc")],
}
