// 5장 실험: 점 사슬 촉수 — 보정을 끄면 튀어 오른다
import { panel, loop, C, label } from '../chapter.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 440, sliders: [
    { key: 'drag', label: '움직임이 남는 비율', min: 0.9, max: 0.999, step: 0.001, value: 0.985, dp: 3 },
    { key: 'grav', label: '아래로 당기는 힘', min: 0, max: 10, step: 0.5, value: 5, dp: 1 },
  ], toggles: [{ key: 'fix', label: '보정 켜기 (끌려간 거리의 90%를 지난 자리에도 반영)', value: true }] });
  const g = p.g, N = 40, SEG = 0.08, S = 85, DT = 1 / 30;
  let P = [], Q = [], drag = null, flips = 0, wasUp = false;
  const reset = () => { P = []; Q = []; for (let i = 0; i < N; i++) { P.push([0, -i * SEG]); Q.push([0, -i * SEG]); } flips = 0; };
  reset(); p.st.onReset = reset;
  const toWorld = e => { const r = p.cv.getBoundingClientRect(); return [((e.clientX - r.left) * 880 / r.width - 440) / S, -((e.clientY - r.top) * 440 / r.height - 140) / S]; };
  p.cv.addEventListener('pointerdown', e => { drag = toWorld(e); p.cv.setPointerCapture(e.pointerId); });
  p.cv.addEventListener('pointermove', e => { if (drag) drag = toWorld(e); });
  p.cv.addEventListener('pointerup', () => { drag = null; });
  p.cv.style.touchAction = 'none';
  requestAnimationFrame(() => { const st = p.cv.parentElement; st.scrollLeft = (st.scrollWidth - st.clientWidth) / 2; });   // 폰: 촉수가 있는 가운데부터 보이게
  loop(p, () => {
    const t = p.st.t;
    P[0] = drag ? drag : [0.9 * Math.sin(2 * Math.PI * t / 3), 0.25 * Math.sin(2 * Math.PI * t / 1.5) ** 2];  // 몸통이 3초에 한 번 좌우로 흔들림
    const gg = p.val.grav * DT * DT;
    for (let i = 1; i < N; i++) { const now = P[i].slice(); P[i] = [now[0] + (now[0] - Q[i][0]) * p.val.drag, now[1] + (now[1] - Q[i][1]) * p.val.drag - gg]; Q[i] = now; }
    const k = p.val.fix ? 0.9 : 0;
    for (let i = 1; i < N; i++) {
      const dx = P[i][0] - P[i - 1][0], dy = P[i][1] - P[i - 1][1], L = Math.hypot(dx, dy) || 1e-9;
      const nx = P[i - 1][0] + dx * SEG / L, ny = P[i - 1][1] + dy * SEG / L;
      Q[i][0] += (nx - P[i][0]) * k; Q[i][1] += (ny - P[i][1]) * k; P[i] = [nx, ny];
    }
    const up = P[N - 1][1] > P[0][1]; if (up && !wasUp) flips++; wasUp = up;
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 440);
    const X = x => 440 + x * S, Y = y => 140 - y * S;
    g.strokeStyle = C.grid; g.setLineDash([4, 6]); g.beginPath(); g.moveTo(0, Y(P[0][1])); g.lineTo(880, Y(P[0][1])); g.stroke(); g.setLineDash([]);
    label(g, '몸통 높이 — 촉수 끝이 이 선 위로 가면 "튀어 오름"', 12, Y(P[0][1]) - 8, C.sub, 12);
    for (let i = 1; i < N; i++) { g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(X(Q[i][0]) - 1.5, Y(Q[i][1]) - 1.5, 3, 3); }
    g.strokeStyle = 'rgba(199,166,255,.5)'; g.beginPath(); P.forEach((q, i) => i ? g.lineTo(X(q[0]), Y(q[1])) : g.moveTo(X(q[0]), Y(q[1]))); g.stroke();
    P.forEach((q, i) => { g.fillStyle = i === 0 ? C.white : i === N - 1 ? C.coral : C.lilac; g.beginPath(); g.arc(X(q[0]), Y(q[1]), i === 0 || i === N - 1 ? 6 : 3.2, 0, 7); g.fill(); });
    label(g, '흰 점 = 몸통에 붙은 점 (끌어서 움직여 보세요),  흐린 점 = 지난 자리,  분홍 = 끝점', 12, 428, C.sub, 12);
    const tip = P[N - 1][1] - P[0][1];
    p.read.textContent = `보정 ${p.val.fix ? '켬' : '끔'} · 남는 비율 ${p.val.drag.toFixed(3)} · 당김 ${p.val.grav.toFixed(1)}\n`
      + `끝점 높이(몸통 기준) ${tip.toFixed(2)}  ·  끝점이 몸통 위로 튄 횟수 ${flips}번`;
  });
}
