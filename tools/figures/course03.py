"""精讲课 03 数形结合：核心图、题图、误区图和解析图。

在仓库根目录运行：python3 tools/figures/course03.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, axis_x, frame_axes

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-学科思维/数学", "images"))


def numline(f, y, lo, hi, x0=60, x1=W - 60):
    k = (x1 - x0) / (hi - lo)
    axis_x(f, x0 - 10, x1 + 20, y, [(x0 + (v - lo) * k, str(v)) for v in range(lo, hi + 1)], size=12)
    return lambda v: x0 + (v - lo) * k


def hcurve(f, xa, xb, y, h, tone, s):
    """数轴上方从 xa 到 xb 的弧形箭头。"""
    f.path(f"M{xa:.1f},{y} Q{(xa + xb) / 2:.1f},{y - h} {xb:.1f},{y}", color=T[tone][0], sw=2.5)
    f.label((xa + xb) / 2, y - h / 2 - 4, s, 13, T[tone][0])


def seg(f, x, y, w, h, tone, s=None, dash=None):
    box(f, x, y, w, h, tone, rx=3, dash=dash)
    if s:
        f.text(x + w / 2, y + h / 2 + 5, s, 13, INK, bold=True)


def brace(f, x0, x1, y, s, color=INK):
    f.add(f'<path d="M{x0:.1f},{y} v8 H{x1:.1f} v-8" fill="none" stroke="{color}" stroke-width="1.5"/>')
    f.text((x0 + x1) / 2, y + 26, s, 13, color, bold=True)


# ---------------- 核心图 ----------------
f = Fig("03-核心", W, 0, "数形结合：在数、式和图之间来回转换", "用图找思路，用式子算准确，再回到图上检查")
pairs = [("有理数、变化量", "数轴", "blue"), ("和、差、倍关系", "线段图", "green"),
         ("乘积、乘法公式", "面积图", "amber"), ("两个变量的关系", "坐标图", "purple")]
f.text(180, 100, "数与式", 14, MUTED, bold=True)
f.text(620, 100, "图", 14, MUTED, bold=True)
for i, (a, b, tone) in enumerate(pairs):
    y = 112 + i * 54
    f.card(60, y, 240, 42, "slate", [a], size=14)
    f.card(500, y, 240, 42, tone, [b], size=15)
    f.arrow(308, y + 21, 492, y + 21, color=T[tone][0], both=True)
ask(f, 340, "画完图要检查：单位、比例、取值范围和图式是否一致。", tag="检查")
f.save()

# ---------------- L1 ----------------
# ---------------- L2 ----------------
a, b = 150, 100
f = Fig("03-L2-题", W, 0, "边长为 a + b 的正方形", "每条边分成 a 和 b 两段；四小块的面积分别是多少？")
X, Y = 100, 118
box(f, X, Y, a + b, a + b, "slate", rx=0, fill="#FFFFFF")
line(f, X + a, Y, X + a, Y + a + b, MUTED, 1.5, "6 4")
line(f, X, Y + a, X + a + b, Y + a, MUTED, 1.5, "6 4")
for cx, cy in [(X + a / 2, Y + a / 2), (X + a + b / 2, Y + a / 2), (X + a / 2, Y + a + b / 2), (X + a + b / 2, Y + a + b / 2)]:
    f.text(cx, cy + 8, "?", 24, MUTED, bold=True)
f.text(X + a / 2, Y - 10, "a", 14, INK, bold=True)
f.text(X + a + b / 2, Y - 10, "b", 14, INK, bold=True)
f.text(X - 12, Y + a / 2 + 5, "a", 14, INK, "end", bold=True)
f.text(X - 12, Y + a + b / 2 + 5, "b", 14, INK, "end", bold=True)
f.card(440, 140, 328, 64, "blue", ["整个正方形面积 = (a + b)²"], size=15)
f.card(440, 222, 328, 64, "red", ["它等于 a² + b² 吗？"], size=15)
f.h = Y + a + b + 28
f.save()

A, B = 240, 80
f = Fig("03-L2-差", W, 0, "(a − b)² 的面积图", "从边长 a 的正方形中去掉两条宽为 b 的长条；角上的 b² 被去掉了两次")
X, Y = 90, 100
box(f, X, Y, A, A, "slate", rx=0, fill="#FFFFFF")
box(f, X, Y + B, A - B, A - B, "blue", rx=0)
f.text(X + (A - B) / 2, Y + B + (A - B) / 2 + 6, "(a − b)²", 17, T["blue"][0], bold=True)
box(f, X, Y, A - B, B, "amber", rx=0)
box(f, X + A - B, Y + B, B, A - B, "amber", rx=0)
box(f, X + A - B, Y, B, B, "red", rx=0)
f.text(X + (A - B) / 2, Y + B / 2 + 5, "ab 长条的一部分", 12, T["amber"][0])
f.text(X + A - B / 2, Y + B / 2 + 5, "b²", 15, T["red"][0], bold=True)
f.text(X + A / 2, Y + A + 22, "a", 14, INK, bold=True)
f.text(X + A + 12, Y + B / 2 + 5, "b", 14, INK, "start", bold=True)
f.text(X + A + 12, Y + B + (A - B) / 2 + 5, "a − b", 14, INK, "start")
f.card(430, 110, 338, 56, "amber", ["去掉两条 ab：a² − 2ab"], size=14)
f.card(430, 180, 338, 56, "red", ["角上的 b² 被去掉两次，加回一次"], size=14)
f.card(430, 250, 338, 56, "blue", ["(a − b)² = a² − 2ab + b²"], size=15)
f.h = Y + A + 40
f.save()

A, B = 200, 80
f = Fig("03-L2-平方差", W, 0, "平方差的剪拼", "a² 剪掉角上的 b²，剩下的 L 形拼成长 a + b、宽 a − b 的长方形")
X, Y = 60, 110
box(f, X + A - B, Y, B, B, "slate", rx=0, fill="#FFFFFF", dash="5 4")
f.text(X + A - B / 2, Y + B / 2 + 5, "b²", 14, MUTED)
box(f, X, Y, A - B, B, "amber", rx=0)
box(f, X, Y + B, A, A - B, "blue", rx=0)
f.text(X + (A - B) / 2, Y + B / 2 + 5, "(a−b)×b", 13, INK, bold=True)
f.text(X + A / 2, Y + B + (A - B) / 2 + 5, "a×(a−b)", 13, INK, bold=True)
f.text(X + A / 2, Y + A + 22, "a", 14, INK, bold=True)
f.arrow(X + A + 24, Y + 120, X + A + 90, Y + 120)
f.label(X + A + 57, Y + 102, "移过去", 12, INK)
X2 = X + A + 110
box(f, X2, Y + B, A, A - B, "blue", rx=0)
f.text(X2 + A / 2, Y + B + (A - B) / 2 + 5, "a×(a−b)", 13, INK, bold=True)
box(f, X2 + A, Y + B, B, A - B, "amber", rx=0)
f.text(X2 + A + B / 2, Y + B + (A - B) / 2 + 5, "旋转", 12, INK)
f.text(X2 + (A + B) / 2, Y + A + 22, "a + b", 14, INK, bold=True)
f.text(X2 + A + B + 10, Y + B + (A - B) / 2 + 5, "a − b", 13, INK, "start")
ask(f, Y + A + 44, "(a + b)(a − b) = a² − b²；例如 21 × 19 = 20² − 1² = 399", tag="结论")
f.save()

# ---------------- L3 ----------------
f = Fig("03-L3-题", W, 0, "甲、乙两人的书", "两个条件：总数和相差的本数")
for i, (nm, tone) in enumerate([("甲", "blue"), ("乙", "green")]):
    x = 60 + i * 220
    f.card(x, 104, 180, 120, tone, ["? 本"], head=nm, size=18)
f.card(520, 104, 248, 54, "slate", ["合计 84 本"], size=16)
f.card(520, 170, 248, 54, "slate", ["甲比乙多 12 本"], size=16)
ask(f, 248, "画线段图：选谁做基准？多出的部分画在哪里？")
f.save()

k = 4.5
f = Fig("03-L3-误区", W, 0, "先平分再加差为什么不对", "每 1 本书对应同样的长度；两人合起来必须是 84")
X = 120
f.text(32, 108, "错解", 14, T["red"][0], "start", bold=True)
for j, (nm, parts) in enumerate([("甲", [(42, "blue", "42"), (12, "amber", "12")]), ("乙", [(42, "green", "42")])]):
    y = 118 + j * 40
    f.text(X - 12, y + 20, nm, 14, INK, "end", bold=True)
    x = X
    for v, tone, s in parts:
        seg(f, x, y, v * k, 30, tone, s)
        x += v * k
f.text(X + 54 * k + 12, 138, "54 + 42 = 96 ≠ 84", 13, T["red"][0], "start", bold=True)
f.text(32, 222, "正解", 14, T["green"][0], "start", bold=True)
for j, (nm, parts) in enumerate([("甲", [(36, "blue", "36"), (12, "amber", "12")]), ("乙", [(36, "green", "36")])]):
    y = 232 + j * 40
    f.text(X - 12, y + 20, nm, 14, INK, "end", bold=True)
    x = X
    for v, tone, s in parts:
        seg(f, x, y, v * k, 30, tone, s)
        x += v * k
f.text(X + 48 * k + 12, 252, "48 + 36 = 84", 13, T["green"][0], "start", bold=True)
f.h = 330
f.save()

k = 5
f = Fig("03-L3-三段", W, 0, "三个量的线段图", "以人数最少的丙班为基准 x")
X = 120
rows = [("甲", [(36, "blue", "x"), (3, "amber", None), (6, "amber", None)], "x + 9"),
        ("乙", [(36, "blue", "x"), (3, "amber", None)], "x + 3"),
        ("丙", [(36, "blue", "x")], "x")]
for j, (nm, parts, ex) in enumerate(rows):
    y = 104 + j * 44
    f.text(X - 12, y + 20, nm, 14, INK, "end", bold=True)
    x = X
    for v, tone, s in parts:
        seg(f, x, y, v * k, 30, tone, s)
        x += v * k
    f.text(X + 47 * k, y + 20, ex, 14, INK, "start")
f.text(X + 36 * k + 7, 96, "3", 11, T["amber"][0])
f.text(X + 39 * k + 15, 96, "6", 11, T["amber"][0])
f.card(32, 250, W - 64, 50, "green", ["3x + 12 = 120，x = 36：丙 36 人，乙 39 人，甲 45 人"], size=14)
f.h = 250 + 50 + 24
f.save()

# ---------------- L4 ----------------
f = Fig("03-L4-题", W, 0, "两种套餐：先列表，再画图", "A：每月 30 元 + 每 GB 2 元；B：每月 10 元 + 每 GB 4 元")
xs = ["0", "5", "10", "15", "20"]
cw = 110
rows = [["用量 x（GB）"] + xs, ["A 费用（元）", "30", "?", "?", "?", "?"], ["B 费用（元）", "10", "?", "?", "?", "?"]]
for r, row in enumerate(rows):
    for c, s_ in enumerate(row):
        x = 32 + (0 if c == 0 else 156 + (c - 1) * cw)
        w_ = 156 if c == 0 else cw
        tone = "blue" if r == 0 else ("slate" if c else ("blue" if r == 1 else "green"))
        f.rect(x, 100 + r * 42, w_, 42, tone, rx=0)
        f.text(x + w_ / 2, 127 + r * 42, s_, 14, INK, bold=(c == 0))
ask(f, 248, "填完表再描点画两条线：它们在哪里相交？交点两边各选哪个？")
f.save()

f = Fig("03-L4-误区", W, 0, "只看固定费会选错", "把用量从 0 列到 20，便宜的方案会换")
vals = [("0", "30", "10", "B"), ("5", "40", "30", "B"), ("10", "50", "50", "一样"), ("15", "60", "70", "A"), ("20", "70", "90", "A")]
rows = [["用量 x（GB）"] + [v[0] for v in vals], ["A 费用（元）"] + [v[1] for v in vals],
        ["B 费用（元）"] + [v[2] for v in vals], ["更省"] + [v[3] for v in vals]]
for r, row in enumerate(rows):
    for c, s_ in enumerate(row):
        x = 32 + (0 if c == 0 else 156 + (c - 1) * cw)
        w_ = 156 if c == 0 else cw
        tone = "blue" if r == 0 else "slate"
        if r == 3 and c:
            tone = {"A": "blue", "B": "green", "一样": "amber"}[s_]
        f.rect(x, 100 + r * 42, w_, 42, tone, rx=0)
        f.text(x + w_ / 2, 127 + r * 42, s_, 14, INK, bold=(c == 0 or r == 3))
ask(f, 290, "B 固定费低，但每 GB 贵；用量超过 10 GB 后 A 更省。", tag="结论")
f.save()

f = Fig("03-L4-三方案", W, 0, "三个套餐：找最低的那条线", "A = 30 + 2x，B = 10 + 4x，C = 60（不限量）；粗线是每个用量下的最低费用")
gx, gy, sx, sy = 90, 330, 24, 2.0
f.arrow(gx, gy, gx + 26 * sx, gy, color=MUTED, sw=1.5)
f.arrow(gx, gy, gx, gy - 118 * sy, color=MUTED, sw=1.5)
for v in range(0, 26, 5):
    f.text(gx + v * sx, gy + 18, str(v), 11, MUTED)
for v in range(20, 111, 20):
    line(f, gx, gy - v * sy, gx + 25 * sx, gy - v * sy, "#EEF0F3", 1)
    f.text(gx - 8, gy - v * sy + 4, str(v), 11, MUTED, "end")
f.text(gx + 26 * sx, gy - 8, "用量 x", 12, MUTED, "end")
f.text(gx + 8, gy - 118 * sy + 4, "费用 y", 12, MUTED, "start")


def P(x, y):
    return f"{gx + x * sx:.1f},{gy - y * sy:.1f}"


for (x1, y1, x2, y2, tone) in [(0, 30, 25, 80, "blue"), (0, 10, 25, 110, "green"), (0, 60, 25, 60, "purple")]:
    f.add(f'<polyline points="{P(x1, y1)} {P(x2, y2)}" fill="none" stroke="{T[tone][0]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
f.add(f'<polyline points="{P(0, 10)} {P(10, 50)} {P(15, 60)} {P(25, 60)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
f.text(gx + 25 * sx + 6, gy - 80 * sy + 4, "A", 14, T["blue"][0], "start", bold=True)
f.text(gx + 25 * sx + 6, gy - 110 * sy + 4, "B", 14, T["green"][0], "start", bold=True)
f.text(gx + 25 * sx + 6, gy - 60 * sy + 4, "C", 14, T["purple"][0], "start", bold=True)
for x, y, s_ in [(10, 50, "(10, 50)"), (15, 60, "(15, 60)")]:
    circle(f, gx + x * sx, gy - y * sy, 5, "red", solid=True)
f.label(gx + 10 * sx + 34, gy - 50 * sy + 16, "(10, 50)", 12, T["red"][0])
f.label(gx + 15 * sx + 10, gy - 60 * sy + 18, "(15, 60)", 12, T["red"][0])
circle(f, gx + 12.5 * sx, gy - 60 * sy, 5, "slate", fill="#FFFFFF")
f.label(gx + 12.5 * sx - 20, gy - 60 * sy - 16, "B、C 交点：此时 A 更低", 12, MUTED)
for i, (s_, tone) in enumerate([("x < 10：选 B", "green"), ("10 < x < 15：选 A", "blue"), ("x > 15：选 C", "purple")]):
    f.pill(gx + 6 * sx + i * 170, 98, s_, tone, 13, anchor="middle", solid=True)
f.h = gy + 44
f.save()

# ---------------- L5 ----------------
s = 24
f = Fig("03-L5-题", W, 0, "切去一角的长方形", "长 12、宽 8 的长方形，切去右上角一个长 5、宽 3 的长方形")
X, Y = 100, 110
pts = [(0, 0), (7, 0), (7, 3), (12, 3), (12, 8), (0, 8)]
d = "M" + " L".join(f"{X + p * s},{Y + q * s}" for p, q in pts) + " Z"
f.add(f'<path d="{d}" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')
box(f, X + 7 * s, Y, 5 * s, 3 * s, "slate", rx=0, fill="none", dash="5 4")
f.text(X + 6 * s, Y + 8 * s + 22, "12", 14, INK, bold=True)
f.text(X - 12, Y + 4 * s + 5, "8", 14, INK, "end", bold=True)
f.text(X + 9.5 * s, Y - 10, "5", 14, T["red"][0], bold=True)
f.text(X + 12 * s + 12, Y + 1.5 * s + 5, "3", 14, T["red"][0], "start", bold=True)
f.text(X + 4 * s, Y + 5 * s, "面积 = ?", 18, T["green"][0], bold=True)
f.card(470, 130, 298, 120, "slate", ["方法一：补成完整长方形", "方法二：切成两块长方形", "两种方法结果相同吗？"], size=14)
f.h = Y + 8 * s + 44
f.save()

f = Fig("03-L5-误区", W, 0, "分割时出现重叠", "下面一块取 12×5，上面一块却用了整个高度 8")
X, Y = 90, 110
d = "M" + " L".join(f"{X + p * s},{Y + q * s}" for p, q in pts) + " Z"
f.add(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
box(f, X, Y + 3 * s, 12 * s, 5 * s, "blue", rx=0, fill="#EEF3FCaa")
box(f, X, Y, 7 * s, 8 * s, "amber", rx=0, fill="#FBF3E4aa")
box(f, X, Y + 3 * s, 7 * s, 5 * s, "red", rx=0, fill=T["red"][2])
f.text(X + 3.5 * s, Y + 5.5 * s + 5, "重叠 7×5 = 35", 14, T["red"][0], bold=True)
f.text(X + 3.5 * s, Y + 1.5 * s + 5, "上面一块 7×8", 13, T["amber"][0], bold=True)
f.add(f'<path d="M{X},{Y + 8 * s + 6} v8 h{12 * s} v-8" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
f.text(X + 6 * s, Y + 8 * s + 32, "下面一块 12×5（含红色部分）", 13, T["blue"][0], bold=True)
f.card(460, 120, 308, 56, "red", ["错：12×5 + 7×8 = 116"], size=15)
f.card(460, 190, 308, 56, "green", ["对：12×5 + 7×3 = 81"], size=15)
f.card(460, 260, 308, 40, "slate", ["116 − 35 = 81"], size=14)
f.h = Y + 8 * s + 52
f.save()

s = 20
f = Fig("03-L5-回字", W, 0, "回字形的两种算法", "10×8 的长方形正中间挖去 4×2")
for i in range(2):
    X, Y = 80 + i * 360, 110
    if i == 0:
        box(f, X, Y, 10 * s, 8 * s, "green", rx=0)
        box(f, X + 3 * s, Y + 3 * s, 4 * s, 2 * s, "slate", rx=0, fill="#FFFFFF", dash="5 4")
        f.text(X + 5 * s, Y + 4 * s + 5, "4×2", 12, MUTED)
        f.text(X + 5 * s, Y + 8 * s + 26, "整体减部分：80 − 8 = 72", 14, INK, bold=True)
    else:
        for (x, y, w_, h_, tone, lab) in [(0, 0, 10, 3, "blue", "10×3"), (0, 5, 10, 3, "blue", "10×3"),
                                           (0, 3, 3, 2, "amber", "3×2"), (7, 3, 3, 2, "amber", "3×2")]:
            box(f, X + x * s, Y + y * s, w_ * s, h_ * s, tone, rx=0)
            f.text(X + (x + w_ / 2) * s, Y + (y + h_ / 2) * s + 5, lab, 12, INK, bold=True)
        f.text(X + 5 * s, Y + 8 * s + 26, "分割：30 + 30 + 6 + 6 = 72", 14, INK, bold=True)
f.h = 110 + 8 * s + 50
f.save()

# ---------------- L6 ----------------
f = Fig("03-L6-题", W, 0, "两种购票方案", "设计一张图，让同学一眼看懂该选哪个")
f.card(32, 100, 232, 90, "blue", ["固定 50 元", "+ 每人 10 元"], head="方案 A", size=15)
f.card(284, 100, 232, 90, "green", ["每人 15 元"], head="方案 B", size=15)
f.card(536, 100, 232, 90, "slate", ["最多 20 人", "人数是整数"], head="限制", size=15)
ask(f, 214, "这是哪一类问题？选数轴、线段图、面积图还是坐标图？")
f.save()

f = Fig("03-L6-坐标", W, 0, "购票方案的坐标图", "人数只能是整数，所以画成点；n = 10 时两种方案都是 150 元")
gx, gy, sx, sy = 90, 340, 30, 0.72
f.arrow(gx, gy, gx + 21 * sx, gy, color=MUTED, sw=1.5)
f.arrow(gx, gy, gx, gy - 320 * sy, color=MUTED, sw=1.5)
for v in range(0, 21, 5):
    f.text(gx + v * sx, gy + 18, str(v), 11, MUTED)
for v in range(50, 301, 50):
    line(f, gx, gy - v * sy, gx + 20 * sx, gy - v * sy, "#EEF0F3", 1)
    f.text(gx - 8, gy - v * sy + 4, str(v), 11, MUTED, "end")
f.text(gx + 21 * sx, gy - 8, "人数 n", 12, MUTED, "end")
f.text(gx + 8, gy - 320 * sy + 4, "费用（元）", 12, MUTED, "start")
for n in range(0, 21):
    circle(f, gx + n * sx, gy - (50 + 10 * n) * sy, 4, "blue", solid=True)
    circle(f, gx + n * sx, gy - 15 * n * sy, 4, "green", solid=True)
f.text(gx + 20 * sx + 10, gy - 250 * sy + 4, "A", 14, T["blue"][0], "start", bold=True)
f.text(gx + 20 * sx + 10, gy - 300 * sy + 4, "B", 14, T["green"][0], "start", bold=True)
circle(f, gx + 10 * sx, gy - 150 * sy, 9, "red", fill="none", sw=2)
f.label(gx + 10 * sx + 64, gy - 150 * sy + 18, "(10, 150)", 12, T["red"][0])
f.pill(gx + 4 * sx, 100, "少于 10 人：选 B", "green", 13, anchor="middle", solid=True)
f.pill(gx + 15 * sx, 100, "多于 10 人：选 A", "blue", 13, anchor="middle", solid=True)
f.h = gy + 44
f.save()


# ---------------- L1 例子 ----------------
def nl_dot(f, x, y, tone, s, below=True):
    circle(f, x, y, 7, tone, solid=True)
    f.text(x, y + 46 if below else y - 16, s, 13, T[tone][0], bold=True)


f = Fig("03-L1-例2", W, 0, "温度从 6°C 降到 1°C", "终点在起点左边：变化量是负数，距离是正数")
y = 200
X = numline(f, y, 0, 8)
hcurve(f, X(6), X(1), y - 10, 90, "red", "向左走 5 格")
nl_dot(f, X(6), y, "slate", "起点 6")
nl_dot(f, X(1), y, "red", "终点 1")
ask(f, 272, "变化量 = 1 − 6 = −5（降低 5°C）；距离 = 5", tag="算式")
f.save()

f = Fig("03-L1-例3", W, 0, "潜水员从水下 8 米上浮到水下 3 米", "竖着的数轴：水面记作 0，水面以下记作负数")
ax, top, k = 250, 112, 22
line(f, 60, top, 740, top, T["blue"][0], 2)
f.text(740, top - 10, "水面", 13, T["blue"][0], "end", bold=True)
f.rect(60, top, 680, 10 * k + 12, "blue", rx=0, stroke="none")
f.arrow(ax, top + 10 * k + 10, ax, top - 18, color=MUTED, sw=1.5)
for d in range(0, -11, -1):
    yy = top - d * k
    line(f, ax - 5, yy, ax + 5, yy, MUTED)
    f.text(ax - 14, yy + 4, str(d) if d == 0 else f"−{-d}", 12, MUTED, "end")
y8, y3 = top + 8 * k, top + 3 * k
circle(f, ax, y8, 7, "slate", solid=True)
circle(f, ax, y3, 7, "green", solid=True)
f.text(ax + 20, y8 + 5, "起点 −8", 13, T["slate"][0], "start", bold=True)
f.text(ax + 20, y3 + 5, "终点 −3", 13, T["green"][0], "start", bold=True)
f.arrow(ax + 110, y8, ax + 110, y3 + 2, color=T["green"][0], sw=2.5)
f.label(ax + 110, (y8 + y3) / 2, "向上 5 格", 13, T["green"][0])
f.card(470, 150, 250, 120, "green", ["变化量 = −3 − (−8)", "= +5", "上升了 5 米"], size=15)
f.h = top + 10 * k + 36
f.save()

f = Fig("03-L1-例4", W, 0, "+5 和 −5：一样远，方向相反", "都从 0 出发：一个向右走 5 格，一个向左走 5 格")
y = 200
X = numline(f, y, -6, 6)
circle(f, X(0), y, 7, "slate", solid=True)
hcurve(f, X(0), X(5), y - 10, 90, "green", "变化量 +5")
hcurve(f, X(0), X(-5), y - 10, 90, "red", "变化量 −5")
circle(f, X(5), y, 7, "green", solid=True)
circle(f, X(-5), y, 7, "red", solid=True)
f.text(X(5), y + 46, "距离 5", 13, T["green"][0], bold=True)
f.text(X(-5), y + 46, "距离 5", 13, T["red"][0], bold=True)
ask(f, 272, "距离只说走了多远；变化量的正负还说明往哪边走。", tag="区别")
f.save()


# ---------------- L2 更多例子 ----------------
def area_grid(f, x0, y0, k, cols, rows, vals, tones):
    """cols/rows: [(长度, 标签)]；vals[r][c] 写在每块中间。"""
    xs = [x0]
    for a, _ in cols:
        xs.append(xs[-1] + a * k)
    ys = [y0]
    for b, _ in rows:
        ys.append(ys[-1] + b * k)
    for r in range(len(rows)):
        for c in range(len(cols)):
            box(f, xs[c], ys[r], xs[c + 1] - xs[c], ys[r + 1] - ys[r], tones[r][c], rx=0)
            f.text((xs[c] + xs[c + 1]) / 2, (ys[r] + ys[r + 1]) / 2 + 6, vals[r][c], 16, INK, bold=True)
    for c, (_, lab) in enumerate(cols):
        f.text((xs[c] + xs[c + 1]) / 2, y0 - 10, lab, 14, T["blue"][0], bold=True)
    for r, (_, lab) in enumerate(rows):
        f.text(x0 - 10, (ys[r] + ys[r + 1]) / 2 + 5, lab, 14, T["amber"][0], "end", bold=True)
    return xs[-1], ys[-1]


f = Fig("03-L2-例1", W, 0, "7 × 12 = 7 × (10 + 2)", "把长 12 分成 10 和 2，长方形就切成两块")
xe, ye = area_grid(f, 80, 124, 22, [(10, "10"), (2, "2")], [(7, "7")],
                   [["7×10 = 70", "14"]], [["blue", "amber"]])
f.card(470, 124, 270, 154, "green", ["70 + 14 = 84", "a(b + c) = ab + ac"], head="两块加起来", size=15)
f.h = ye + 32
f.save()

f = Fig("03-L2-例2", W, 0, "12 × 13 = (10 + 2) × (10 + 3)", "两条边都拆开，长方形切成四块")
xe, ye = area_grid(f, 80, 124, 14, [(10, "10"), (3, "3")], [(10, "10"), (2, "2")],
                   [["100", "30"], ["20", "6"]], [["blue", "green"], ["amber", "purple"]])
f.card(400, 124, 340, 154, "green", ["100 + 30 + 20 + 6", "= 156"], head="四块加起来", size=16)
f.h = ye + 32
f.save()

f = Fig("03-L2-例3", W, 0, "口算 24 × 15 = (20 + 4) × (10 + 5)", "拆成整十数和零头，每块都好算")
xe, ye = area_grid(f, 80, 124, 10, [(20, "20"), (4, "4")], [(10, "10"), (5, "5")],
                   [["200", "40"], ["100", "20"]], [["blue", "green"], ["amber", "purple"]])
f.card(400, 124, 340, 150, "green", ["200 + 40 + 100 + 20", "= 360"], head="四块加起来", size=16)
f.h = max(ye, 274) + 32
f.save()

# ---------------- L3 更多例子 ----------------
def bar_row(f, y, label, parts, k, x0=150, h=34):
    """parts: [(长度, tone, 文字)]，从 x0 开始依次画。"""
    f.text(x0 - 14, y + h / 2 + 5, label, 14, INK, "end", bold=True)
    x = x0
    for a, tone, s_ in parts:
        seg(f, x, y, a * k, h, tone, s_, dash="5 4" if tone == "amber" else None)
        x += a * k
    return x


f = Fig("03-L3-例1", W, 0, "父子年龄：和是 46，差是 26", "以小的量（小明）为基准，爸爸 = 小明 + 26")
k = 12
xe1 = bar_row(f, 104, "小明", [(10, "blue", "?")], k)
xe2 = bar_row(f, 156, "爸爸", [(10, "blue", "?"), (26, "amber", "多 26")], k)
f.add(f'<path d="M{xe2 + 14:.1f},104 h10 V190 h-10" fill="none" stroke="{INK}" stroke-width="1.5"/>')
f.text(xe2 + 34, 152, "合计 46", 14, INK, "start", bold=True)
ask(f, 222, "去掉多出的 26：46 − 26 = 20 是两个小明，小明 10 岁，爸爸 36 岁。", tag="算式")
f.save()

f = Fig("03-L3-例2", W, 0, "苹果是梨的 2 倍，一共 45 个", "梨画一段，苹果就是同样长的两段")
k = 7
xe1 = bar_row(f, 104, "梨", [(15, "green", "1 段")], k)
xe2 = bar_row(f, 156, "苹果", [(15, "green", "1 段"), (15, "green", "1 段")], k)
f.add(f'<path d="M{xe2 + 14:.1f},104 h10 V190 h-10" fill="none" stroke="{INK}" stroke-width="1.5"/>')
f.text(xe2 + 34, 152, "合计 45", 14, INK, "start", bold=True)
ask(f, 222, "一共 3 段 = 45，1 段 = 15：梨 15 个，苹果 30 个。检验 30 = 2 × 15。", tag="算式")
f.save()

f = Fig("03-L3-例3", W, 0, "36 厘米的绳子剪成两段", "长段是短段的 2 倍还多 3 厘米")
k = 10
xe1 = bar_row(f, 104, "短段", [(11, "blue", "1 段")], k)
xe2 = bar_row(f, 156, "长段", [(11, "blue", "1 段"), (11, "blue", "1 段"), (3, "amber", "3")], k)
f.add(f'<path d="M{xe2 + 14:.1f},104 h10 V190 h-10" fill="none" stroke="{INK}" stroke-width="1.5"/>')
f.text(xe2 + 34, 152, "合计 36", 14, INK, "start", bold=True)
ask(f, 222, "3 段 + 3 = 36，3 段 = 33，1 段 = 11：短段 11 厘米，长段 25 厘米。", tag="算式")
f.save()


# ---------------- L4 更多例子 ----------------
def plot(f, x0, y0, w, h, xmax, ymax, xt, yt, xlab, ylab):
    X = lambda v: x0 + v / xmax * w
    Y = lambda v: y0 + h - v / ymax * h
    for v in xt:
        line(f, X(v), y0, X(v), y0 + h, "#EEF0F3", 1)
        f.text(X(v), y0 + h + 18, f"{v:g}", 12, MUTED)
    for v in yt:
        line(f, x0, Y(v), x0 + w, Y(v), "#EEF0F3", 1)
        f.text(x0 - 8, Y(v) + 4, f"{v:g}", 12, MUTED, "end")
    frame_axes(f, x0, y0 - 14, w + 18, h + 14, xlab, ylab)
    return X, Y


def two_lines(name, title, sub, xmax, ymax, xt, yt, xlab, ylab, la, lb, cross, cards, note):
    f = Fig(name, W, 0, title, sub)
    X, Y = plot(f, 80, 110, 420, 200, xmax, ymax, xt, yt, xlab, ylab)
    for (fn, tone, lab, lx) in (la, lb):
        f.path(f"M{X(0):.1f},{Y(fn(0)):.1f} L{X(xmax):.1f},{Y(fn(xmax)):.1f}", color=T[tone][0], sw=2.5, arrow=False)
        f.label(X(lx), Y(fn(lx)) - 16, lab, 12, T[tone][0])
    if cross:
        cx, cy, s_ = cross
        line(f, X(cx), Y(cy), X(cx), Y(0), T["red"][0], 1.2, "5 4")
        circle(f, X(cx), Y(cy), 6, "red", solid=True)
        f.label(X(cx) + 52, Y(cy) + 18, s_, 12, T["red"][0])
    for i, (tone, head, ls) in enumerate(cards):
        f.card(560, 104 + i * 106, 210, 94, tone, ls, head=head, size=13)
    ask(f, 350, note, tag="看图")
    f.save()


two_lines("03-L4-例1", "健身房：办卡还是不办卡", "办卡 100 元，每次再付 10 元；不办卡每次 30 元",
          8, 250, [0, 2, 4, 5, 6, 8], [0, 50, 100, 150, 200, 250], "次数", "费用（元）",
          (lambda x: 100 + 10 * x, "blue", "办卡 100 + 10x", 1.3), (lambda x: 30 * x, "amber", "不办卡 30x", 7),
          (5, 150, "5 次：都是 150 元"),
          [("amber", "少于 5 次", ["不办卡的线更低", "选不办卡"]), ("blue", "多于 5 次", ["办卡的线更低", "选办卡"])],
          "100 + 10x = 30x，x = 5。交点左边橙线低，右边蓝线低。")

two_lines("03-L4-例2", "复印：普通价还是会员价", "普通每张 0.5 元；会员先交 10 元，每张 0.3 元",
          80, 40, [0, 20, 40, 50, 60, 80], [0, 10, 20, 25, 30, 40], "张数", "费用（元）",
          (lambda x: 0.5 * x, "amber", "普通 0.5x", 70), (lambda x: 10 + 0.3 * x, "blue", "会员 10 + 0.3x", 18),
          (50, 25, "50 张：都是 25 元"),
          [("amber", "少于 50 张", ["普通价更省"]), ("blue", "多于 50 张", ["会员价更省"])],
          "0.5x = 10 + 0.3x，x = 50。印得多，会员费才“赚得回来”。")

two_lines("03-L4-例3", "单价相同：两条线不相交", "A：20 + 3x；B：10 + 3x，每多用 1 次都多 3 元",
          10, 50, [0, 2, 4, 6, 8, 10], [0, 10, 20, 30, 40, 50], "次数", "费用（元）",
          (lambda x: 20 + 3 * x, "blue", "A：20 + 3x", 8), (lambda x: 10 + 3 * x, "green", "B：10 + 3x", 3),
          None,
          [("green", "B 一直更省", ["每个用量都", "比 A 少 10 元"]), ("slate", "列方程", ["20 + 3x = 10 + 3x", "化简得 20 = 10，无解"])],
          "20 + 3x = 10 + 3x 无解：没有临界点，不用分情况。")


# ---------------- L5 更多例子 ----------------
def shape(f, x0, y0, k, rects, tone, labels=None, dash=False):
    for i, (x, y, w, h) in enumerate(rects):
        box(f, x0 + x * k, y0 + y * k, w * k, h * k, tone if isinstance(tone, str) else tone[i], rx=0,
            dash="5 4" if dash else None)
        if labels and labels[i]:
            f.text(x0 + (x + w / 2) * k, y0 + (y + h / 2) * k + 5, labels[i], 13, INK, bold=True)


def two_ways(name, title, sub, k, whole, holes, pieces, plabs, size, left_note, right_note, result):
    f = Fig(name, W, 0, title, sub)
    W0, H0 = size
    xa, xb, y0 = 90, 470, 120
    f.pill(xa + W0 * k / 2, y0 - 22, "补成整体再减", "blue", 12, anchor="middle", solid=True)
    f.pill(xb + W0 * k / 2, y0 - 22, "分割再相加", "amber", 12, anchor="middle", solid=True)
    box(f, xa, y0, W0 * k, H0 * k, "blue", rx=0)
    f.text(xa + W0 * k / 2, y0 + H0 * k - 12, whole, 13, INK, bold=True)
    for (x, y, w, h) in holes:
        f.rect(xa + x * k, y0 + y * k, w * k, h * k, "red", rx=0, fill="#FFFFFF", dash="5 4")
    for (x, y, w, h), s_ in zip(holes, left_note):
        f.text(xa + (x + w / 2) * k, y0 + (y + h / 2) * k + 5, s_, 12, T["red"][0], bold=True)
    tones = ["amber", "green", "purple", "blue", "slate"]
    shape(f, xb, y0, k, pieces, [tones[i % 5] for i in range(len(pieces))], plabs)
    f.text(xa + W0 * k / 2, y0 + H0 * k + 22, f"宽 {W0}，高 {H0}", 12, MUTED)
    f.text(xb + W0 * k / 2, y0 + H0 * k + 22, right_note, 12, MUTED)
    ask(f, y0 + H0 * k + 44, result, tag="结果")
    f.save()


two_ways("03-L5-例1", "凹字形：两种算法", "9 × 6 的长方形，上边正中间挖去宽 3、深 4 的缺口", 24,
         "9×6 = 54", [(3, 0, 3, 4)], [(0, 4, 9, 2), (0, 0, 3, 4), (6, 0, 3, 4)], ["9×2 = 18", "12", "12"],
         (9, 6), ["缺 12"], "底下一块 + 两根柱子", "54 − 12 = 42；18 + 12 + 12 = 42：两种算法一样。")

two_ways("03-L5-例2", "十字形：两种算法", "6 × 6 的正方形，四个角各去掉 2 × 2", 24,
         "", [(0, 0, 2, 2), (4, 0, 2, 2), (0, 4, 2, 2), (4, 4, 2, 2)],
         [(2, 0, 2, 2), (0, 2, 2, 2), (2, 2, 2, 2), (4, 2, 2, 2), (2, 4, 2, 2)], ["4", "4", "4", "4", "4"],
         (6, 6), ["缺 4", "缺 4", "缺 4", "缺 4"], "5 个 2 × 2 的小正方形", "36 − 4 × 4 = 20；5 × 4 = 20：两种算法一样。")

two_ways("03-L5-例3", "T 形：两种算法", "上面一横 10 × 2，下面一竖宽 2、高 6，在正中间", 20,
         "", [(0, 2, 4, 6), (6, 2, 4, 6)], [(0, 0, 10, 2), (4, 2, 2, 6)], ["10×2 = 20", "12"],
         (10, 8), ["缺 24", "缺 24"], "一横 + 一竖", "10 × 8 − 24 × 2 = 32；20 + 12 = 32：两种算法一样。")


# ---------------- L6 更多例子 ----------------
f = Fig("03-L6-例1", W, 0, "温差问题：选数轴", "一天最低气温 −5°C，最高气温 4°C，相差多少度？")
y = 200
X = numline(f, y, -6, 6)
hcurve(f, X(-5), X(4), y - 10, 90, "green", "向右 9 格")
nl_dot(f, X(-5), y, "blue", "最低 −5")
nl_dot(f, X(4), y, "red", "最高 4")
ask(f, 272, "顺序和距离的问题选数轴：温差 4 − (−5) = 9°C。", tag="为什么")
f.save()

f = Fig("03-L6-例2", W, 0, "菜地面积：选面积图", "菜地长 23 米、宽 12 米，把两条边拆成整十和零头")
xe, ye = area_grid(f, 80, 124, 12, [(20, "20"), (3, "3")], [(10, "10"), (2, "2")],
                   [["200", "30"], ["40", "6"]], [["blue", "green"], ["amber", "purple"]])
f.card(420, 124, 320, 144, "green", ["200 + 30 + 40 + 6", "= 276 平方米"], head="乘积问题选面积图", size=15)
f.h = max(ye, 220) + 32
f.save()

f = Fig("03-L6-例3", W, 0, "画图会误导：纵轴从哪里开始", "两个班平均分 86 和 88，同样的数据画出两种印象")
for i, (lo, title, tone) in enumerate([(84, "纵轴从 84 开始", "red"), (0, "纵轴从 0 开始", "green")]):
    x0 = 90 + i * 360
    top, base = 120, 300
    k_ = (base - top) / (90 - lo)
    f.pill(x0 + 110, 100, title, tone, 12, anchor="middle", solid=True)
    line(f, x0, base, x0 + 240, base, MUTED)
    line(f, x0, top - 6, x0, base, MUTED)
    for v in ([84, 86, 88, 90] if lo else [0, 30, 60, 90]):
        f.text(x0 - 8, base - (v - lo) * k_ + 4, str(v), 11, MUTED, "end")
    for j, (v, lab) in enumerate([(86, "一班 86"), (88, "二班 88")]):
        hh = (v - lo) * k_
        box(f, x0 + 40 + j * 100, base - hh, 60, hh, "blue" if j == 0 else "amber", rx=2)
        f.text(x0 + 70 + j * 100, base + 18, lab, 12, INK)
ask(f, 336, "左图看起来二班“高了一倍”，其实只差 2 分。纵轴不从 0 开始时要注明。", tag="检查")
f.save()

print("done")
