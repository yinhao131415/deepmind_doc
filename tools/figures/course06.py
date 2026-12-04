"""精讲课 06 变化与函数：推导图、误区图和变式图（坐标图按真实比例绘制）。

在仓库根目录运行：python3 tools/figures/course06.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


class Plot:
    """坐标系：数据坐标 → 像素坐标。"""

    def __init__(self, f, x0, y0, w, h, xmax, ymax, xticks, yticks, xlab, ylab, xmin=0, ymin=0):
        self.f, self.x0, self.y0, self.w, self.h = f, x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        for v in xticks:
            px = self.X(v)
            line(f, px, y0, px, y0 + h, "#EEF0F3", 1)
            f.text(px, y0 + h + 18, f"{v:g}", 11, MUTED)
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


def table(f, x, y, rows, cw, rh=34, first=110, size=13, tone_fn=None):
    for r, row in enumerate(rows):
        for c, s in enumerate(row):
            xx = x + (0 if c == 0 else first + (c - 1) * cw)
            ww = first if c == 0 else cw
            tone = tone_fn(r, c) if tone_fn else ("blue" if r == 0 else "slate")
            if tone == "white":
                f.rect(xx, y + r * rh, ww, rh, "slate", rx=0, fill="#FFFFFF")
            else:
                f.rect(xx, y + r * rh, ww, rh, tone, rx=0)
            f.text(xx + ww / 2, y + r * rh + rh / 2 + size * 0.36, s, size, INK, bold=(c == 0))


# ---------------- L1 ----------------
# ---------------- L2 ----------------
f = Fig("06-L2-误区", W, 0, "7 公里的车费：先分段再计算", "每格代表 1 公里")
X0, k = 150, 70
box(f, X0, 110, 3 * k, 40, "amber", rx=0)
box(f, X0 + 3 * k, 110, 4 * k, 40, "blue", rx=0)
f.text(X0 + 1.5 * k, 135, "起步 3 公里：10 元", 13, T["amber"][0], bold=True)
f.text(X0 + 5 * k, 135, "4 公里 × 2 元 = 8 元", 13, T["blue"][0], bold=True)
for i in range(8):
    line(f, X0 + i * k, 150, X0 + i * k, 156, MUTED)
    f.text(X0 + i * k, 172, str(i), 11, MUTED)
f.text(X0 - 16, 135, "7 公里", 13, INK, "end", bold=True)
cw2 = (W - 64 - 16) / 2
f.card(32, 196, cw2, 66, "red", ["10 + 2 × 7 = 24 元"], head="错：前 3 公里又按里程算了一次", size=13)
f.card(48 + cw2, 196, cw2, 66, "green", ["10 + 2 × (7 − 3) = 18 元"], head="对：只有超出的 4 公里另计", size=13)
f.h = 262 + 24
f.save()

f = Fig("06-L2-两家", W, 0, "两家出租车：几公里时一样贵？", "A：起步 10 元含 3 公里，之后 2 元/公里；B：起步 8 元含 2 公里，之后 2.5 元/公里")
p = Plot(f, 80, 104, 460, 210, 8, 24, range(0, 9), range(0, 25, 4), "里程 x（公里）", "车费（元）")


def fa(x):
    return 10 if x <= 3 else 10 + 2 * (x - 3)


def fb(x):
    return 8 if x <= 2 else 8 + 2.5 * (x - 2)


p.poly([(0, 10), (3, 10), (8, fa(8))], "blue")
p.poly([(0, 8), (2, 8), (8, fb(8))], "amber")
p.dot(2.8, 10, "red", r=6)
line(f, p.X(2.8), p.Y(10), p.X(4.2), p.Y(5.2), T["red"][0], 1)
f.label(p.X(5.2), p.Y(5), "2.8 公里，都是 10 元", 12, T["red"][0])
f.text(p.X(8) + 6, p.Y(fa(8)) + 4, "A", 13, T["blue"][0], "start", bold=True)
f.text(p.X(8) + 6, p.Y(fb(8)) + 4, "B", 13, T["amber"][0], "start", bold=True)
f.card(580, 110, 188, 60, "amber", ["不到 2.8 公里", "B 便宜"], size=13)
f.card(580, 184, 188, 60, "blue", ["超过 2.8 公里", "A 便宜"], size=13)
f.h = 104 + 210 + 50
f.save()

# ---------------- L3 ----------------
f = Fig("06-L3-表格", W, 0, "列表比较：每一列找最低的费用", "A = 30 + 2x，B = 10 + 4x，C = 50 + x；绿色是该用量下最便宜的方案")
xs = [0, 5, 10, 15, 20, 25, 30]
A = [30 + 2 * x for x in xs]
B = [10 + 4 * x for x in xs]
C = [50 + x for x in xs]
rows = [["用量 x"] + [str(x) for x in xs], ["A"] + [str(v) for v in A], ["B"] + [str(v) for v in B], ["C"] + [str(v) for v in C]]
cols = list(zip(A, B, C))


def tone_fn(r, c):
    if r == 0:
        return "blue"
    if c == 0:
        return "slate"
    m = min(cols[c - 1])
    return "green" if cols[c - 1][r - 1] == m else "white"


table(f, 32, 96, rows, (W - 64 - 110) / 7, rh=38, tone_fn=tone_fn)
ask(f, 266, "x = 10 时 A、B 并列，x = 20 时 A、C 并列：切换点在 10 和 20。", tag="读表")
f.save()

f = Fig("06-L3-误区", W, 0, "三个交点，只有两个是切换点", "粗线是每个用量下的最低费用；B、C 的交点在 A 的上方")
p = Plot(f, 80, 100, 460, 230, 30, 130, range(0, 31, 5), range(0, 131, 20), "用量 x", "费用 y")
p.poly([(0, 30), (30, 90)], "blue", sw=1.8)
p.poly([(0, 10), (30, 130)], "amber", sw=1.8)
p.poly([(0, 50), (30, 80)], "green", sw=1.8)
p.poly([(0, 10), (10, 50), (20, 70), (30, 80)], "slate", sw=5)
for a, b in [(10, 50), (20, 70)]:
    p.dot(a, b, "green", r=6)
p.dot(40 / 3, 10 + 4 * 40 / 3, "red", r=6, solid=False)
p.dot(40 / 3, 30 + 2 * 40 / 3, "blue", r=4)
f.label(p.X(40 / 3) - 40, p.Y(63.3) - 16, "B=C≈63.3 ✗", 12, T["red"][0])
for nm, y_, tone in [("A", 90, "blue"), ("B", 130, "amber"), ("C", 80, "green")]:
    f.text(p.X(30) + 8, p.Y(y_) + 4, nm, 13, T[tone][0], "start", bold=True)
f.card(580, 110, 188, 54, "amber", ["x < 10：B 最便宜"], size=13)
f.card(580, 176, 188, 54, "blue", ["10 < x < 20：A"], size=13)
f.card(580, 242, 188, 54, "green", ["x > 20：C"], size=13)
f.h = 100 + 230 + 50
f.save()

# ---------------- L4 ----------------
f = Fig("06-L4-图像", W, 0, "路程—时间图：两条线的交点就是追上", "t 从甲出发时算起；甲 s = 80t，乙 s = 120(t − 5)")
p = Plot(f, 90, 100, 440, 220, 20, 1800, range(0, 21, 5), range(0, 1801, 600), "时间 t（分）", "离家距离 s（米）")
p.poly([(0, 0), (20, 1600)], "blue")
p.poly([(5, 0), (20, 1800)], "green")
p.dot(15, 1200, "red", r=6)
f.label(p.X(15) - 50, p.Y(1200) - 14, "t = 15，1200 米", 12, T["red"][0])
line(f, p.X(5), p.Y(0), p.X(5), p.Y(400), T["amber"][0], 1.5, "4 3")
f.label(p.X(5) + 40, p.Y(200), "相差 400 米", 11, T["amber"][0])
f.text(p.X(20) + 6, p.Y(1600) + 4, "甲", 13, T["blue"][0], "start", bold=True)
f.text(p.X(20) + 6, p.Y(1800) + 4, "乙", 13, T["green"][0], "start", bold=True)
f.card(570, 110, 198, 92, "slate", ["乙出发时差 400 米", "每分钟追近 40 米", "400 ÷ 40 = 10 分钟"], size=13, head="另一种算法")
f.h = 100 + 220 + 50
f.save()

f = Fig("06-L4-停顿", W, 0, "乙中途停 2 分钟：何时追上？", "乙从 t = 11 到 t = 13 停下（720 米处），之后继续以 120 米/分前进")
p = Plot(f, 90, 100, 460, 230, 24, 2000, range(0, 25, 3), range(0, 2001, 500), "时间 t（分）", "离家距离 s（米）")
p.poly([(0, 0), (24, 1920)], "blue")
p.poly([(5, 0), (11, 720), (13, 720), (22.5, 1860)], "green")
p.dot(21, 1680, "red", r=6)
f.label(p.X(21) - 56, p.Y(1680) - 14, "t = 21，1680 米", 12, T["red"][0])
p.dot(15, 1200, "slate", r=4, solid=False)
f.label(p.X(19.5), p.Y(650), "空心点：不停时在 t=15 追上", 11, MUTED)
f.label(p.X(12), p.Y(720) + 18, "停 2 分钟", 11, T["green"][0])
f.card(580, 110, 188, 100, "slate", ["80t = 720 + 120(t−13)", "t = 21"], head="列式", size=12)
f.h = 100 + 230 + 50
f.save()

# ---------------- L5 ----------------
f = Fig("06-L5-差分", W, 0, "面积每次增加的量在变小", "周长 24：一边为 x，面积 x(12 − x)；第三行是 x 每增加 1 时面积的变化")
xs = list(range(1, 12))
areas = [x * (12 - x) for x in xs]
diffs = [""] + [f"{areas[i] - areas[i - 1]:+d}" for i in range(1, 11)]
rows = [["x"] + [str(x) for x in xs], ["面积"] + [str(a) for a in areas], ["变化"] + diffs]


def tone_fn5(r, c):
    if r == 0:
        return "blue"
    if c == 0:
        return "slate"
    if r == 1 and c == 6:
        return "green"
    if r == 2 and c > 1:
        return "amber" if c <= 6 else "red"
    return "white"


table(f, 32, 96, rows, (W - 64 - 80) / 11, rh=38, first=80, tone_fn=tone_fn5)
cw2 = (W - 64 - 16) / 2
f.card(32, 226, cw2, 66, "red", ["从 x=1 到 2 增加 9，就以为每次都加 9", "推出 x=6 时面积是 56"], head="错：当成匀速变化", size=12)
f.card(48 + cw2, 226, cw2, 66, "green", ["增加量 9、7、5、3、1 逐渐变小，", "x=6 之后变成减少，最大是 36"], head="对：先看变化量", size=12)
f.h = 226 + 66 + 24
f.save()

f = Fig("06-L5-曲线", W, 0, "面积至少 32 平方米时，x 的范围", "面积 = x(12 − x)，图中阴影是面积 ≥ 32 的部分")
p = Plot(f, 90, 100, 460, 210, 12, 40, range(0, 13, 2), range(0, 41, 8), "一边长 x（米）", "面积（平方米）")
f.add(f'<rect x="{p.X(4):.1f}" y="{p.Y(40):.1f}" width="{p.X(8) - p.X(4):.1f}" height="{p.Y(0) - p.Y(40):.1f}" fill="{T["green"][1]}"/>')
line(f, p.X(0), p.Y(32), p.X(12), p.Y(32), T["red"][0], 1.5, "6 4")
f.text(p.X(12) + 6, p.Y(32) + 4, "32", 12, T["red"][0], "start")
pts = [(i / 10, i / 10 * (12 - i / 10)) for i in range(0, 121)]
p.poly(pts, "blue")
for a in (4, 8):
    p.dot(a, 32, "red", r=5)
p.dot(6, 36, "green", r=6)
f.label(p.X(6), p.Y(36) - 16, "x = 6，最大 36", 12, T["green"][0])
f.label(p.X(6), p.Y(20), "4 ≤ x ≤ 8", 13, T["green"][0])
f.card(580, 110, 188, 120, "slate", ["列表：x=4、8 时面积 32", "x 在 4 和 8 之间更大", "选学：", "36 − (x−6)² ≥ 32"], size=12, head="依据")
f.h = 100 + 210 + 50
f.save()

# ---------------- L6 ----------------
f = Fig("06-L6-误差", W, 0, "两种预测规则的误差记录", "假设数据（°C）：周一到周日 12、14、13、15、17、16、18，下周一实际 17；误差 = 预测 − 实际")
days = ["周四", "周五", "周六", "周日", "下周一"]
actual = [15, 17, 16, 18, 17]
pa = [13, 15, 17, 16, 18]
pb = [13, 14, 15, 16, 17]
rows = [["", *days, "平均绝对误差"],
        ["实际", *map(str, actual), ""],
        ["最近一天", *map(str, pa), ""],
        ["  误差", *[f"{a - b:+d}" for a, b in zip(pa, actual)], "1.6"],
        ["三天均值", *map(str, pb), ""],
        ["  误差", *[(f"{a - b:+d}" if a != b else "0") for a, b in zip(pb, actual)], "1.6"]]


def tone_fn6(r, c):
    if r == 0:
        return "blue"
    if c == 0:
        return "slate"
    if r in (3, 5):
        return "amber"
    return "white"


table(f, 32, 96, rows, (W - 64 - 110) / 6, rh=34, tone_fn=tone_fn6)
ask(f, 318, "两种规则这周的平均误差一样：5 天数据太少，还不能说哪种更好。", tag="结论")
f.save()

# ================= L1 例子图 =================
f = Fig("06-L1-例2", W, 0, "汽车行驶的路程：s = 60t", "速度 60 千米/时不变；时间 t 可以取小数，所以画成一条连续的线")
rows = [["时间 t（时）", "0", "0.5", "1", "1.5", "2"], ["路程 s（千米）", "0", "30", "60", "90", "120"]]
table(f, 32, 100, rows, 52, rh=34, first=128, tone_fn=lambda r, c: "blue" if r == 0 else ("amber" if c == 4 else "white"))
P = Plot(f, 470, 96, 280, 180, 2, 120, [0, 0.5, 1, 1.5, 2], [0, 30, 60, 90, 120], "时间 t（时）", "路程 s（千米）")
P.poly([(0, 0), (2, 120)], "blue")
for t in (0, 0.5, 1, 2):
    P.dot(t, 60 * t, "blue", r=4)
P.dot(1.5, 90, "amber", r=6)
f.label(P.X(1.5) - 66, P.Y(90) - 20, "1.5 时：90 千米", 12, T["amber"][0])
f.card(32, 190, 380, 60, "slate", ["常量：速度 60", "变量：时间 t、路程 s"], size=13)
f.h = 96 + 180 + 64
f.save()

f = Fig("06-L1-例3", W, 0, "正方形的周长：C = 4a", "边长 a 在变，周长 C 跟着变；“4 条边”这个 4 不变")
u = 48
xs = [70, 200, 390]
for x, a in zip(xs, (1, 2, 3)):
    yb = 300
    box(f, x, yb - a * u, a * u, a * u, "blue", rx=0)
    f.text(x + a * u / 2, yb + 22, f"a = {a}", 14, INK, bold=True)
    f.text(x + a * u / 2, yb + 44, f"C = 4 × {a} = {4 * a}", 14, T["blue"][0], bold=True)
f.card(600, 170, 170, 110, "slate", ["常量：4", "变量：a、C", "a 必须大于 0"], size=14)
f.h = 300 + 68
f.save()

f = Fig("06-L1-例4", W, 0, "存钱罐：y = 20 + 5n", "灰色是原有的 20 元（常量），每周多一块 5 元（橙色）")
base, k, bw, gap, x0 = 330, 5, 64, 44, 70
line(f, x0 - 20, base, x0 + 5 * (bw + gap), base, MUTED)
for n in range(5):
    x = x0 + n * (bw + gap)
    box(f, x, base - 20 * k, bw, 20 * k, "slate", rx=0)
    for j in range(n):
        box(f, x, base - (20 + 5 * (j + 1)) * k, bw, 5 * k, "amber", rx=0)
    y = 20 + 5 * n
    f.text(x + bw / 2, base - y * k - 8, f"{y} 元", 13, INK, bold=True)
    f.text(x + bw / 2, base + 20, f"第 {n} 周", 12, MUTED)
f.card(600, 170, 170, 84, "slate", ["常量：20、5", "变量：n、y"], size=14)
f.h = base + 40
f.save()

# ================= L2 更多例子图 =================
def piece_fig(name, title, sub, xmax, ymax, xt, yt, xlab, ylab, pts, brk, marks, notes, open0=False):
    f = Fig(name, W, 0, title, sub)
    P = Plot(f, 80, 100, 430, 210, xmax, ymax, xt, yt, xlab, ylab)
    bx, by = brk
    line(f, P.X(bx), P.Y(0), P.X(bx), P.Y(by), T["red"][0], 1.2, "5 4")
    f.text(P.X(bx), P.Y(0) + 34, f"分界点 {bx:g}", 12, T["red"][0], bold=True)
    P.poly(pts[:2], "blue")
    P.poly(pts[1:], "amber")
    if open0:
        P.dot(*pts[0], "blue", r=5, solid=False)
    for (a, b, s_) in marks:
        P.dot(a, b, "green", r=6)
        f.label(P.X(a) - 6, P.Y(b) - 16, s_, 12, T["green"][0])
    for i, (tone, head, ls) in enumerate(notes):
        f.card(570, 104 + i * 104, 200, 92, tone, ls, head=head, size=13)
    f.h = 100 + 210 + 60
    f.save()


piece_fig("06-L2-例1", "快递费：分界点是 1 千克", "1 千克以内 12 元，超过 1 千克的部分每千克 2 元", 6, 25, [0, 1, 2, 3, 4, 5, 6], [0, 5, 10, 15, 20, 25],
          "重量（千克）", "费用（元）", [(0, 12), (1, 12), (6, 22)], (1, 12), [(5, 20, "5 千克：20 元")],
          [("blue", "第一段（不超过 1 千克）", ["都是 12 元", "变化率 0"]), ("amber", "第二段（超过 1 千克）", ["12 + 2 ×（重量 − 1）", "每多 1 千克多 2 元"])], open0=True)
piece_fig("06-L2-例2", "电费：分界点是 200 度", "200 度以内每度 0.5 元，超过的部分每度 0.8 元", 300, 200, [0, 50, 100, 150, 200, 250, 300], [0, 50, 100, 150, 200],
          "用电量（度）", "电费（元）", [(0, 0), (200, 100), (300, 180)], (200, 100), [(250, 140, "250 度：140 元")],
          [("blue", "第一段（不超过 200 度）", ["0.5 × 度数", "每多 1 度多 0.5 元"]), ("amber", "第二段（超过 200 度）", ["100+0.8×（度数−200）", "每多 1 度多 0.8 元"])])
piece_fig("06-L2-例3", "流量套餐：分界点是 20G", "月费 30 元含 20G，超出的部分每 G 3 元", 30, 60, [0, 5, 10, 15, 20, 25, 30], [0, 15, 30, 45, 60],
          "流量（G）", "费用（元）", [(0, 30), (20, 30), (30, 60)], (20, 30), [(15, 30, "15G：30 元"), (25, 45, "25G：45 元")],
          [("blue", "第一段（不超过 20G）", ["都是 30 元", "变化率 0"]), ("amber", "第二段（超过 20G）", ["30 + 3 ×（流量 − 20）", "每多 1G 多 3 元"])])

# ================= L3–L6 例子图 =================
def side_cards(f, notes, y0=104, h=64, gap=12):
    for i, (tone, head, ls) in enumerate(notes):
        f.card(570, y0 + i * (h + gap), 200, h, tone, ls, head=head, size=13)


def vbars(f, x0, base, vals, labels, k, bw, gap, tones, vmin, size=12):
    for i, v in enumerate(vals):
        x = x0 + i * (bw + gap)
        h = (v - vmin) * k
        box(f, x, base - h, bw, h, tones[i], rx=3)
        f.text(x + bw / 2, base - h - 6, str(v), size, INK, bold=True)
        f.text(x + bw / 2, base + 18, labels[i], 11, MUTED)
    line(f, x0 - 12, base, x0 + len(vals) * (bw + gap) - gap + 12, base, MUTED)


# ---- L3 ----
f = Fig("06-L3-例1", W, 0, "两种游泳卡：6 次时一样贵", "甲：每次 15 元；乙：月卡 60 元，每次再交 5 元")
P = Plot(f, 80, 100, 430, 210, 10, 150, [0, 2, 4, 6, 8, 10], [0, 30, 60, 90, 120, 150], "每月次数", "费用（元）")
P.poly([(0, 0), (10, 150)], "blue")
P.poly([(0, 60), (10, 110)], "amber")
f.label(P.X(8) - 24, P.Y(120), "甲", 13, T["blue"][0])
f.label(P.X(9.4), P.Y(107) + 18, "乙", 13, T["amber"][0])
line(f, P.X(6), P.Y(0), P.X(6), P.Y(90), T["red"][0], 1.2, "5 4")
P.dot(6, 90, "green", r=6)
f.label(P.X(6) - 50, P.Y(90) - 10, "6 次：都是 90 元", 12, T["green"][0])
side_cards(f, [("blue", "不到 6 次", ["选甲"]), ("amber", "超过 6 次", ["选乙"]), ("green", "求交点", ["15x = 60 + 5x", "x = 6"])])
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L3-例2", W, 0, "三种通话套餐：100 分钟不是切换点", "甲 0.5x；乙 20 + 0.25x；丙包月 50 元（x 是通话分钟数）")
P = Plot(f, 80, 100, 430, 210, 160, 80, [0, 40, 80, 100, 120, 160], [0, 20, 40, 50, 60, 80], "通话时间（分）", "费用（元）")
P.poly([(0, 0), (160, 80)], "blue")
P.poly([(0, 20), (160, 60)], "amber")
P.poly([(0, 50), (160, 50)], "purple")
f.label(P.X(140) - 24, P.Y(70), "甲", 13, T["blue"][0])
f.label(P.X(148), P.Y(57) - 12, "乙", 13, T["amber"][0])
f.label(P.X(20), P.Y(50) - 10, "丙", 13, T["purple"][0])
for a, b in [(80, 40), (120, 50)]:
    P.dot(a, b, "green", r=6)
P.dot(100, 50, "slate", r=6, solid=False)
f.label(P.X(100) - 74, P.Y(50) - 14, "100 分：乙只要 45 元", 11, MUTED)
side_cards(f, [("blue", "80 分钟以内", ["选甲"]), ("amber", "80 到 120 分钟", ["选乙"]), ("purple", "超过 120 分钟", ["选丙"])])
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L3-例3", W, 0, "租自行车：4 小时时一样贵", "A：每小时 3 元；B：前 2 小时共 8 元，之后每小时 2 元")
P = Plot(f, 80, 100, 430, 210, 6, 20, [0, 1, 2, 3, 4, 5, 6], [0, 4, 8, 12, 16, 20], "租车时间（时）", "费用（元）")
P.poly([(0, 0), (6, 18)], "blue")
P.poly([(0, 8), (2, 8), (6, 16)], "amber")
P.dot(0, 8, "amber", r=5, solid=False)
f.label(P.X(5) - 18, P.Y(15), "A", 13, T["blue"][0])
f.label(P.X(5.7), P.Y(15.4) + 20, "B", 13, T["amber"][0])
line(f, P.X(4), P.Y(0), P.X(4), P.Y(12), T["red"][0], 1.2, "5 4")
P.dot(4, 12, "green", r=6)
f.label(P.X(4) - 40, P.Y(12) - 12, "4 时：都是 12 元", 12, T["green"][0])
side_cards(f, [("blue", "不到 4 小时", ["选 A"]), ("amber", "超过 4 小时", ["选 B"]), ("green", "超过 2 小时后", ["3x = 8 + 2(x − 2)", "x = 4"])])
f.h = 100 + 210 + 60
f.save()

# ---- L4 ----
f = Fig("06-L4-例1", W, 0, "爸爸骑车追小明", "t 从小明出发时算起：小明 50t，爸爸 200(t − 6)")
P = Plot(f, 80, 100, 430, 210, 10, 500, [0, 2, 4, 6, 8, 10], [0, 100, 200, 300, 400, 500], "t（分）", "离家（米）")
P.poly([(0, 0), (10, 500)], "blue")
P.poly([(6, 0), (8.5, 500)], "amber")
f.label(P.X(2.6), P.Y(130) - 8, "小明", 13, T["blue"][0])
f.label(P.X(7.6) + 22, P.Y(150), "爸爸", 13, T["amber"][0])
f.label(P.X(6), P.Y(0) - 14, "晚 6 分钟", 11, T["amber"][0])
line(f, P.X(8), P.Y(0), P.X(8), P.Y(400), T["red"][0], 1.2, "5 4")
P.dot(8, 400, "green", r=6)
f.label(P.X(8) - 64, P.Y(400) - 8, "t = 8：离家 400 米", 12, T["green"][0])
side_cards(f, [("green", "列方程", ["50t = 200(t − 6)", "t = 8"]), ("blue", "检验", ["小明：50 × 8 = 400", "爸爸：200 × 2 = 400"])], h=80)
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L4-例2", W, 0, "读路程—时间图：小红骑车去图书馆", "水平的一段表示停下；线越陡，骑得越快")
P = Plot(f, 80, 100, 430, 210, 25, 3000, [0, 5, 10, 15, 20, 25], [0, 1000, 1500, 2000, 3000], "时间（分）", "路程（米）")
P.poly([(0, 0), (10, 1500)], "blue")
P.poly([(10, 1500), (15, 1500)], "red")
P.poly([(15, 1500), (25, 3000)], "blue")
for a, b in [(10, 1500), (15, 1500), (25, 3000)]:
    P.dot(a, b, "blue", r=4)
f.label(P.X(12.5), P.Y(1500) - 12, "停 5 分钟", 12, T["red"][0])
f.label(P.X(5) + 44, P.Y(750) + 4, "150 米/分", 12, T["blue"][0])
f.label(P.X(20) + 44, P.Y(2250) + 4, "150 米/分", 12, T["blue"][0])
side_cards(f, [("blue", "骑行的两段", ["1500 ÷ 10 = 150", "米/分，一样快"]), ("red", "水平的一段", ["10 到 15 分钟", "路程不变：停下"])], h=80)
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L4-例3", W, 0, "环形跑道：多跑一圈就追上", "跑道一圈 400 米；甲每分钟比乙多跑 250 − 200 = 50 米")
P = Plot(f, 80, 100, 430, 210, 10, 500, [0, 2, 4, 6, 8, 10], [0, 100, 200, 300, 400, 500], "t（分）", "甲比乙多跑（米）")
line(f, P.X(0), P.Y(400), P.X(10), P.Y(400), T["red"][0], 1.5, "6 4")
f.label(P.X(2), P.Y(400) - 12, "一圈 400 米", 12, T["red"][0])
P.poly([(0, 0), (10, 500)], "blue")
line(f, P.X(8), P.Y(0), P.X(8), P.Y(400), T["red"][0], 1.2, "5 4")
P.dot(8, 400, "green", r=6)
f.label(P.X(8) + 52, P.Y(400) + 22, "t = 8：追上", 12, T["green"][0])
f.label(P.X(4) + 30, P.Y(200) + 8, "每分钟多 50 米", 12, T["blue"][0])
side_cards(f, [("green", "列方程", ["250t = 200t + 400", "t = 8"]), ("blue", "检验", ["甲 2000 米，乙 1600 米", "正好多 1 圈"])], h=80)
f.h = 100 + 210 + 60
f.save()

# ---- L5 ----
f = Fig("06-L5-例1", W, 0, "正方形的面积：每次增加得越来越多", "边长每加 1 厘米，面积增加 3、5、7、9、11")
rows = [["边长（厘米）", "1", "2", "3", "4", "5", "6"], ["面积", "1", "4", "9", "16", "25", "36"],
        ["比上一个多", "—", "+3", "+5", "+7", "+9", "+11"]]
table(f, 32, 96, rows, 100, first=136, tone_fn=lambda r, c: "blue" if r == 0 else ("amber" if r == 2 and c > 0 else "white"))
k = 15
base = 330
x = 60
for a in range(1, 7):
    box(f, x, base - a * k, a * k, a * k, "green", rx=0)
    f.text(x + a * k / 2, base + 18, f"{a}²", 12, MUTED)
    x += a * k + 40
f.text(600, 290, "不是匀速变化：", 13, INK, "start", bold=True)
f.text(600, 312, "增加量本身在变大", 13, INK, "start")
f.h = base + 40
f.save()

f = Fig("06-L5-例2", W, 0, "对折纸：越折厚得越快", "纸厚 0.1 毫米，每对折一次厚度变成 2 倍；对折 n 次厚 0.1 × 2ⁿ 毫米")
thick = [0.1 * 2 ** n for n in range(7)]
P = Plot(f, 80, 100, 430, 210, 6, 7, list(range(7)), [0, 1, 2, 3, 4, 5, 6, 7], "", "厚度（毫米）")
P.poly([(n, v) for n, v in enumerate(thick)], "blue")
for n, v in enumerate(thick):
    P.dot(n, v, "blue", r=5)
    if n >= 3:
        f.label(P.X(n) - 22, P.Y(v) - 4, f"{v:g}", 11, INK)
for n in range(6):
    xm = (P.X(n) + P.X(n + 1)) / 2
    f.text(xm, P.Y(0) + 40, f"+{thick[n + 1] - thick[n]:g}", 11, T["amber"][0])
f.text(P.X(0) - 10, P.Y(0) + 40, "每次增加", 11, T["amber"][0], "end")
f.text(P.X(6) + 14, P.Y(0) + 18, "对折次数 n", 12, MUTED, "start")
side_cards(f, [("blue", "表格", ["n：0、1、2、3、4、5、6", "0.1、0.2、0.4、0.8、", "1.6、3.2、6.4"]), ("amber", "每次增加", ["0.1、0.2、0.4、0.8……", "增加量也在翻倍"])], h=96)
f.h = 100 + 210 + 70
f.save()

f = Fig("06-L5-例3", W, 0, "涨价与收入：涨 5 元时收入最多", "原价 10 元卖 100 件，每涨 1 元少卖 5 件；收入 =（10+x）(100−5x)（纵轴从 900 开始）")
vals = [(10 + x) * (100 - 5 * x) for x in range(11)]
tones = ["green" if x == 5 else "slate" for x in range(11)]
vbars(f, 70, 330, vals, [f"{10 + x}元" for x in range(11)], 0.8, 50, 14, tones, 900, size=11)
f.text(W / 2, 370, "售价", 12, MUTED)
ask(f, 392, "售价 15 元、卖 75 件时收入最多，1125 元；涨得太多，卖得太少，收入反而下降。", tag="结论")
f.save()

# ---- L6 ----
f = Fig("06-L6-例1", W, 0, "按“每年长 6 厘米”预测身高", "先写预测，再看实际：误差 = 预测值 − 实际值")
P = Plot(f, 80, 100, 430, 210, 4.5, 160, [1, 2, 3, 4], [130, 140, 150, 160], "第几年", "身高（厘米）", xmin=0.5, ymin=130)
P.poly([(1, 140), (2, 146), (3, 152)], "blue")
P.poly([(3, 152), (4, 158)], "amber", dash="6 4")
for a, b in [(1, 140), (2, 146), (3, 152)]:
    P.dot(a, b, "blue", r=5)
P.dot(4, 158, "amber", r=6, solid=False)
P.dot(4, 157, "green", r=6)
f.label(P.X(4) - 44, P.Y(158) - 14, "预测 158", 12, T["amber"][0])
f.label(P.X(4), P.Y(157) + 26, "实际 157", 12, T["green"][0])
side_cards(f, [("blue", "规则", ["140、146、152", "每年长 6 厘米"]), ("amber", "误差", ["158 − 157 = +1", "预测偏高 1 厘米"])], h=80)
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L6-例2", W, 0, "规律不能一直往后推", "小树前 4 年每年长 50 厘米，之后越长越慢")
act = [(1, 50), (2, 100), (3, 150), (4, 200), (5, 240), (6, 270), (7, 290), (8, 300)]
P = Plot(f, 80, 100, 430, 210, 8, 400, [0, 1, 2, 3, 4, 5, 6, 7, 8], [0, 100, 200, 300, 400], "第几年", "高度（厘米）")
line(f, P.X(4), P.Y(0), P.X(4), P.Y(400), MUTED, 1, "4 4")
f.label(P.X(2), P.Y(390) + 6, "测过的范围", 11, MUTED)
P.poly([(4, 200), (8, 400)], "amber", dash="6 4")
P.poly(act, "blue")
for a, b in act:
    P.dot(a, b, "blue", r=4)
P.dot(8, 400, "amber", r=5, solid=False)
f.label(P.X(6.4), P.Y(372), "按规律：400", 12, T["amber"][0])
f.label(P.X(8) - 30, P.Y(300) + 20, "实际：300", 12, T["blue"][0])
side_cards(f, [("amber", "照规律推", ["第 8 年 400 厘米"]), ("blue", "实际测量", ["第 8 年 300 厘米"]), ("red", "误差", ["+100：越往后越大"])])
f.h = 100 + 210 + 60
f.save()

f = Fig("06-L6-例3", W, 0, "三天的天气预报：误差要看绝对值", "灰色是预报的最高气温，蓝色是实际（纵轴从 20°C 开始）")
base, k = 300, 22
days = [("第 1 天", 25, 24), ("第 2 天", 27, 28), ("第 3 天", 26, 26)]
for i, (d, pv, av) in enumerate(days):
    x0 = 90 + i * 160
    for j, (v, tone) in enumerate([(pv, "slate"), (av, "blue")]):
        h = (v - 20) * k
        box(f, x0 + j * 56, base - h, 50, h, tone, rx=3)
        f.text(x0 + j * 56 + 25, base - h - 6, f"{v}", 12, INK, bold=True)
    e = pv - av
    f.text(x0 + 53, base + 20, d, 12, MUTED)
    f.text(x0 + 53, base + 40, f"误差 {e:+d}" if e else "误差 0", 12, T["red"][0] if e else T["green"][0], bold=True)
line(f, 70, base, 560, base, MUTED)
side_cards(f, [("slate", "直接相加", ["+1 − 1 + 0 = 0", "看起来“没误差”"]), ("red", "看绝对值", ["(1 + 1 + 0) ÷ 3", "≈ 0.67°C"])], y0=110, h=80)
f.h = base + 60
f.save()

print("done")
