# 5장 촉수 — 베를레 적분 + 앞 점과의 거리 고정 (+ 속도 보정)
# 실행: python ch05_tentacle.py  →  ch05_tentacle.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
plt.rcParams["axes.unicode_minus"] = False

N, LENGTH, DRAG, GRAV = 72, 3.2, 0.985, 5.0
SEG, DT = LENGTH / N, 1 / 30

def run(correction, seconds=8):
    """correction: 거리를 맞추려고 끌려간 만큼을 '지난 자리'에도 얼마나 반영할지 (0 = 반영 안 함)"""
    P = np.zeros((N, 2)); P[:, 1] = -np.arange(N) * SEG     # (가로, 높이), 처음엔 곧게 늘어뜨림
    Q = P.copy()                                              # 지난 자리
    tips = []
    for i in range(int(seconds / DT)):
        t = i * DT
        anchor = np.array([0.6 * np.sin(2 * np.pi * t / 1.5), 0.25 * np.sin(2 * np.pi * t / 1.5) ** 2])  # 몸통 테두리가 흔들림
        P[0] = anchor
        for k in range(1, N):                                 # ① 베를레: 새 = 지금 + (지금 − 지난) × 0.985 + 당김
            now = P[k].copy()
            P[k] = now + (now - Q[k]) * DRAG + np.array([0, -GRAV * DT * DT])
            Q[k] = now
        for k in range(1, N):                                 # ② 앞 점과의 거리를 SEG로 되돌림
            d = P[k] - P[k - 1]
            new = P[k - 1] + d * SEG / np.linalg.norm(d)
            Q[k] += (new - P[k]) * correction                 # ③ 보정: 끌려간 만큼 속도가 붙지 않게
            P[k] = new
        tips.append(P[-1, 1] - P[0, 1])
    return np.arange(len(tips)) * DT, np.array(tips), P

# 숫자로 한 번: 점 하나의 한 장면
now, prev = -1.00, -0.98
new = now + (now - prev) * DRAG - GRAV * DT * DT
print(f"지금 {now}, 지난 {prev} → 움직임 {(now-prev):.2f} × 0.985 = {(now-prev)*DRAG:.4f}, 당김 {-GRAV*DT*DT:.4f} → 새 자리 {new:.4f}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4), dpi=110)
for c, col, lab, en in ((0.0, "#e2577f", "보정 없음", "no correction"), (0.9, "#2f7fb8", "보정 90%", "90% correction")):
    t, tip, P = run(c)
    print(lab, "→ 끝점 높이(몸통 기준) 최고:", round(tip[30:].max(), 2), " 평균:", round(tip[30:].mean(), 2))
    a1.plot(t, tip, color=col, label=en)
    a2.plot(P[:, 0], P[:, 1] - P[0, 1], color=col, marker="o", ms=2, lw=1, label=en)
a1.axhline(0, color="k", lw=.8); a1.set_title("Tentacle tip height (above 0 = flipped over the bell)"); a1.set_xlabel("Time (s)"); a1.legend(); a1.grid(alpha=.3)
a2.set_title("Tentacle shape after 8 s"); a2.set_aspect("equal"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch05_tentacle.png")
