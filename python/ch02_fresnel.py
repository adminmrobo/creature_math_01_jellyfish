# 2장 가장자리 빛 — 내적과 거듭제곱으로 테두리를 밝게
# 실행: python ch02_fresnel.py  →  ch02_fresnel.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
plt.rcParams["axes.unicode_minus"] = False

def brightness(ndv, power=2.2):
    """ndv: 바깥 방향과 눈 방향이 맞는 정도(내적, -1~1). 절댓값을 써서 뒷면도 같은 규칙."""
    f = (1 - np.abs(ndv)) ** power
    return 0.12 + 1.5 * f

# 숫자로 한 번
for ndv in (1.0, 0.5, 0.2, 0.0):
    print(f"맞는 정도 {ndv:.1f} → 1-{ndv:.1f}={1-ndv:.1f} → {1-ndv:.1f}^2.2={(1-ndv)**2.2:.3f} → 밝기 {brightness(ndv):.3f}")

# 내적 계산 예: 바깥 방향 (0.6, 0.8), 눈 방향 (0, 1)
n, e = np.array([0.6, 0.8]), np.array([0.0, 1.0])
print("내적 =", 0.6*0 + 0.8*1, "=", n @ e)

ang = np.linspace(0, 90, 181)                      # 바깥 방향과 눈 방향 사이 각도
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.2), dpi=110)
for p, c in ((1, "#9bb7cc"), (2.2, "#2f7fb8"), (5, "#e2577f")):
    a1.plot(ang, brightness(np.cos(np.radians(ang)), p), color=c, lw=2, label=f"power {p}")
a1.set_xlabel("Angle between surface normal and view direction (deg)"); a1.set_ylabel("Brightness"); a1.legend(); a1.grid(alpha=.3)
a1.set_title("Closer to 90° (the rim) = brighter")
# 단면 원: 점마다 밝기
th = np.linspace(0, 2*np.pi, 120, endpoint=False)
ndv = np.cos(th)                                    # 눈은 오른쪽에서 봄: 바깥 방향 (cos, sin) · 눈 방향 (1, 0) = cos
a2.scatter(np.cos(th), np.sin(th), c=brightness(ndv), cmap="Blues_r", s=40, vmin=0, vmax=1.7)
a2.annotate("◀ eye (viewing from the right)", (1.25, 0), fontsize=11, va="center")
a2.set_xlim(-1.4, 2.4); a2.set_aspect("equal"); a2.axis("off")
a2.set_title("Cross-section: facing = dark, rim = bright", fontsize=10)
plt.tight_layout(); plt.savefig("ch02_fresnel.png")
