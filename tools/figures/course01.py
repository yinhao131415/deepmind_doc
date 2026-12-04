"""精讲课 01 抽象思维：题图、推导图、误区图和变式图。

在仓库根目录运行：python3 tools/figures/course01.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line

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

print("done")
