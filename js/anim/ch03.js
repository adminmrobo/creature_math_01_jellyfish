// 3장 실험: 나머지 연산으로 만든 박동
import { panel, loop, C, label } from '../chapter.js';
import { bellPoint } from '../jelly-core.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'period', label: '박동 주기 (초)', min: 0.6, max: 3, step: 0.05, value: 1.5 },
    { key: 'fast', label: '오므리는 시간 (초)', min: 0.05, max: 0.6, step: 0.01, value: 0.18 },
    { key: 'slow', label: '펴지는 느림', min: 0.1, max: 1.5, step: 0.05, value: 0.6 },
  ], toggles: [{ key: 'noend', label: '끝 맞춤 빼기 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g;
  const pulse = (t, P, F, S, noend) => { const u = ((t % P) + P) % P; if (u < F) return Math.sin(0.5 * Math.PI * u / F);
    if (noend) return Math.exp(-(u - F) / S); const e = Math.exp(-(P - F) / S); return (Math.exp(-(u - F) / S) - e) / (1 - e); };
  loop(p, () => {}, () => {
    const { period: P, fast: F, slow: S, noend } = p.val, t = p.st.t, u = ((t % P) + P) % P, s = pulse(t, P, F, S, noend);
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const gx = 40, gy = 190, gw = 520, gh = 140, span = 2 * P, t0 = Math.max(0, t - span * 0.75);
    for (let k = Math.floor(t0 / P); k * P < t0 + span; k++) {
      const x0 = gx + (k * P - t0) / span * gw, x1 = gx + (k * P + F - t0) / span * gw;
      g.fillStyle = 'rgba(242,177,85,.18)'; g.fillRect(Math.max(gx, x0), gy - gh, Math.max(0, Math.min(gx + gw, x1) - Math.max(gx, x0)), gh);
    }
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath();
    for (let i = 0; i <= 400; i++) { const tt = t0 + span * i / 400, x = gx + gw * i / 400, y = gy - gh * pulse(tt, P, F, S, noend); i ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); g.lineWidth = 1;
    g.fillStyle = C.coral; g.beginPath(); g.arc(gx + (t - t0) / span * gw, gy - gh * s, 6, 0, 7); g.fill();
    label(g, '오므린 정도 (주황 구간 = 오므리는 시간)', gx, gy - gh - 12, C.text, 13);
    label(g, '시간 →', gx + gw, gy + 18, C.sub, 12, 'right');
    // 나머지 시계
    const cx = 300, cy = 320, r = 60;
    g.strokeStyle = C.grid; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
    g.strokeStyle = C.amber; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * F / P); g.stroke(); g.lineWidth = 1;
    const ua = -Math.PI / 2 + 2 * Math.PI * u / P;
    g.strokeStyle = C.white; g.lineWidth = 2; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(ua) * r, cy + Math.sin(ua) * r); g.stroke(); g.lineWidth = 1;
    label(g, '나머지 시계: 한 바퀴 = 주기', cx - 110, cy + r + 26, C.sub, 12);
    // 종 단면
    const bx = 730, by = 180, sc = 110, q = { squeeze: 0.36, period: P }, o = [0, 0, 0];
    g.strokeStyle = C.cyan; g.lineWidth = 2;
    for (const side of [0, Math.PI]) { g.beginPath(); for (let k = 0; k <= 40; k++) { bellPoint(k / 40, side, s, 0, q, o); const X = bx + o[0] * sc, Y = by - o[1] * sc; k ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); }
    g.lineWidth = 1;
    for (const side of [0, Math.PI]) { bellPoint(1, side, s, 0, q, o); g.fillStyle = C.white; g.beginPath(); g.arc(bx + o[0] * sc, by - o[1] * sc, 4, 0, 7); g.fill(); }
    label(g, '종 단면', bx, by - 110, C.text, 13, 'center');
    p.read.textContent = `시각 t = ${t.toFixed(2)}초  →  ${t.toFixed(2)} ÷ ${P.toFixed(2)}의 나머지 u = ${u.toFixed(2)}초\n`
      + (u < F ? `u < ${F.toFixed(2)} 이므로 오므리는 중: sin(90° × ${u.toFixed(2)}/${F.toFixed(2)}) = ${s.toFixed(3)}`
               : `u ≥ ${F.toFixed(2)} 이므로 펴지는 중: 박동 = ${s.toFixed(3)}` + (noend ? '  (끝 맞춤을 빼서 주기 끝에서 뚝 끊깁니다)' : ''));
  });
}
