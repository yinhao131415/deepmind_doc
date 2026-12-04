"""样板课 04 整体与分解：精讲用的推导图、误区图和变式图。

在仓库根目录运行：python3 tools/figures/course04.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, axis_x

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


def seg(f, x0, k, a, b, y, h, tone, s=None, dash=None, fill=None):
    box(f, x0 + a * k, y, (b - a) * k, h, tone, rx=3, dash=dash, fill=fill)
    if s:
        f.text(x0 + (a + b) / 2 * k, y + h / 2 + 5, s, 13, INK, bold=True)


# ---------------- L1 ----------------
f = Fig("04-L1-误区", W, 0, "两种常见错解与正解对比", "每 1 格代表 1 人；红色虚线是全班 40 人")
X0, k = 150, 13
rows = [("全班", 104), ("直接相加", 156), ("按重叠摆放", 222)]
for nm, y in rows:
    f.text(X0 - 14, y + 19, nm, 14, INK, "end", bold=True)
seg(f, X0, k, 0, 40, 104, 28, "slate", "40")
seg(f, X0, k, 0, 23, 156, 28, "blue", "篮球 23")
seg(f, X0, k, 23, 42, 156, 28, "green", "足球 19")
f.text(X0 + 42 * k + 8, 175, "42 ✗", 14, T["red"][0], "start", bold=True)
seg(f, X0, k, 0, 23, 210, 24, "blue", "篮球 23")
seg(f, X0, k, 15, 34, 238, 24, "green", "足球 19")
box(f, X0 + 15 * k, 210, 8 * k, 52, "purple", rx=3, fill="none", dash="4 3", sw=2)
f.text(X0 + 19 * k, 280, "重叠 8", 13, T["purple"][0], bold=True)
seg(f, X0, k, 34, 40, 238, 24, "slate", "6", dash="4 3")
f.text(X0 + 37 * k, 280, "都不参加", 12, MUTED)
line(f, X0 + 40 * k, 94, X0 + 40 * k, 270, T["red"][0], 1.5, "6 4")
cw = (W - 64 - 32) / 3
for i, (hd, s, tone) in enumerate([("错解一", "至少一项 = 23 + 19 = 42", "red"), ("错解二", "都不参加 = 40 − 23 − 19 = −2", "red"),
                                    ("正解", "23 + 19 − 8 = 34，40 − 34 = 6", "green")]):
    f.card(32 + i * (cw + 16), 300, cw, 64, tone, [s], head=hd, size=13)
f.h = 300 + 64 + 24
f.save()

f = Fig("04-L1-范围", W, 0, "重叠人数的范围：2 ≤ x ≤ 19", "两项都参加的人数未知时，看两种极端摆放")
X0, k = 130, 12
f.text(32, 108, "重叠最少", 14, T["blue"][0], "start", bold=True)
seg(f, X0, k, 0, 23, 120, 26, "blue", "篮球 23")
seg(f, X0, k, 21, 40, 150, 26, "green", "足球 19")
box(f, X0 + 21 * k, 120, 2 * k, 56, "purple", rx=3, fill="none", dash="4 3", sw=2)
f.text(X0 + 40 * k + 10, 156, "重叠 2，都不参加 0", 13, INK, "start")
f.text(32, 214, "重叠最多", 14, T["green"][0], "start", bold=True)
seg(f, X0, k, 0, 23, 226, 26, "blue", "篮球 23")
seg(f, X0, k, 0, 19, 256, 26, "green", "足球 19")
box(f, X0, 226, 19 * k, 56, "purple", rx=3, fill="none", dash="4 3", sw=2)
seg(f, X0, k, 23, 40, 256, 26, "slate", "都不参加 17", dash="4 3")
f.text(X0 + 40 * k + 10, 262, "重叠 19", 13, INK, "start")
for y in (114, 220):
    line(f, X0 + 40 * k, y, X0 + 40 * k, y + 70, T["red"][0], 1.5, "6 4")
f.card(32, 304, W - 64, 48, "slate", ["至少一项 = 42 − x 不能超过 40，所以 x ≥ 2；重叠不能超过人数少的一组，所以 x ≤ 19"], size=13)
f.h = 304 + 48 + 24
f.save()

# ---------------- L2 ----------------
f = Fig("04-L2-割补", W, 0, "平行四边形割补成长方形", "沿高剪下左边的三角形，平移到右边")
s, X, Y = 22, 60, 120
b, h, o = 10 * s, 6 * s, 3 * s
P = [(X + o, Y), (X + o + b, Y), (X + b, Y + h), (X, Y + h)]
f.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (
    " ".join(f"{a},{c}" for a, c in P), T["blue"][1], T["blue"][0]))
f.add(f'<polygon points="{X + o},{Y} {X + o},{Y + h} {X},{Y + h}" fill="{T["amber"][2]}" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
line(f, X + o, Y, X + o, Y + h, T["red"][0], 1.5, "5 4")
f.text(X + b / 2, Y + h + 24, "底 10", 13, INK)
f.text(X + o + 8, Y + h / 2 + 5, "高 6", 13, T["red"][0], "start")
f.arrow(X + b + o + 16, Y + h / 2, X + b + o + 84, Y + h / 2)
f.label(X + b + o + 50, Y + h / 2 - 18, "平移", 12, INK)
X2 = X + b + o + 130
box(f, X2, Y, b, h, "blue", rx=0, fill=T["blue"][1])
f.add(f'<polygon points="{X2 + b},{Y} {X2 + b},{Y + h} {X2 + b - o},{Y + h}" fill="{T["amber"][2]}" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
f.text(X2 + b / 2, Y + h + 24, "长 10", 13, INK)
f.text(X2 + 10, Y + h / 2 + 5, "宽 6", 13, INK, "start")
ask(f, Y + h + 48, "两条斜边平行且相等，所以正好拼合：面积 = 10 × 6 = 60", tag="结论")
f.save()

f = Fig("04-L2-误区", W, 0, "拼接重叠时面积不再相加", "两块 6×8 的纸，重叠了 2 个单位宽")
s, X, Y = 18, 90, 100
box(f, X, Y, 6 * s, 8 * s, "blue", rx=0, fill=T["blue"][1])
box(f, X + 4 * s, Y, 6 * s, 8 * s, "green", rx=0, fill="#EAF6EFaa")
box(f, X + 4 * s, Y, 2 * s, 8 * s, "red", rx=0, fill=T["red"][2])
f.text(X + 5 * s, Y + 8 * s + 22, "重叠 2×8 = 16", 13, T["red"][0], bold=True)
f.text(X + 5 * s, Y - 10, "覆盖的总宽度 10", 12, MUTED)
f.card(360, 104, 408, 60, "red", ["48 + 48 = 96"], head="错误：直接相加", size=14)
f.card(360, 178, 408, 60, "green", ["48 + 48 − 16 = 80，也就是 10 × 8"], head="正确：减去被算两次的重叠", size=14)
f.h = 290
f.save()

# ---------------- L3 ----------------
f = Fig("04-L3-平移", W, 0, "平移小路后草地拼成长方形", "把横路移到最下面、竖路移到最右边，草地面积不变")
s = 10


def yard(f, X, Y, cross):
    box(f, X, Y, 20 * s, 15 * s, "green", rx=2)
    if cross:
        box(f, X, Y + 6.5 * s, 20 * s, 2 * s, "amber", rx=0)
        box(f, X + 9 * s, Y, 2 * s, 15 * s, "amber", rx=0)
    else:
        box(f, X, Y + 13 * s, 20 * s, 2 * s, "amber", rx=0)
        box(f, X + 18 * s, Y, 2 * s, 15 * s, "amber", rx=0)


yard(f, 80, 110, True)
f.text(180, 286, "原来：草地分成四块", 13, INK)
f.arrow(310, 185, 400, 185)
yard(f, 440, 110, False)
f.text(530, 185, "18 × 13", 18, T["green"][0], bold=True)
f.text(530, 286, "平移后：(20−2) × (15−2) = 234", 13, INK)
f.h = 316
f.save()

f = Fig("04-L3-斜路", W, 0, "斜路和直路的面积相同", "竖路改成斜的，水平方向的宽度仍是 2 米")
s = 10
for i, slant in enumerate([0, 6]):
    X, Y = 80 + i * 360, 110
    box(f, X, Y, 20 * s, 15 * s, "green", rx=2)
    box(f, X, Y + 6.5 * s, 20 * s, 2 * s, "amber", rx=0)
    x_top = X + (9 - slant / 2) * s
    x_bot = X + (9 + slant / 2) * s
    pts = f"{x_top},{Y} {x_top + 2 * s},{Y} {x_bot + 2 * s},{Y + 15 * s} {x_bot},{Y + 15 * s}"
    f.add(f'<polygon points="{pts}" fill="{T["amber"][1]}" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
    y1, y2 = Y + 6.5 * s, Y + 8.5 * s
    xa = x_top + (x_bot - x_top) * 6.5 / 15
    xb = x_top + (x_bot - x_top) * 8.5 / 15
    f.add(f'<polygon points="{xa},{y1} {xa + 2 * s},{y1} {xb + 2 * s},{y2} {xb},{y2}" fill="{T["red"][2]}" stroke="{T["red"][0]}" stroke-width="1.2"/>')
    cap = "竖路：15 × 2 = 30" if i == 0 else "斜路：底 2 × 高 15 = 30"
    f.text(X + 10 * s, Y + 15 * s + 24, cap, 13, INK, bold=True)
    f.text(X + 10 * s, Y + 15 * s + 46, "与横路重叠：2 × 2 = 4", 12, T["red"][0])
ask(f, 330, "两种情况草地都是 300 − (40 + 30 − 4) = 234 平方米", tag="结论")
f.save()

# ---------------- L4 ----------------
f = Fig("04-L4-误区", W, 0, "公倍数要找最小公倍数", "1–36 中：蓝点是 4 的倍数，绿点是 6 的倍数")
X0, k = 60, 19
axis_x(f, X0 - 10, X0 + 37 * k, 190, [(X0 + v * k, str(v)) for v in range(0, 37, 6)], size=11)
for v in range(4, 37, 4):
    circle(f, X0 + v * k, 160, 6, "blue", solid=True)
for v in range(6, 37, 6):
    circle(f, X0 + v * k, 140, 6, "green", solid=True)
for v in (12, 24, 36):
    box(f, X0 + v * k - 13, 126, 26, 48, "red", rx=8, fill="none", sw=2)
f.text(X0 - 16, 165, "4", 13, T["blue"][0], "end", bold=True)
f.text(X0 - 16, 145, "6", 13, T["green"][0], "end", bold=True)
cw2 = (W - 64 - 16) / 2
f.card(32, 230, cw2, 64, "red", ["“4 和 6 的公倍数是 24 的倍数”", "1–36 中只找到 24"], head="错误", size=13)
f.card(48 + cw2, 230, cw2, 64, "green", ["12、24、36：都是最小公倍数 12 的倍数"], head="正确", size=13)
f.h = 230 + 64 + 24
f.save()

f = Fig("04-L4-三集合", W, 0, "三个集合的重叠计数（1–100）", "圆里的数是各部分的个数；中间 30 的倍数先加 3 次、又减 3 次，要加回 1 次")
cx, cy, r = 250, 220, 92
C = {"2": (cx - 52, cy - 36, "blue"), "3": (cx + 52, cy - 36, "green"), "5": (cx, cy + 50, "amber")}
for nm, (x, y, tone) in C.items():
    circle(f, x, y, r, tone, fill=T[tone][1] + "99")
f.text(cx - 130, cy - 110, "2 的倍数 50", 13, T["blue"][0], "end", bold=True)
f.text(cx + 130, cy - 110, "3 的倍数 33", 13, T["green"][0], "start", bold=True)
f.text(cx + 100, cy + 136, "5 的倍数 20", 13, T["amber"][0], "start", bold=True)
nums = [(cx - 100, cy - 50, "27"), (cx + 100, cy - 50, "14"), (cx, cy + 108, "7"), (cx, cy - 80, "13"),
        (cx - 56, cy + 38, "7"), (cx + 56, cy + 38, "3"), (cx, cy + 4, "3")]
for x, y, s_ in nums:
    f.text(x, y, s_, 16, INK, bold=True)
x0 = 470
for i, s_ in enumerate(["单个相加：50 + 33 + 20 = 103", "减两两重叠：16 + 10 + 6 = 32", "加回三者共同：3",
                        "103 − 32 + 3 = 74", "都不能整除：100 − 74 = 26"]):
    tone = "green" if i == 3 else "slate"
    f.card(x0, 108 + i * 50, 298, 40, tone, [s_], size=13)
f.h = 108 + 5 * 50 + 24
f.save()

# ---------------- L5 ----------------
f = Fig("04-L5-奇数配对", W, 0, "项数为奇数时的配对", "1 + 2 + … + 9：配成 4 对，还剩中间一项")
X0, d = 120, 70
for i in range(1, 10):
    tone = "amber" if i == 5 else "blue"
    circle(f, X0 + (i - 1) * d, 200, 22, tone, solid=(i == 5))
    f.text(X0 + (i - 1) * d, 206, str(i), 16, "#FFFFFF" if i == 5 else INK, bold=True)
for j in range(4):
    a, b = X0 + j * d, X0 + (8 - j) * d
    top = 170 - 20 * (4 - j)
    f.add(f'<path d="M{a},176 C{a},{top} {b},{top} {b},176" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
    f.label((a + b) / 2, top + 15, "和 10", 11, T["blue"][0])
f.text(X0 + 4 * d, 250, "中间项 5 没有配对", 13, T["amber"][0], bold=True)
ask(f, 272, "4 × 10 + 5 = 45，与 9 × 10 ÷ 2 = 45 一致；只算 4 × 10 = 40 就错了", tag="检验")
f.save()

f = Fig("04-L5-奇数和", W, 0, "连续奇数之和是平方数", "5×5 方阵按 L 形一层层剥开：1、3、5、7、9")
tones = ["red", "amber", "green", "blue", "purple"]
c, X, Y = 36, 90, 100
for i in range(5):
    for j in range(5):
        layer = max(i, j)
        tone = tones[layer]
        circle(f, X + j * c + c / 2, Y + (4 - i) * c + c / 2, 13, tone, solid=True)
for n, tone in enumerate(tones):
    f.card(400, 100 + n * 38, 200, 30, tone, [f"第 {n + 1} 层：{2 * n + 1} 个"], size=13, pad=6)
f.card(400, 100 + 5 * 38 + 6, 368, 40, "slate", ["1 + 3 + 5 + 7 + 9 = 25 = 5²"], size=15)
f.h = 100 + 5 * 38 + 6 + 40 + 24
f.save()

# ---------------- L6 ----------------
f = Fig("04-L6-变式", W, 0, "预算超限时的四种调整方案", "45 人参加，上限 500 元；柱高为总费用（纵轴从 300 元开始）")
vals = [528, 498.3, 504, 492.8, 396]
labels = ["原方案", "材料 7.4 元/人", "备用金 5%", "限 41 人", "免费教室"]
tones = ["red", "green", "red", "green", "green"]
base, k = 300, 0.75
yb = base - (500 - 300) * k
line(f, 50, yb, 760, yb, T["red"][0], 1.5, "6 4")
f.text(760, yb - 6, "上限 500", 12, T["red"][0], "end")
for i, v in enumerate(vals):
    x = 80 + i * 136
    h = (v - 300) * k
    box(f, x, base - h, 90, h, tones[i], rx=3)
    f.text(x + 45, base - h - 8, f"{v:g}", 13, INK, bold=True)
    f.text(x + 45, base + 18, labels[i], 12, MUTED)
line(f, 60, base, 760, base, MUTED)
f.h = base + 44
f.save()

print("done")
