// 6장 실험: 거리가 2배면 크기는 절반, 흐려짐은 따로
import { panel, loop, C, label } from '../chapter.js';
const haze = d => Math.min(1, Math.max(0.18, 1.15 - d / 26));
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'z', label: '해파리까지 거리 (멈춘 뒤 움직여 보세요)', min: 1, max: 30, step: 0.5, value: 8, dp: 1 },
  ], toggles: [{ key: 'fog', label: '연무(멀수록 흐리게) 켜기', value: true }] });
  const g = p.g;
  loop(p, () => {}, () => {
    const z = p.st.running ? 13.5 - 11.5 * Math.cos(p.st.t * 0.5) : p.val.z, fog = p.val.fog;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const ex = 40, ey = 210, sx = 100, k = 15, jx = ex + z * k, half = 1;
    label(g, '위에서 내려다본 모습', 20, 30, C.text, 13);
    g.fillStyle = C.white; g.beginPath(); g.arc(ex, ey, 6, 0, 7); g.fill(); label(g, '눈', ex - 6, ey + 26, C.sub, 12);
    g.strokeStyle = C.green; g.lineWidth = 2; g.beginPath(); g.moveTo(sx, ey - 110); g.lineTo(sx, ey + 110); g.stroke(); g.lineWidth = 1;
    label(g, '화면', sx - 12, ey - 118, C.green, 12);
    g.strokeStyle = 'rgba(127,211,255,.5)'; g.beginPath(); g.moveTo(ex, ey); g.lineTo(jx, ey - half * k * 4); g.moveTo(ex, ey); g.lineTo(jx, ey + half * k * 4); g.stroke();
    g.strokeStyle = C.cyan; g.lineWidth = 3; g.beginPath(); g.moveTo(jx, ey - half * k * 4); g.lineTo(jx, ey + half * k * 4); g.stroke(); g.lineWidth = 1;
    const hs = (sx - ex) * half * 4 / z;
    g.strokeStyle = C.coral; g.lineWidth = 4; g.beginPath(); g.moveTo(sx, ey - hs); g.lineTo(sx, ey + hs); g.stroke(); g.lineWidth = 1;
    label(g, `거리 ${z.toFixed(1)}`, jx - 20, ey + 90, C.cyan, 12);
    // 오른쪽: 화면에 보이는 모습
    const bx = 620, by = 210, sz = 260 / z, a = fog ? haze(z) : 1;
    g.strokeStyle = C.grid; g.strokeRect(bx - 160, by - 170, 320, 340);
    label(g, '화면에 보이는 모습', bx - 150, by - 180, C.text, 13);
    g.fillStyle = `rgba(127,211,255,${0.85 * a})`; g.beginPath(); g.ellipse(bx, by - sz * 0.2, sz, sz * 0.75, 0, Math.PI, 0); g.fill();
    g.strokeStyle = `rgba(199,166,255,${0.8 * a})`;
    for (let i = -3; i <= 3; i++) { g.beginPath(); g.moveTo(bx + i * sz / 4, by - sz * 0.2); g.lineTo(bx + i * sz / 4 + Math.sin(p.st.t * 2 + i) * sz * 0.08, by + sz * 1.1); g.stroke(); }
    p.read.textContent = `화면 위 크기 = 실제 크기 ÷ 거리 = 1 ÷ ${z.toFixed(1)} = ${(1 / z).toFixed(3)}   (거리 2 → 0.5, 거리 4 → 0.25)\n`
      + `흐림 계수 = 1.15 − 거리 ÷ 26 (0.18 ~ 1 사이로 자름) = ${haze(z).toFixed(2)}  ${fog ? '' : '← 지금은 꺼서 멀어도 밝음'}`;
  });
}
