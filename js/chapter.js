// 장 페이지 공통 동작: 복사 버튼, 퀴즈, 실험 패널 틀
export function initPage() {
  document.querySelectorAll('.prompt .copy').forEach(b => b.addEventListener('click', async () => {
    const txt = b.closest('.prompt').querySelector('pre').innerText;
    try { await navigator.clipboard.writeText(txt); b.textContent = '복사했어요'; }
    catch { b.textContent = '길게 눌러 복사하세요'; }
    setTimeout(() => (b.textContent = '프롬프트 복사'), 1600);
  }));
  document.querySelectorAll('.quiz').forEach(q => {
    const fb = q.querySelector('.fb');
    q.querySelectorAll('button.opt').forEach(o => o.addEventListener('click', () => {
      q.querySelectorAll('button.opt').forEach(x => x.classList.remove('right', 'wrong'));
      const ok = o.dataset.ok === '1';
      o.classList.add(ok ? 'right' : 'wrong');
      fb.textContent = ok ? q.dataset.right : q.dataset.wrong;
    }));
  });
}

// 실험 패널: 캔버스 + 슬라이더 + 켜고 끄기 + 읽기 줄 + 재생 버튼
export function panel(root, { w = 880, h = 420, sliders = [], toggles = [] }) {
  root.classList.add('panel');
  root.innerHTML = '';
  const stage = document.createElement('div'); stage.className = 'stage';
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', root.dataset.alt || '실험 애니메이션');
  stage.appendChild(cv); root.appendChild(stage);
  const swipe = document.createElement('div'); swipe.className = 'swipe'; swipe.textContent = T('← 화면을 옆으로 밀면 나머지가 보입니다 →'); root.appendChild(swipe);
  const ctl = document.createElement('div'); ctl.className = 'ctl'; root.appendChild(ctl);
  const val = {};
  for (const s of sliders) {
    const wrap = document.createElement('div');
    const id = 's' + Math.random().toString(36).slice(2);
    wrap.innerHTML = `<label for="${id}">${T(s.label)}<span class="v"></span></label><input id="${id}" type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.value}">`;
    const inp = wrap.querySelector('input'), out = wrap.querySelector('.v');
    const upd = () => { val[s.key] = +inp.value; out.textContent = (s.fmt ? s.fmt(+inp.value) : (+inp.value).toFixed(s.dp ?? 2)); s.on && s.on(+inp.value); };
    inp.addEventListener('input', upd); upd();
    ctl.appendChild(wrap);
  }
  for (const t of toggles) {
    const wrap = document.createElement('label'); wrap.className = 'tog';
    wrap.innerHTML = `<input type="checkbox" ${t.value ? 'checked' : ''}> ${T(t.label)}`;
    const inp = wrap.querySelector('input');
    const upd = () => { val[t.key] = inp.checked; t.on && t.on(inp.checked); };
    inp.addEventListener('change', upd); upd();
    ctl.appendChild(wrap);
  }
  const read = document.createElement('div'); read.className = 'read'; root.appendChild(read);
  const bar = document.createElement('div'); bar.className = 'bar'; root.appendChild(bar);
  const play = document.createElement('button'); play.className = 'btn'; bar.appendChild(play);
  const reset = document.createElement('button'); reset.className = 'btn'; reset.textContent = '처음으로'; bar.appendChild(reset);
  const hint = document.createElement('span'); hint.textContent = root.dataset.hint || ''; bar.appendChild(hint);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const st = { running: !reduce, t: 0, onReset: null };
  play.textContent = st.running ? '⏸ 멈춤' : '▶ 움직이기';
  play.onclick = () => { st.running = !st.running; play.textContent = st.running ? '⏸ 멈춤' : '▶ 움직이기'; };
  reset.onclick = () => { st.t = 0; st.onReset && st.onReset(); };
  const g = cv.getContext('2d');
  const fit = () => { const k = cv.getBoundingClientRect().width / w; g.__fs = k && k < 0.8 ? 1.3 : 1; };   // 작게 보이면 글자를 1.3배로
  fit(); addEventListener('resize', fit);
  return { cv, g, val, read, st, w, h };
}

// 화면에 보일 때만 돌리는 고정 간격(1/30초) 반복
export function loop(p, step, draw) {
  if (window.__MANUAL) { window.__MANUAL.push({ p, step, draw }); draw(); return; }   // 영상 만들 때: 한 장면씩 직접 넘김
  let visible = true, last = performance.now(), acc = 0;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(p.cv);
  const DT = 1 / 30;
  function f(now) {
    const real = Math.min(0.1, (now - last) / 1000); last = now;
    if (visible) {
      if (p.st.running) { acc += real; while (acc >= DT) { p.st.t += DT; step(DT); acc -= DT; } }
      draw();
    }
    requestAnimationFrame(f);
  }
  draw(); requestAnimationFrame(f);
}

export const C = { bg: '#0b1d2b', grid: 'rgba(255,255,255,.08)', text: '#cfe0ee', sub: '#8ea6b8', cyan: '#7fd3ff', amber: '#f2b155', coral: '#ff7a9c', lilac: '#c7a6ff', white: '#ffffff', green: '#7be0a8' };
export function label(g, txt, x, y, col = C.text, size = 14, align = 'left') {
  size *= g.__fs || 1; txt = T(txt);
  g.fillStyle = col; g.font = `${size}px 'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif`; g.textAlign = align; g.fillText(txt, x, y);
}

// ── 영어판(영상용): window.__LANG = 'en' 이면 화면 글자를 영어로 ─────────────
const EN = {
  '위에서 아래 줄 수': 'Rings (top to bottom)', '둘레 개수': 'Dots around', '짚어 볼 줄 (위에서 몇 번째)': 'Pick a ring (from the top)', '짚어 볼 자리 (둘레 몇 번째)': 'Pick a spot (around)',
  '주황 = 짚은 줄,  하늘 = 짚은 세로선,  분홍 = 두 선이 만나는 점': 'orange = picked ring,  sky = picked line,  pink = where they meet',
  '옆에서 본 모습: 꼭대기에서 기울기 θ': 'Side view: tilt from the top, θ', '위에서 본 모습: 둘레 각도 φ': 'Top view: angle around, φ',
  '가장자리 빛 지수': 'Rim-light power', '짚어 볼 점의 각도 (멈춘 뒤 움직여 보세요)': 'Angle of the picked dot', '눈': 'eye',
  '주황 = 바깥 방향,  초록 = 눈 쪽 방향': 'orange = surface normal,  green = toward the eye', '각도 0° (정면)': '0° (facing)', '90° (테두리)': '90° (rim)', '밝기': 'brightness',
  '박동 주기 (초)': 'Pulse period (s)', '오므리는 시간 (초)': 'Squeeze time (s)', '펴지는 느림': 'Relax slowness', '끝 맞춤 빼기 (AI가 자주 하는 실수)': 'Drop the end fix (a common AI slip)',
  '오므린 정도 (주황 구간 = 오므리는 시간)': 'Contraction (orange = squeeze time)', '시간 →': 'time →', '나머지 시계: 한 바퀴 = 주기': 'Remainder clock: one turn = one period', '종 단면': 'bell cross-section',
  '미는 힘': 'Thrust', '1/30초마다 남는 속도': 'Speed kept every 1/30 s', '속도 (최근 8초): 오므릴 때 위로 뛰고, 매 장면 조금씩 깎임': 'Speed (last 8 s): jumps on each squeeze, shrinks every frame',
  '움직임이 남는 비율': 'Motion kept (drag)', '아래로 당기는 힘': 'Pull downward', '보정 켜기 (끌려간 거리의 90%를 지난 자리에도 반영)': 'Correction on (90% of each pull also moves the previous position)',
  '몸통 높이 — 촉수 끝이 이 선 위로 가면 "튀어 오름"': 'bell height — tip above this line = "flipped over"', '흰 점 = 몸통에 붙은 점 (끌어서 움직여 보세요),  흐린 점 = 지난 자리,  분홍 = 끝점': 'white = attached to the bell,  faint = previous positions,  pink = tip',
  '해파리까지 거리 (멈춘 뒤 움직여 보세요)': 'Distance to the jellyfish', '연무(멀수록 흐리게) 켜기': 'Haze on (fainter when far)', '위에서 내려다본 모습': 'Seen from above', '화면': 'screen', '화면에 보이는 모습': 'What the screen shows',
  '퍼지는 넓이 σ (시그마)': 'Spread σ (sigma)', '번짐 세기': 'Glow strength', '나눠 주는 몫의 합을 1로 맞추기': 'Make the shares add up to 1', '밝은 것만 골라서 흐리기': 'Blur only the bright dots',
  '밝은 점만 골라 흐린 뒤 원래 그림에 더함': 'bright dots only, blurred, then added back', '모든 점을 흐려서 더함 → 배경까지 뿌옇게': 'everything blurred and added → the background goes hazy',
  '← 화면을 옆으로 밀면 나머지가 보입니다 →': '← swipe to see the rest →',
  '고리 가운데 (가로)': 'Loop center (x)', '고리 가운데 (세로)': 'Loop center (y)', '고리 반지름': 'Loop radius', '소용돌이 세기 ω (오므림이 셀수록 큼)': 'Whirl strength ω (stronger squeeze)',
  '반대 방향(시계)으로 걷기': 'Walk the other way (clockwise)', '안쪽을 작은 칸으로 쪼개 보기': 'Split the inside into tiny cells',
  '해파리 갓 (단면)': 'jellyfish bell (cross-section)', '시계 (−)': 'clockwise (−)', '반시계 (+)': 'counterclockwise (+)', '두 방법으로 잰 순환': 'Circulation, two ways',
  '둘레 걷기': 'walk around', '안쪽 칸 합': 'cells inside', '걷는 중': 'walking now',
};
const RULES = [
  [/^점 (\d+) × (\d+) = ([\d,]+)개$/, 'dots $1 × $2 = $3'],
  [/^높이 (.+)$/, 'height $1'],
  [/^거리 (.+)$/, 'distance $1'],
  [/^흰 막대 = 원래 밝은 점 하나,  주황 = 흐린 뒤 \(합계 ([\d.]+)( ← 1보다 커서 화면이 밝아짐)?\)$/, (m, a, b) => `white = one bright dot,  orange = after the blur (sum ${a}${b ? ' ← above 1, the screen gets brighter' : ''})`],
];
export function T(s) {
  if (window.__LANG !== 'en' || typeof s !== 'string') return s;
  if (EN[s]) return EN[s];
  for (const [re, f] of RULES) if (re.test(s)) return s.replace(re, f);
  return s;
}
