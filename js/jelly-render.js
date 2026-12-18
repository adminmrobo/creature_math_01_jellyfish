// jelly-render.js — 엔진이 계산한 점들을 글자로 그리기 (Three.js)
// 2장 프레넬(가장자리 빛)과 7장 빛 번짐이 여기 들어 있다.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { GLYPHS } from './jelly-core.js';

const COLS = 8, ROWS = 4, CELL = 64;

function glyphAtlas() {
  const c = document.createElement('canvas');
  c.width = COLS * CELL; c.height = ROWS * CELL;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = "700 50px 'Noto Sans KR','Noto Sans CJK KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif";
  [...GLYPHS].forEach((ch, i) => {
    g.fillText(ch, (i % COLS + 0.5) * CELL, (Math.floor(i / COLS) + 0.54) * CELL);
  });
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace;
  t.generateMipmaps = true;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

function seaBackground() {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 512;
  const g = c.getContext('2d');
  const grd = g.createLinearGradient(0, 0, 0, 512);
  grd.addColorStop(0, '#103a55'); grd.addColorStop(0.45, '#071c2c'); grd.addColorStop(1, '#02060b');
  g.fillStyle = grd; g.fillRect(0, 0, 256, 512);
  for (let i = 0; i < 9; i++) {                       // 위에서 내려오는 빛줄기
    const x = 20 + i * 27 + Math.sin(i * 7.3) * 12, w = 6 + (i % 3) * 7;
    const b = g.createLinearGradient(0, 0, 0, 420);
    b.addColorStop(0, 'rgba(140,200,230,0.10)'); b.addColorStop(1, 'rgba(140,200,230,0)');
    g.fillStyle = b;
    g.beginPath(); g.moveTo(x, 0); g.lineTo(x + w, 0); g.lineTo(x + w * 2.2 + 10, 420); g.lineTo(x - w * 0.6 + 10, 420); g.fill();
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace;
  return t;
}

const VERT = /* glsl */`
attribute vec3 aNormal; attribute vec3 aColor; attribute float aSize; attribute float aGlyph; attribute float aKind;
uniform float uFresnel; uniform float uFilm; uniform float uScale; uniform float uShade; uniform float uColorMix;
varying vec3 vColor; varying float vGlyph;
void main(){
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vec3 n = normalize(normalMatrix * aNormal);
  vec3 view = normalize(-mv.xyz);
  // 2장: 눈 방향과 바깥 방향이 얼마나 맞는지(내적) → 덜 맞을수록 밝게
  float ndv = abs(dot(n, view));
  float f = pow(1.0 - ndv, uFresnel);
  float surf = step(aKind, 1.5);                         // 몸통(0)·호박색 줄(1)만 프레넬 적용
  vec3 film = 0.5 + 0.5 * cos(6.2831 * (vec3(0.0, 0.33, 0.67) + f * 0.9 + 0.12));
  vec3 c = mix(aColor, aColor * 0.55 + film * 0.6, uFilm * surf * step(aKind, 0.5));
  float b = mix(1.0, mix(0.55, 0.12 + 1.5 * f, uShade), surf);   // uShade 0 = 고른 밝기(영상 앞부분), 1 = 가장자리 빛
  if (aKind > 2.5 && aKind < 3.5) b = 2.2;                // 테두리 구슬
  if (aKind > 1.5 && aKind < 2.5) b = 2.0;                // 산호색 고리는 또렷하게
  if (aKind > 0.5 && aKind < 1.5) b = max(b, mix(b, 1.2, uColorMix));       // 호박색 줄도 또렷하게
  c = mix(vec3(0.78, 0.86, 1.0), c, uColorMix);        // uColorMix 0 = 색 입히기 전
  float dist = -mv.z;
  float haze = clamp(1.15 - dist / 26.0, 0.18, 1.0);   // 멀수록 흐리게
  vColor = c * b * haze * 0.36;
  vGlyph = aGlyph;
  gl_PointSize = aSize * uScale / dist;
  gl_Position = projectionMatrix * mv;
}`;

const FRAG = /* glsl */`
uniform sampler2D uAtlas;
varying vec3 vColor; varying float vGlyph;
void main(){
  float col = mod(vGlyph, ${COLS}.0), row = floor(vGlyph / ${COLS}.0);
  vec2 uv = vec2((col + gl_PointCoord.x) / ${COLS}.0, 1.0 - (row + gl_PointCoord.y) / ${ROWS}.0);
  float a = texture2D(uAtlas, uv).r;
  if (a < 0.02) discard;
  gl_FragColor = vec4(vColor, a);
}`;

export function createView(container, swarm, opt = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(opt.pixelRatio ?? Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = seaBackground();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 200);
  camera.position.set(0.6, 1.0, 7.2);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.target.set(0, -0.7, 0);
  controls.minDistance = 1.2; controls.maxDistance = 30;

  const uniforms = {
    uAtlas: { value: glyphAtlas() },   // 먼저 기기 글꼴로 그리고, 미리 구운 글자판(img/glyph_atlas.png)이 오면 바꿈
    uFresnel: { value: swarm.p.fresnel },
    uFilm: { value: swarm.p.film },
    uScale: { value: 500 },
    uShade: { value: 1 },
    uColorMix: { value: 1 },
  };
  new THREE.TextureLoader().load(new URL('../img/glyph_atlas.png', import.meta.url).href, t => {
    t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
    uniforms.uAtlas.value = t;          // 한글 글꼴이 없는 기기에서도 자모가 깨지지 않게
  });
  const mat = new THREE.ShaderMaterial({
    uniforms, vertexShader: VERT, fragmentShader: FRAG,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });

  let points = null, geo = null;
  function attach() {
    if (points) { scene.remove(points); geo.dispose(); }
    geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(swarm.position, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aNormal', new THREE.BufferAttribute(swarm.normal, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aColor', new THREE.BufferAttribute(swarm.color, 3));
    geo.setAttribute('aSize', new THREE.BufferAttribute(swarm.size, 1));
    geo.setAttribute('aGlyph', new THREE.BufferAttribute(swarm.glyph, 1));
    geo.setAttribute('aKind', new THREE.BufferAttribute(swarm.kind, 1));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e4);
    points = new THREE.Points(geo, mat);
    points.frustumCulled = false;
    scene.add(points);
  }
  attach();

  // 바다 눈(떠다니는 작은 알갱이)
  const SN = 700, snow = new Float32Array(SN * 3);
  for (let i = 0; i < SN; i++) { snow[i * 3] = (Math.random() - 0.5) * 30; snow[i * 3 + 1] = (Math.random() - 0.5) * 20; snow[i * 3 + 2] = -Math.random() * 22 + 4; }
  const snowGeo = new THREE.BufferGeometry();
  snowGeo.setAttribute('position', new THREE.BufferAttribute(snow, 3));
  scene.add(new THREE.Points(snowGeo, new THREE.PointsMaterial({ color: 0x6f95ad, size: 0.03, transparent: true, opacity: 0.45, depthWrite: false })));

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), swarm.p.glow, 0.42, 0.32);
  composer.addPass(bloom);

  let fitted = false;
  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    if (!fitted && !opt.capture && w / h < 0.8) {        // 폰처럼 세로로 긴 화면: 처음 한 번만 조금 멀리서 보기
      const k = Math.pow(0.8 / (w / h), 0.85);
      camera.position.sub(controls.target).multiplyScalar(k).add(controls.target);
    }
    fitted = true;
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
    composer.setSize(w, h);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    uniforms.uScale.value = renderer.getDrawingBufferSize(new THREE.Vector2()).y / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  resize();

  let follow = true, lookOff = 1.0;               // 카메라가 볼 곳: 몸통 중심보다 lookOff 만큼 아래
  function render(dt = 1 / 30) {
    for (let i = 0; i < SN; i++) { snow[i * 3 + 1] -= 0.05 * dt; if (snow[i * 3 + 1] < -10) snow[i * 3 + 1] += 20; }
    snowGeo.attributes.position.needsUpdate = true;
    geo.attributes.position.needsUpdate = true;
    geo.attributes.aNormal.needsUpdate = true;
    uniforms.uFresnel.value = swarm.p.fresnel;
    uniforms.uFilm.value = swarm.p.film;
    bloom.strength = swarm.p.glow;
    if (follow) {                                          // 카메라가 해파리를 부드럽게 따라감
      const m = swarm.main.pos, tg = controls.target;
      const dx = (m[0] - tg.x) * 0.04, dy = (m[1] - lookOff - tg.y) * 0.04, dz = (m[2] - tg.z) * 0.04;
      tg.x += dx; tg.y += dy; tg.z += dz; camera.position.x += dx; camera.position.y += dy; camera.position.z += dz;
    }
    controls.update();
    composer.render();
  }

  return {
    renderer, scene, camera, controls, bloom, composer, resize, render, attach, uniforms, get geo() { return geo; },
    setFollow(v) { follow = v; },
    zoomTo(dist, off = dist < 4 ? 0.1 : 1.0) {
      lookOff = off;
      const m = swarm.main.pos;
      controls.target.set(m[0], m[1] - off, m[2]);
      const dir = camera.position.clone().sub(controls.target).normalize();
      camera.position.copy(controls.target).addScaledVector(dir, dist);
    },
  };
}
