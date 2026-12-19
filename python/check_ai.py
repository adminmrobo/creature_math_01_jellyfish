# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch03 ai_pulse.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("점 개수", 4608, 0), ("v=0.5 점의 높이 y", 0.535, 0.002), ("v=0.5, φ=90° 점의 z", 0.758, 0.002)],
    "ch02": [("정면(내적 1) 밝기", 0.120, 0.002), ("내적 0.5 밝기", 0.446, 0.002), ("내적 0.2 밝기", 1.038, 0.002), ("내적 0 밝기", 1.620, 0.002)],
    "ch03": [("t=0.1 박동", 0.766, 0.002), ("t=2.0 박동", 0.535, 0.002), ("t=4.7 박동", 0.963, 0.002), ("t=1.49 박동 (끝 맞춤)", 0.002, 0.002)],
    "ch04": [("0.98^30", 0.5455, 0.001), ("첫 오므림 최고 속도", 0.392, 0.01), ("6초 뒤 높이", 1.95, 0.05)],
    "ch05": [("보정 없음 끝점 최고 (몸통 위로 튐)", 2.43, 0.3), ("보정 90% 끝점 최고 (0보다 아래)", -0.85, 0.1)],
    "ch06": [("거리 2 → 0.5", 0.5, 0.001), ("거리 4 → 0.25", 0.25, 0.001), ("거리 8 → 0.125", 0.125, 0.001), ("거리 20 흐림 계수", 0.38, 0.01)],
    "ch07": [("가운데 몫", 0.403, 0.002), ("옆 몫", 0.244, 0.002), ("그 옆 몫", 0.054, 0.002), ("나누기 전 합", 2.484, 0.002)],
    "ch08": [("통째로 도는 물 둘레 합 2π", 6.283, 0.003), ("소용돌이 세기 Γ", 2.827, 0.003), ("심 안 고리 R=0.2", 1.257, 0.003), ("반대 방향·왼쪽 소용돌이", -2.827, 0.003), ("400칸 합 = 바깥 둘레", 8.0, 0.003)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
FLAGS = {
    "ch01": [("점 개수가 4,736(꼭대기 포함 37줄)이나 4,480으로 나옴 → 꼭대기 줄 처리 확인", lambda xs: any(x in (4736, 4480) for x in xs))],
    "ch02": [("밝기가 1.62보다 큼 → 절댓값을 빼먹었거나 방향 길이를 1로 맞추지 않았을 수 있음", lambda xs: any(1.63 < x < 10 for x in xs))],
    "ch03": [("주기 끝 근처 값이 약 0.11 → 끝 맞춤(끝값 빼기)을 빼먹었을 수 있음", lambda xs: any(abs(x - 0.111) < 0.004 or abs(x - 0.112) < 0.004 for x in xs))],
    "ch04": [("1초 뒤 남는 비율이 0.98로 나옴 → 30번 곱하지 않았을 수 있음", lambda xs: any(abs(x - 0.98) < 1e-9 for x in xs) and not any(abs(x - 0.5455) < 0.001 for x in xs))],
    "ch05": [("두 경우 모두 끝점 최고가 0보다 큼 → 보정이 적용되지 않았을 수 있음", lambda xs: sum(1 for x in xs if 1.5 < x < 4) >= 2)],
    "ch06": [("음수 거리나 0으로 나누기 오류 처리가 없는지 코드에서 확인하세요 (출력으로는 판단 못 함)", lambda xs: False)],
    "ch08": [("7.854가 보임 → 심 반지름 a 대신 고리 반지름 R로 Γ를 계산했을 수 있음", lambda xs: any(abs(x - 7.854) < 0.003 for x in xs)),
             ("음수가 하나도 없음 → 걷는 방향(부호)을 정하지 않았거나 빠르기 크기만 더했을 수 있음", lambda xs: not any(x < -0.5 for x in xs))],
    "ch07": [("나눈 뒤 합계가 1이 아님(2.484 그대로) → 몫을 합으로 나누지 않았을 수 있음", lambda xs: xs.count(2.484) >= 2 or (any(abs(x - 2.484) < 0.002 for x in xs) and not any(abs(x - 0.403) < 0.002 for x in xs)))],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
