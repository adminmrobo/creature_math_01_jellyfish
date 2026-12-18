# 1장 구면좌표 — 각도 두 개로 종 모양 위 점 4,608개 찍기
# 실행: python ch01_sphere.py  →  ch01_sphere.png
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm                  # 한글 글꼴: 컴퓨터에 있는 것 하나 고르기
_have = {f.name for f in _fm.fontManager.ttflist}
plt.rcParams["font.family"] = [n for n in ("Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR", "Noto Sans KR") if n in _have][:1] or ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

RINGS, RIBS = 36, 128        # 위에서 아래 36줄, 둘레 128개
THETA_MAX = 1.72             # 꼭대기(0)에서 테두리까지 기울기 (라디안, 약 99도)
H = 0.82                     # 종의 납작한 정도

v = np.arange(1, RINGS + 1) / RINGS                 # 1/36 … 36/36  (꼭대기 0은 빼서 한 점에 128개가 겹치지 않게)
phi = 2 * np.pi * np.arange(RIBS) / RIBS            # 0 … 2π
V, PHI = np.meshgrid(v, phi, indexing="ij")         # 36 × 128 조합
theta = THETA_MAX * V
r = np.sin(theta)                                   # 가운데 축에서 떨어진 거리
x, z = r * np.cos(PHI), r * np.sin(PHI)
y = H * np.cos(theta)                               # 높이
print("점 개수:", x.size)                           # 4608

# 숫자로 한 번: 18번째 줄(v=0.5), 둘레 32번째(φ=90°)
t = THETA_MAX * 0.5
print(f"θ={t:.2f}  r=sin θ={np.sin(t):.3f}  y=0.82·cos θ={H*np.cos(t):.3f}  → (x,y,z)=({np.sin(t)*np.cos(np.pi/2):.3f}, {H*np.cos(t):.3f}, {np.sin(t):.3f})")

fig = plt.figure(figsize=(9, 4.5), dpi=110)
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.scatter(x, z, y, s=1.2, c=V, cmap="cool")
ax.set_title(f"점 {x.size:,}개로 만든 종 (36줄 × 128개)")
ax.set_box_aspect((1, 1, 0.7)); ax.view_init(elev=22, azim=35); ax.set_axis_off()
ax2 = fig.add_subplot(1, 2, 2)
th = np.linspace(0, THETA_MAX, 200)
ax2.plot(np.sin(th), H * np.cos(th), color="#2f7fb8", lw=2, label="옆에서 본 종 (θ: 0 → 1.72)")
ax2.plot(-np.sin(th), H * np.cos(th), color="#2f7fb8", lw=2)
ax2.scatter(np.sin(THETA_MAX * v), H * np.cos(THETA_MAX * v), s=14, color="#e0952f", zorder=3, label="36줄의 자리")
ax2.annotate("v=0.5 (18번째 줄)", (np.sin(t), H*np.cos(t)), (-0.35, 0.3), arrowprops=dict(arrowstyle="->"))
ax2.set_aspect("equal"); ax2.legend(loc="lower center", fontsize=8); ax2.set_title("옆에서 본 모습: 줄마다 높이와 반지름이 정해짐")
ax2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch01_sphere.png")
