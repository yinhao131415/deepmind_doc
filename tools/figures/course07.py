"""精讲课 07 数据与概率：例子图、推导图、误区图和解析图。

在仓库根目录运行：python3 tools/figures/course07.py
"""
import math
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, axis_x

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-学科思维/数学", "images"))


class Plot:
    """坐标系：数据坐标 → 像素坐标。"""

    def __init__(self, f, x0, y0, w, h, xmax, ymax, xticks, yticks, xlab, ylab, xmin=0, ymin=0, xfmt=None):
        self.f, self.x0, self.y0, self.w, self.h = f, x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        for v in xticks:
            px = self.X(v)
            line(f, px, y0, px, y0 + h, "#EEF0F3", 1)
            f.text(px, y0 + h + 18, xfmt(v) if xfmt else f"{v:g}", 11, MUTED)
        for v in yticks:
            py = self.Y(v)
            line(f, x0, py, x0 + w, py, "#EEF0F3", 1)
            f.text(x0 - 8, py + 4, f"{v:g}", 11, MUTED, "end")
        f.arrow(x0, y0 + h, x0 + w + 14, y0 + h, color=MUTED, sw=1.5)
        f.arrow(x0, y0 + h, x0, y0 - 14, color=MUTED, sw=1.5)
        f.text(x0 + w + 14, y0 + h + 36, xlab, 12, MUTED, "end")
        f.text(x0 + 8, y0 - 6, ylab, 12, MUTED, "start")

    def X(self, v):
        return self.x0 + (v - self.xmin) / (self.xmax - self.xmin) * self.w

    def Y(self, v):
        return self.y0 + self.h - (v - self.ymin) / (self.ymax - self.ymin) * self.h

    def poly(self, pts, tone, sw=2.5, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{self.X(a):.1f},{self.Y(b):.1f}" for a, b in pts)
        self.f.add(f'<polyline points="{p}" fill="none" stroke="{T[tone][0]}" stroke-width="{sw}"{d} stroke-linejoin="round"/>')

    def dot(self, a, b, tone, r=5, solid=True):
        circle(self.f, self.X(a), self.Y(b), r, tone, solid=solid, fill=None if solid else "#FFFFFF")


def dotrow(f, X, y, vals, tone, r=8, step=19):
    """在 y 这条线上方堆点：相同的值往上叠。"""
    seen = {}
    for v in vals:
        k = seen.get(v, 0)
        seen[v] = k + 1
        circle(f, X(v), y - r - 3 - k * step, r, tone, solid=True)


def dotspread(f, X, y, vals, tone, r=6):
    """按值放点；离得太近就往上叠一层，避免重叠。"""
    placed = []
    for v in sorted(vals):
        lvl = 0
        while any(l == lvl and abs(X(v) - px) < 2 * r + 2 for px, l in placed):
            lvl += 1
        placed.append((X(v), lvl))
        circle(f, X(v), y - r - 3 - lvl * (2 * r + 3), r, tone, solid=True)


def side_cards(f, notes, x=560, y0=100, w=208, h=70, gap=12, size=13):
    for i, (tone, head, ls) in enumerate(notes):
        f.card(x, y0 + i * (h + gap), w, h, tone, ls, head=head, size=size)


def sector(f, cx, cy, r, a0, a1, tone):
    """扇形，角度从正上方顺时针计（度）。"""
    def pt(a):
        rad = math.radians(a - 90)
        return cx + r * math.cos(rad), cy + r * math.sin(rad)
    x0, y0 = pt(a0)
    x1, y1 = pt(a1)
    large = 1 if a1 - a0 > 180 else 0
    fg, bg, bd = T[tone]
    f.add(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} Z" fill="{bg}" stroke="{fg}" stroke-width="1.5"/>')


def grid6(f, x0, y0, c, fn, title):
    """6×6 结果表：fn(i, j) -> (文字, tone 或 None)。"""
    f.text(x0 + 3 * c, y0 - 30, title, 13, INK, bold=True)
    for k in range(6):
        f.text(x0 + k * c + c / 2, y0 - 8, str(k + 1), 12, T["blue"][0], bold=True)
        f.text(x0 - 12, y0 + k * c + c / 2 + 4, str(k + 1), 12, T["blue"][0], "end", bold=True)
    for i in range(6):
        for j in range(6):
            s, tone = fn(i + 1, j + 1)
            if tone:
                f.rect(x0 + j * c, y0 + i * c, c - 3, c - 3, tone, rx=3, stroke=T[tone][0])
            else:
                f.rect(x0 + j * c, y0 + i * c, c - 3, c - 3, "slate", rx=3, fill="#FFFFFF")
            f.text(x0 + j * c + (c - 3) / 2, y0 + i * c + (c - 3) / 2 + 4, s, 12, INK)


# ================= L1 例子 =================
f = Fig("07-L1-例2", W, 0, "两座城市冬季一周的最低气温", "每个点是一天；两城平均都是 −1°C（虚线）")
X = lambda v: 110 + (v + 10) * 21
for yy, name, vals, tone in [(190, "甲城", [-3, -2, -1, -1, -1, 0, 1], "blue"),
                             (300, "乙城", [-9, -5, -1, -1, -1, 3, 7], "amber")]:
    axis_x(f, 100, 520, yy, [(X(v), str(v).replace("-", "−")) for v in range(-10, 9, 2)], 11)
    f.text(70, yy - 10, name, 14, T[tone][0], bold=True)
    dotrow(f, X, yy, vals, tone, r=7, step=17)
for a, b in [(92, 196), (220, 306), (330, 340)]:
    line(f, X(-1), a, X(-1), b, T["red"][0], 1.2, "5 4")
side_cards(f, [("blue", "甲城极差", ["1 − (−3) = 4°C", "每天差不多"]),
               ("amber", "乙城极差", ["7 − (−9) = 16°C", "冷热变化大"])], y0=110, h=84, gap=24)
f.h = 360
f.save()

f = Fig("07-L1-例3", W, 0, "两台机器装的米袋：比标准多了还是少了", "每袋标准 5 千克，多记作正、少记作负；柱子向上为正，向下为负（千克）")
base = 205
k = 140  # 每千克的像素
for gi, (name, devs, tone) in enumerate([("A 机器", [-0.1, 0, 0, 0, 0.1], "blue"),
                                         ("B 机器", [-0.4, -0.2, 0, 0.2, 0.4], "amber")]):
    x0 = 60 + gi * 250
    line(f, x0 - 10, base, x0 + 5 * 42 + 4, base, MUTED, 1.5)
    f.text(x0 + 105, 300, name, 14, T[tone][0], bold=True)
    for i, d in enumerate(devs):
        x = x0 + i * 42
        h = abs(d) * k
        if h > 0:
            box(f, x, base - h if d > 0 else base, 30, h, tone, rx=2)
        else:
            line(f, x, base, x + 30, base, T[tone][0], 3)
        lab = "0" if d == 0 else f"{d:+.1f}".replace("-", "−")
        f.text(x + 15, base - h - 8 if d >= 0 else base + h + 18, lab, 11, INK)
f.text(48, base + 4, "0", 11, MUTED, "end")
side_cards(f, [("blue", "A：极差 0.2 千克", ["0.1 − (−0.1) = 0.2", "更稳定"]),
               ("amber", "B：极差 0.8 千克", ["0.4 − (−0.4) = 0.8", "忽多忽少"])], y0=100, h=84, gap=24)
f.h = 330
f.save()

f = Fig("07-L1-例4", W, 0, "平均水深 1 米的河", "水面记作 0，向下为负；河底 6 个测量点的位置（米），按比例画")
top = 110
s = 80
xs = [80 + i * 76 for i in range(6)]
depths = [0.4, 0.8, 1.2, 2.0, 1.0, 0.6]
pts = [(40, top)] + [(x, top + d * s) for x, d in zip(xs, depths)] + [(520, top)]
f.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{T["blue"][1]}" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
line(f, 30, top, 530, top, T["blue"][0], 2)
f.text(530, top + 18, "水面 0", 12, T["blue"][0], "end", bold=True)
for x, d in zip(xs, depths):
    line(f, x, top, x, top + d * s, T["blue"][0], 1, "3 3")
    f.text(x, top - 8, f"−{d}", 12, T["red"][0] if d == 2.0 else INK, bold=d == 2.0)
line(f, 30, top + 1.0 * s, 530, top + 1.0 * s, T["green"][0], 1.5, "6 4")
f.label(110, top + 1.0 * s, "平均 −1.0 米", 12, T["green"][0])
line(f, 30, top + 1.6 * s, 530, top + 1.6 * s, T["amber"][0], 1.5, "6 4")
f.label(450, top + 1.6 * s, "−1.6 米（身高 1.6 米）", 12, T["amber"][0])
side_cards(f, [("green", "平均位置", ["(−6.0) ÷ 6 = −1.0 米", "平均水深 1.0 米"]),
               ("red", "最深处 −2.0 米", ["−1.6 − (−2.0) = 0.4", "比身高还深 0.4 米"])], y0=100, h=84, gap=24)
f.h = 330
f.save()

# ================= L2 例子 =================
f = Fig("07-L2-例1", W, 0, "网上投票：投票的是谁？", "游戏网站上的投票：你每天玩游戏超过 1 小时吗？")
circle(f, 230, 210, 120, "slate")
f.text(230, 115, "全体学生", 14, T["slate"][0], bold=True)
circle(f, 300, 250, 52, "amber")
f.text(300, 245, "常上游戏", 12, T["amber"][0], bold=True)
f.text(300, 262, "网站的人", 12, T["amber"][0], bold=True)
f.arrow(354, 250, 440, 250, color=T["amber"][0])
f.label(398, 232, "来投票", 12, T["amber"][0])
f.card(450, 118, 318, 80, "amber", ["80% 选“是”"], head="投票结果", size=14)
f.card(450, 214, 318, 92, "red", ["投票的人本来就爱玩游戏", "不能代表全体学生：结论偏高"], head="问题", size=13)
f.h = 350
f.save()

f = Fig("07-L2-例2", W, 0, "尝汤：先搅匀再尝", "颜色越深表示越咸；随机抽样就像把汤搅匀")
for pi, (name, layers, note, tone) in enumerate([
        ("没搅匀", ["#FFF8EC", "#F6E2BC", "#EBC587", "#D9A24F"], "只尝最上面：偏淡", "red"),
        ("搅匀了", ["#F1D29E"] * 4, "每一勺都像整锅", "green")]):
    x0 = 70 + pi * 260
    for i, col in enumerate(layers):
        f.add(f'<rect x="{x0}" y="{120 + i * 36}" width="180" height="36" fill="{col}"/>')
    f.add(f'<path d="M{x0},{110} V{264} Q{x0},{276} {x0 + 12},{276} H{x0 + 168} Q{x0 + 180},{276} {x0 + 180},{264} V{110}" fill="none" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<ellipse cx="{x0 + 150}" cy="{128}" rx="18" ry="8" fill="#FFFFFF" stroke="{T[tone][0]}" stroke-width="2"/>')
    line(f, x0 + 165, 124, x0 + 205, 96, T[tone][0], 2.5)
    f.text(x0 + 90, 300, name, 14, INK, bold=True)
    f.text(x0 + 90, 322, note, 13, T[tone][0], bold=True)
f.card(580, 140, 188, 110, "blue", ["随机抽样 = 搅匀", "每个人被选中的", "机会差不多"], head="对应", size=13)
f.h = 350
f.save()

f = Fig("07-L2-例3", W, 0, "全校 24 个班，每班抽签选 2 人", "每个方框是一个班，橙点是抽中的同学")
for gi, g in enumerate(["七年级", "八年级", "九年级"]):
    y = 100 + gi * 66
    f.text(78, y + 34, g, 13, INK, "end", bold=True)
    for c in range(8):
        x = 92 + c * 56
        f.rect(x, y, 48, 52, "slate", rx=6, fill="#FFFFFF")
        f.text(x + 24, y + 18, f"{c + 1} 班", 10, MUTED)
        for d in range(2):
            circle(f, x + 15 + d * 18, y + 36, 6, "amber", solid=True)
f.card(560, 112, 208, 150, "green", ["24 × 2 = 48 人", "每个年级、每个班", "都有人被选到"], head="样本", size=13)
f.h = 320
f.save()

f = Fig("07-L2-抽样", W, 0, "两种抽样方法对比", "橙点：喜欢篮球；灰点：不喜欢；方框圈出的是样本")
# 左：只问篮球社
f.pill(40, 100, "只问篮球社", "red", 12, solid=True)
import random
rnd = random.Random(7)
cells = [(60 + c * 26, 130 + r * 26) for r in range(6) for c in range(12)]
like = set(rnd.sample(range(len(cells)), 25))
club = [i for i in range(len(cells)) if cells[i][0] >= 60 + 9 * 26 and cells[i][1] >= 130 + 3 * 26]
for i, (x, y) in enumerate(cells):
    tone = "amber" if (i in like or i in club) else "slate"
    circle(f, x, y, 7, tone, solid=tone == "amber")
cx0 = 60 + 9 * 26 - 14
f.add(f'<rect x="{cx0}" y="{130 + 3 * 26 - 14}" width="{3 * 26 + 2}" height="{3 * 26 + 2}" rx="6" fill="none" stroke="{T["red"][0]}" stroke-width="2"/>')
f.text(cx0 + 40, 300, "篮球社：几乎都喜欢", 12, T["red"][0], bold=True)
f.text(220, 324, "比例明显偏高", 13, T["red"][0], bold=True)
# 右：按年级比例
f.pill(440, 100, "按年级人数比例抽", "green", 12, solid=True)
f.rect(440, 120, 80, 160, "blue", rx=6)
f.text(480, 142, "七年级", 12, T["blue"][0], bold=True)
f.text(480, 160, "100 人", 11, MUTED)
f.rect(530, 120, 240, 160, "purple", rx=6)
f.text(650, 142, "八年级", 12, T["purple"][0], bold=True)
f.text(650, 160, "300 人", 11, MUTED)
for i in range(10):
    circle(f, 456 + (i % 3) * 22, 186 + (i // 3) * 20, 6, "blue", solid=True)
for i in range(30):
    circle(f, 548 + (i % 10) * 22, 186 + (i // 10) * 26, 6, "purple", solid=True)
f.text(480, 300, "抽 10 人", 12, T["blue"][0], bold=True)
f.text(650, 300, "抽 30 人", 12, T["purple"][0], bold=True)
f.text(605, 324, "10 ∶ 30 = 100 ∶ 300", 13, T["green"][0], bold=True)
f.h = 350
f.save()

f = Fig("07-L2-误区", W, 0, "人多也救不了选错的人", "三次调查得到的“喜欢篮球”的比例（示意数据，纵轴从 0 开始）")
P = Plot(f, 90, 100, 420, 200, 3, 100, [], [0, 20, 40, 60, 80, 100], "", "比例（%）")
bars = [("篮球场边 50 人", 80, "red"), ("篮球场边 500 人", 78, "red"), ("各班抽签 60 人", 38, "green")]
for i, (lab, v, tone) in enumerate(bars):
    x = P.X(i + 0.5) - 40
    box(f, x, P.Y(v), 80, P.Y(0) - P.Y(v), tone, rx=3)
    f.text(x + 40, P.Y(v) - 8, f"{v}%", 13, INK, bold=True)
    f.text(x + 40, P.Y(0) + 20, lab, 12, MUTED)
side_cards(f, [("red", "只加人数", ["选错了人，问 500 人", "仍然偏高"]),
               ("green", "先选对人", ["各班都有人", "再考虑问多少人"])], y0=110, h=84, gap=24)
f.h = 350
f.save()

# ================= L3 =================
f = Fig("07-L3-例1", W, 0, "5 名同学每周的零花钱", "单位：元；▲ 标出平均数和中位数的位置")
X = lambda v: 70 + v * 2.3
axis_x(f, 60, 540, 200, [(X(v), str(v)) for v in range(0, 201, 25)], 11)
dotspread(f, X, 200, [10, 12, 15, 15, 200], "blue")
f.text(X(12), 132, "10、12、15、15", 11, INK)
f.text(X(200), 178, "200", 11, INK)
for v, lab, tone, dy in [(50.4, "平均数 50.4", "red", 0), (15, "中位数 15", "green", 30)]:
    x = X(v)
    f.add(f'<polygon points="{x},{226 + dy} {x - 7},{240 + dy} {x + 7},{240 + dy}" fill="{T[tone][0]}"/>')
    f.text(x + 12, 238 + dy, lab, 12, T[tone][0], "start", bold=True)
side_cards(f, [("red", "平均数 50.4 元", ["被 200 拉高了", "4 个人都不到它"]),
               ("green", "中位数 15 元", ["更像大多数人"])], y0=100, h=84, gap=24)
f.h = 310
f.save()

f = Fig("07-L3-例2", W, 0, "7 位评委打分：去掉一个最高分和一个最低分", "一位评委打了 6.0 分，和其他人差得很远；以 9.4 分为基准记录每个分数")
scores = [9.3, 9.5, 9.4, 6.0, 9.4, 9.6, 9.2]
f.text(40, 112, "分数", 12, MUTED, "start")
f.text(40, 172, "与 9.4 比", 12, MUTED, "start")
for i, v in enumerate(scores):
    x = 120 + i * 92
    cut = v in (6.0, 9.6)
    tone = "red" if v == 6.0 else ("amber" if v == 9.6 else "blue")
    f.rect(x, 92, 76, 34, tone, rx=6, fill="#FFFFFF" if cut else None)
    f.text(x + 38, 115, f"{v:.1f}", 15, INK, bold=True)
    if cut:
        line(f, x + 4, 122, x + 72, 96, T[tone][0], 2)
        f.text(x + 38, 172, "最低，去掉" if v == 6.0 else "最高，去掉", 12, T[tone][0], bold=True)
    else:
        d = round(v - 9.4, 1)
        f.text(x + 38, 172, "0" if d == 0 else f"{d:+.1f}".replace("-", "−"), 14, INK, bold=True)
f.card(40, 206, 350, 84, "red", ["62.4 ÷ 7 ≈ 8.91", "被 6.0 拉低了"], head="7 个分数全算", size=13)
f.card(410, 206, 358, 84, "green", ["(−0.1) + 0.1 + 0 + 0 + (−0.2) = −0.2", "9.4 + (−0.2) ÷ 5 = 9.36"], head="去掉最高、最低后", size=13)
f.h = 316
f.save()

f = Fig("07-L3-误区", W, 0, "中位数要先排序", "同样五个数：按记录顺序取中间，和排好序再取中间")
for ri, (head, vals, mid, tone, note) in enumerate([
        ("错：按记录顺序", [25, 22, 90, 20, 23], 2, "red", "取到 90：不是中间大小的数"),
        ("对：从小到大排好", [20, 22, 23, 25, 90], 2, "green", "中位数 23")]):
    y = 110 + ri * 100
    f.text(40, y - 12, head, 13, T[tone][0], "start", bold=True)
    for i, v in enumerate(vals):
        x = 40 + i * 76
        f.rect(x, y, 64, 48, tone if i == mid else "slate", rx=6, fill=None if i == mid else "#FFFFFF")
        f.text(x + 32, y + 30, str(v), 16, INK, bold=i == mid)
    f.text(440, y + 30, note, 14, T[tone][0], "start", bold=True)
f.h = 300
f.save()

f = Fig("07-L3-练习", W, 0, "跳绳成绩：平均数被 30 拉低了", "7 名同学一分钟跳绳（次）；▲ 标出平均数和中位数")
X = lambda v: 70 + (v - 20) * 4.4
axis_x(f, 60, 540, 200, [(X(v), str(v)) for v in range(20, 121, 10)], 11)
dotspread(f, X, 200, [98, 102, 105, 110, 112, 115, 30], "blue")
for v, lab, tone, dy, anc in [(96, "平均数 96", "red", 0, "end"), (105, "中位数 105", "green", 30, "start")]:
    x = X(v)
    f.add(f'<polygon points="{x},{226 + dy} {x - 7},{240 + dy} {x + 7},{240 + dy}" fill="{T[tone][0]}"/>')
    f.text(x + (12 if anc == "start" else -12), 238 + dy, lab, 12, T[tone][0], anc, bold=True)
side_cards(f, [("blue", "7 个数", ["672 ÷ 7 = 96", "第 4 个：105"]),
               ("amber", "加入 108 后", ["780 ÷ 8 = 97.5", "(105 + 108) ÷ 2 = 106.5"])], y0=100, h=84, gap=24)
f.h = 310
f.save()

# ================= L4 =================
f = Fig("07-L4-例1", W, 0, "苹果和香蕉的平均价", "每块宽 1 千克，高度是每千克的价格；面积就是花的钱")
P = Plot(f, 90, 100, 360, 200, 4, 10, [0, 1, 2, 3, 4], [0, 2, 4, 6, 8, 10], "千克", "元/千克")
for i in range(4):
    v, tone = (8, "red") if i < 3 else (4, "amber")
    box(f, P.X(i), P.Y(v), P.X(i + 1) - P.X(i) - 2, P.Y(0) - P.Y(v), tone, rx=2)
    f.text((P.X(i) + P.X(i + 1)) / 2, P.Y(v) + (82 if v == 8 else 46), "苹果 8" if v == 8 else "香蕉 4", 12, INK)
line(f, P.X(0), P.Y(7), P.X(4) + 10, P.Y(7), T["green"][0], 2, "6 4")
f.text(P.X(4) + 14, P.Y(7) + 4, "7", 13, T["green"][0], "start", bold=True)
line(f, P.X(0), P.Y(6), P.X(4) + 10, P.Y(6), T["red"][0], 1.2, "3 4")
f.text(P.X(4) + 14, P.Y(6) + 4, "6 ✗", 12, T["red"][0], "start")
side_cards(f, [("green", "按总量算", ["(24 + 4) ÷ 4 = 7", "元/千克"]),
               ("red", "直接平均", ["(8 + 4) ÷ 2 = 6", "忽略了买多少"])], y0=100, h=84, gap=24)
f.h = 350
f.save()

f = Fig("07-L4-例2", W, 0, "两组合起来的达标率", "每格是 1 个人，绿色是达标的人")
rows = [("A 组", 10, 8), ("B 组", 40, 20), ("合起来", 50, 28)]
for ri, (name, n, ok) in enumerate(rows):
    y = 110 + ri * 62
    f.text(80, y + 20, name, 13, INK, "end", bold=True)
    for i in range(n):
        x = 92 + i * 8
        f.rect(x, y + 4 if ri < 2 else y, 6, 26, "green" if (i < ok) else "slate", rx=1,
               stroke=T["green"][0] if i < ok else None, sw=0.8)
    f.text(92 + n * 8 + 10, y + 22, f"{ok}/{n} = {round(ok * 100 / n)}%", 13, T["green"][0] if ri == 2 else INK, "start", bold=ri == 2)
f.text(92, 300, "合起来时，A 组 8 人和 B 组 20 人排在一起", 12, MUTED, "start")
f.card(624, 110, 144, 140, "red", ["(80% + 50%) ÷ 2", "= 65%", "B 组人多，", "不能直接平均"], head="直接平均 ✗", size=13)
f.h = 330
f.save()

f = Fig("07-L4-例3", W, 0, "往返的平均速度", "每格是 1 小时；去程、回程各 120 千米")
for i in range(5):
    tone = "blue" if i < 2 else "amber"
    x = 60 + i * 96
    f.rect(x, 120, 90, 60, tone, rx=6)
    f.text(x + 45, 146, f"第 {i + 1} 时", 12, INK)
    f.text(x + 45, 166, "60 千米" if i < 2 else "40 千米", 12, T[tone][0], bold=True)
f.add(f'<path d="M60,196 v8 H246 v-8" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
f.text(153, 224, "去程 2 时 × 60 = 120 千米", 12, T["blue"][0], bold=True)
f.add(f'<path d="M252,196 v8 H534 v-8" fill="none" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
f.text(393, 224, "回程 3 时 × 40 = 120 千米", 12, T["amber"][0], bold=True)
f.card(570, 104, 198, 130, "green", ["240 ÷ 5 = 48", "千米/时", "不是 (60 + 40) ÷ 2"], head="全程平均", size=13)
ask(f, 256, "回程慢，用的时间多，在 5 个小时里占了 3 个小时。", tag="为什么")
f.save()

f = Fig("07-L4-误区", W, 0, "跷跷板：平均分靠近人多的一边", "每块代表 10 个人；支点在 79 分时两边平衡")
X = lambda v: 80 + (v - 70) * 22
axis_x(f, 70, 530, 250, [(X(v), str(v)) for v in range(70, 91, 2)], 11)
line(f, X(72), 216, X(88), 216, INK, 3)
for v, n, tone, name in [(75, 3, "amber", "乙班 30 人"), (85, 2, "blue", "甲班 20 人")]:
    for k in range(n):
        box(f, X(v) - 18, 216 - (k + 1) * 30, 36, 28, tone, rx=3)
    f.text(X(v), 216 - n * 30 - 10, name, 12, T[tone][0], bold=True)
x79 = X(79)
f.add(f'<polygon points="{x79},{219} {x79 - 14},{246} {x79 + 14},{246}" fill="{T["green"][0]}"/>')
f.text(x79, 290, "79 ✓", 13, T["green"][0], bold=True)
line(f, X(80), 100, X(80), 246, T["red"][0], 1.2, "4 4")
f.text(X(80) + 6, 112, "80 ✗", 12, T["red"][0], "start")
side_cards(f, [("green", "总分 ÷ 总人数", ["1700 + 2250 = 3950", "3950 ÷ 50 = 79"]),
               ("red", "(85 + 75) ÷ 2 = 80", ["把两班当成", "一样多人"])], y0=100, h=84, gap=24)
f.h = 310
f.save()

f = Fig("07-L4-分赛季", W, 0, "分赛季看和合起来看", "每个赛季都是 A 准；合起来却是 B 准：两人在每个赛季投的次数差很多")
heads = ["", "难打的赛季", "好打的赛季", "合起来"]
rows = [("A", ["100 中 30：30%", "10 中 9：90%", "110 中 39：约 35%"]),
        ("B", ["10 中 2：20%", "100 中 80：80%", "110 中 82：约 75%"])]
cw, X0, Y0, rh = 200, 110, 100, 46
for c, h in enumerate(heads[1:]):
    f.rect(X0 + c * cw, Y0, cw - 4, 36, "blue", rx=4)
    f.text(X0 + c * cw + (cw - 4) / 2, Y0 + 24, h, 13, INK, bold=True)
for r, (who, cells) in enumerate(rows):
    y = Y0 + 44 + r * (rh + 8)
    f.text(X0 - 16, y + 28, who, 16, INK, "end", bold=True)
    for c, s in enumerate(cells):
        win = (c < 2 and who == "A") or (c == 2 and who == "B")
        tone = "green" if win else "slate"
        f.rect(X0 + c * cw, y, cw - 4, rh, tone, rx=4, fill=None if win else "#FFFFFF")
        f.text(X0 + c * cw + (cw - 4) / 2, y + 28, s, 13, INK, bold=win)
ask(f, 262, "A 的投篮大多在难打的赛季，B 的大多在好打的赛季：要分组比较。", tag="原因")
f.save()

# ================= L5 =================
f = Fig("07-L5-例1", W, 0, "抛两枚硬币：树状图", "先看第一枚，再看第二枚；末端的 4 种结果同样可能")
start = (70, 210)
f.text(70, 236, "开始", 12, MUTED)
circle(f, 70, 210, 6, "slate", solid=True)
outs = []
for i, a in enumerate(["正", "反"]):
    y1 = 150 + i * 120
    f.arrow(76, 210, 196, y1)
    circle(f, 214, y1, 18, "blue")
    f.text(214, y1 + 5, a, 14, T["blue"][0], bold=True)
    for j, b in enumerate(["正", "反"]):
        y2 = y1 - 30 + j * 60
        f.arrow(232, y1, 346, y2)
        circle(f, 364, y2, 18, "purple")
        f.text(364, y2 + 5, b, 14, T["purple"][0], bold=True)
        mixed = a != b
        f.rect(400, y2 - 18, 90, 36, "green" if mixed else "slate", rx=6)
        f.text(445, y2 + 5, a + b, 14, INK, bold=mixed)
f.text(214, 96, "第一枚", 12, MUTED)
f.text(364, 96, "第二枚", 12, MUTED)
f.card(530, 120, 238, 150, "green", ["正反、反正：2 种", "全部 4 种", "可能性 2/4 = 1/2"], head="一正一反", size=13)
f.h = 320
f.save()

f = Fig("07-L5-例2", W, 0, "石头剪刀布的 9 种结果", "行是甲出的，列是乙出的；每格同样可能")
opts = ["石头", "剪刀", "布"]
beats = {("石头", "剪刀"), ("剪刀", "布"), ("布", "石头")}
c = 80
x0, y0 = 170, 120
for k, o in enumerate(opts):
    f.text(x0 + k * c + c / 2, y0 - 12, "乙：" + o, 12, T["purple"][0], bold=True)
    f.text(x0 - 12, y0 + k * c + c / 2 + 4, "甲：" + o, 12, T["blue"][0], "end", bold=True)
for i, a in enumerate(opts):
    for j, b in enumerate(opts):
        if a == b:
            s, tone = "平", "slate"
        elif (a, b) in beats:
            s, tone = "甲赢", "blue"
        else:
            s, tone = "乙赢", "purple"
        f.rect(x0 + j * c, y0 + i * c, c - 4, c - 4, tone, rx=6)
        f.text(x0 + j * c + (c - 4) / 2, y0 + i * c + (c - 4) / 2 + 5, s, 14, INK, bold=tone != "slate")
f.card(470, 130, 298, 170, "green", ["甲赢 3 格、乙赢 3 格、平 3 格", "甲赢 3/9，乙赢 3/9", "游戏公平"], head="数一数", size=13)
f.h = 380
f.save()

f = Fig("07-L5-例3", W, 0, "转盘：红 3 份，蓝 5 份", "转盘平均分成 8 份，指针停在每一份的机会相同")
cx, cy, r = 200, 220, 110
for i in range(8):
    sector(f, cx, cy, r, i * 45 - 22.5, (i + 1) * 45 - 22.5, "red" if i < 3 else "blue")
f.add(f'<polygon points="{cx},{cy - r - 4} {cx - 9},{cy - r - 22} {cx + 9},{cy - r - 22}" fill="{INK}"/>')
circle(f, cx, cy, 5, "slate", solid=True)
f.card(380, 110, 388, 84, "red", ["3 份 ÷ 8 份 = 3/8"], head="转到红色", size=14)
f.card(380, 206, 388, 84, "blue", ["5 份 ÷ 8 份 = 5/8"], head="转到蓝色", size=14)
f.text(574, 316, "“红色甲赢，蓝色乙赢”不公平；红蓝各 4 份才公平", 13, INK)
f.h = 350
f.save()

f = Fig("07-L5-误区", W, 0, "(3,5) 和 (5,3) 是两种结果", "把两枚骰子涂成红、蓝两色，就能看出谁出了几")


def die_pair(f, x, y, a, b, hl=False):
    f.rect(x, y, 34, 34, "red", rx=6)
    f.text(x + 17, y + 23, str(a), 15, INK, bold=True)
    f.rect(x + 40, y, 34, 34, "blue", rx=6)
    f.text(x + 57, y + 23, str(b), 15, INK, bold=True)


f.pill(40, 104, "错：只数“哪两个数”", "red", 12, solid=True)
f.text(40, 140, "和为 7：1 和 6、2 和 5、3 和 4", 13, INK, "start")
f.text(40, 166, "和为 8：2 和 6、3 和 5、4 和 4", 13, INK, "start")
f.text(40, 196, "各 3 种，“一样容易” ✗", 13, T["red"][0], "start", bold=True)
f.pill(330, 104, "对：分清红骰和蓝骰", "green", 12, solid=True)
f.text(330, 142, "和为 7", 13, T["green"][0], "start", bold=True)
for i, (a, b) in enumerate([(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)]):
    die_pair(f, 400 + (i % 3) * 124, 120 + (i // 3) * 42, a, b)
f.text(330, 242, "和为 8", 13, T["green"][0], "start", bold=True)
for i, (a, b) in enumerate([(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)]):
    die_pair(f, 400 + (i % 3) * 124, 220 + (i // 3) * 42, a, b)
f.text(330, 330, "6 种对 5 种：(4,4) 只有一种", 13, T["green"][0], "start", bold=True)
f.h = 356
f.save()

f = Fig("07-L5-积奇偶", W, 0, "和的奇偶与积的奇偶", "行是第一枚骰子，列是第二枚；涂色的格子是“奇数”")
grid6(f, 70, 130, 34, lambda i, j: (str(i + j), "amber" if (i + j) % 2 else None), "点数和：奇数 18 格")
grid6(f, 380, 130, 34, lambda i, j: (str(i * j), "amber" if (i * j) % 2 else None), "点数积：奇数 9 格")
f.text(172, 362, "18 对 18：公平", 13, T["green"][0], bold=True)
f.text(482, 362, "9 对 27：不公平", 13, T["red"][0], bold=True)
f.card(620, 150, 150, 150, "amber", ["积是奇数：", "两个都要是", "奇数", "3 × 3 = 9"], head="为什么", size=13)
f.h = 390
f.save()

# ================= L6 =================
f = Fig("07-L6-例1", W, 0, "冰淇淋和电风扇：一起变多", "某商店每月销量（示意数据）；两条线一起升降")
ice = [2, 2, 4, 6, 10, 16, 20, 19, 12, 6, 3, 2]
fan = [1, 1, 2, 5, 9, 14, 18, 17, 10, 4, 1, 1]
P = Plot(f, 80, 100, 400, 190, 12, 20, range(1, 13), [0, 5, 10, 15, 20], "月份", "销量", xmin=0.5, xfmt=lambda v: f"{v:g}")
P.poly([(i + 1, v) for i, v in enumerate(ice)], "amber")
P.poly([(i + 1, v) for i, v in enumerate(fan)], "blue")
for i in range(12):
    P.dot(i + 1, ice[i], "amber", r=4)
    P.dot(i + 1, fan[i], "blue", r=4)
f.label(P.X(2.3), P.Y(8.5), "冰淇淋（百支）", 12, T["amber"][0])
f.label(P.X(10.6), P.Y(13), "电风扇（台）", 12, T["blue"][0])
f.card(540, 100, 228, 84, "red", ["吃冰淇淋让人买电风扇？✗"], head="错误的解释", size=13)
f.card(540, 196, 228, 84, "green", ["天气热，两样都好卖"], head="第三个原因：气温", size=13)
f.h = 350
f.save()

f = Fig("07-L6-例2", W, 0, "背单词：只差一个条件", "两组各 20 人，原来水平相近；一周后测同一张单词表")
heads = ["", "A 组", "B 组"]
rows = [("人数", "20 人", "20 人"), ("单词表", "同一张", "同一张"), ("测试", "同一份", "同一份"),
        ("每天复习 5 分钟", "复习", "不复习")]
for r, row in enumerate([heads] + rows):
    y = 100 + r * 38
    for c, s in enumerate(row):
        x = 40 if c == 0 else 190 + (c - 1) * 110
        w = 146 if c == 0 else 106
        if r == 0 and c == 0:
            continue
        diff = r == 4
        tone = "blue" if r == 0 else ("red" if diff and c else "slate")
        f.rect(x, y, w, 34, tone, rx=4, fill="#FFFFFF" if (tone == "slate" and c) else None)
        f.text(x + w / 2, y + 22, s, 13, INK, bold=(c == 0 or r == 0 or diff))
f.text(300, 312, "↑ 只有这一行不同", 12, T["red"][0], bold=True)
P = Plot(f, 500, 110, 200, 180, 2, 20, [], [0, 5, 10, 15, 20], "", "平均记住（个）")
for i, (lab, v, tone) in enumerate([("A 组", 18, "blue"), ("B 组", 12, "amber")]):
    x = P.X(i + 0.5) - 30
    box(f, x, P.Y(v), 60, P.Y(0) - P.Y(v), tone, rx=3)
    f.text(x + 30, P.Y(v) - 8, str(v), 13, INK, bold=True)
    f.text(x + 30, P.Y(0) + 20, lab, 12, MUTED)
f.h = 340
f.save()

f = Fig("07-L6-例3", W, 0, "抛 10 次，7 次正面", "次数少时，结果会有偶然的起伏")
seq = "正反正正反正正正反正"
for i, s in enumerate(seq):
    x = 60 + i * 50
    tone = "amber" if s == "正" else "slate"
    circle(f, x + 20, 140, 20, tone, solid=False)
    f.text(x + 20, 146, s, 15, T[tone][0], bold=True)
f.text(60, 196, "正面 7 次，反面 3 次", 14, INK, "start", bold=True)
f.card(60, 216, 330, 74, "amber", ["比 5 次多 2 次，很可能只是偶然"], head="只抛 10 次", size=13)
f.card(410, 216, 358, 74, "green", ["253 ÷ 500 = 0.506 ≈ 0.51，接近一半"], head="抛 500 次，正面 253 次", size=13)
f.h = 316
f.save()

f = Fig("07-L6-误区", W, 0, "自愿使用软件的同学，本来就更认真", "实心点：平时就很认真的同学；两组一开始就不一样")
for gi, (name, n, k, tone) in enumerate([("自愿用软件的 12 人", 12, 9, "blue"), ("没用软件的 28 人", 28, 9, "slate")]):
    x0 = 50 + gi * 250
    f.rect(x0, 100, 220 if gi == 0 else 230, 150, tone, rx=8)
    f.text(x0 + 110, 124, name, 13, T[tone][0], bold=True)
    cols = 4 if gi == 0 else 7
    for i in range(n):
        circle(f, x0 + 30 + (i % cols) * 30, 150 + (i // cols) * 24, 8, "green", solid=i < k)
    f.text(x0 + 110, 274, f"认真的 {k}/{n}", 13, INK, bold=True)
f.card(560, 100, 208, 150, "red", ["软件组成绩高", "可能是因为", "认真的人多", "先比原来的成绩"], head="提醒", size=13)
f.h = 300
f.save()

f = Fig("07-L6-设计", W, 0, "睡前看手机的对照比较方案", "两组只差一个条件；分组用抽签")
steps = [("blue", "1 自愿报名", ["抽签分两组", "人数相同"]),
         ("amber", "2 只改一个条件", ["A：睡前 30 分钟不看", "B：照常"]),
         ("purple", "3 记录一周", ["第一节课后", "自评困倦 1–5 分"]),
         ("green", "4 比较", ["两组的一周", "平均分"])]
bw = 170
for i, (tone, head, ls) in enumerate(steps):
    x = 32 + i * (bw + 22)
    f.card(x, 100, bw, 100, tone, ls, head=head, size=12)
    if i < 3:
        f.arrow(x + bw + 2, 150, x + bw + 20, 150)
ask(f, 224, "注意：自愿、匿名；人数少时差别可能是偶然；自评可能不准。", tag="局限")
f.save()

print("done")
