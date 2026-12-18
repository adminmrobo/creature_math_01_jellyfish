# 3장 박동 — 나머지 연산으로 만든 1.5초 주기 함수
# 실행: python ch03_pulse.py  →  ch03_pulse.png
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm                  # 한글 글꼴: 컴퓨터에 있는 것 하나 고르기
_have = {f.name for f in _fm.fontManager.ttflist}
plt.rcParams["font.family"] = [n for n in ("Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR", "Noto Sans KR") if n in _have][:1] or ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

PERIOD, FAST, SLOW = 1.5, 0.18, 0.6

def pulse(t):
    u = t % PERIOD                                     # 언제나 0 ~ 1.5 사이로 돌아옴
    if u < FAST:                                       # 0.18초 동안 0 → 1 로 빠르게 오므림
        return np.sin(0.5 * np.pi * u / FAST)
    end = np.exp(-(PERIOD - FAST) / SLOW)             # 주기 끝 값 (이걸 빼야 끝에서 정확히 0)
    return (np.exp(-(u - FAST) / SLOW) - end) / (1 - end)

for t in (0.1, 0.18, 2.0, 4.7, 1.49):
    print(f"t={t:4.2f}초 → 나머지 u={t % PERIOD:.2f} → 박동 {pulse(t):.3f}")

ts = np.linspace(0, 4.5, 900)
fig, ax = plt.subplots(figsize=(9, 3.8), dpi=110)
for k in range(3):
    ax.axvspan(k * PERIOD, k * PERIOD + FAST, color="#e0952f", alpha=.18)
ax.plot(ts, [pulse(t) for t in ts], color="#2f7fb8", lw=2.2)
ax.scatter([2.0], [pulse(2.0)], color="#e2577f", zorder=3); ax.annotate("2.0초 → 나머지 0.5 → 0.535", (2.0, pulse(2.0)), (2.3, .8), arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("시각 (초)"); ax.set_ylabel("오므린 정도 (0 = 활짝, 1 = 꽉)"); ax.grid(alpha=.3)
ax.set_title("주황 구간 = 0.18초 동안 빠르게 오므림, 나머지 1.32초 동안 천천히 폄")
plt.tight_layout(); plt.savefig("ch03_pulse.png")
