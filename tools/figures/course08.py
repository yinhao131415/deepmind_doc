"""精讲课 08 数学建模：例子图、推导图、误区图和解析图（坐标图按真实比例绘制）。

在仓库根目录运行：python3 tools/figures/course08.py
题图（08-L1-题 … 08-L6-题）在 problems.py 中，核心图 08-核心 在 advanced.py 中。
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, W
from figlib import ask, circle, box, line

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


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

    def hline(self, v, tone, text=None, anchor="end", dy=-6):
        line(self.f, self.x0, self.Y(v), self.x0 + self.w, self.Y(v), T[tone][0], 1.5, "6 4")
        if text:
            x = self.x0 + self.w if anchor == "end" else self.x0 + 6
            self.f.text(x, self.Y(v) + dy, text, 12, T[tone][0], anchor, bold=True)


def table(f, x, y, rows, widths, rh=34, size=13, tone_fn=None):
    """rows: 二维列表；widths: 每列宽度。tone_fn(r, c) 返回底色（white 表示白底）。"""
    for r, row in enumerate(rows):
        xx = x
        for c, s in enumerate(row):
            ww = widths[c]
            tone = tone_fn(r, c) if tone_fn else ("blue" if r == 0 else "white")
            if tone == "white":
                f.rect(xx, y + r * rh, ww, rh, "slate", rx=0, fill="#FFFFFF")
            else:
                f.rect(xx, y + r * rh, ww, rh, tone, rx=0)
            f.text(xx + ww / 2, y + r * rh + rh / 2 + size * 0.36, s, size, INK, bold=(r == 0 or c == 0), maxw=ww - 6)
            xx += ww
    return y + len(rows) * rh


def side_cards(f, notes, x=570, y0=104, w=200, h=64, gap=12, size=13):
    for i, (tone, head, ls) in enumerate(notes):
        f.card(x, y0 + i * (h + gap), w, h, tone, ls, head=head, size=size)


def vbars(f, x0, base, vals, labels, k, bw, gap, tones, vmin=0, size=13, sub=None):
    for i, v in enumerate(vals):
        x = x0 + i * (bw + gap)
        h = (v - vmin) * k
        box(f, x, base - h, bw, h, tones[i], rx=3)
        f.text(x + bw / 2, base - h - 8, f"{v:g}", size, INK, bold=True)
        f.text(x + bw / 2, base + 18, labels[i], 12, MUTED)
        if sub:
            f.text(x + bw / 2, base + 36, sub[i], 11, MUTED)
    line(f, x0 - 14, base, x0 + len(vals) * (bw + gap) - gap + 14, base, MUTED)


# ================= L1 例子 =================
f = Fig("08-L1-例1", W, 0, "包饺子：目标、变量、常量、约束", "每人吃 15 个，来 n 个人，一共要包 y 个")
cw = (W - 64 - 36) / 4
for i, (tone, head, ls) in enumerate([("purple", "目标", ["一共包多少个"]), ("blue", "变量", ["人数 n、个数 y"]),
                                      ("amber", "常量", ["每人 15 个"]), ("green", "约束", ["n 是正整数"])]):
    f.card(32 + i * (cw + 12), 96, cw, 70, tone, ls, head=head, size=14)
table(f, 120, 192, [["人数 n", "2", "3", "4", "5", "6"], ["个数 y", "30", "45", "60", "75", "90"]],
      [120] + [88] * 5, rh=36, size=14, tone_fn=lambda r, c: "blue" if c == 0 else "white")
ask(f, 282, "关系：y = 15n。每多来 1 个人，多包 15 个。", tag="关系")
f.save()

f = Fig("08-L1-例2", W, 0, "烧开水：变量有上限", "水温 20°C，每分钟升高 16°C；到 100°C 沸腾后不再升高")
P = Plot(f, 80, 104, 430, 210, 7, 110, range(0, 8), [0, 20, 40, 60, 80, 100], "时间 t（分）", "水温 T（°C）")
P.hline(100, "red", "沸点 100°C", anchor="start", dy=-8)
P.poly([(0, 20), (5, 100)], "blue")
P.poly([(5, 100), (7, 100)], "amber")
for t in range(0, 6):
    P.dot(t, 20 + 16 * t, "blue", r=4)
f.label(P.X(6), P.Y(100) + 22, "5 分钟烧开", 12, T["amber"][0])
side_cards(f, [("blue", "关系", ["T = 20 + 16t"]), ("green", "约束", ["t 从 0 到 5 分钟", "T 不超过 100"]),
               ("amber", "超出约束", ["5 分钟后 T 一直是 100", "式子不再适用"])], h=70)
f.h = 104 + 210 + 60
f.save()

f = Fig("08-L1-例3", W, 0, "读一本书：剩下的页数", "全书 240 页，每天读 20 页，d 天后还剩 r 页")
X0, Y0, cw = 64, 112, 56
for i in range(12):
    read = i < 5
    box(f, X0 + i * cw, Y0, cw - 4, 48, "blue" if read else "slate", rx=4)
    f.text(X0 + i * cw + (cw - 4) / 2, Y0 + 30, f"第{i + 1}天" if read else "20", 12, T["blue"][0] if read else MUTED, bold=read)
f.add(f'<path d="M{X0},{Y0 + 60} v8 h{5 * cw - 4} v-8" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
f.text(X0 + 2.5 * cw, Y0 + 88, "读了 5 天：5 × 20 = 100 页", 13, T["blue"][0], bold=True)
f.add(f'<path d="M{X0 + 5 * cw},{Y0 + 60} v8 h{7 * cw - 4} v-8" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
f.text(X0 + 8.5 * cw, Y0 + 88, "还剩 240 − 100 = 140 页", 13, INK, bold=True)
ask(f, 226, "r = 240 − 20d；约束：d 从 0 到 12，r 不会小于 0。", tag="关系")
f.save()

f = Fig("08-L1-例4", W, 0, "目标变了，要的量也变", "同样是全家包饺子，问的问题不同")
cw2 = (W - 64 - 24) / 2
for i, (tone, q, need, skip) in enumerate([
        ("blue", "目标一：一共包多少个？", ["人数", "每人吃几个（15 个）"], "包的速度用不上"),
        ("purple", "目标二：多久能包完？", ["一共要包几个", "几个人一起包", "每人每分钟包几个"], "只知道每人吃 15 个不够")]):
    x = 32 + i * (cw2 + 24)
    f.pill(x + cw2 / 2, 104, q, tone, 14, anchor="middle", solid=True)
    f.card(x, 126, cw2, 110, tone, need, head="需要的量", size=14)
    f.text(x + cw2 / 2, 260, skip, 13, MUTED)
ask(f, 280, "先定目标，再挑变量；和目标无关的信息可以先放一边。", tag="记住")
f.save()

# ================= L2 =================
f = Fig("08-L2-例1", W, 0, "公交车上的人数", "车上原有 20 人，每站上 5 人、下 3 人；车上最多坐 40 人")
P = Plot(f, 80, 104, 430, 200, 12, 50, range(0, 13, 2), range(0, 51, 10), "经过的站数 n", "车上人数")
P.hline(40, "red", "最多 40 人", anchor="start")
P.poly([(0, 20), (10, 40)], "blue")
for n in range(0, 11, 2):
    P.dot(n, 20 + 2 * n, "blue", r=4)
P.dot(10, 40, "green", r=6)
f.label(P.X(10) - 6, P.Y(40) + 22, "第 10 站后坐满", 12, T["green"][0])
side_cards(f, [("blue", "每站净增", ["5 − 3 = 2 人"]), ("green", "关系", ["人数 = 20 + 2n"]),
               ("amber", "坐满", ["20 + 2n = 40，n = 10"])])
f.h = 104 + 200 + 60
f.save()

f = Fig("08-L2-例2", W, 0, "攒钱买书", "已有 30 元，每周得 20 元、花 12 元；想买 70 元的书")
vals = [30, 38, 46, 54, 62, 70]
base, k = 300, 2.6
y70 = base - 70 * k
line(f, 50, y70, 520, y70, T["red"][0], 1.5, "6 4")
f.text(50, y70 - 8, "书价 70 元", 12, T["red"][0], "start", bold=True)
vbars(f, 70, base, vals, [f"第 {w} 周" for w in range(6)], k, 52, 25, ["slate"] * 5 + ["green"])
side_cards(f, [("blue", "每周净存", ["20 − 12 = 8 元"]), ("green", "关系", ["钱数 = 30 + 8w"]),
               ("amber", "够买书", ["30 + 8w = 70，w = 5"])])
f.h = base + 46
f.save()

f = Fig("08-L2-例3", W, 0, "蓄水池用到见底：假设失效", "存水 600 升，每小时用 40 升，没有进水")
P = Plot(f, 80, 104, 430, 200, 20, 600, range(0, 21, 5), range(0, 601, 150), "时间 h（小时）", "水量（升）")
P.poly([(0, 600), (15, 0)], "blue")
P.poly([(15, 0), (20, 0)], "red", dash="6 4")
P.dot(15, 0, "red", r=6)
f.label(P.X(17.5), P.Y(0) - 22, "15 小时用完", 12, T["red"][0])
side_cards(f, [("blue", "关系", ["水量 = 600 − 40h"]), ("amber", "适用范围", ["只在 0 到 15 小时"]),
               ("red", "15 小时以后", ["算出负数，不合实际"])])
f.h = 104 + 200 + 60
f.save()

f = Fig("08-L2-案例", W, 0, "水箱：每分钟净增 3 升", "V = 120 + 3t；装满后多余的水从溢流口流走")
P = Plot(f, 80, 104, 430, 210, 80, 360, range(0, 81, 20), range(0, 361, 60), "时间 t（分）", "水量 V（升）")
P.hline(300, "red", "容量 300 升", anchor="start", dy=-8)
P.poly([(0, 120), (60, 300)], "blue")
P.poly([(60, 300), (80, 300)], "green", sw=3)
for t in (0, 20, 40, 60):
    P.dot(t, 120 + 3 * t, "blue", r=4)
    f.text(P.X(t) + 6, P.Y(120 + 3 * t) + 18, f"{120 + 3 * t}", 11, T["blue"][0], "start")
P.dot(60, 300, "green", r=6)
side_cards(f, [("blue", "0 到 60 分钟", ["V = 120 + 3t"]), ("green", "60 分钟装满", ["120 + 3t = 300，t = 60"]),
               ("amber", "60 分钟以后", ["V 一直是 300", "溢流每分钟 3 升"])], h=70)
f.h = 104 + 210 + 60
f.save()

f = Fig("08-L2-误区", W, 0, "三种算法，只有一种对", "原有 120 升，每分钟流入 8 升、流出 5 升，容量 300 升")
cw3 = (W - 64 - 24) / 3
for i, (tone, head, ls) in enumerate([("red", "错解一", ["120 + 8t = 300", "t = 22.5 分钟", "忘了同时在流出"]),
                                      ("red", "错解二", ["300 ÷ 3 = 100 分钟", "忘了原来已有 120 升"]),
                                      ("green", "正解", ["每分钟净增 3 升", "120 + 3t = 300", "t = 60 分钟"])]):
    f.card(32 + i * (cw3 + 12), 96, cw3, 120, tone, ls, head=head, size=14)
ask(f, 236, "检验：t = 60 时流入 480、流出 300，120 + 480 − 300 = 300。", tag="检验")
f.save()

f = Fig("08-L2-图书馆", W, 0, "图书馆里的人数：分两段变化", "8:00 有 40 人；8:00–9:00 每分钟净增 2 人，9:00–10:00 每分钟净减 1 人")
lab = {0: "8:00", 30: "8:30", 60: "9:00", 90: "9:30", 120: "10:00"}
P = Plot(f, 80, 104, 430, 210, 120, 220, range(0, 121, 30), range(0, 221, 40), "时刻", "人数", xfmt=lambda v: lab[v])
P.hline(200, "red", "座位 200 个", anchor="start", dy=-8)
P.poly([(0, 40), (60, 160), (120, 100)], "blue")
P.dot(0, 40, "blue", r=4)
P.dot(60, 160, "amber", r=6)
P.dot(120, 100, "green", r=6)
f.label(P.X(60), P.Y(160) - 18, "9:00 最多 160 人", 12, T["amber"][0])
f.label(P.X(120) - 30, P.Y(100) + 22, "10:00 有 100 人", 12, T["green"][0])
side_cards(f, [("blue", "第一段", ["40 + 2 × 60 = 160"]), ("green", "第二段", ["160 − 1 × 60 = 100"]),
               ("amber", "满过吗", ["最多 160 人，没满"])])
f.h = 104 + 210 + 60
f.save()

# ================= L3 =================
best = lambda rr: (lambda r, c: "blue" if r == 0 else ("green" if r == rr else "white"))
f = Fig("08-L3-例1", W, 0, "买鸡蛋：大盒的数量从 0 开始试", "小盒 6 个 8 元，大盒 10 个 12 元；至少要 26 个蛋")
rows = [["大盒", "还差几个", "小盒", "蛋数", "价钱（元）"], ["0", "26", "5", "30", "40"], ["1", "16", "3", "28", "36"],
        ["2", "6", "1", "26", "32"], ["3", "0", "0", "30", "36"]]
yb = table(f, 80, 96, rows, [120] * 5, rh=34, tone_fn=best(3))
f.text(80 + 600 + 12, 96 + 3 * 34 + 22, "← 最省", 13, T["green"][0], "start", bold=True)
ask(f, yb + 20, "2 大盒 1 小盒：正好 26 个蛋，32 元。", tag="结论")
f.save()

f = Fig("08-L3-例2", W, 0, "13 人买门票：团体票买几张", "单人票 30 元，5 人团体票 120 元（5 人用一张）")
vals = [390, 360, 330, 360]
vbars(f, 80, 300, vals, ["团体 0 张", "团体 1 张", "团体 2 张", "团体 3 张"], 0.45, 80, 40,
      ["slate", "slate", "green", "amber"], sub=["单人 13 张", "单人 8 张", "单人 3 张", "单人 0 张"])
f.card(600, 120, 170, 120, "amber", ["15 个名额", "空出 2 个", "反而贵 30 元"], head="团体 3 张", size=13)
ask(f, 362, "最省：2 张团体票 + 3 张单人票 = 330 元。", tag="结论")
f.save()

f = Fig("08-L3-案例", W, 0, "46 人租车：大车从 0 辆试到 5 辆", "小车 6 座 180 元，大车 10 座 260 元；座位要够 46 个")
rows = [["大车", "还差座位", "小车", "总座位", "总价（元）"], ["0", "46", "8", "48", "1440"], ["1", "36", "6", "46", "1340"],
        ["2", "26", "5", "50", "1420"], ["3", "16", "3", "48", "1320"], ["4", "6", "1", "46", "1220"], ["5", "0", "0", "50", "1300"]]
yb = table(f, 80, 96, rows, [120] * 5, rh=32, tone_fn=best(5))
f.text(80 + 600 + 12, 96 + 5 * 32 + 21, "← 最省", 13, T["green"][0], "start", bold=True)
ask(f, yb + 20, "小车数 = “还差座位 ÷ 6”向上取整；5 辆大车已够 46 人，不用再试。", tag="方法")
f.save()

f = Fig("08-L3-误区", W, 0, "只看每座单价会选错", "大车每座 26 元，小车每座 30 元；但座位空着也要付钱")
def seats(x0, y0, groups, filled, tone):
    k = 0
    for gi, n in enumerate(groups):
        for j in range(n):
            x = x0 + j * 17
            y = y0 + gi * 26
            empty = k >= filled
            f.rect(x, y, 14, 18, "red" if empty else tone, rx=3, fill=T["red"][0] if empty else None)
            k += 1
for i, (tone, head, groups, filled, text) in enumerate([
        ("red", "全租大车：5 辆", [10] * 5, 46, ["50 座，空 4 座", "5 × 260 = 1300 元"]),
        ("green", "4 大 1 小", [10] * 4 + [6], 46, ["46 座，一个不空", "1040 + 180 = 1220 元"])]):
    x = 32 + i * 376
    f.pill(x, 100, head, tone, 13, solid=True)
    seats(x + 4, 122, groups, filled, tone)
    f.card(x + 190, 122, 170, 120, tone, text, size=13)
f.text(32, 272, "红色小格：空座位", 12, T["red"][0], "start")
ask(f, 286, "按单价挑车，只在能正好坐满时才可靠；要把总价全部算出来比。", tag="记住")
f.save()

f = Fig("08-L3-练3", W, 0, "买 40 本笔记本：最省的几种买法", "单本 4 元，5 本装 17 元，12 本装 36 元；至少 40 本")
rows = [["12 本装", "5 本装", "单本", "本数", "价钱（元）"], ["3", "0", "4", "40", "124"], ["3", "1", "0", "41", "125"],
        ["2", "3", "1", "40", "127"], ["0", "8", "0", "40", "136"]]
yb = table(f, 80, 96, rows, [120] * 5, rh=34, tone_fn=best(1))
ask(f, yb + 20, "零头 4 本单买 16 元，比再买一个 5 本装（17 元）还便宜 1 元。", tag="关键")
f.save()

# ================= L4 =================
f = Fig("08-L4-例1", W, 0, "出门 8 小时的手机电量", "满电 100%，每小时耗电 15%；充电宝每次充 25%，充后不能超过 100%")
P = Plot(f, 80, 104, 430, 210, 8, 100, range(0, 9), range(0, 101, 20), "时间（小时）", "电量（%）")
P.hline(20, "red", "回家至少 20%", anchor="start", dy=-8)
P.poly([(0, 100), (3, 55), (3, 80), (6, 35), (6, 60), (8, 30)], "blue")
for t, a, b in [(3, 55, 80), (6, 35, 60)]:
    P.dot(t, b, "green", r=5)
    f.label(P.X(t) + 34, P.Y(b) - 12, "充 25%", 11, T["green"][0])
P.dot(8, 30, "blue", r=5)
f.text(P.X(8) - 4, P.Y(30) + 22, "30%", 12, T["blue"][0], "end", bold=True)
side_cards(f, [("blue", "总量", ["要用 8 × 15 = 120%", "至少还要补 40%"]), ("green", "至少 2 次", ["2 × 25% = 50%"]),
               ("amber", "逐时检查", ["第 1 小时后充会超 100%"])], h=70)
f.h = 104 + 210 + 60
f.save()

f = Fig("08-L4-例2", W, 0, "小卖部进货：货架装不下就不能进", "原有 30 瓶，每天卖 12 瓶；早上可进货 24 瓶；货架最多放 40 瓶")
rows = [["", "第 1 天", "第 2 天", "第 3 天", "第 4 天", "第 5 天"],
        ["开门时", "30", "18", "6", "18", "6"],
        ["进货后", "54 放不下", "42 放不下", "30", "42 放不下", "30"],
        ["卖完后", "18", "6", "18", "6", "18"]]
def tf(r, c):
    if r == 0 or c == 0:
        return "blue"
    if r == 2:
        return "red" if c in (1, 2, 4) else "green"
    return "white"
yb = table(f, 40, 96, rows, [120] + [124] * 5, rh=36, tone_fn=tf)
ask(f, yb + 20, "总量：要卖 60 瓶，差 30 瓶以上，至少进 2 次；货架限制只能在第 3、5 天进。", tag="结论")
f.save()

f = Fig("08-L4-案例", W, 0, "在第 3、5 小时补水：逐小时检查", "初始 200 升，容量 240 升；每小时用 30 升，补水一次 40 升")
rows = [["", "第1时", "第2时", "第3时", "第4时", "第5时", "第6时"],
        ["开始时", "200", "170", "140", "150", "120", "130"],
        ["补水后", "—", "—", "180", "—", "160", "—"],
        ["用水后", "170", "140", "150", "120", "130", "100"]]
def tf2(r, c):
    if r == 0 or c == 0:
        return "blue"
    if r == 2 and c in (3, 5):
        return "green"
    return "white"
yb = table(f, 40, 96, rows, [118] + [102] * 6, rh=36, tone_fn=tf2)
f.card(32, yb + 18, 360, 70, "blue", ["200 − 6 × 30 = 20，差 80", "80 ÷ 40 = 2，至少补 2 次"], head="第一步：总量", size=13)
f.card(408, yb + 18, 360, 70, "green", ["每格都在 0 和 240 之间", "结束时 100 升，达标"], head="第二步：逐小时检查", size=13)
f.h = yb + 18 + 70 + 24
f.save()

f = Fig("08-L4-误区", W, 0, "总量够了，每一步不一定可行", "两次补水都放在最前面：第 1、2 小时")
rows = [["", "第1时", "第2时", "第3时"], ["开始时", "200", "210", "—"], ["补水后", "240", "250 溢出", "—"], ["用水后", "210", "—", "—"]]
def tf3(r, c):
    if r == 0 or c == 0:
        return "blue"
    if r == 2 and c == 2:
        return "red"
    return "white"
yb = table(f, 40, 96, rows, [118, 120, 120, 120], rh=36, tone_fn=tf3)
f.card(540, 96, 228, 144, "red", ["第 2 小时开始有 210 升", "再补 40 升是 250 升", "超过容量 240 升"], head="错在哪里", size=13)
ask(f, yb + 20, "总量只告诉我们“至少补几次”；补在哪一小时，要一格一格检查。", tag="记住")
f.save()

f = Fig("08-L4-练3", W, 0, "公交卡充值：只有一种安排", "余额 25 元，每周坐车花 20 元；周一可充 20 元，余额不能超过 40 元")
rows = [["", "第 1 周", "第 2 周", "第 3 周", "第 4 周"],
        ["周一余额", "25", "5", "5", "5"],
        ["充值后", "45 超上限", "25", "25", "25"],
        ["周末余额", "5", "5", "5", "5"]]
def tf4(r, c):
    if r == 0 or c == 0:
        return "blue"
    if r == 2:
        return "red" if c == 1 else "green"
    return "white"
yb = table(f, 60, 96, rows, [140] + [140] * 4, rh=36, tone_fn=tf4)
ask(f, yb + 20, "第 1 周不能充；第 2、3、4 周不充，这一周就不够花，所以每周都得充。", tag="结论")
f.save()

# ================= L5 =================
f = Fig("08-L5-例1", W, 0, "春游带水：最坏情况不够", "30 人，每人喝 1 到 1.5 升；准备了 40 升")
X0, X1, Y = 80, 720, 170
def xs(v):
    return X0 + (v - 25) / 25 * (X1 - X0)
f.arrow(X0 - 10, Y, X1 + 16, Y, color=MUTED, sw=1.5)
for v in range(25, 51, 5):
    line(f, xs(v), Y - 5, xs(v), Y + 5, MUTED)
    f.text(xs(v), Y + 22, str(v), 12, MUTED)
f.text(X1 + 16, Y + 40, "需要的水（升）", 12, MUTED, "end")
box(f, xs(30), Y - 46, xs(40) - xs(30), 26, "green", rx=0)
box(f, xs(40), Y - 46, xs(45) - xs(40), 26, "red", rx=0)
f.text((xs(30) + xs(40)) / 2, Y - 28, "40 升够用", 12, T["green"][0], bold=True)
f.text((xs(40) + xs(45)) / 2, Y - 28, "不够", 12, T["red"][0], bold=True)
line(f, xs(40), Y - 70, xs(40), Y + 6, T["blue"][0], 2)
f.text(xs(40), Y - 78, "准备 40 升", 12, T["blue"][0], bold=True)
f.text(xs(30), Y - 56, "最好 30", 12, MUTED)
f.text(xs(45), Y - 56, "最坏 45", 12, MUTED)
ask(f, 232, "临界值：40 ÷ 30 ≈ 1.33 升。每人喝得比这多，水就不够。", tag="临界")
f.save()

f = Fig("08-L5-例2", W, 0, "骑车上学：最坏情况也来得及", "家到学校 3000 米，速度每分钟 200 到 250 米；7:40 出发，8:00 前到")
X0, U = 120, 28
def tx(m):
    return X0 + m * U
f.arrow(X0, 230, tx(21), 230, color=MUTED, sw=1.5)
for m in range(0, 21, 5):
    line(f, tx(m), 225, tx(m), 235, MUTED)
    f.text(tx(m), 252, f"7:{40 + m}" if m < 20 else "8:00", 12, MUTED)
for i, (tone, name, m) in enumerate([("green", "最快：3000 ÷ 250 = 12 分钟", 12), ("amber", "最慢：3000 ÷ 200 = 15 分钟", 15)]):
    y = 116 + i * 52
    box(f, tx(0), y, tx(m) - tx(0), 30, tone, rx=4)
    f.text(tx(0) + 10, y + 20, name, 13, T[tone][0], "start", bold=True)
    f.text(tx(m) + 8, y + 20, f"7:{40 + m} 到", 13, T[tone][0], "start", bold=True)
line(f, tx(20), 100, tx(20), 236, T["red"][0], 2, "6 4")
f.text(tx(20), 94, "8:00", 13, T["red"][0], bold=True)
ask(f, 276, "连最慢的情况都在 8:00 前到：这个出发时间是稳妥的。", tag="结论")
f.save()

f = Fig("08-L5-例3", W, 0, "柠檬水摊：哪个量最影响利润", "售价 4 元、成本 1.5 元、摊位费 50 元、卖 60 杯：利润 100 元")
items = [("售价降 0.5 元", 30, "red"), ("成本涨 0.5 元", 30, "red"), ("少卖 10 杯", 25, "amber"), ("摊位费涨 10 元", 10, "slate")]
X0, k = 230, 12
for i, (name, v, tone) in enumerate(items):
    y = 100 + i * 50
    f.text(X0 - 14, y + 22, name, 14, INK, "end", bold=True)
    box(f, X0, y, v * k, 32, tone, rx=3)
    f.text(X0 + v * k + 10, y + 22, f"利润少 {v} 元", 13, T[tone][0], "start", bold=True)
ask(f, 310, "每次只改一个量：售价和成本最敏感，定价要特别小心。", tag="比较")
f.save()

f = Fig("08-L5-案例", W, 0, "人数从 40 到 60：预算什么时候不够", "费用 = 200 + 8n（纵轴从 500 开始）")
P = Plot(f, 80, 104, 430, 210, 60, 700, range(40, 61, 5), range(500, 701, 50), "人数 n", "费用（元）", xmin=40, ymin=500)
P.hline(650, "red", "预算 650 元", anchor="start", dy=-8)
P.poly([(40, 520), (60, 680)], "blue")
P.dot(40, 520, "green", r=5)
P.dot(56, 648, "green", r=6)
P.dot(60, 680, "red", r=6)
f.label(P.X(56), P.Y(630), "56 人：648 元", 12, T["green"][0])
f.label(P.X(60) - 30, P.Y(680) - 16, "60 人：680 元", 12, T["red"][0])
side_cards(f, [("blue", "临界值", ["200 + 8n = 650", "n = 56.25"]), ("green", "人数是整数", ["最多 56 人"]),
               ("amber", "超出时", ["限人数、加预算", "或降材料费"])], h=70)
f.h = 104 + 210 + 60
f.save()

f = Fig("08-L5-误区", W, 0, "只用平均人数算，会漏掉最坏情况", "费用 = 200 + 8n；纵轴从 400 开始")
base, k = 290, 0.6
y650 = base - (650 - 400) * k
line(f, 60, y650, 560, y650, T["red"][0], 1.5, "6 4")
f.text(60, y650 - 8, "预算 650 元", 12, T["red"][0], "start", bold=True)
vbars(f, 110, base, [520, 600, 680], ["40 人", "50 人（平均）", "60 人"], k, 90, 60, ["slate", "amber", "red"], vmin=400)
side_cards(f, [("amber", "错：只算平均", ["600 元，说“够了”"]), ("red", "如果来 60 人", ["680 元，超 30 元"])], y0=120, h=70)
f.h = base + 46
f.save()

f = Fig("08-L5-练3", W, 0, "运动会买水：先算最坏情况", "每箱 24 瓶；80 到 100 人，每人每天 2 到 3 瓶，共 2 天；预算 800 元")
rows = [["", "瓶数", "箱数", "每箱 30 元", "每箱 34 元"],
        ["最好情况", "80 × 2 × 2 = 320", "14", "420", "476"],
        ["最坏情况", "100 × 3 × 2 = 600", "25", "750", "850"]]
def tf5(r, c):
    if r == 0 or c == 0:
        return "blue"
    if r == 2 and c == 3:
        return "green"
    if r == 2 and c == 4:
        return "red"
    return "white"
yb = table(f, 40, 96, rows, [120, 200, 100, 150, 150], rh=40, tone_fn=tf5)
ask(f, yb + 20, "每箱 30 元时最坏也够；临界单价 800 ÷ 25 = 32 元，超过就不够。", tag="结论")
f.save()

# ================= L6 =================
f = Fig("08-L6-例1", W, 0, "煎蛋：假设错了，预测就偏", "每个蛋煎 3 分钟；一共煎 4 个")
X0, U = 150, 44
def gx(m):
    return X0 + m * U
f.arrow(gx(0), 290, gx(13), 290, color=MUTED, sw=1.5)
for m in range(0, 13):
    line(f, gx(m), 285, gx(m), 295, MUTED)
    f.text(gx(m), 312, str(m), 11, MUTED)
f.text(gx(13), 330, "分钟", 12, MUTED, "end")
f.text(X0 - 14, 124, "假设：一次煎 1 个", 13, T["red"][0], "end", bold=True)
for i in range(4):
    box(f, gx(3 * i), 106, 3 * U - 4, 30, "red", rx=4)
    f.text(gx(3 * i) + 1.5 * U - 2, 126, f"蛋{i + 1}", 12, T["red"][0], bold=True)
f.text(gx(12) + 8, 126, "预测 12 分钟", 12, T["red"][0], "start", bold=True)
f.text(X0 - 14, 196, "实际：一锅放 2 个", 13, T["green"][0], "end", bold=True)
for lane in range(2):
    y = 170 + lane * 36
    box(f, gx(0), y, 3 * U - 4, 28, "green", rx=4)
    f.text(gx(0) + 1.5 * U - 2, y + 19, f"蛋{lane + 1}", 12, T["green"][0], bold=True)
    box(f, gx(4), y, 3 * U - 4, 28, "green", rx=4)
    f.text(gx(4) + 1.5 * U - 2, y + 19, f"蛋{lane + 3}", 12, T["green"][0], bold=True)
box(f, gx(3), 170, U - 4, 64, "amber", rx=4)
f.text(gx(3) + U / 2 - 2, 206, "盛出", 11, T["amber"][0], bold=True)
f.text(gx(7) + 8, 206, "实际 7 分钟", 12, T["green"][0], "start", bold=True)
ask(f, 344, "误差 5 分钟，不是算错了，是“一次只能煎 1 个”这条假设错了。", tag="修正")
f.save()

f = Fig("08-L6-例2", W, 0, "走路上学：误差总是偏同一边", "按“1200 米、每分钟 80 米”预测 15 分钟；5 天实测（纵轴从 10 开始）")
base, k = 300, 22
vals = [17, 18, 16, 17, 17]
for yv, tone, s in [(15, "red", "旧模型 15 分钟"), (17, "green", "新模型 17 分钟")]:
    y = base - (yv - 10) * k
    line(f, 40, y, 530, y, T[tone][0], 1.5, "6 4")
    f.text(40, y - 6, s, 12, T[tone][0], "start", bold=True)
vbars(f, 170, base, vals, ["周一", "周二", "周三", "周四", "周五"], k, 50, 24, ["slate"] * 5, vmin=10)
side_cards(f, [("red", "旧模型误差", ["−2、−3、−1、−2、−2", "平均绝对误差 2 分钟"]),
               ("green", "加上红绿灯 2 分钟", ["0、−1、+1、0、0", "平均绝对误差 0.4 分钟"])], y0=110, h=86)
f.h = base + 46
f.save()

f = Fig("08-L6-案例", W, 0, "排队人数和等待时间：改一次模型", "点是 5 次观测；虚线是旧模型（每分钟 3 人），实线是新模型（每分钟 2 人）")
P = Plot(f, 80, 104, 430, 210, 16, 8, range(0, 17, 3), range(0, 9, 2), "前面的人数", "等待（分）")
P.poly([(0, 0), (16, 16 / 3)], "red", sw=2, dash="6 4")
P.poly([(0, 0), (16, 8)], "green", sw=2.5)
for n, w in [(3, 1.5), (6, 2.8), (9, 4.6), (12, 6.1), (15, 7.4)]:
    P.dot(n, w, "blue", r=5)
f.label(P.X(15) - 4, P.Y(5) + 14, "旧：n ÷ 3", 12, T["red"][0])
f.label(P.X(12) - 30, P.Y(6) - 16, "新：n ÷ 2", 12, T["green"][0])
side_cards(f, [("red", "旧模型", ["误差全是负数", "平均绝对误差 1.48"]), ("blue", "重新估计速度", ["45 人 ÷ 22.4 分 ≈ 2"]),
               ("green", "新模型", ["平均绝对误差 0.1"])], h=70)
f.h = 104 + 210 + 60
f.save()

f = Fig("08-L6-误区", W, 0, "误差不大，就不用改模型吗？", "看误差的规律，不只看大小")
def errbars(x0, vals, tone, head, note):
    zero = 200
    f.pill(x0, 100, head, tone, 13, solid=True)
    line(f, x0, zero, x0 + 320, zero, MUTED, 1.5)
    f.text(x0 + 326, zero + 4, "0", 12, MUTED, "start")
    for i, v in enumerate(vals):
        x = x0 + 20 + i * 60
        h = abs(v) * 36
        y = zero - h if v > 0 else zero
        if h > 0:
            box(f, x, y, 36, h, tone, rx=2)
        f.text(x + 18, zero - h - 6 if v > 0 else zero + h + 16, f"{v:+g}" if v else "0", 12, T[tone][0], bold=True)
    f.text(x0 + 160, 326, note, 13, T[tone][0], bold=True)
errbars(40, [-0.5, -0.8, -1.6, -2.1, -2.4], "red", "旧模型：全偏一边、越来越大", "系统误差：假设错了，要改")
errbars(430, [0, 0.2, -0.1, -0.1, 0.1], "green", "新模型：有正有负、都很小", "偶然误差：模型可以用")
ask(f, 346, "误差全是负数、越排越大：说明服务速度估高了，不是运气不好。", tag="判断")
f.save()

print("done")
