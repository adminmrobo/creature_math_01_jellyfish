// 8장(보너스) 실험: 해파리 뒤 소용돌이 두 개, 고리 하나 — 둘레 합 = 안쪽 회전도 합
import { panel, loop, C, label } from '../chapter.js';
const A = 0.3;                                      // 소용돌이 심 반지름
const VORTS = [[-0.8, 0, -1], [0.8, 0, +1]];        // 왼쪽 시계(−), 오른쪽 반시계(+)
const S = 110, OX = 300, OY = 215;                  // 화면 배율과 가운데
const X = x => OX + x * S, Y = y => OY - y * S;

function field(x, y, w) {                           // 랭킨 소용돌이 두 개의 합
  let u = 0, v = 0;
  for (const [cx, cy, s] of VORTS) {
    const dx = x - cx, dy = y - cy, r2 = dx * dx + dy * dy;
    const k = r2 < A * A ? w : w * A * A / Math.max(r2, 1e-9);
    u += -s * k * dy; v += s * k * dx;
  }
  return [u, v];
}
function curl(x, y, w) {                            // 심 안이면 ±2ω, 밖이면 0
  for (const [cx, cy, s] of VORTS) if ((x - cx) ** 2 + (y - cy) ** 2 < A * A) return 2 * w * s;
  return 0;
}
function walk(cx, cy, R, w, rev, n = 720) {         // 둘레를 n걸음으로 돌며 F·dr 더하기
  let sum = 0;
  for (let i = 0; i < n; i++) {
    let t0 = 2 * Math.PI * i / n, t1 = 2 * Math.PI * (i + 1) / n;
    if (rev) { t0 = -t0; t1 = -t1; }
    const x0 = cx + R * Math.cos(t0), y0 = cy + R * Math.sin(t0), x1 = cx + R * Math.cos(t1), y1 = cy + R * Math.sin(t1);
    const [u, v] = field((x0 + x1) / 2, (y0 + y1) / 2, w);
    sum += u * (x1 - x0) + v * (y1 - y0);
  }
  return sum;
}
function inside(cx, cy, R, w, rev, h = 0.005) {      // 안쪽을 h×h 칸으로 쪼개 회전도 × 넓이 더하기
  let sum = 0;
  for (let x = cx - R + h / 2; x < cx + R; x += h)
    for (let y = cy - R + h / 2; y < cy + R; y += h)
      if ((x - cx) ** 2 + (y - cy) ** 2 < R * R) sum += curl(x, y, w) * h * h;
  return rev ? -sum : sum;
}
const z3 = s => (Math.abs(s) < 0.0005 ? 0 : s).toFixed(3);

export function mount(root) {
  const p = panel(root, { w: 880, h: 430, sliders: [
    { key: 'cx', label: '고리 가운데 (가로)', min: -1.6, max: 1.6, step: 0.05, value: 0.8, dp: 2 },
    { key: 'cy', label: '고리 가운데 (세로)', min: -1, max: 1, step: 0.05, value: 0, dp: 2 },
    { key: 'R', label: '고리 반지름', min: 0.1, max: 1.6, step: 0.05, value: 0.5, dp: 2 },
    { key: 'w', label: '소용돌이 세기 ω (오므림이 셀수록 큼)', min: 0, max: 8, step: 0.5, value: 5, dp: 1 },
  ], toggles: [
    { key: 'rev', label: '반대 방향(시계)으로 걷기', value: false },
    { key: 'cells', label: '안쪽을 작은 칸으로 쪼개 보기', value: false },
  ] });
  const g = p.g;
  const dots = Array.from({ length: 420 }, () => ({ x: (Math.random() - 0.5) * 4.8, y: (Math.random() - 0.5) * 3.4, a: Math.random() * 80 }));
  let walker = 0, part = 0, key = '', L = 0, I = 0;
  p.st.onReset = () => { walker = 0; part = 0; };
  loop(p, dt => {
    const w = p.val.w;
    for (const d of dots) {
      const [u, v] = field(d.x, d.y, w);
      d.x += u * dt * 0.25; d.y += v * dt * 0.25; d.a += 1;
      if (d.a > 90 || Math.abs(d.x) > 2.5 || Math.abs(d.y) > 1.85) { d.x = (Math.random() - 0.5) * 4.8; d.y = (Math.random() - 0.5) * 3.4; d.a = 0; }
    }
    const { cx, cy, R, rev } = p.val, n = 90;                 // 걷는 점: 4초에 한 바퀴
    const step = 2 * Math.PI / n;
    let t0 = walker * step, t1 = (walker + 1) * step; if (rev) { t0 = -t0; t1 = -t1; }
    const [u, v] = field(cx + R * Math.cos((t0 + t1) / 2), cy + R * Math.sin((t0 + t1) / 2), w);
    part += u * R * (Math.cos(t1) - Math.cos(t0)) + v * R * (Math.sin(t1) - Math.sin(t0));
    walker++; if (walker > n) { walker = 0; part = 0; }
  }, () => {
    const { cx, cy, R, w, rev, cells } = p.val;
    const k = [cx, cy, R, w, rev].join();
    if (k !== key) { key = k; L = walk(cx, cy, R, w, rev); I = inside(cx, cy, R, w, rev); walker = 0; part = 0; }
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 430);
    // 해파리 갓 단면
    g.strokeStyle = 'rgba(127,211,255,.55)'; g.lineWidth = 5; g.beginPath();
    g.moveTo(X(-0.95), Y(0.3)); g.quadraticCurveTo(X(0), Y(1.75), X(0.95), Y(0.3)); g.stroke(); g.lineWidth = 1;
    label(g, '해파리 갓 (단면)', X(0), Y(1.2), C.sub, 12, 'center');
    // 작은 칸
    if (cells) {
      const h = 0.2;
      for (let x = cx - R + h / 2; x < cx + R; x += h) for (let y = cy - R + h / 2; y < cy + R; y += h) {
        if ((x - cx) ** 2 + (y - cy) ** 2 > R * R) continue;
        const c = curl(x, y, 1) * (rev ? -1 : 1);
        g.strokeStyle = c > 0 ? C.amber : c < 0 ? C.coral : 'rgba(255,255,255,.12)';
        g.strokeRect(X(x - h / 2) + 1, Y(y + h / 2) + 1, h * S - 2, h * S - 2);
        if (c) { g.beginPath(); g.arc(X(x), Y(y), 6, 0, 1.6 * Math.PI, c < 0); g.stroke(); }
      }
    }
    // 물살 알갱이
    for (const d of dots) {
      const [u, v] = field(d.x, d.y, w), sp = Math.hypot(u, v);
      g.strokeStyle = `rgba(170,220,255,${Math.min(0.95, 0.4 + sp * 0.3)})`; g.lineWidth = 1.5;
      g.beginPath(); g.moveTo(X(d.x), Y(d.y)); g.lineTo(X(d.x - u * 0.06), Y(d.y - v * 0.06)); g.stroke();
    }
    g.lineWidth = 1;
    // 소용돌이 심
    for (const [vx, vy, s] of VORTS) {
      g.fillStyle = s > 0 ? 'rgba(242,177,85,.25)' : 'rgba(255,122,156,.25)';
      g.beginPath(); g.arc(X(vx), Y(vy), A * S, 0, 2 * Math.PI); g.fill();
      label(g, s > 0 ? '반시계 (+)' : '시계 (−)', X(vx), Y(vy) + A * S + 16, s > 0 ? C.amber : C.coral, 12, 'center');
    }
    // 고리와 걷는 점
    g.strokeStyle = C.white; g.lineWidth = 2.5; g.beginPath(); g.arc(X(cx), Y(cy), R * S, 0, 2 * Math.PI); g.stroke(); g.lineWidth = 1;
    for (let q = 0; q < 4; q++) {                       // 걷는 방향 화살표
      const t = q * Math.PI / 2 + 0.4, d = rev ? -1 : 1;
      const px = X(cx + R * Math.cos(t)), py = Y(cy + R * Math.sin(t)), tx = -Math.sin(t) * d, ty = -Math.cos(t) * d;
      g.fillStyle = C.white; g.beginPath(); g.moveTo(px + tx * 9, py + ty * 9); g.lineTo(px - ty * 5, py + tx * 5); g.lineTo(px + ty * 5, py - tx * 5); g.fill();
    }
    const ta = (rev ? -1 : 1) * walker * 2 * Math.PI / 90;
    g.fillStyle = C.green; g.beginPath(); g.arc(X(cx + R * Math.cos(ta)), Y(cy + R * Math.sin(ta)), 7, 0, 2 * Math.PI); g.fill();
    // 오른쪽: 두 값 비교 막대
    const bx = 640, top = 40, mid = 230, sc = 150 / 3.2;
    label(g, '두 방법으로 잰 순환', bx, top, C.text, 14);
    g.strokeStyle = C.grid; g.beginPath(); g.moveTo(bx, mid); g.lineTo(860, mid); g.stroke();
    [[L, '둘레 걷기', C.white], [I, '안쪽 칸 합', C.amber], [part, '걷는 중', C.green]].forEach(([val, name, col], i) => {
      const x = bx + 10 + i * 72, hgt = Math.max(-170, Math.min(170, val * sc));
      g.fillStyle = col; g.globalAlpha = 0.85; g.fillRect(x, Math.min(mid, mid - hgt), 44, Math.abs(hgt)); g.globalAlpha = 1;
      label(g, z3(val), x + 22, hgt >= 0 ? mid - hgt - 6 : mid - hgt + 16, col, 13, 'center');
      label(g, name, x + 22, 412, C.sub, 12, 'center');
    });
    p.read.textContent = `둘레를 걸으며 모은 합 = ${z3(L)}   ·   안쪽 칸마다 회전도 × 넓이를 더한 합 ≈ ${z3(I)} (칸으로 어림)\n`
      + `소용돌이 하나의 세기 Γ = 2π × ${w.toFixed(1)} × 0.3² = ${(2 * Math.PI * w * 0.09).toFixed(3)}   ·   심 밖은 회전도 0 → 고리를 키워도 그대로`;
  });
}
