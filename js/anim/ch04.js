// 4장 실험: 밀고, 물이 깎고
import { panel, loop, C, label } from '../chapter.js';
import { pulse, bellPoint } from '../jelly-core.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'thrust', label: '미는 힘', min: 0, max: 6, step: 0.1, value: 2.6, dp: 1 },
    { key: 'water', label: '1/30초마다 남는 속도', min: 0.9, max: 0.999, step: 0.001, value: 0.98, dp: 3 },
  ] });
  const g = p.g; let v = 0, y = 0; const hist = [];
  p.st.onReset = () => { v = 0; y = 0; hist.length = 0; };
  loop(p, dt => {
    const t = p.st.t, u = t % 1.5;
    if (u < 0.18) v += p.val.thrust * dt;
    v *= Math.pow(p.val.water, dt * 30); v -= 0.10 * dt; y += v * dt;
    hist.push(v); if (hist.length > 240) hist.shift();
  }, () => {
    const t = p.st.t, s = pulse(t);
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    // 왼쪽 수조: 높이는 3만큼마다 돌아옴
    const tx = 40, tw = 260, top = 30, bot = 390;
    g.strokeStyle = C.grid; g.strokeRect(tx, top, tw, bot - top);
    const off = ((y % 3) + 3) % 3, scale = 110;
    for (let k = -1; k < 5; k++) { const yy = bot - ((k - off) * 1 + 0.2) * scale * 0.9; if (yy > top && yy < bot) { g.strokeStyle = 'rgba(255,255,255,.05)'; g.beginPath(); g.moveTo(tx, yy); g.lineTo(tx + tw, yy); g.stroke(); } }
    const jx = tx + tw / 2, jy = bot - 150, o = [0, 0, 0], q = { squeeze: 0.3, period: 1.5 };
    g.strokeStyle = C.cyan; g.lineWidth = 2;
    for (const side of [0, Math.PI]) { g.beginPath(); for (let k = 0; k <= 30; k++) { bellPoint(k / 30, side, s, t, q, o); const X = jx + o[0] * 60, Y = jy - o[1] * 60; k ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); }
    g.lineWidth = 1; g.strokeStyle = 'rgba(199,166,255,.7)';
    for (let k = -3; k <= 3; k++) { g.beginPath(); g.moveTo(jx + k * 12, jy + 10); for (let i = 1; i < 12; i++) g.lineTo(jx + k * 12 + Math.sin(i * 0.6 - t * 3 + k) * 4, jy + 10 + i * 9 + v * i * 4); g.stroke(); }
    label(g, `높이 ${y.toFixed(2)}`, tx + 10, top + 22, C.text, 13);
    // 오른쪽 속도 그래프
    const gx = 340, gy = 360, gw = 500, gh = 300;
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    const vmax = Math.max(0.8, ...hist.map(Math.abs));
    g.strokeStyle = C.amber; g.lineWidth = 2; g.beginPath();
    hist.forEach((h, i) => { const X = gx + gw * i / 240, Y = gy - gh * 0.5 - gh * 0.45 * h / vmax; i ? g.lineTo(X, Y) : g.moveTo(X, Y); });
    g.stroke(); g.lineWidth = 1;
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(gx, gy - gh * 0.5); g.lineTo(gx + gw, gy - gh * 0.5); g.stroke();
    label(g, '속도 (최근 8초): 오므릴 때 위로 뛰고, 매 장면 조금씩 깎임', gx, gy - gh - 10, C.text, 13);
    const keep = Math.pow(p.val.water, 30);
    p.read.textContent = `지금 속도 ${v.toFixed(3)}, 높이 ${y.toFixed(2)}  ·  오므리는 0.18초 동안 장면마다 +${(p.val.thrust / 30).toFixed(4)}\n`
      + `1초(30장면) 뒤 남는 비율 = ${p.val.water.toFixed(3)}^30 = ${keep.toFixed(4)}  →  1초 만에 속도의 ${(100 * (1 - keep)).toFixed(0)}%가 사라짐`;
  });
}
