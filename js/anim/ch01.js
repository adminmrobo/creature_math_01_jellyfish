// 1장 실험: 각도 두 개로 점 자리 정하기
import { panel, loop, C, label } from '../chapter.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 440, sliders: [
    { key: 'rings', label: '위에서 아래 줄 수', min: 2, max: 36, step: 1, value: 36, dp: 0 },
    { key: 'ribs', label: '둘레 개수', min: 4, max: 128, step: 4, value: 128, dp: 0 },
    { key: 'vi', label: '짚어 볼 줄 (위에서 몇 번째)', min: 1, max: 36, step: 1, value: 18, dp: 0 },
    { key: 'pj', label: '짚어 볼 자리 (둘레 몇 번째)', min: 0, max: 127, step: 1, value: 32, dp: 0 },
  ] });
  const TH = 1.72, H = 0.82, g = p.g; let ang = 0.5;
  const pt = (v, phi) => { const t = TH * v, r = Math.sin(t); return [r * Math.cos(phi), H * Math.cos(t), r * Math.sin(phi)]; };
  function proj([x, y, z]) {             // 돌려서 화면에 놓기
    const c = Math.cos(ang), s = Math.sin(ang);
    const X = x * c - z * s, Z = x * s + z * c;
    const tp = 0.42, Y = y * Math.cos(tp) - Z * Math.sin(tp), D = y * Math.sin(tp) + Z * Math.cos(tp);
    return [280 + X * 170, 230 - Y * 170, D];
  }
  loop(p, dt => { ang += dt * 0.3; }, () => {
    const R = p.val.rings | 0, B = p.val.ribs | 0, vi = Math.min(p.val.vi, R) | 0, pj = Math.min(p.val.pj, B - 1) | 0;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 440);
    for (let i = 1; i <= R; i++) for (let j = 0; j < B; j++) {
      const [x, y, d] = proj(pt(i / R, 2 * Math.PI * j / B));
      const a = 0.35 + 0.65 * (d + 1) / 2;
      g.fillStyle = i === vi ? `rgba(242,177,85,${a})` : j === pj ? `rgba(127,211,255,${a})` : `rgba(180,220,255,${a * 0.55})`;
      g.fillRect(x - 1.3, y - 1.3, 2.6, 2.6);
    }
    const P = pt(vi / R, 2 * Math.PI * pj / B), [hx, hy] = proj(P);
    g.fillStyle = C.coral; g.beginPath(); g.arc(hx, hy, 6, 0, 7); g.fill();
    label(g, `점 ${R} × ${B} = ${(R * B).toLocaleString()}개`, 24, 34, C.text, 16);
    label(g, '주황 = 짚은 줄,  하늘 = 짚은 세로선,  분홍 = 두 선이 만나는 점', 24, 420, C.sub, 12.5);
    // 오른쪽: 옆에서 본 θ, 위에서 본 φ
    const ox = 640, oy = 150, s = 95, th = TH * vi / R;
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(ox, oy - 100); g.lineTo(ox, oy + 40); g.stroke();
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath();
    for (let k = 0; k <= 60; k++) { const t = TH * k / 60; const X = ox + Math.sin(t) * s, Y = oy - H * Math.cos(t) * s; k ? g.lineTo(X, Y) : g.moveTo(X, Y); }
    g.stroke(); g.lineWidth = 1;
    const ex = ox + Math.sin(th) * s, ey = oy - H * Math.cos(th) * s;
    g.strokeStyle = C.amber; g.beginPath(); g.moveTo(ox, oy); g.lineTo(ex, ey); g.stroke();
    g.beginPath(); g.arc(ox, oy, 28, -Math.PI / 2, -Math.PI / 2 + th); g.stroke();
    g.fillStyle = C.coral; g.beginPath(); g.arc(ex, ey, 5, 0, 7); g.fill();
    label(g, '옆에서 본 모습: 꼭대기에서 기울기 θ', ox - 30, 34, C.text, 13);
    label(g, `θ = 1.72 × ${vi}/${R} = ${th.toFixed(2)}`, ox + 8, oy + 34, C.amber, 13);
    const tx = 680, ty = 330, tr = 60, ph = 2 * Math.PI * pj / B;
    g.strokeStyle = C.cyan; g.beginPath(); g.arc(tx, ty, tr, 0, 7); g.stroke();
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(tx, ty); g.lineTo(tx + tr + 10, ty); g.stroke();
    g.strokeStyle = C.amber; g.beginPath(); g.moveTo(tx, ty); g.lineTo(tx + Math.cos(ph) * tr, ty + Math.sin(ph) * tr); g.stroke();
    g.beginPath(); g.arc(tx, ty, 20, 0, ph); g.stroke();
    g.fillStyle = C.coral; g.beginPath(); g.arc(tx + Math.cos(ph) * tr, ty + Math.sin(ph) * tr, 5, 0, 7); g.fill();
    label(g, '위에서 본 모습: 둘레 각도 φ', tx - 90, ty - 74, C.text, 13);
    label(g, `φ = 360° × ${pj}/${B} = ${(360 * pj / B).toFixed(1)}°`, tx - 90, ty + 88, C.amber, 13);
    p.read.textContent = `짚은 점: 위에서 ${vi}번째 줄(v = ${vi}/${R} = ${(vi / R).toFixed(3)}), 둘레 ${pj}번째(φ = ${(360 * pj / B).toFixed(1)}°)\n`
      + `θ = 1.72 × v = ${th.toFixed(3)}  →  반지름 r = sin θ = ${Math.sin(th).toFixed(3)},  높이 y = 0.82 × cos θ = ${(H * Math.cos(th)).toFixed(3)}\n`
      + `x = r × cos φ = ${P[0].toFixed(3)},  z = r × sin φ = ${P[2].toFixed(3)}`;
  });
}
