# 8장(보너스) 소용돌이 고리 — 스토크스 정리: 둘레를 따라 모은 물살 = 안쪽 작은 소용돌이의 합
# 실행: python ch08_vortex.py  →  ch08_vortex.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
plt.rcParams["axes.unicode_minus"] = False

CORE, SPIN = 0.3, 5.0          # 소용돌이 심의 반지름 a, 심 안에서 도는 빠르기 ω
VORTS = [(-0.8, 0.0, -1), (0.8, 0.0, +1)]   # 해파리 단면: 왼쪽은 시계 방향(−), 오른쪽은 반시계(+)

def rigid(x, y, w=1.0):
    """통째로 도는 물 (강체 회전): F = (−ωy, ωx)"""
    return -w * y, w * x

def rankine(x, y, cx, cy, s, a=CORE, w=SPIN):
    """랭킨 소용돌이: 심 안은 통째로 돌고(빠르기 ωr), 심 밖은 ωa²/r로 줄어든다."""
    dx, dy = x - cx, y - cy
    r2 = dx * dx + dy * dy
    k = np.where(r2 < a * a, w, w * a * a / np.maximum(r2, 1e-12))   # 가운데서 0으로 나누지 않게
    return -s * k * dy, s * k * dx

def jelly(x, y):
    u = v = 0.0
    for cx, cy, s in VORTS:
        du, dv = rankine(x, y, cx, cy, s); u = u + du; v = v + dv
    return u, v

def walk(field, cx, cy, R, n=4000, reverse=False):
    """둘레를 n걸음으로 한 바퀴 돌며 F·dr(물살 × 한 걸음)을 모두 더한다."""
    t = np.linspace(0, 2 * np.pi, n + 1)
    if reverse: t = t[::-1]
    x, y = cx + R * np.cos(t), cy + R * np.sin(t)
    xm, ym = (x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2
    u, v = field(xm, ym)
    return float(np.sum(u * np.diff(x) + v * np.diff(y)))

def curl_sum(field, cx, cy, R, h=0.004):
    """안쪽을 h×h 칸으로 쪼개, 칸마다 회전도(∂v/∂x − ∂u/∂y) × 칸 넓이를 더한다."""
    g = np.arange(-R + h / 2, R, h)
    X, Y = np.meshgrid(cx + g, cy + g)
    inside = (X - cx) ** 2 + (Y - cy) ** 2 < R * R
    e = 1e-5
    dvdx = (field(X + e, Y)[1] - field(X - e, Y)[1]) / (2 * e)
    dudy = (field(X, Y + e)[0] - field(X, Y - e)[0]) / (2 * e)
    return float(np.sum((dvdx - dudy)[inside]) * h * h)

r3 = lambda z: f"{round(z, 3) + 0.0:.3f}"
print("① 통째로 도는 물 (ω = 1, 반지름 1인 원)")
print("   둘레를 걸으며 모은 합:", r3(walk(rigid, 0, 0, 1)), "  안쪽 회전도 2 × 넓이 π:", r3(2 * np.pi), "  칸으로 더한 합(어림):", r3(curl_sum(rigid, 0, 0, 1)))

G = 2 * np.pi * SPIN * CORE ** 2
print(f"② 해파리 소용돌이 하나의 세기 Γ = 2π × {SPIN} × {CORE}² =", r3(G))
for R in (0.2, 0.5, 1.0):
    print(f"   오른쪽 소용돌이를 반지름 {R} 고리로 감싸면:", r3(walk(jelly, 0.8, 0, R)))
print("   왼쪽 소용돌이를 감싸면:", r3(walk(jelly, -0.8, 0, 0.5)))
print("   두 소용돌이를 함께 감싸면:", r3(walk(jelly, 0, 0, 1.5)))
print("   소용돌이가 없는 곳(위쪽)을 감싸면:", r3(walk(jelly, 0, 1.0, 0.4)))
print("   오른쪽을 반대 방향(시계)으로 돌면:", r3(walk(jelly, 0.8, 0, 0.5, reverse=True)))

# ③ 작은 칸으로 쪼개도 안쪽 변은 서로 지워진다: 한 변 2인 정사각형을 20×20칸으로
n, L = 20, 2.0
h = L / n
def edge(x0, y0, x1, y1, m=50):
    t = np.linspace(0, 1, m + 1); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
    u, v = rigid((x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2)
    return float(np.sum(u * np.diff(x) + v * np.diff(y)))
def square(x0, y0, s):
    return edge(x0, y0, x0 + s, y0) + edge(x0 + s, y0, x0 + s, y0 + s) + edge(x0 + s, y0 + s, x0, y0 + s) + edge(x0, y0 + s, x0, y0)
cells = sum(square(-1 + i * h, -1 + j * h, h) for i in range(n) for j in range(n))
print("③ 정사각형(한 변 2)을 20×20 = 400칸으로 쪼갬")
print("   칸 하나의 둘레 합:", r3(square(-1, -1, h)), "  400칸을 모두 더하면:", r3(cells), "  바깥 둘레만 걸으면:", r3(square(-1, -1, L)))

# 그림
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4), dpi=110)
xs, ys = np.meshgrid(np.linspace(-2, 2, 36), np.linspace(-1.3, 1.3, 24))
U, V = jelly(xs, ys)
a1.streamplot(xs, ys, U, V, color=np.hypot(U, V), cmap="Blues", density=1.3, linewidth=.8)
for (cx, cy, R, c, lab) in ((0.8, 0, 0.5, "#e0952f", "+2.827"), (-0.8, 0, 0.5, "#e2577f", "-2.827"), (0, 0, 1.5, "#2f7fb8", "0.000")):
    a1.add_patch(plt.Circle((cx, cy), R, fill=False, ec=c, lw=2)); a1.text(cx, cy + R + 0.06, lab, color=c, ha="center", fontsize=9)
a1.set_aspect("equal"); a1.set_xlim(-2, 2); a1.set_ylim(-1.7, 1.7)
a1.set_title("Jellyfish wake (cross-section of a vortex ring)")
Rs = np.linspace(0.02, 1.2, 60)
a2.plot(Rs, [walk(jelly, 0.8, 0, R, n=800) for R in Rs], color="#e0952f", label="walk around the loop")
a2.plot(Rs, [curl_sum(jelly, 0.8, 0, R, h=0.01) for R in Rs], "--", color="#2f7fb8", label="add up tiny whirls inside")
a2.axvline(CORE, color="#999", lw=.8); a2.text(CORE + 0.02, 0.3, "core edge a = 0.3", fontsize=8, color="#666")
a2.set_xlabel("Loop radius R"); a2.set_title("Circulation: grows as R², then stays at 2.827"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch08_vortex.png")
