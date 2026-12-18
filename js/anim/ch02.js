// 2장 실험: 내적과 거듭제곱으로 테두리를 밝게
import { panel, loop, C, label } from '../chapter.js';
const bright = (ndv, pw) => 0.12 + 1.5 * Math.pow(1 - Math.abs(ndv), pw);
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'pw', label: '가장자리 빛 지수', min: 0.5, max: 6, step: 0.1, value: 2.2, dp: 1 },
    { key: 'pick', label: '짚어 볼 점의 각도 (멈춘 뒤 움직여 보세요)', min: 0, max: 90, step: 1, value: 78, dp: 0, fmt: v => v + '°' },
  ] });
  const g = p.g;
  loop(p, () => {}, () => {
    const pw = p.val.pw, alpha = p.st.running ? 45 - 45 * Math.cos(p.st.t * 0.7) : p.val.pick;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const cx = 210, cy = 210, R = 140;
    for (let k = 0; k < 96; k++) {
      const a = 2 * Math.PI * k / 96, ndv = Math.cos(a), b = bright(ndv, pw) / 1.62;
      g.fillStyle = `rgba(${120 + 135 * b},${200 + 55 * b},255,${0.15 + 0.85 * b})`;
      g.beginPath(); g.arc(cx + Math.cos(a) * R, cy - Math.sin(a) * R, 5, 0, 7); g.fill();
    }
    label(g, '눈', 452, 216, C.text, 16); g.fillStyle = C.white; g.beginPath(); g.arc(432, 210, 6, 0, 7); g.fill();
    const ar = alpha * Math.PI / 180, px = cx + Math.cos(ar) * R, py = cy - Math.sin(ar) * R;
    const arrow = (x0, y0, dx, dy, col) => { g.strokeStyle = col; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + dx, y0 + dy); g.stroke(); g.lineWidth = 1;
      const an = Math.atan2(dy, dx); g.fillStyle = col; g.beginPath(); g.moveTo(x0 + dx, y0 + dy); g.lineTo(x0 + dx - 10 * Math.cos(an - .4), y0 + dy - 10 * Math.sin(an - .4)); g.lineTo(x0 + dx - 10 * Math.cos(an + .4), y0 + dy - 10 * Math.sin(an + .4)); g.fill(); };
    arrow(px, py, Math.cos(ar) * 70, -Math.sin(ar) * 70, C.amber);
    arrow(px, py, 70, 0, C.green);
    g.strokeStyle = C.white; g.beginPath(); g.arc(px, py, 26, -ar, 0); g.stroke();
    g.fillStyle = C.coral; g.beginPath(); g.arc(px, py, 7, 0, 7); g.fill();
    label(g, '주황 = 바깥 방향,  초록 = 눈 쪽 방향', 24, 400, C.sub, 12.5);
    // 오른쪽 그래프
    const gx = 520, gy = 340, gw = 320, gh = 260;
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath();
    for (let d = 0; d <= 90; d++) { const x = gx + gw * d / 90, y = gy - gh * bright(Math.cos(d * Math.PI / 180), pw) / 1.7; d ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); g.lineWidth = 1;
    const b = bright(Math.cos(ar), pw);
    g.fillStyle = C.coral; g.beginPath(); g.arc(gx + gw * alpha / 90, gy - gh * b / 1.7, 6, 0, 7); g.fill();
    label(g, '각도 0° (정면)', gx, gy + 20, C.sub, 12); label(g, '90° (테두리)', gx + gw, gy + 20, C.sub, 12, 'right');
    label(g, '밝기', gx, gy - gh - 10, C.text, 13);
    const ndv = Math.cos(ar);
    p.read.textContent = `두 방향 사이 각도 ${alpha.toFixed(0)}°  →  내적 = cos ${alpha.toFixed(0)}° = ${ndv.toFixed(3)}\n`
      + `1 − ${ndv.toFixed(3)} = ${(1 - ndv).toFixed(3)}  →  ${(1 - ndv).toFixed(3)}^${pw.toFixed(1)} = ${Math.pow(1 - ndv, pw).toFixed(3)}  →  밝기 = 0.12 + 1.5 × ${Math.pow(1 - ndv, pw).toFixed(3)} = ${b.toFixed(3)}`;
  });
}
