# -*- coding: utf-8 -*-
"""第08回（検定の多重性）の図2点。

1. 08_names.svg      … 1枚の分布に、検定での名前と区間推定での名前を両方つける
2. 08_bonferroni.svg … ボンフェローニ補正は「区間を広げること」と同じだと見せる

色は本文の .ck-* と同じ CSS 変数を参照する（docs/stylesheets/colorkey.css）。
ダークモードで図と本文の色がずれないようにするため。CSS が落ちたとき用の既定値も書く。
値は svgkit.py の RED/INDIGO/TEAL/AMBER と同じ。

🔴 SVG の中に生の * を書くと Markdown が <em> を入れて SVG がそこで切れる。
   書き出すときに &#42; へ置換している。
"""
import os
from scipy import stats

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)

FONT = "system-ui,-apple-system,'Hiragino Sans','Yu Gothic',Meiryo,sans-serif"
REJ  = "var(--ck-rej,#c62828)"
ACC  = "var(--ck-acc,#5c6bc0)"
CRIT = "var(--ck-crit,#ef6c00)"
CI   = "var(--ck-ci,#00897b)"
DF = 60
TC = stats.t.ppf(0.975, DF)
PKMAX = stats.t.pdf(0, DF)


def curve_pts(x0, x1, X, Y, n=400):
    return [(X(x0 + (x1 - x0) * i / n), Y(stats.t.pdf(x0 + (x1 - x0) * i / n, DF)))
            for i in range(n + 1)]


def path_from(pts, close_at=None):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    if close_at is not None:
        d += f" L{pts[-1][0]:.1f},{close_at:.1f} L{pts[0][0]:.1f},{close_at:.1f} Z"
    return d


def write(name, parts):
    open(os.path.join(OUT, name), "w").write("".join(parts).replace("*", "&#42;"))
    print("out/" + name, sum(len(p) for p in parts), "bytes")


# ============================================================ 図1：2組の名前
W, H = 720, 430
L, R = 70, 664
def X1(t): return L + (t + 4.2) / 8.4 * (R - L)
TOP, BASE = 96, 262
def Y1(d): return BASE - d / PKMAX * (BASE - TOP)

s = []
A = s.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="n2t n2d" '
  f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
A('<title id="n2t">同じ1枚の絵に、検定の名前と区間推定の名前が両方ついている</title>')
A('<desc id="n2d">1つの分布の上側に検定での呼び方、下側に区間推定での呼び方を並べた図。'
  'まん中の面積95%の部分は、検定では採択域、区間推定では信頼係数95%の範囲すなわち信頼区間である。'
  '両端の赤い部分は合わせて面積5%で、検定では棄却域、これが有意水準にあたる。'
  'その境目は、検定では臨界値、区間推定では下方信頼限界・上方信頼限界と呼ぶ。'
  '名前が2組あるだけで、絵は1枚しかない。</desc>')
A(f'<text x="0" y="20" font-size="13.5" font-weight="bold" fill="currentColor">同じ1枚の絵に、2組の名前がついているだけ</text>')
A(f'<text x="0" y="44" font-size="12.5" font-weight="bold" fill="currentColor" fill-opacity="0.85">▲ 検定での呼び方</text>')
A(f'<path d="{path_from(curve_pts(-TC, TC, X1, Y1), BASE)}" fill="{ACC}" fill-opacity="0.16" stroke="none"/>')
for a, b in ((-4.2, -TC), (TC, 4.2)):
    A(f'<path d="{path_from(curve_pts(a, b, X1, Y1), BASE)}" fill="{REJ}" fill-opacity="0.80" stroke="none"/>')
A(f'<path d="{path_from(curve_pts(-4.2, 4.2, X1, Y1))}" fill="none" stroke="{ACC}" stroke-width="2"/>')
for sgn in (-1, 1):
    A(f'<line x1="{X1(sgn*TC):.1f}" y1="{TOP-34}" x2="{X1(sgn*TC):.1f}" y2="{BASE+86}" stroke="{CRIT}" stroke-width="1.8" stroke-dasharray="5 3"/>')
    A(f'<text x="{X1(sgn*TC):.1f}" y="{TOP-38}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">臨界値</text>')
A(f'<text x="{X1(0):.1f}" y="{TOP-18}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{ACC}">採択域（面積 95%）</text>')
for t in (-3.25, 3.25):
    A(f'<text x="{X1(t):.1f}" y="{BASE-62}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{REJ}">棄却域</text>')
    A(f'<text x="{X1(t):.1f}" y="{BASE-46}" font-size="11.5" text-anchor="middle" fill="{REJ}">2.5%</text>')
    A(f'<line x1="{X1(t):.1f}" y1="{BASE-38}" x2="{X1(t*0.76):.1f}" y2="{BASE-5}" stroke="{REJ}" stroke-width="1.2" stroke-opacity="0.8"/>')
A(f'<line x1="{L-6}" y1="{BASE}" x2="{R+6}" y2="{BASE}" stroke="currentColor" stroke-opacity="0.55"/>')
for t in (-4, -3, -2, -1, 0, 1, 2, 3, 4):
    A(f'<line x1="{X1(t):.1f}" y1="{BASE}" x2="{X1(t):.1f}" y2="{BASE+5}" stroke="currentColor" stroke-opacity="0.45"/>')
    A(f'<text x="{X1(t):.1f}" y="{BASE+19}" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">{t}</text>')
A(f'<text x="0" y="{BASE+46}" font-size="12.5" font-weight="bold" fill="currentColor" fill-opacity="0.85">▼ 区間推定での呼び方</text>')
yb = BASE + 72
A(f'<line x1="{X1(-TC):.1f}" y1="{yb}" x2="{X1(TC):.1f}" y2="{yb}" stroke="{CI}" stroke-width="7" stroke-opacity="0.45"/>')
for e in (-TC, TC):
    A(f'<line x1="{X1(e):.1f}" y1="{yb-10}" x2="{X1(e):.1f}" y2="{yb+10}" stroke="{CI}" stroke-width="2.6"/>')
A(f'<text x="{X1(0):.1f}" y="{yb-18}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="{CI}">信頼区間（信頼係数 95%）</text>')
A(f'<text x="{X1(-TC):.1f}" y="{yb+26}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">下方信頼限界</text>')
A(f'<text x="{X1(TC):.1f}" y="{yb+26}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">上方信頼限界</text>')
A(f'<text x="{(L+R)/2:.1f}" y="{H-14}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'まん中 <tspan fill="{ACC}" font-weight="bold">95%</tspan> ＋ 両端 <tspan fill="{REJ}" font-weight="bold">5%</tspan> = 100%'
  f'　／　<tspan font-weight="bold">信頼係数 = 1 − 有意水準</tspan></text>')
A('</svg>')
write("08_names.svg", s)

# ============================================================ 図2：補正＝区間を広げる
MS = [1, 5, 20]
CENTER = 2.8                       # 観測した差（t 単位）
rows = [(m, 0.05 / m, stats.t.ppf(1 - (0.05 / m) / 2, DF)) for m in MS]

W2, H2 = 720, 392
L2, R2 = 108, 648
XMIN, XMAX = -1.6, 6.6
def X2(t): return L2 + (t - XMIN) / (XMAX - XMIN) * (R2 - L2)

q = []
B = q.append
B(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" role="img" aria-labelledby="bft bfd" '
  f'style="width:100%;height:auto;max-width:{W2}px;display:block;margin:0.9em auto" font-family="{FONT}" font-size="13">')
B('<title id="bft">ボンフェローニ補正は、信頼区間を広げることと同じである</title>')
B('<desc id="bfd">同じ1つの差について、比較の本数 m を 1・5・20 と変えたときの信頼区間を3本並べた図。'
  'どれも中心は同じだが、m が増えて有意水準が 0.05・0.01・0.0025 と厳しくなるにつれ、'
  '臨界値は 2.000・2.660・3.156 と大きくなり、区間は 1.00 倍・1.33 倍・1.58 倍と広がる。'
  'm が 1 と 5 のときは区間が 0 を含まず有意だが、m が 20 になると区間が 0 をまたぎ有意でなくなる。'
  '同じデータでも、いくつの比較の中で見るかによって結論が変わる。</desc>')
B(f'<text x="0" y="20" font-size="13.5" font-weight="bold" fill="currentColor">補正は「基準を厳しくする」＝「区間を広げる」</text>')
B(f'<line x1="{X2(0):.1f}" y1="54" x2="{X2(0):.1f}" y2="300" stroke="currentColor" stroke-width="1.6" stroke-dasharray="4 3" stroke-opacity="0.6"/>')
B(f'<text x="{X2(0):.1f}" y="48" font-size="12" font-weight="bold" text-anchor="middle" fill="currentColor">差 0</text>')
for i, (m, a, tc) in enumerate(rows):
    y = 92 + i * 68
    lo, hi = CENTER - tc, CENTER + tc
    ok = lo > 0
    col = CI if ok else ACC
    B(f'<line x1="{X2(lo):.1f}" y1="{y}" x2="{X2(hi):.1f}" y2="{y}" stroke="{col}" stroke-width="7" stroke-opacity="0.42"/>')
    for e in (lo, hi):
        B(f'<line x1="{X2(e):.1f}" y1="{y-10}" x2="{X2(e):.1f}" y2="{y+10}" stroke="{col}" stroke-width="2.6"/>')
    B(f'<circle cx="{X2(CENTER):.1f}" cy="{y}" r="5" fill="{col}"/>')
    B(f'<text x="{L2-14}" y="{y-2}" font-size="12.5" font-weight="bold" text-anchor="end" fill="currentColor">m = {m}</text>')
    B(f'<text x="{L2-14}" y="{y+14}" font-size="11" text-anchor="end" fill="currentColor" fill-opacity="0.75">α = {a:g}</text>')
    B(f'<text x="{X2(CENTER):.1f}" y="{y-18}" font-size="11.5" font-weight="bold" text-anchor="middle" fill="{CRIT}">'
      f't&#8288;* = {tc:.3f}　幅 {tc/rows[0][2]:.2f} 倍</text>')
    B(f'<text x="{X2(hi)+10:.1f}" y="{y+5}" font-size="12.5" font-weight="bold" fill="{REJ if ok else ACC}">'
      f'{"有意" if ok else "有意でない"}</text>')
B(f'<line x1="{L2-6}" y1="300" x2="{R2+6}" y2="300" stroke="currentColor" stroke-opacity="0.55"/>')
for t in (-1, 0, 1, 2, 3, 4, 5, 6):
    B(f'<line x1="{X2(t):.1f}" y1="300" x2="{X2(t):.1f}" y2="305" stroke="currentColor" stroke-opacity="0.45"/>')
    B(f'<text x="{X2(t):.1f}" y="319" font-size="11" text-anchor="middle" fill="currentColor" fill-opacity="0.7">{t}</text>')
B(f'<text x="{R2+6}" y="337" font-size="11.5" text-anchor="end" fill="currentColor" fill-opacity="0.75">平均の差（標準誤差を1目盛りとして）</text>')
B(f'<text x="{(L2+R2)/2:.1f}" y="{H2-14}" font-size="12.5" text-anchor="middle" fill="currentColor" fill-opacity="0.9">'
  f'中心は3本とも同じ。<tspan font-weight="bold">動いたのは線の引き方だけ</tspan>'
  f' ―― それでも m = 20 では <tspan fill="{ACC}" font-weight="bold">0 をまたぐ</tspan></text>')
B('</svg>')
write("08_bonferroni.svg", q)
