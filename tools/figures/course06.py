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


piece_fig("06-L2-例1", "停车费：分界点是 1 小时", "第 1 小时 5 元，之后每小时 3 元", 5, 20, [0, 1, 2, 3, 4, 5], [0, 5, 10, 15, 20],
          "停车时间（时）", "费用（元）", [(0, 5), (1, 5), (5, 17)], (1, 5), [(4, 14, "4 时：14 元")],
          [("blue", "第一段（不超过 1 时）", ["都是 5 元", "变化率 0"]), ("amber", "第二段（超过 1 时）", ["5 + 3 ×（时间 − 1）", "每多 1 时多 3 元"])], open0=True)
piece_fig("06-L2-例2", "水费：分界点是 10 吨", "10 吨以内每吨 3 元，超过 10 吨的部分每吨 5 元", 16, 60, [0, 4, 8, 10, 12, 16], [0, 10, 20, 30, 40, 50, 60],
          "用水量（吨）", "水费（元）", [(0, 0), (10, 30), (16, 60)], (10, 30), [(14, 50, "14 吨：50 元")],
          [("blue", "第一段（不超过 10 吨）", ["3 × 吨数", "每多 1 吨多 3 元"]), ("amber", "第二段（超过 10 吨）", ["30 + 5 ×（吨数 − 10）", "每多 1 吨多 5 元"])])
piece_fig("06-L2-例3", "流量套餐：分界点是 20G", "月费 30 元含 20G，超出的部分每 G 3 元", 30, 60, [0, 5, 10, 15, 20, 25, 30], [0, 15, 30, 45, 60],
          "流量（G）", "费用（元）", [(0, 30), (20, 30), (30, 60)], (20, 30), [(15, 30, "15G：30 元"), (25, 45, "25G：45 元")],
          [("blue", "第一段（不超过 20G）", ["都是 30 元", "变化率 0"]), ("amber", "第二段（超过 20G）", ["30 + 3 ×（流量 − 20）", "每多 1G 多 3 元"])])

print("done")
