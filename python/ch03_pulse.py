# 3장 박동 — 나머지 연산으로 만든 1.5초 주기 함수
# 실행: python ch03_pulse.py  →  ch03_pulse.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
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
ax.scatter([2.0], [pulse(2.0)], color="#e2577f", zorder=3); ax.annotate("t = 2.0 s → remainder 0.5 → 0.535", (2.0, pulse(2.0)), (2.3, .8), arrowprops=dict(arrowstyle="->"))
ax.set_xlabel("Time (s)"); ax.set_ylabel("Contraction (0 = open, 1 = fully squeezed)"); ax.grid(alpha=.3)
ax.set_title("Orange = fast squeeze (0.18 s), then slow relaxation (1.32 s)")
plt.tight_layout(); plt.savefig("ch03_pulse.png")
