# 7장 빛 번짐 — 밝은 부분만 골라 가우시안으로 흐리게 한 뒤 다시 더하기
# 실행: python ch07_glow.py  →  ch07_glow.png
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm                  # 한글 글꼴: 컴퓨터에 있는 것 하나 고르기
_have = {f.name for f in _fm.fontManager.ttflist}
plt.rcParams["font.family"] = [n for n in ("Malgun Gothic", "AppleGothic", "NanumGothic", "Noto Sans CJK KR", "Noto Sans KR") if n in _have][:1] or ["sans-serif"]
plt.rcParams["axes.unicode_minus"] = False

def gaussian_weights(sigma, radius):
    x = np.arange(-radius, radius + 1)
    w = np.exp(-x**2 / (2 * sigma**2))
    return w / w.sum()                                 # 나눠 주는 몫의 합을 1로 (안 하면 화면이 점점 밝아짐)

w = gaussian_weights(1.0, 2)
print("나누기 전:", np.round(np.exp(-np.arange(-2, 3)**2 / 2), 3), " 합", round(np.exp(-np.arange(-2, 3)**2 / 2).sum(), 3))
print("나눈 뒤  :", np.round(w, 3), " 합", round(w.sum(), 3))

def blur(img, sigma):                                  # 가로로 한 번, 세로로 한 번
    r = int(3 * sigma); k = gaussian_weights(sigma, r)
    pad = np.pad(img, r, mode="constant")
    h = np.apply_along_axis(lambda row: np.convolve(row, k, mode="valid"), 1, pad)
    return np.apply_along_axis(lambda col: np.convolve(col, k, mode="valid"), 0, h)

rng = np.random.default_rng(3)
img = np.zeros((120, 200))
th = np.linspace(0.15, np.pi - 0.15, 60)              # 종 모양 테두리 점들
for x, y in zip(100 + 70 * np.cos(th), 85 - 60 * np.sin(th)):
    img[int(y), int(x)] = 1.0
img += (rng.random(img.shape) > 0.995) * 0.25          # 흐린 배경 점
bright = np.where(img > 0.5, img, 0)                   # ① 밝은 것만 고르기
glow = blur(bright, 4) * 18                            # ② 흐리게 ③ 세기
out = np.clip(img + glow, 0, 1)                        # ④ 원래 그림에 더하기

fig, ax = plt.subplots(1, 3, figsize=(9, 2.6), dpi=110)
for a, im, tt in zip(ax, (img, glow.clip(0, 1), out), ("원래 점", "밝은 점만 흐리게", "더한 결과 (빛 번짐)")):
    a.imshow(im, cmap="magma", vmin=0, vmax=1); a.set_title(tt); a.axis("off")
plt.tight_layout(); plt.savefig("ch07_glow.png")
