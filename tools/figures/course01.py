"""精讲课 01 抽象思维：题图、推导图、误区图和变式图。

在仓库根目录运行：python3 tools/figures/course01.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, chain

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


def lines_grid(f, X, Y, nh, nv, s, color=None, sw=1.5):
    """nh 条横线、nv 条竖线，间距 s。"""
    color = color or T["slate"][0]
    for i in range(nh):
        line(f, X, Y + i * s, X + (nv - 1) * s, Y + i * s, color, sw)
    for j in range(nv):
        line(f, X + j * s, Y, X + j * s, Y + (nh - 1) * s, color, sw)


def cell_grid(f, X, Y, rows, cols, c, tone_of, gap=2, strong=False):
    for r in range(rows):
        for k in range(cols):
            t = tone_of(r, k)
            if t is None:
                f.rect(X + k * c, Y + r * c, c - gap, c - gap, "slate", rx=2, fill="#FFFFFF", dash="3 3")
            elif strong and t != "slate":
                f.rect(X + k * c, Y + r * c, c - gap, c - gap, t, rx=2, fill=T[t][2], stroke=T[t][0])
            else:
                f.rect(X + k * c, Y + r * c, c - gap, c - gap, t, rx=2)


def dots(f, X, Y, rows, cols, d, tone="blue", r=6, tone_of=None):
    for i in range(rows):
        for j in range(cols):
            t = tone_of(i, j) if tone_of else tone
            if t:
                circle(f, X + j * d, Y + i * d, r, t, solid=True)


def sticks_row(f, X, Y, n, s, color, sw=3):
    """一排 n 个共用边的正方形。"""
    line(f, X, Y, X + n * s, Y, color, sw)
    line(f, X, Y + s, X + n * s, Y + s, color, sw)
    for j in range(n + 1):
        line(f, X + j * s, Y, X + j * s, Y + s, color, sw)


def table(f, X, Y, rows, cw, ch=34, first=110, tones=None):
    for r, row in enumerate(rows):
        for c, s_ in enumerate(row):
            x = X + (0 if c == 0 else first + (c - 1) * cw)
            w_ = first if c == 0 else cw
            tone = tones(r, c) if tones else ("blue" if r == 0 else "slate")
            f.rect(x, Y + r * ch, w_, ch, tone, rx=0, fill="#FFFFFF" if tone == "white" else None) if tone != "white" else \
                f.rect(x, Y + r * ch, w_, ch, "slate", rx=0, fill="#FFFFFF")
            f.text(x + w_ / 2, Y + r * ch + ch / 2 + 5, s_, 13, INK, bold=(c == 0))


# ---------------- 核心图 ----------------
f = Fig("01-核心", W, 0, "抽象思维：留下结构，用符号说清", "先看目的再取舍；写成式子以后，换一个例子检验")
chain(f, 96, ["看目的", "留下有关的", "用符号表示", "换例子检验"], ["", "", ""], gap=48, h=48, size=15,
      tones=["slate", "blue", "purple", "green"])
y0, ch, cw = 172, 134, 150
for i, (nm, kind, tone, drop) in enumerate([("排队", "dot", "blue", "衣服颜色：不管"),
                                             ("地砖", "sq", "amber", "花纹：不管"),
                                             ("座位", "seat", "green", "桌椅样式：不管")]):
    x0 = 32 + i * (cw + 12)
    f.rect(x0, y0, cw, ch, "slate")
    f.text(x0 + cw / 2, y0 + 24, nm, 14, INK, bold=True)
    gx, gy, d = x0 + cw / 2 - 1.5 * 22, y0 + 44, 22
    for r in range(3):
        for c in range(4):
            cx, cy = gx + c * d, gy + r * d
            if kind == "dot":
                circle(f, cx, cy, 7, tone, solid=True)
            elif kind == "sq":
                box(f, cx - 9, cy - 9, 18, 18, tone, rx=2)
            else:
                box(f, cx - 8, cy - 6, 16, 12, tone, rx=4)
    f.text(x0 + cw / 2, y0 + ch - 12, drop, 12, MUTED)
f.arrow(32 + 3 * cw + 2 * 12 + 6, y0 + ch / 2, 566 - 6, y0 + ch / 2)
f.card(566, y0, W - 32 - 566, ch, "purple", ["都是 3 行，每行 4 个", "总数 = 行数 × 每行个数"], head="同一个结构", size=13, pad=10)
ask(f, y0 + ch + 24, "几个例子对上不等于规律成立；目的变了，要留下的特征也会变。", tag="提醒")
f.save()

# ---------------- L1 ----------------
# ---------------- L2 ----------------
f = Fig("01-L2-题", W, 0, "连续拼正方形的木棒数", "相邻的正方形共用一条边")
s = 40
xs = [60, 170, 330]
for n, x in zip((1, 2, 3), xs):
    sticks_row(f, x, 104, n, s, T["blue"][0])
    f.text(x + n * s / 2, 104 + s + 24, f"{n} 个", 13, MUTED)
f.text(560, 130, "……", 18, MUTED)
rows = [["正方形个数", "1", "2", "3", "4", "…", "n"], ["木棒根数", "4", "7", "10", "?", "…", "?"]]
table(f, 60, 196, rows, 96, first=120)
ask(f, 286, "每多一个正方形，木棒多几根？为什么？")
f.save()

f = Fig("01-L2-误区", W, 0, "前几项相同，规律不一定相同", "两个不同的规则，前三项都是 1、2、4")
rows = [["第几项", "1", "2", "3", "4", "5"], ["每次乘 2", "1", "2", "4", "8", "16"], ["每次多加 1", "1", "2", "4", "7", "11"]]


def tn(r, c):
    if r == 0:
        return "blue"
    if 1 <= c <= 3:
        return "green"
    return "red" if c >= 4 else "slate"


table(f, 80, 100, rows, 100, ch=40, first=140, tones=tn)
f.text(80 + 140 + 1.5 * 100, 236, "前三项相同", 13, T["green"][0], bold=True)
f.text(80 + 140 + 3.5 * 100, 236, "从第 4 项起不同", 13, T["red"][0], bold=True)
ask(f, 258, "规律要靠结构来说明，例如“共用一条边，每次多 3 根”。", tag="记住")
f.save()

f = Fig("01-L2-两行", W, 0, "两行正方形按方向数木棒", "以每行 3 个为例：横向 3 条线、竖向 4 条线")
s = 50
X, Y = 80, 104
for r in range(3):
    line(f, X, Y + r * s, X + 3 * s, Y + r * s, T["blue"][0], 4)
for k in range(4):
    line(f, X + k * s, Y, X + k * s, Y + 2 * s, T["green"][0], 4)
f.card(340, 100, 428, 44, "blue", ["横向：3 条线 × 每条 3 根 = 9"], size=14)
f.card(340, 154, 428, 44, "green", ["竖向：4 条线 × 每条 2 根 = 8"], size=14)
f.card(340, 208, 428, 44, "slate", ["合计 17 = 5 × 3 + 2；每行 n 个时 5n + 2"], size=14)
f.h = 280
f.save()

# ---------------- L3 ----------------
f = Fig("01-L3-题", W, 0, "长方形点阵的规律", "第 1 组 1 行 3 列，第 2 组 2 行 4 列，第 3 组 3 行 5 列……")
d = 22
X = 60
for n in (1, 2, 3):
    dots(f, X, 112, n, n + 2, d, "blue", r=6)
    f.text(X + (n + 1) * d / 2, 112 + 3 * d + 16, f"第 {n} 组", 13, MUTED)
    X += (n + 2) * d + 50
box(f, X, 100, 110, 80, "slate", rx=10, dash="5 4", fill="#FFFFFF")
f.text(X + 55, 146, "第 4 组？", 14, MUTED, bold=True)
f.card(608, 100, 160, 90, "amber", ["第 n 组有几个点？", "第 20 组呢？"], size=14)
ask(f, 222, "每一组有几行？每行有几个？和组号 n 有什么关系？")
f.save()

f = Fig("01-L3-补一", W, 0, "长方形点阵补成方阵", "以第 3 组为例：把最右边一列移到下面")
d = 30
X, Y = 70, 112
dots(f, X, Y, 3, 5, d, tone_of=lambda i, j: "amber" if j == 4 else "blue", r=8)
f.text(X + 2 * d, Y + 3 * d + 14, "3 行 × 5 列 = 15", 14, INK, bold=True)
f.arrow(X + 5 * d + 10, Y + d, X + 5 * d + 80, Y + d)
X2 = X + 5 * d + 110
dots(f, X2, Y, 4, 4, d, tone_of=lambda i, j: None if (i == 3 and j == 3) else ("amber" if i == 3 else "blue"), r=8)
circle(f, X2 + 3 * d, Y + 3 * d, 8, "red", fill="#FFFFFF", dash="3 2")
f.text(X2 + 1.5 * d, Y + 4 * d + 14, "4 × 4 少一个角 = 15", 14, INK, bold=True)
f.card(560, 108, 208, 100, "green", ["n(n + 2)", "= (n + 1)² − 1"], size=16)
f.h = Y + 4 * d + 44
f.save()

f = Fig("01-L3-误区", W, 0, "只验证前两项不够", "把几个猜出来的式子代入 n = 1、2、3，和实际点数比较")
rows = [["", "n = 1", "n = 2", "n = 3"], ["实际点数", "3", "8", "15"], ["n² + 2", "3", "6 ✗", "11 ✗"],
        ["5n − 2", "3", "8", "13 ✗"], ["n(n + 2)", "3", "8", "15"]]


def t3(r, c):
    if r == 0:
        return "blue"
    if r == 1:
        return "slate"
    if r == 4:
        return "green"
    bad = {(2, 2), (2, 3), (3, 3)}
    return "red" if (r, c) in bad else "white"


table(f, 60, 100, rows, 140, ch=38, first=140, tones=t3)
f.text(60 + 140 + 3 * 140 + 14, 100 + 4 * 38 + 24, "← 从结构写出", 12, T["green"][0], "start", bold=True)
f.h = 100 + 5 * 38 + 28
f.save()

# ---------------- L4 ----------------
f = Fig("01-L4-题", W, 0, "带缺口的地砖区域", "10 行 12 列，中间去掉一个 2 行 3 列的区域")
c = 20
cell_grid(f, 70, 100, 10, 12, c, lambda r, k: None if (r in (4, 5) and 4 <= k <= 6) else "blue")
f.text(70 + 6 * c, 100 + 10 * c + 22, "12 列", 13, MUTED)
f.text(58, 100 + 5 * c + 5, "10 行", 13, MUTED, "end")
f.card(420, 110, 348, 56, "slate", ["缺口完整地在区域内部"], size=14)
f.card(420, 180, 348, 56, "amber", ["还剩多少块？", ], size=15)
ask(f, 336, "整体是什么结构？缺口又是什么结构？")
f.save()

f = Fig("01-L4-误区", W, 0, "两个缺口重叠时不能直接相减", "10 行 12 列，两个 2×3 的缺口有 2 块重叠")
c = 20


def hole(r, k):
    a = r in (3, 4) and 3 <= k <= 5
    b = r in (4, 5) and 4 <= k <= 6
    if a and b:
        return "red"
    if a:
        return "amber"
    if b:
        return "purple"
    return "slate"


cell_grid(f, 70, 100, 10, 12, c, hole, strong=True)
f.card(420, 104, 348, 66, "red", ["120 − 6 − 6 = 108"], head="错：重叠的 2 块被减了两次", size=14)
f.card(420, 184, 348, 66, "green", ["120 − (6 + 6 − 2) = 110"], head="对：缺口合起来只有 10 块", size=14)
f.h = 100 + 10 * c + 28
f.save()

f = Fig("01-L4-线与格", W, 0, "线、点和格的数量不同", "以 3 条横线、4 条竖线为例")
s = 50
X, Y = 90, 110
lines_grid(f, X, Y, 3, 4, s)
dots(f, X, Y, 3, 4, s, "blue", r=6)
for r in range(2):
    for k in range(3):
        f.rect(X + k * s + 6, Y + r * s + 6, s - 12, s - 12, "green", rx=2)
f.card(340, 100, 428, 44, "blue", ["交叉点：3 × 4 = 12"], size=14)
f.card(340, 154, 428, 44, "green", ["小方格：2 × 3 = 6"], size=14)
f.card(340, 208, 428, 44, "slate", ["12 条横线、15 条竖线：交叉点 180，小方格 154"], size=14)
f.h = 280
f.save()

# ---------------- L5 ----------------
f = Fig("01-L5-题", W, 0, "方阵最外一圈有几块？", "以 6 × 6 为例；n × n 时呢？")
c = 34
cell_grid(f, 80, 96, 6, 6, c, lambda r, k: "blue" if r in (0, 5) or k in (0, 5) else "slate", strong=True)
f.card(400, 104, 368, 130, "amber", ["方法一：整体减里面", "方法二：四条边减重复的角", "方法三：上下两边加左右剩下的"], size=14,
       head="用三种方法数")
ask(f, 318, "三种方法数的是同一批方块，结果应该怎样？")
f.save()

f = Fig("01-L5-四段", W, 0, "把一圈分成四段", "每段 n − 1 块，四段互不重叠")
c = 34
tones4 = ["blue", "green", "amber", "purple"]


def seg4(r, k):
    n = 6
    if r == 0 and k < n - 1:
        return tones4[0]
    if k == n - 1 and r < n - 1:
        return tones4[1]
    if r == n - 1 and k > 0:
        return tones4[2]
    if k == 0 and r > 0:
        return tones4[3]
    return "slate"


cell_grid(f, 80, 96, 6, 6, c, seg4, strong=True)
f.card(400, 110, 368, 50, "slate", ["每段 6 − 1 = 5 块"], size=15)
f.card(400, 174, 368, 50, "green", ["4 × 5 = 20；一般为 4(n − 1)"], size=15)
f.h = 96 + 6 * c + 28
f.save()

f = Fig("01-L5-误区", W, 0, "角被数了两次", "6 × 6 方阵：四条边各 6 块，但四个角同时在两条边上")
c = 34


def corner(r, k):
    if (r, k) in [(0, 0), (0, 5), (5, 0), (5, 5)]:
        return "red"
    return "blue" if r in (0, 5) or k in (0, 5) else "slate"


cell_grid(f, 80, 96, 6, 6, c, corner, strong=True)
f.card(400, 100, 368, 56, "red", ["4n = 24：每个角数了两次"], head="错", size=14)
f.card(400, 168, 368, 56, "green", ["4n − 4 = 20"], head="对", size=14)
f.card(400, 236, 368, 56, "amber", ["n = 1 时只有 1 块，4n − 4 = 0 不对"], head="注意范围", size=14)
f.h = 96 + 6 * c + 28 + 10
f.save()

# ---------------- L6 ----------------
f = Fig("01-L6-题", W, 0, "为校园活动安排座位", "8 排，每排 12 座（通道已扣除）；每排还要留 2 个空位")
c = 22
X, Y = 60, 104
for r in range(8):
    for k in range(12):
        x = X + k * c + (30 if k >= 6 else 0)
        f.rect(x, Y + r * c, c - 4, c - 4, "blue", rx=3)
f.text(X + 6 * c + 13, Y + 8 * c + 20, "通道", 12, MUTED)
f.card(420, 104, 348, 50, "slate", ["目标：一共能坐多少人？"], size=15)
f.card(420, 168, 348, 50, "amber", ["约束：每排留 2 个空位"], size=15)
ask(f, 322, "要用到哪些数量？哪些信息可以忽略？")
f.save()

f = Fig("01-L6-两种目标", W, 0, "目标不同，保留的信息不同", "同一个礼堂，两个不同的问题")
cw2 = (W - 64 - 16) / 2
for i, (hd, tone, keep, drop) in enumerate([
        ("目标一：能坐多少人？", "blue", ["排数、每排座位数", "每排要留的空位"], ["椅子颜色", "出口位置"]),
        ("目标二：5 分钟内全部离场", "purple", ["出口数量、通道宽度", "每分钟能通过的人数"], ["椅子颜色", "座位编号"])]):
    x = 32 + i * (cw2 + 16)
    f.pill(x + cw2 / 2, 104, hd, tone, 14, anchor="middle", solid=True)
    f.card(x, 126, cw2, 84, "green", keep, head="保留", size=13)
    f.card(x, 222, cw2, 70, "slate", ["、".join(drop)], head="可以忽略", size=13)
f.h = 222 + 70 + 24
f.save()

# ================= 例子配图：L1 =================
def panel(f, x, y, w, h, head, tone="slate"):
    f.rect(x, y, w, h, "slate", fill="#FFFFFF")
    f.pill(x + 14, y + 22, head, tone, 13)


PW = (W - 64 - 16) / 2

f = Fig("01-L1-例1", W, 0, "6 行 8 列：队伍和地砖是同一个结构", "数总数时，只保留“几行”和“每行几个”")
panel(f, 32, 92, PW, 190, "队伍：6 行，每行 8 人", "blue")
d = 22
dots(f, 32 + (PW - 7 * d) / 2, 140, 6, 8, d, "blue", r=7)
panel(f, 48 + PW, 92, PW, 190, "地砖：6 行，每行 8 块", "green")
c = 22
cell_grid(f, 48 + PW + (PW - 8 * c) / 2, 130, 6, 8, c, lambda r, k: "green", strong=True)
ask(f, 298, "两个都是 6 × 8 = 48：人和地砖不同，行列结构相同。", tag="相同结构")
f.save()

f = Fig("01-L1-例2", W, 0, "鸡蛋盒和电影院：也是行乘列", "左：2 行，每行 5 个；右：12 排，每排 20 个座位")
panel(f, 32, 92, PW, 220, "鸡蛋盒", "amber")
ex = 32 + (PW - 5 * 50) / 2
f.rect(ex - 10, 150, 5 * 50 + 10, 2 * 50 + 10, "amber", rx=10)
for i in range(2):
    for j in range(5):
        f.add(f'<ellipse cx="{ex + 20 + j * 50:.1f}" cy="{180 + i * 50:.1f}" rx="16" ry="20" fill="#FFFFFF" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
f.text(32 + PW / 2, 292, "2 × 5 = 10 个", 15, INK, bold=True)
x0 = 48 + PW
panel(f, x0, 92, PW, 220, "电影院", "purple")
c = 12
sx = x0 + (PW - 20 * c) / 2
f.rect(sx + 30, 126, 20 * c - 60, 8, "slate", rx=4, fill=T["slate"][2])
f.text(sx + 10 * c, 122, "银幕", 11, MUTED)
cell_grid(f, sx, 142, 12, 20, c, lambda r, k: "purple", gap=3, strong=True)
f.text(x0 + PW / 2, 300, "12 × 20 = 240 个", 15, INK, bold=True)
f.h = 312 + 24
f.save()

f = Fig("01-L1-例3", W, 0, "日历：5 行 7 列", "一个月有 31 天，从星期三开始")
cw, chh, X, Y = 52, 34, 48, 96
for k, s_ in enumerate("一二三四五六日"):
    f.rect(X + k * cw, Y, cw - 3, 26, "blue", rx=4)
    f.text(X + k * cw + (cw - 3) / 2, Y + 18, s_, 13, T["blue"][0], bold=True)
for r in range(5):
    for k in range(7):
        n = r * 7 + k - 1
        yy = Y + 30 + r * chh
        if 1 <= n <= 31:
            f.rect(X + k * cw, yy, cw - 3, chh - 3, "slate", rx=4, fill="#FFFFFF")
            f.text(X + k * cw + (cw - 3) / 2, yy + 21, str(n), 13, INK)
        else:
            f.rect(X + k * cw, yy, cw - 3, chh - 3, "slate", rx=4, fill="#FFFFFF", dash="3 3")
f.card(450, 120, 318, 120, "blue", ["5 行 × 7 列 = 35 格", "这个月 31 天，空着 4 格"], head="行列结构", size=14)
f.h = Y + 30 + 5 * chh + 24
f.save()

f = Fig("01-L1-例4", W, 0, "问题变了，要保留的信息也变了", "同一个 6 行 8 列的队伍，红点表示穿红衣服的人")
reds = {(0, 1), (0, 6), (1, 3), (1, 4), (2, 0), (2, 7), (3, 2), (3, 5), (4, 1), (4, 4), (5, 0), (5, 3), (5, 6)}
d = 24
dots(f, 60, 118, 6, 8, d, r=7, tone_of=lambda i, j: "red" if (i, j) in reds else "slate")
cx = 60 + 7 * d + 60
cw2 = W - 32 - cx
f.card(cx, 96, cw2, 80, "green", ["6 × 8 = 48，只看行和列就够"], head="问：一共几个人？", size=14)
f.card(cx, 190, cw2, 80, "red", ["行和列帮不上忙，要一个个看颜色：13 人"], head="问：几个人穿红衣服？", size=14)
f.h = 290
f.save()

# ================= 例子配图：L2 =================
f = Fig("01-L2-例1", W, 0, "拼桌子：每多 1 张只多 2 人", "正方形桌子每边坐 1 人；红色虚线是拼在一起、坐不了人的边")
s = 44
TY = 150
for g, (x0, n) in enumerate([(84, 1), (230, 2), (420, 3)]):
    for i in range(n):
        box(f, x0 + i * s, TY, s, s, "amber", rx=2)
        circle(f, x0 + i * s + s / 2, TY - 16, 8, "blue", solid=True)
        circle(f, x0 + i * s + s / 2, TY + s + 16, 8, "blue", solid=True)
        if i:
            line(f, x0 + i * s, TY + 3, x0 + i * s, TY + s - 3, T["red"][0], 3, "4 3")
    circle(f, x0 - 16, TY + s / 2, 8, "blue", solid=True)
    circle(f, x0 + n * s + 16, TY + s / 2, 8, "blue", solid=True)
    f.text(x0 + n * s / 2, TY + s + 56, f"{n} 张：{2 * n + 2} 人", 15, INK, bold=True)
f.card(600, 104, 168, 136, "blue", ["上下各 n 人", "两头各 1 人", "共 2n + 2 人"], head="n 张一排", size=14)
ask(f, 266, "每多 1 张桌子：上面多 1 人，下面多 1 人，两头不变。", tag="为什么")
f.save()

f = Fig("01-L2-例2", W, 0, "种树：棵数 = 段数 + 1", "20 米长的小路，每隔 5 米种一棵，两头都种")
X0, X1, Y = 100, 700, 190
line(f, X0, Y, X1, Y, MUTED, 3)
for i in range(5):
    x = X0 + i * 150
    f.rect(x - 4, Y - 34, 8, 34, "amber", rx=2, fill=T["amber"][0], stroke=T["amber"][0])
    circle(f, x, Y - 48, 20, "green", solid=True)
    f.text(x, Y - 43, str(i + 1), 14, "#FFFFFF", bold=True)
    line(f, x, Y - 5, x, Y + 5, MUTED)
    f.text(x, Y + 24, f"{i * 5} 米", 12, MUTED)
for i in range(4):
    x = X0 + i * 150 + 75
    f.pill(x, Y - 16, f"第 {i + 1} 段", "amber", 12, anchor="middle")
ask(f, 240, "4 段，5 棵：第 1 棵之后，每一段的末端配 1 棵，所以多出 1 棵。", tag="结构")
f.save()

f = Fig("01-L2-例3", W, 0, "前几项也会骗人", "圆上取几个点，两两连线，最多把圆分成几块？")
import math as _m
sets = [[90, 270], [90, 210, 330], [45, 135, 225, 315], [90, 162, 234, 306, 18], [10, 70, 140, 175, 250, 300]]
counts = [2, 4, 8, 16, 31]
R, CY = 50, 160
for i, (angs, cnt) in enumerate(zip(sets, counts)):
    cx = 104 + i * 148
    last = i == 4
    tone = "red" if last else "blue"
    circle(f, cx, CY, R, tone, fill="#FFFFFF", sw=2)
    pts = [(cx + R * _m.cos(_m.radians(a)), CY - R * _m.sin(_m.radians(a))) for a in angs]
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            line(f, pts[a][0], pts[a][1], pts[b][0], pts[b][1], T[tone][0], 1.2)
    for p in pts:
        circle(f, p[0], p[1], 4, tone, solid=True)
    f.text(cx, CY + R + 26, f"{len(angs)} 个点", 13, MUTED)
    f.text(cx, CY + R + 52, f"{cnt} 块", 17, T[tone][0], bold=True)
f.text(104 + 4 * 148, CY + R + 74, "不是 32", 13, T["red"][0], bold=True)
ask(f, 304, "2、4、8、16 像是每次翻倍，第 6 个点却只有 31 块：猜想要用结构说明。", tag="注意")
f.save()

# ================= 例子配图：L3 =================
f = Fig("01-L3-例1", W, 0, "方阵的两条对角线：2n − 1 个点", "n 是奇数时，正中间的点被两条对角线共用（红点）")
d = 22
xs = [60, 200, 384]
for X, n in zip(xs, [3, 5, 7]):
    c = (n - 1) // 2
    def tone_of(i, j, n=n, c=c):
        if i == c and j == c:
            return "red"
        if i == j or i + j == n - 1:
            return "blue"
        return "slate"
    Y = 104 + (7 - n) * d / 2
    for i in range(n):
        for j in range(n):
            t = tone_of(i, j)
            circle(f, X + j * d, Y + i * d, 7 if t != "slate" else 4, t, solid=(t != "slate"), fill=None if t != "slate" else "#FFFFFF")
    f.text(X + (n - 1) * d / 2, 104 + 7 * d + 16, f"n = {n}：{2 * n - 1} 个", 15, INK, bold=True)
f.card(588, 100, 180, 150, "blue", ["每条 n 个", "中心算了两次", "共 2n − 1 个"], head="结构", size=14)
ask(f, 296, "反过来：共 25 个点时，2n − 1 = 25，n = 13。", tag="反求")
f.save()

f = Fig("01-L3-例2", W, 0, "座位编号：8(r − 1) + c", "每排 8 个座位，从第 1 排开始按顺序编号")
cw, ch, X, Y = 40, 30, 96, 96
for r in range(6):
    f.text(X - 12, Y + r * ch + 20, f"第 {r + 1} 排", 12, MUTED, "end")
    for c in range(8):
        n = r * 8 + c + 1
        if n == 21:
            tone = "green"
        elif n == 45:
            tone = "red"
        elif r < 5:
            tone = "blue"
        else:
            tone = "slate"
        f.rect(X + c * cw, Y + r * ch, cw - 4, ch - 4, tone, rx=4, fill=None if tone != "slate" else "#FFFFFF")
        f.text(X + c * cw + (cw - 4) / 2, Y + r * ch + 18, str(n), 12, INK, bold=(n in (21, 45)))
f.add(f'<path d="M{X + 8 * cw + 4},{Y} h8 v{5 * ch - 4} h-8" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
f.text(X + 8 * cw + 18, Y + 2.5 * ch + 4, "前 5 排坐满：40 个", 12, T["blue"][0], "start", bold=True)
f.card(566, 96, 202, 78, "green", ["8 × 2 + 5 = 21"], head="第 3 排第 5 个", size=14)
f.card(566, 186, 202, 78, "red", ["45 = 8 × 5 + 5", "第 6 排第 5 个"], head="45 号在哪里", size=14)
f.h = Y + 6 * ch + 24
f.save()

# ================= 例子配图：L4 =================
f = Fig("01-L4-例1", W, 0, "用掉两个角的贴纸", "6 行 8 列，左上角用掉 2 × 3，右下角用掉 1 × 4，两处不重叠")
c, X, Y = 34, 60, 100
def gone(r, k):
    return (r < 2 and k < 3) or (r == 5 and k >= 4)
cell_grid(f, X, Y, 6, 8, c, lambda r, k: None if gone(r, k) else "blue", strong=True)
for r, s_ in [(0, "5"), (1, "5"), (2, "8"), (3, "8"), (4, "8"), (5, "4")]:
    f.text(X + 8 * c + 14, Y + r * c + 22, s_, 13, T["blue"][0], "start", bold=True)
f.text(X + 8 * c + 14, Y - 10, "每行", 11, MUTED, "start")
f.card(430, 100, 338, 86, "green", ["6 × 8 − 2 × 3 − 1 × 4", "= 48 − 6 − 4 = 38"], head="整体减缺口", size=14)
f.card(430, 198, 338, 86, "blue", ["5 + 5 + 8 + 8 + 8 + 4 = 38"], head="按行核对", size=14)
f.h = Y + 6 * c + 24
f.save()

f = Fig("01-L4-例2", W, 0, "箱子堆三层：行 × 列 × 层", "每层 4 行 5 列；平面模型多了一个“层”")
c = 28
ox = 26
for L in range(2, -1, -1):
    X0 = 70 + L * ox
    Y0 = 120 + (2 - L) * 54
    for r in range(4):
        for k in range(5):
            f.rect(X0 + k * c, Y0 + r * 10, c - 3, 9, ["blue", "green", "amber"][L], rx=2, stroke=T[["blue", "green", "amber"][L]][0])
    f.text(X0 + 5 * c + 12, Y0 + 26, ["下层", "中层", "上层"][L] + "：4 × 5 = 20", 13, T[["blue", "green", "amber"][L]][0], "start", bold=True)
f.card(470, 110, 298, 120, "blue", ["一层：4 × 5 = 20 个", "三层：3 × 20 = 60 个", "也就是 3 × 4 × 5"], head="结构还在，多乘一个数", size=14)
f.h = 120 + 2 * 54 + 40 + 24
f.save()

f = Fig("01-L4-例3", W, 0, "每排不一样多：先拼成长方形", "第 1 排 10 座，往后每排多 2 座，共 6 排")
c, X, Y = 14, 60, 104
for r in range(6):
    n = 10 + 2 * r
    for k in range(30):
        tone = "blue" if k < n else "amber"
        f.rect(X + k * c, Y + r * 24, c - 3, 18, tone, rx=2, stroke=T[tone][0])
    f.text(X - 10, Y + r * 24 + 14, str(n), 12, T["blue"][0], "end", bold=True)
    f.text(X + 30 * c + 10, Y + r * 24 + 14, str(30 - n), 12, T["amber"][0], "start", bold=True)
f.text(X + 5 * c, Y - 10, "原来的看台", 12, T["blue"][0], bold=True)
f.text(X + 25 * c, Y - 10, "倒过来的一份", 12, T["amber"][0], bold=True)
f.card(560, 104, 208, 140, "green", ["每排 10 + 20 = 30", "长方形 6 × 30 = 180", "看台是一半：90 座"], head="补成长方形", size=14)
f.h = Y + 6 * 24 + 24
f.save()

# ================= 例子配图：L5 =================
f = Fig("01-L5-例1", W, 0, "5 × 5 方阵的一个“L”角：三种数法", "最左一列和最下一行涂色，一共几个？")
pw = (W - 64 - 32) / 3
d = 22
heads = [("一列 + 一行 − 角", "5 + 5 − 1 = 9"), ("一列 + 一行去掉角", "5 + 4 = 9"), ("整体 − 右上角", "25 − 16 = 9")]
for m, (hd, eq) in enumerate(heads):
    x0 = 32 + m * (pw + 16)
    f.rect(x0, 92, pw, 220, "slate", fill="#FFFFFF")
    f.text(x0 + pw / 2, 116, hd, 14, INK, bold=True)
    X = x0 + (pw - 4 * d) / 2
    for i in range(5):
        for j in range(5):
            inL = (j == 0 or i == 4)
            if m == 0:
                t = "red" if (i == 4 and j == 0) else ("blue" if j == 0 else ("green" if i == 4 else None))
            elif m == 1:
                t = "blue" if j == 0 else ("green" if i == 4 else None)
            else:
                t = "blue" if inL else "slate"
            if t is None:
                circle(f, X + j * d, 140 + i * d, 4, "slate", fill="#FFFFFF")
            elif m == 2 and t == "slate":
                circle(f, X + j * d, 140 + i * d, 7, "slate", fill=T["slate"][2])
            else:
                circle(f, X + j * d, 140 + i * d, 7, t, solid=True)
    f.text(x0 + pw / 2, 290, eq, 16, INK, bold=True)
ask(f, 330, "换成 n × n：2n − 1、n + (n − 1)、n² − (n − 1)²，数的是同一批点。", tag="三个式子")
f.save()

f = Fig("01-L5-例2", W, 0, "三角形点阵的三条边：三种数法", "每条边 5 个点；三个角上的点各属于两条边")
import math as _m2
pw = (W - 64 - 32) / 3
heads = [("3 × 5 − 3 = 12", "三条边相加，减去三个角"), ("3 × 4 = 12", "每条边只数去掉一端的 4 个"), ("5 + 4 + 3 = 12", "第三条边只剩中间 3 个")]
for m, (eq, note) in enumerate(heads):
    x0 = 32 + m * (pw + 16)
    f.rect(x0, 92, pw, 220, "slate", fill="#FFFFFF")
    A = (x0 + pw / 2, 112)
    B = (x0 + pw / 2 - 80, 112 + 138)
    C = (x0 + pw / 2 + 80, 112 + 138)
    edges = [(A, B), (B, C), (C, A)]
    tones = ["blue", "green", "amber"]
    for e, (P, Q) in enumerate(edges):
        line(f, P[0], P[1], Q[0], Q[1], T["slate"][2], 2)
    for e, (P, Q) in enumerate(edges):
        for k in range(5):
            x = P[0] + (Q[0] - P[0]) * k / 4
            y = P[1] + (Q[1] - P[1]) * k / 4
            corner = k in (0, 4)
            if m == 0:
                t = "red" if corner else tones[e]
            elif m == 1:
                t = tones[e] if k < 4 else None
            else:
                t = tones[e] if (e == 0 or (e == 1 and k > 0) or (e == 2 and 0 < k < 4)) else None
            if t:
                circle(f, x, y, 7, t, solid=True)
    f.text(x0 + pw / 2, 280, eq, 16, INK, bold=True)
    f.text(x0 + pw / 2, 302, note, 12, MUTED, maxw=pw - 12)
ask(f, 330, "每条边 n 个点时：3n − 3 = 3(n − 1) = n + (n − 1) + (n − 2)。", tag="三个式子")
f.save()

f = Fig("01-L5-例3", W, 0, "5 个人两两握手：两种数法", "每条线代表一次握手")
cx, cy, R = 170, 210, 100
pts = [(cx + R * _m2.cos(_m2.radians(90 + 72 * k)), cy - R * _m2.sin(_m2.radians(90 + 72 * k))) for k in range(5)]
for a in range(5):
    for b in range(a + 1, 5):
        line(f, pts[a][0], pts[a][1], pts[b][0], pts[b][1], T["blue"][0], 1.5)
for k, p in enumerate(pts):
    circle(f, p[0], p[1], 15, "amber", solid=True)
    f.text(p[0], p[1] + 5, "ABCDE"[k], 13, "#FFFFFF", bold=True)
f.card(330, 100, 438, 96, "blue", ["每人和另外 4 人握手：5 × 4 = 20", "每次握手被两个人各数一次：20 ÷ 2 = 10"], head="数法一：按人数", size=14)
f.card(330, 210, 438, 96, "green", ["A 握 4 次，B 再握 3 次，C 再握 2 次，D 再握 1 次", "4 + 3 + 2 + 1 = 10"], head="数法二：一个个往后数", size=14)
f.h = 330
f.save()

# ================= 例子配图：L6 =================
f = Fig("01-L6-例1", W, 0, "同一次春游，两个目标", "全班 45 人；目标不同，保留的信息不同")
f.pill(W / 2, 104, "全班 45 人去春游", "slate", 15, anchor="middle", solid=True)
cw2 = (W - 64 - 16) / 2
for i, (hd, tone, keep, calc) in enumerate([
        ("目标一：租几辆车？", "blue", ["人数 45", "每辆车 20 座"], ["45 ÷ 20 = 2.25", "要租 3 辆"]),
        ("目标二：买多少瓶水？", "purple", ["人数 45", "每人 2 瓶"], ["45 × 2 = 90", "买 90 瓶"])]):
    x = 32 + i * (cw2 + 16)
    f.arrow(W / 2, 120, x + cw2 / 2, 140)
    f.pill(x + cw2 / 2, 158, hd, tone, 14, anchor="middle", solid=True)
    f.card(x, 180, cw2 / 2 - 6, 90, "green", keep, head="保留", size=13)
    f.card(x + cw2 / 2 + 6, 180, cw2 / 2 - 6, 90, tone, calc, head="计算", size=13)
ask(f, 288, "身高、衣服颜色：两个目标都用不上，可以忽略。", tag="忽略")
f.save()

f = Fig("01-L6-例2", W, 0, "铺地砖：走完抽象的五步", "房间长 4 米、宽 3 米，地砖边长 0.5 米")
c, X, Y = 24, 48, 104
cell_grid(f, X, Y, 6, 8, c, lambda r, k: "amber", strong=True)
f.text(X + 4 * c, Y + 6 * c + 22, "4 米：8 块", 13, INK, bold=True)
f.text(X - 10, Y + 3 * c + 5, "3 米", 13, INK, "end", bold=True)
f.text(X - 10, Y + 3 * c + 22, "6 块", 13, INK, "end", bold=True)
steps = [("确定目标", "买多少块地砖"), ("选取变量", "长 4、宽 3、砖边 0.5"), ("建立关系", "8 × 6 = 48 块"),
         ("检查假设", "边角切割会有损坏"), ("修正模型", "多买约 5%：48 × 1.05 = 50.4，买 51 块")]
for k, (a, b) in enumerate(steps):
    y = 96 + k * 44
    f.badge(282, y + 16, str(k + 1), "blue")
    f.text(302, y + 21, a, 14, T["blue"][0], "start", bold=True)
    f.text(380, y + 21, b, 14, INK, "start", maxw=W - 32 - 380)
f.h = 96 + 5 * 44 + 20
f.save()

print("done")
