// 7장 실험: 가우시안 흐림과 빛 번짐
import { panel, loop, C, label } from '../chapter.js';
function weights(sig, norm) {
  const r = Math.max(1, Math.ceil(2 * sig)), w = [];   // 반지름 2σ까지 (본문 예시와 같은 값)
  for (let x = -r; x <= r; x++) w.push(Math.exp(-x * x / (2 * sig * sig)));
  if (norm) { const s = w.reduce((a, b) => a + b, 0); return w.map(v => v / s); }
  return w;
}
export function mount(root) {
  const p = panel(root, { w: 880, h: 440, sliders: [
    { key: 'sig', label: '퍼지는 넓이 σ (시그마)', min: 0.5, max: 4, step: 0.1, value: 1, dp: 1 },
    { key: 'str', label: '번짐 세기', min: 0, max: 3, step: 0.05, value: 1.2, dp: 2 },
  ], toggles: [
    { key: 'norm', label: '나눠 주는 몫의 합을 1로 맞추기', value: true },
    { key: 'pick', label: '밝은 것만 골라서 흐리기', value: true },
  ] });
  const g = p.g, W = 176, H = 66, img = new Float32Array(W * H), tmp = new Float32Array(W * H), out = new Float32Array(W * H);
  const off = document.createElement('canvas'); off.width = W; off.height = H; const og = off.getContext('2d'); const id = og.createImageData(W, H);
  const seed = []; for (let i = 0; i < 90; i++) seed.push([Math.random() * W | 0, Math.random() * H | 0]);
  loop(p, () => {}, () => {
    const { sig, str, norm, pick } = p.val, w = weights(sig, norm), r = (w.length - 1) / 2;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 440);
    // 위: 한 줄짜리 픽셀 21개
    const n = 21, bw = 30, x0 = 440 - n * bw / 2, base = 170, hh = 110, row = new Array(n).fill(0); row[10] = 1;
    const bl = row.map((_, i) => { let s = 0; for (let k = -r; k <= r; k++) { const j = i + k; if (j >= 0 && j < n) s += row[j] * w[k + r]; } return s; });
    for (let i = 0; i < n; i++) {
      g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(x0 + i * bw + 3, base - row[i] * hh, bw - 6, row[i] * hh);
      g.fillStyle = C.amber; g.fillRect(x0 + i * bw + 7, base - Math.min(bl[i], 1.5) * hh, bw - 14, Math.min(bl[i], 1.5) * hh);
    }
    const sum = bl.reduce((a, b) => a + b, 0);
    label(g, `흰 막대 = 원래 밝은 점 하나,  주황 = 흐린 뒤 (합계 ${sum.toFixed(2)}${norm ? '' : ' ← 1보다 커서 화면이 밝아짐'})`, 24, 34, C.text, 13);
    // 아래: 작은 그림에 빛 번짐
    const tt = p.st.t; img.fill(0);
    for (const [x, y] of seed) img[y * W + x] = 0.22;
    for (let k = 0; k < 46; k++) { const a = 0.2 + 2.74 * k / 45, x = (W / 2 + Math.cos(a) * 62) | 0, y = (H - 8 - Math.sin(a) * 50 * (0.9 + 0.1 * Math.sin(tt * 4))) | 0; if (y >= 0 && y < H) img[y * W + x] = 1; }
    const src = pick ? img.map(v => (v > 0.5 ? v : 0)) : img;
    const wk = weights(sig * 2, norm), rk = (wk.length - 1) / 2;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0; for (let k = -rk; k <= rk; k++) { const xx = x + k; if (xx >= 0 && xx < W) s += src[y * W + xx] * wk[k + rk]; } tmp[y * W + x] = s; }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0; for (let k = -rk; k <= rk; k++) { const yy = y + k; if (yy >= 0 && yy < H) s += tmp[yy * W + x] * wk[k + rk]; } out[y * W + x] = img[y * W + x] + s * str * 4; }
    for (let i = 0; i < W * H; i++) { const v = Math.min(1, out[i]); id.data[i * 4] = 120 * v + 135 * v * v; id.data[i * 4 + 1] = 200 * v; id.data[i * 4 + 2] = 255 * Math.min(1, v * 1.3); id.data[i * 4 + 3] = 255; }
    og.putImageData(id, 0, 0); g.imageSmoothingEnabled = true; g.drawImage(off, 440 - W * 1.9, 200, W * 3.8, H * 3.6);
    label(g, pick ? '밝은 점만 골라 흐린 뒤 원래 그림에 더함' : '모든 점을 흐려서 더함 → 배경까지 뿌옇게', 440, 432, C.sub, 12.5, 'center');
    p.read.textContent = `나눠 주는 몫 (가운데 다섯 개): ${w.slice(Math.max(0, r - 2), r + 3).map(v => v.toFixed(3)).join(', ')}  ·  전체 합 ${w.reduce((a, b) => a + b, 0).toFixed(3)}`;
  });
}
