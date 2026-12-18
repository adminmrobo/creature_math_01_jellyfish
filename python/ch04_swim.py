# 4장 헤엄 — 오므릴 때 밀고, 1/30초마다 속도의 98%만 남는 감쇠 운동
# 실행: python ch04_swim.py  →  ch04_swim.png
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm                  # 한글 글꼴: 컴퓨터에 있는 것 하나 고르기
_have = {f.name for f in _fm.fontManager.ttflist}
plt.rcParams["font.family"] = [n for n in ("Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR", "Noto Sans KR") if n in _have][:1] or ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

PERIOD, FAST = 1.5, 0.18
THRUST, WATER, SINK = 2.6, 0.98, 0.10
DT = 1 / 30                                            # 한 장면 = 1/30초

def simulate(seconds=6, water=WATER):
    v = y = 0.0
    T, V, Y = [], [], []
    for i in range(int(seconds / DT)):
        t = (i + 1) * DT
        if t % PERIOD < FAST:                          # 오므리는 동안만 위로 민다
            v += THRUST * DT
        v *= water ** (DT * 30)                        # 물이 깎음 (1/30초마다 98% 남김)
        v -= SINK * DT                                 # 아주 천천히 가라앉음
        y += v * DT
        T.append(t); V.append(v); Y.append(y)
    return np.array(T), np.array(V), np.array(Y)

print("한 번 밀 때 더해지는 속도:", round(THRUST * DT, 4), "(장면마다)")
print("1초(30장면) 뒤 남는 비율: 0.98^30 =", round(WATER ** 30, 4))
T, V, Y = simulate()
print("첫 오므림 직후 최고 속도:", round(V[:10].max(), 3), " 6초 뒤 높이:", round(Y[-1], 2))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
a1.plot(T, V, color="#2f7fb8"); a1.set_title("속도: 밀면 오르고, 매 장면 2%씩 깎임"); a1.set_xlabel("시각 (초)"); a1.grid(alpha=.3)
for w, c in ((0.98, "#2f7fb8"), (0.90, "#e2577f"), (0.995, "#e0952f")):
    t, v, y = simulate(water=w); a2.plot(t, y, color=c, label=f"남는 비율 {w}")
a2.set_title("높이: 계단처럼 올라감"); a2.set_xlabel("시각 (초)"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch04_swim.png")
