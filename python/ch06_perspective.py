# 6장 원근 — 화면 위 크기 = 실제 크기 ÷ 거리, 흐려짐은 따로 계산
# 실행: python ch06_perspective.py  →  ch06_perspective.png
import numpy as np
import matplotlib.pyplot as plt
# 그래프 글자는 영어로 둡니다 (Colab 등 한글 글꼴이 없는 곳에서도 깨지지 않게)
plt.rcParams["axes.unicode_minus"] = False

def project(x, z):
    """눈에서 z만큼 떨어진 곳, 옆으로 x만큼 있는 점 → 화면 위 자리 (z는 0보다 커야 함)"""
    if z <= 0:
        raise ValueError("눈 뒤(z≤0)에 있는 점은 화면에 그리지 않습니다")
    return x / z

def haze(dist):
    """멀수록 흐리게: 원근과는 별개로 정한 규칙 (놀이터 셰이더와 같은 식)"""
    return np.clip(1.15 - dist / 26, 0.18, 1.0)

for z in (2, 4, 8, 20):
    print(f"거리 {z:>2} → 옆 1만큼인 점이 화면에서 {project(1, z):.3f}, 흐림 계수 {haze(z):.2f}")

d = np.linspace(1, 30, 300)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
a1.plot(d, 1 / d, color="#2f7fb8", lw=2); a1.set_title("Size: twice as far = half as big (perspective)")
a1.set_xlabel("Distance"); a1.grid(alpha=.3)
a2.plot(d, haze(d), color="#e0952f", lw=2); a2.set_title("Brightness: fainter with distance (separate haze rule)")
a2.set_xlabel("Distance"); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch06_perspective.png")
