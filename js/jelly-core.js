// jelly-core.js — 해파리 엔진 (계산만 하고 그리지는 않는다)
// creature_math_01_jellyfish · 글 안상선 ((주)M-Robo)
//
// 이 파일 하나에 해파리를 움직이는 수학이 모두 들어 있다.
//   1장 구면좌표      : bellPoint()      — 각도 두 개로 종 모양 위 점 자리 정하기
//   2장 내적·프레넬   : (그리기 쪽 셰이더) — 여기서는 점마다 바깥 방향(법선)을 넘겨 준다
//   3장 주기 함수     : pulse()          — 1.5초마다 다시 뛰는 박동
//   4장 감쇠 운동     : Jelly.step()     — 오므릴 때 밀고, 물이 막아 느려짐
//   5장 베를레 적분   : stepChain()      — 촉수 점 72개가 앞 점을 따라감
//   6장 원근 투영     : Swarm (깊이 배치) — 멀수록 작고 흐리게
//   7장 가우시안 흐림 : (그리기 쪽 빛 번짐)

export const DEFAULTS = {
  rings: 36, ribs: 128, tilt: 28,          // 몸통: 위에서 아래 36줄 × 둘레 128개
  fresnel: 2.2, film: 0.8,                 // 가장자리 빛 지수, 무지갯빛 세기
  canals: 16, gonads: 4,                   // 호박색 줄 16개, 산호색 고리 4개
  tentacles: 16, tentSegs: 72, tentLen: 3.2, drag: 0.985,
  arms: 4, armSegs: 46, armLen: 1.7, frills: 7,
  period: 1.5, fast: 0.18, slow: 0.6,      // 박동: 1.5초 주기, 0.18초 오므림, 펴짐 빠르기 0.6
  squeeze: 0.24,                           // 오므릴 때 테두리가 안으로 들어가는 정도
  thrust: 2.6,                             // 오므리는 동안 위로 미는 힘
  water: 0.98,                             // 한 장면(1/30초)마다 남는 속도 비율
  glow: 0.45,                              // 빛 번짐 세기
};

const PROFILE_H = 0.82;   // 종의 납작한 정도 (높이 ÷ 반지름)
const THETA_MAX = 1.72;   // 꼭대기(0)에서 테두리까지 기울기 각도 (라디안, 약 99°)
const FPS = 30;

// ── 글자 모양 번호 (그리기 쪽 글자판과 같은 순서) ─────────────────────
// 0~9: 숫자, 10~23: 자음 ㄱ~ㅎ, 24~31: 모음 ㅏ~ㅠ
export const GLYPHS = '0123456789ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎㅏㅑㅓㅕㅗㅛㅜㅠ';

// 점의 종류 — 셰이더가 빛을 다르게 준다
export const KIND = { BELL: 0, CANAL: 1, GONAD: 2, RIM: 3, TENTACLE: 4, ARM: 5 };

function rng(seed) {                    // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ── 3장. 박동: 나머지 연산으로 만든 주기 함수 ─────────────────────────
// t를 period로 나눈 나머지 u는 언제나 0 ~ period 사이로 돌아온다.
//   u < fast  : 0 → 1 로 빠르게 오므림
//   u ≥ fast  : 1 → 0 으로 천천히 펴짐 (남은 양의 일정 비율씩 줄어듦 = 지수 감쇠)
export function pulse(t, period = 1.5, fast = 0.18, slow = 0.6) {
  const u = ((t % period) + period) % period;
  if (u < fast) return Math.sin(0.5 * Math.PI * u / fast);
  const end = Math.exp(-(period - fast) / slow);       // 주기 끝에서 정확히 0이 되도록 맞춤
  return (Math.exp(-(u - fast) / slow) - end) / (1 - end);
}

// ── 1장. 구면좌표: (v, φ) 두 숫자 → 종 위의 한 점 ────────────────────
// v : 꼭대기 0 → 테두리 1,  φ : 둘레를 도는 각도 0 ~ 2π
// s : 지금 오므린 정도(박동 값), t : 시각
export function bellPoint(v, phi, s, t, p, out, nOut) {
  const th = THETA_MAX * v;
  const w = Math.pow(v, 1.6);                           // 테두리 쪽일수록 많이 움직임
  let r = Math.sin(th);
  r *= 1 - p.squeeze * s * w;                           // 오므림
  r *= 1 + 0.02 * Math.cos(16 * phi) * Math.pow(v, 10); // 테두리 물결 무늬
  r *= 1 + 0.012 * Math.sin(5 * Math.PI * v - 2 * Math.PI * t / p.period); // 몸통을 타고 내려가는 잔물결
  const y = PROFILE_H * Math.cos(th) * (1 + 0.18 * s * v);
  out[0] = r * Math.cos(phi);
  out[1] = y;
  out[2] = r * Math.sin(phi);
  if (nOut) {                                           // 바깥 방향(법선): 2장 프레넬에 쓰임
    const nr = PROFILE_H * Math.sin(th), ny = Math.cos(th);
    const L = Math.hypot(nr, ny) || 1;
    nOut[0] = (nr / L) * Math.cos(phi);
    nOut[1] = ny / L;
    nOut[2] = (nr / L) * Math.sin(phi);
  }
  return out;
}

// 회전: 좌우 돌기(yaw) · 앞뒤 기울기(pitch) · 옆 기울기(roll) → 3×3 행렬
function rotMatrix(yaw, pitch, roll, m) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw);
  const cp = Math.cos(pitch), sp = Math.sin(pitch);
  const cr = Math.cos(roll), sr = Math.sin(roll);
  // M = Ry · Rz · Rx
  m[0] = cy * cr;  m[1] = -cy * sr * cp + sy * sp;  m[2] = cy * sr * sp + sy * cp;
  m[3] = sr;       m[4] = cr * cp;                  m[5] = -cr * sp;
  m[6] = -sy * cr; m[7] = sy * sr * cp + cy * sp;   m[8] = -sy * sr * sp + cy * cp;
  return m;
}

const PALETTE = {
  main: {
    bell: [0.50, 0.78, 1.00], canal: [1.00, 0.70, 0.28], gonad: [1.00, 0.42, 0.62],
    rim: [1.00, 0.96, 0.96], tentA: [0.95, 0.50, 0.85], tentB: [0.55, 0.35, 1.00],
    arm: [1.00, 0.78, 0.95],
  },
  far: {
    bell: [1.00, 0.86, 0.55], canal: [1.00, 0.80, 0.45], gonad: [1.00, 0.70, 0.55],
    rim: [1.00, 0.95, 0.80], tentA: [1.00, 0.80, 0.55], tentB: [0.90, 0.60, 0.50],
    arm: [1.00, 0.88, 0.70],
  },
};

export class Jelly {
  constructor(p, opt = {}) {
    this.p = p;
    this.full = opt.full !== false;
    this.scale = opt.scale ?? 1;
    this.pos = (opt.pos || [0, 0, 0]).slice();
    this.home = opt.home ? opt.home.slice() : null;     // 놀이터용: 화면 밖으로 너무 멀리 가지 않게 묶는 끈
    this.wrapY = opt.wrapY || 0;                         // 군무용: 위로 빠져나가면 아래에서 다시 등장
    this.vel = [0, 0, 0];
    this.phase = opt.phase || 0;
    this.yaw = opt.yaw || 0;
    this.tilt = (opt.tilt ?? p.tilt) * Math.PI / 180;
    this.wob = opt.wob ?? 0;
    this.dim = opt.dim ?? 1;
    this.pal = PALETTE[opt.palette || 'main'];
    this.seed = opt.seed ?? 1;
    this.m = new Float64Array(9);
    this.t = 0;
    this.s = 0;
    this.build();
  }

  build() {
    const p = this.p, full = this.full, R = rng(this.seed);
    const rings = full ? p.rings : 12, ribs = full ? p.ribs : 40;
    const nT = full ? p.tentacles : 6, tSeg = full ? p.tentSegs : 24;
    const nA = full ? p.arms : 2, aSeg = full ? p.armSegs : 16, fr = full ? p.frills : 4;
    const nC = full ? p.canals : 8;
    const sv = [], sphi = [], sin = [];                  // 몸통 위 점들의 (v, φ, 안쪽으로 들어간 정도)
    const kind = [], glyph = [], col = [], size = [];
    const pal = this.pal, d = this.dim;
    const push = (k, g, c, sz) => { kind.push(k); glyph.push(g); col.push(c[0] * d, c[1] * d, c[2] * d); size.push(sz); };

    // 몸통: rings × ribs
    const canalEvery = Math.max(1, Math.round(ribs / nC));
    for (let i = 1; i <= rings; i++) {
      const v = i / rings;
      for (let j = 0; j < ribs; j++) {
        sv.push(v); sphi.push(2 * Math.PI * j / ribs); sin.push(0);
        const isCanal = j % canalEvery === 0 && v > 0.08;
        push(isCanal ? KIND.CANAL : KIND.BELL, Math.floor(R() * 10), isCanal ? pal.canal : pal.bell, isCanal ? 0.055 : 0.048);
      }
    }
    // 생식선: 말굽 모양 고리 4개 (몸통 안쪽에 살짝 들어가 있음)
    const gN = full ? 90 : 18;
    for (let g = 0; g < p.gonads; g++) {
      const cphi = 2 * Math.PI * g / p.gonads + Math.PI / 4, cv = 0.36;
      for (let k = 0; k < gN; k++) {
        const a = 0.7 + (2 * Math.PI - 1.4) * k / (gN - 1); // 한쪽이 열린 고리
        const rr = 0.10 + (k % 2) * 0.018;
        sv.push(cv + rr * Math.cos(a)); sphi.push(cphi + rr * 1.9 * Math.sin(a)); sin.push(0.03);
        push(KIND.GONAD, 10 + Math.floor(R() * 14), pal.gonad, 0.062);
      }
    }
    // 테두리 구슬
    const rimN = full ? 64 : 20;
    for (let j = 0; j < rimN; j++) {
      sv.push(1.0); sphi.push(2 * Math.PI * (j + 0.5) / rimN); sin.push(-0.01);
      push(KIND.RIM, Math.floor(R() * 10), pal.rim, full ? 0.075 : 0.07);
    }
    this.nSurf = sv.length;
    this.sv = Float32Array.from(sv); this.sphi = Float32Array.from(sphi); this.sin = Float32Array.from(sin);

    // 촉수: 테두리에 매달린 점 사슬
    this.chains = [];
    const tLen = p.tentLen * this.scale;
    for (let k = 0; k < nT; k++) {
      this.chains.push(this.makeChain('tent', 2 * Math.PI * (k + 0.25) / nT, tSeg, tLen / tSeg, p.drag));
      for (let i = 0; i < tSeg; i++) {
        const f = i / (tSeg - 1), c = [0, 0, 0];
        for (let q = 0; q < 3; q++) c[q] = (pal.tentA[q] * (1 - f) + pal.tentB[q] * f) * (1 - 0.55 * f);
        push(KIND.TENTACLE, 10 + Math.floor(R() * 22), c, 0.042 * (1 - 0.4 * f));
      }
    }
    // 입팔: 가운데에서 늘어지는 주름 리본
    this.fr = fr;
    for (let k = 0; k < nA; k++) {
      this.chains.push(this.makeChain('arm', 2 * Math.PI * k / nA + 0.3, aSeg, p.armLen * this.scale / aSeg, Math.min(p.drag, 0.97)));
      for (let i = 0; i < aSeg; i++) for (let m = 0; m < fr; m++) {
        const f = i / (aSeg - 1);
        push(KIND.ARM, 24 + Math.floor(R() * 8), pal.arm.map(x => x * (1 - 0.5 * f)), 0.04);
      }
    }
    this.count = kind.length;
    this.kind = Float32Array.from(kind); this.glyph = Float32Array.from(glyph);
    this.color = Float32Array.from(col); this.size = Float32Array.from(size.map(x => x * this.scale));
    this.resetChains();
  }

  makeChain(type, phi, n, seg, drag) {
    return { type, phi, n, seg, drag, pts: new Float64Array(n * 3), prev: new Float64Array(n * 3) };
  }

  // 몸통 좌표(지역) → 세상 좌표
  toWorld(lp, out) {
    const m = this.m, s = this.scale, P = this.pos;
    out[0] = P[0] + s * (m[0] * lp[0] + m[1] * lp[1] + m[2] * lp[2]);
    out[1] = P[1] + s * (m[3] * lp[0] + m[4] * lp[1] + m[5] * lp[2]);
    out[2] = P[2] + s * (m[6] * lp[0] + m[7] * lp[1] + m[8] * lp[2]);
    return out;
  }
  rotate(v, out) {
    const m = this.m;
    out[0] = m[0] * v[0] + m[1] * v[1] + m[2] * v[2];
    out[1] = m[3] * v[0] + m[4] * v[1] + m[5] * v[2];
    out[2] = m[6] * v[0] + m[7] * v[1] + m[8] * v[2];
    return out;
  }

  anchorLocal(c, out) {
    if (c.type === 'tent') return bellPoint(1.0, c.phi, this.s, this.t, this.p, out);
    out[0] = 0.10 * Math.cos(c.phi); out[1] = 0.30; out[2] = 0.10 * Math.sin(c.phi);
    return out;
  }

  orient() {
    const tt = this.t + this.wob;
    const pitch = 0.32 + 0.10 * Math.sin(0.37 * tt);   // 위쪽 면이 살짝 보이도록 앞으로 숙임
    const roll = this.tilt * (0.75 + 0.25 * Math.sin(0.23 * tt));
    rotMatrix(this.yaw + 0.15 * Math.sin(0.11 * tt), pitch, roll, this.m);
  }

  resetChains() {
    this.orient();
    const lp = [0, 0, 0], wp = [0, 0, 0];
    for (const c of this.chains) {
      this.toWorld(this.anchorLocal(c, lp), wp);
      for (let i = 0; i < c.n; i++) {
        c.pts[i * 3] = c.prev[i * 3] = wp[0];
        c.pts[i * 3 + 1] = c.prev[i * 3 + 1] = wp[1] - i * c.seg;
        c.pts[i * 3 + 2] = c.prev[i * 3 + 2] = wp[2];
      }
    }
  }

  shift(dy) {
    this.pos[1] += dy;
    for (const c of this.chains) for (let i = 0; i < c.n; i++) { c.pts[i * 3 + 1] += dy; c.prev[i * 3 + 1] += dy; }
  }

  // ── 4장. 헤엄: 오므리는 동안 위로 밀고, 물이 매 장면 속도를 깎는다 ──
  step(dt) {
    const p = this.p;
    this.t += dt;
    const tt = this.t + this.phase;
    const u = ((tt % p.period) + p.period) % p.period;
    this.s = pulse(tt, p.period, p.fast, p.slow);
    this.orient();
    const up = this.rotate([0, 1, 0], [0, 0, 0]);
    if (u < p.fast) for (let q = 0; q < 3; q++) this.vel[q] += up[q] * p.thrust * this.scale * dt;
    const keep = Math.pow(p.water, dt * FPS);          // 1/30초마다 0.98 만큼 남음
    for (let q = 0; q < 3; q++) this.vel[q] *= keep;
    this.vel[1] -= 0.10 * this.scale * dt;             // 아주 천천히 가라앉음
    if (this.home) for (let q = 0; q < 3; q++) this.vel[q] += (this.home[q] - this.pos[q]) * 0.9 * dt;
    for (let q = 0; q < 3; q++) this.pos[q] += this.vel[q] * dt;
    if (this.wrapY && this.pos[1] > this.wrapY) this.shift(-2 * this.wrapY);
    if (this.wrapY && this.pos[1] < -this.wrapY - 2) this.shift(2 * this.wrapY);
    for (const c of this.chains) this.stepChain(c, dt, tt);
  }

  // ── 5장. 촉수: 베를레 적분 + 앞 점과의 거리 고정 ──────────────────
  stepChain(c, dt, tt) {
    const P = c.pts, Q = c.prev, n = c.n;
    const drag = c.type === 'tent' ? this.p.drag : Math.min(this.p.drag, 0.97);
    const g = -5 * this.scale * dt * dt;              // 아래로 당기는 힘
    const cur = 0.25 * this.scale * Math.sin(0.3 * tt + c.phi) * dt * dt; // 느린 물살
    const lp = [0, 0, 0], wp = [0, 0, 0];
    this.toWorld(this.anchorLocal(c, lp), wp);
    Q[0] = P[0]; Q[1] = P[1]; Q[2] = P[2];
    P[0] = wp[0]; P[1] = wp[1]; P[2] = wp[2];           // 맨 윗점은 몸통에 붙어 있음
    for (let i = 1; i < n; i++) {
      const k = i * 3;
      for (let q = 0; q < 3; q++) {
        const x = P[k + q];
        // 새 자리 = 지금 자리 + (지금 − 지난) × drag  (+ 당기는 힘)
        P[k + q] = x + (x - Q[k + q]) * drag +(q === 1 ? g : q === 0 ? cur : 0);
        Q[k + q] = x;
      }
    }
    for (let i = 1; i < n; i++) {                        // 앞 점과의 거리를 seg로 되돌림
      const k = i * 3, j = k - 3;
      const dx = P[k] - P[j], dy = P[k + 1] - P[j + 1], dz = P[k + 2] - P[j + 2];
      const L = Math.hypot(dx, dy, dz) || 1e-9, f = c.seg / L;
      const nx = P[j] + dx * f, ny = P[j + 1] + dy * f, nz = P[j + 2] + dz * f;
      // 끌려간 거리의 90%는 '지난 자리'도 같이 옮긴다 → 끌려간 만큼 속도가 붙지 않음
      Q[k] += (nx - P[k]) * 0.9; Q[k + 1] += (ny - P[k + 1]) * 0.9; Q[k + 2] += (nz - P[k + 2]) * 0.9;
      P[k] = nx; P[k + 1] = ny; P[k + 2] = nz;
    }
  }

  // 지금 모습을 버퍼에 쓰기 (위치·법선)
  write(pos, nor, off) {
    const lp = [0, 0, 0], ln = [0, 0, 0], wp = [0, 0, 0], wn = [0, 0, 0];
    let o = off * 3;
    const tt = this.t + this.phase;
    for (let i = 0; i < this.nSurf; i++) {
      bellPoint(this.sv[i], this.sphi[i], this.s, tt, this.p, lp, ln);
      const ins = this.sin[i];
      lp[0] -= ln[0] * ins; lp[1] -= ln[1] * ins; lp[2] -= ln[2] * ins;
      this.toWorld(lp, wp); this.rotate(ln, wn);
      pos[o] = wp[0]; pos[o + 1] = wp[1]; pos[o + 2] = wp[2];
      nor[o] = wn[0]; nor[o + 1] = wn[1]; nor[o + 2] = wn[2];
      o += 3;
    }
    for (const c of this.chains) {
      const P = c.pts;
      if (c.type === 'tent') {
        for (let i = 0; i < c.n; i++) {
          pos[o] = P[i * 3]; pos[o + 1] = P[i * 3 + 1]; pos[o + 2] = P[i * 3 + 2];
          nor[o] = 0; nor[o + 1] = 0; nor[o + 2] = 1; o += 3;
        }
      } else {
        const fr = this.fr, sc = this.scale;
        for (let i = 0; i < c.n; i++) {
          const f = i / (c.n - 1), w = (0.07 + 0.05 * Math.sin(f * Math.PI)) * sc;
          for (let m = 0; m < fr; m++) {
            const a = 2 * Math.PI * m / fr + c.phi + 1.3 * Math.sin(i * 0.45 - 3 * tt);
            const rr = w * (0.6 + 0.4 * Math.sin(3 * a + i * 0.8));   // 주름
            pos[o] = P[i * 3] + rr * Math.cos(a); pos[o + 1] = P[i * 3 + 1]; pos[o + 2] = P[i * 3 + 2] + rr * Math.sin(a);
            nor[o] = 0; nor[o + 1] = 0; nor[o + 2] = 1; o += 3;
          }
        }
      }
    }
  }
}

// ── 6장. 여러 마리: 깊이를 0.3~0.9 사이에서 골라 뒤쪽에 배치 ─────────
export class Swarm {
  constructor(params = {}, opt = {}) {
    this.p = Object.assign({}, DEFAULTS, params);
    this.n = opt.count ?? 1;
    this.depth = opt.depth || [0.3, 0.9];
    this.seed = opt.seed ?? 7;
    this.time = 0;
    this.rebuild();
  }
  rebuild() {
    const R = rng(this.seed), p = this.p;
    this.jellies = [new Jelly(p, { full: true, pos: [0, 0.3, 0], home: [0, 0.3, 0], seed: 11, wob: 0, phase: 0 })];
    for (let k = 1; k < this.n; k++) {
      const d = this.depth[0] + (this.depth[1] - this.depth[0]) * R();
      const z = -2.5 - 16 * d;
      const spread = 3 + 9 * d;                         // 멀수록 화면에 넓게 퍼져 보이도록
      this.jellies.push(new Jelly(p, {
        full: false, palette: 'far', seed: 100 + k,
        pos: [(R() * 2 - 1) * spread, (R() * 2 - 1) * (4 + 4 * d), z],
        scale: 0.55 + 0.35 * R(), phase: R() * p.period, tilt: 8 + 28 * R(),
        yaw: R() * 6.28, wob: R() * 20, dim: 1.7 - 0.9 * d, wrapY: 6 + 5 * d,
      }));
    }
    this.count = this.jellies.reduce((a, j) => a + j.count, 0);
    this.position = new Float32Array(this.count * 3);
    this.normal = new Float32Array(this.count * 3);
    this.color = new Float32Array(this.count * 3);
    this.size = new Float32Array(this.count);
    this.glyph = new Float32Array(this.count);
    this.kind = new Float32Array(this.count);
    let o = 0;
    for (const j of this.jellies) {
      this.color.set(j.color, o * 3); this.size.set(j.size, o); this.glyph.set(j.glyph, o); this.kind.set(j.kind, o);
      o += j.count;
    }
    this.write();
  }
  step(dt) {
    this.time += dt;
    for (const j of this.jellies) j.step(dt);
    this.write();
  }
  write() {
    let o = 0;
    for (const j of this.jellies) { j.write(this.position, this.normal, o); o += j.count; }
  }
  get main() { return this.jellies[0]; }
  get depthMeters() { return Math.round(140 - this.main.pos[1] * 8); }
}
