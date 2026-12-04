"""精讲课 02 逻辑推理：题图、误区图和解析图。

在仓库根目录运行：python3 tools/figures/course02.py
"""
import math
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, chain

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


def ellipse(f, cx, cy, rx, ry, tone, fill=None):
    fg, bg, bd = T[tone]
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill or bg}" stroke="{fg}" stroke-width="1.5"/>')


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def lines_through(f, cx, cy, dirs, L=150, color=INK):
    for d in dirs:
        x1, y1 = pt(cx, cy, L, d)
        x2, y2 = pt(cx, cy, L, d + 180)
        line(f, x1, y1, x2, y2, color, 2)
    circle(f, cx, cy, 3.5, "slate", solid=True)


def angle_label(f, cx, cy, a1, a2, s, tone="blue", r=62, arc=26):
    """在射线 a1 到 a2（逆时针）之间画弧并标注。"""
    x1, y1 = pt(cx, cy, arc, a1)
    x2, y2 = pt(cx, cy, arc, a2)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    f.add(f'<path d="M{x1:.1f},{y1:.1f} A{arc},{arc} 0 {large},0 {x2:.1f},{y2:.1f}" fill="none" stroke="{T[tone][0]}" stroke-width="1.5"/>')
    lx, ly = pt(cx, cy, r, (a1 + a2) / 2)
    f.text(lx, ly + 5, s, 15, T[tone][0], bold=True)


# ---------------- L1 ----------------
# ---------------- L2 ----------------
f = Fig("02-L2-题", W, 0, "几个例子能说明“所有”吗", "下面三个例子都对；要说明的是“任意两个偶数”")
for i, s in enumerate(["2 + 4 = 6", "4 + 6 = 10", "8 + 10 = 18", "……"]):
    f.card(32 + i * 190, 100, 170, 56, "green" if i < 3 else "slate", [s], size=16)
f.card(120, 182, 560, 66, "amber", ["偶数有无穷多个，一个个试永远试不完", "怎样写才能代表“任意一个偶数”？"], size=14)
ask(f, 270, "举例能提出猜想；要说明“所有”，还需要什么？")
f.save()

f = Fig("02-L2-误区", W, 0, "前 40 个都对，第 41 个错了", "n² + n + 41：从 n = 0 开始逐个检验")
rows = [("0", "41", "质数"), ("1", "43", "质数"), ("2", "47", "质数"), ("3", "53", "质数"), ("…", "…", "…"),
        ("39", "1601", "质数"), ("40", "1681 = 41 × 41", "不是质数")]
cw, ch, X, Y = 180, 32, 130, 92
for c, hd in enumerate(["n", "n² + n + 41", "是不是质数"]):
    f.rect(X + c * cw, Y, cw, ch, "blue", rx=0)
    f.text(X + c * cw + cw / 2, Y + 21, hd, 13, INK, bold=True)
for r, row in enumerate(rows):
    tone = "red" if r == 6 else "slate"
    for c, s in enumerate(row):
        f.rect(X + c * cw, Y + (r + 1) * ch, cw, ch, tone, rx=0, fill=None if tone == "red" else "#FFFFFF")
        col = T["red"][0] if r == 6 else (T["green"][0] if c == 2 and s == "质数" else INK)
        f.text(X + c * cw + cw / 2, Y + (r + 1) * ch + 21, s, 13, col, bold=(r == 6))
ask(f, Y + 8 * ch + 16, "例子再多，也不能代替证明；一个反例就能推翻。", tag="记住")
f.save()

f = Fig("02-L2-两位数", W, 0, "交换数字后的差是 9 的倍数", "一根长条表示 10，一个小方块表示 1")


def number_blocks(f, x, y, tens, ones, tone):
    for i in range(tens):
        f.rect(x + i * 16, y, 12, 80, tone, rx=2, fill=T[tone][2])
    for j in range(ones):
        r, c = divmod(j, 3)
        f.rect(x + tens * 16 + 8 + c * 12, y + 80 - 12 - r * 12, 10, 10, tone, rx=1, fill=T[tone][0])


number_blocks(f, 60, 110, 7, 3, "blue")
f.text(130, 214, "73 = 7 个十 + 3 个一", 13, INK, bold=True)
number_blocks(f, 300, 110, 3, 7, "green")
f.text(360, 214, "37 = 3 个十 + 7 个一", 13, INK, bold=True)
f.card(500, 100, 268, 64, "slate", ["73 − 37 = 36 = 9 × 4"], size=15)
f.card(500, 176, 268, 64, "green", ["(10a + b) − (10b + a)", "= 9a − 9b = 9(a − b)"], size=14)
ask(f, 256, "每个“十”换成“一”时少了 9，所以差一定是 9 的倍数。", tag="理解")
f.save()

# ---------------- L3 ----------------
f = Fig("02-L3-题", W, 0, "两条直线相交成四个角", "相邻的两个角分别是 3x 和 2x；另外两个角未知")
cx, cy = 260, 230
lines_through(f, cx, cy, [0, 72], L=130)
angle_label(f, cx, cy, 0, 72, "2x", "blue")
angle_label(f, cx, cy, 72, 180, "3x", "green")
angle_label(f, cx, cy, 180, 252, "?", "slate")
angle_label(f, cx, cy, 252, 360, "?", "slate")
f.card(470, 130, 298, 150, "slate", ["3x 和 2x 相邻", "求四个角各是多少度", "每一步写出依据"], head="任务", size=14)
f.h = 390
f.save()

f = Fig("02-L3-误区", W, 0, "邻补角和对顶角不要混淆", "有公共边的是邻补角，相对的是对顶角")
cx, cy = 230, 225
lines_through(f, cx, cy, [20, 120], L=125)
angle_label(f, cx, cy, 20, 120, "∠1", "blue")
angle_label(f, cx, cy, 120, 200, "∠2", "green")
angle_label(f, cx, cy, 200, 300, "∠3", "blue")
angle_label(f, cx, cy, 300, 380, "∠4", "green")
f.card(440, 96, 328, 80, "red", ["∠1 = ∠2（对顶角相等）", "∠1 和 ∠2 相邻，不是对顶角"], head="错误", size=13)
f.card(440, 188, 328, 100, "green", ["∠1 + ∠2 = 180°（邻补角互补）", "∠1 = ∠3，∠2 = ∠4（对顶角相等）"], head="正确", size=13)
f.h = 360
f.save()

f = Fig("02-L3-三线", W, 0, "三条直线交于一点", "∠1、∠2、∠3 依次相邻")
cx, cy = 300, 220
lines_through(f, cx, cy, [0, 30, 80], L=170)
angle_label(f, cx, cy, 0, 30, "∠1", "blue", r=96, arc=60)
angle_label(f, cx, cy, 30, 80, "∠2", "green", r=80, arc=40)
angle_label(f, cx, cy, 80, 180, "∠3", "amber", r=70, arc=30)
f.card(560, 120, 208, 110, "slate", ["∠1 = 30°", "∠2 = 50°", "∠3 = ?"], size=15)
f.text(cx + 8, cy + 24, "O", 14, INK, "start", bold=True)
f.h = 330
f.save()

# ---------------- L4 ----------------
f = Fig("02-L4-题", W, 0, "检验一个“所有”的说法", "说法：两个数的乘积为正，那么这两个数都是正数")
f.card(32, 96, 352, 60, "blue", ["乘积为正"], head="条件", size=14)
f.card(416, 96, 352, 60, "green", ["两个数都是正数"], head="结论", size=14)
x = 40
f.text(x, 196, "试一试：", 14, INK, "start", bold=True)
x += 80
for s in ["正数", "负数", "0", "分数"]:
    x += f.pill(x, 192, s, "amber", 13) + 12
f.card(32, 224, W - 64, 48, "slate", ["找到一组满足条件、但不满足结论的数，并检查它真的满足条件"], size=14)
ask(f, 290, "只试正数会发现问题吗？每个数都可以换成不同类型的数试试。")
f.save()

f = Fig("02-L4-误区", W, 0, "无效的反例与有效的反例", "说法：如果 a > b，那么 a² > b²")
cw2 = (W - 64 - 16) / 2
for i, (hd, tone, a, b, c1, c2, verdict) in enumerate([
        ("a = 1，b = 2", "red", 1, 2, "条件 1 > 2？ 不满足", "结论不用看了", "无效：没有满足条件"),
        ("a = 1，b = −2", "green", 1, -2, "条件 1 > −2？ 满足", "结论 1 > 4？ 不成立", "有效反例：说法被推翻")]):
    x0 = 32 + i * (cw2 + 16)
    f.rect(x0, 92, cw2, 220, tone)
    f.pill(x0 + cw2 / 2, 114, hd, tone, 14, anchor="middle", solid=True)
    f.text(x0 + cw2 / 2, 164, c1, 15, INK, bold=True)
    f.text(x0 + cw2 / 2, 204, c2, 15, INK, bold=True)
    f.text(x0 + cw2 / 2, 260, verdict, 15, T[tone][0], bold=True)
ask(f, 330, "先检查例子是否满足条件，再看结论是否成立。", tag="记住")
f.save()

f = Fig("02-L4-周长面积", W, 0, "周长大的面积反而小", "每格代表 1 个单位")
s = 22
box(f, 60, 130, 10 * s, 1 * s, "blue", rx=0)
for i in range(1, 10):
    line(f, 60 + i * s, 130, 60 + i * s, 130 + s, T["blue"][2], 1)
f.text(60 + 5 * s, 120, "1 × 10", 14, T["blue"][0], bold=True)
f.text(60 + 5 * s, 190, "周长 22，面积 10", 14, INK, bold=True)
box(f, 420, 100, 4 * s, 4 * s, "green", rx=0)
for i in range(1, 4):
    line(f, 420 + i * s, 100, 420 + i * s, 100 + 4 * s, T["green"][2], 1)
    line(f, 420, 100 + i * s, 420 + 4 * s, 100 + i * s, T["green"][2], 1)
f.text(420 + 2 * s, 92, "4 × 4", 14, T["green"][0], bold=True)
f.text(420 + 2 * s, 216, "周长 16，面积 16", 14, INK, bold=True)
ask(f, 240, "周长 22 > 16，面积却是 10 < 16：一个反例就推翻了说法。", tag="结论")
f.save()

# ---------------- L5 ----------------
f = Fig("02-L5-题", W, 0, "从平方的奇偶倒推整数的奇偶", "已知 n² 是奇数，要证明 n 是奇数")
f.card(32, 96, 300, 60, "blue", ["n² 是奇数"], head="已知", size=15)
f.arrow(340, 126, 460, 126)
f.label(400, 110, "?", 14, INK)
f.card(468, 96, 300, 60, "green", ["n 是奇数"], head="要证明", size=15)
cw2 = (W - 64 - 16) / 2
f.card(32, 182, cw2, 74, "slate", ["整数分成哪几类？", "每一类的平方是什么？"], head="试试分类讨论", size=13)
f.card(48 + cw2, 182, cw2, 74, "slate", ["如果 n 不是奇数，", "会发生什么？"], head="试试反证法", size=13)
ask(f, 276, "从 n² 往回推 n 不好下手，从 n 往前算 n² 容易吗？")
f.save()

f = Fig("02-L5-误区", W, 0, "反证法的第一步：写对结论的反面", "反面要把“结论不成立”的所有情况都包括进去")
rows = [("n 是奇数", "n 是偶数", "n 是负数"), ("两个数都是正数", "至少有一个不是正数", "两个数都是负数"),
        ("至少有一个是 0", "一个 0 也没有", "全都是 0")]
cw, ch, X, Y = (W - 64 - 12) / 3, 44, 32, 92
for c, (hd, tone) in enumerate([("要证明的结论", "blue"), ("正确的反面", "green"), ("常见的错误写法", "red")]):
    f.rect(X + c * cw + c * 6, Y, cw, ch, tone, rx=6)
    f.text(X + c * (cw + 6) + cw / 2, Y + 28, hd, 14, T[tone][0], bold=True)
for r, row in enumerate(rows):
    for c, s in enumerate(row):
        f.rect(X + c * (cw + 6), Y + (r + 1) * (ch + 6), cw, ch, "slate", rx=6, fill="#FFFFFF")
        f.text(X + c * (cw + 6) + cw / 2, Y + (r + 1) * (ch + 6) + 28, s, 14, INK)
f.h = Y + 4 * (ch + 6) + 24
f.save()

f = Fig("02-L5-余数", W, 0, "按除以 3 的余数分三类", "每个整数恰好属于其中一类，不重不漏")
items = [("余数 0：n = 3k", ["n² = 9k²", "能被 3 整除"], "green"),
         ("余数 1：n = 3k + 1", ["n² = 9k² + 6k + 1", "除以 3 余 1"], "slate"),
         ("余数 2：n = 3k + 2", ["n² = 9k² + 12k + 4", "除以 3 余 1"], "slate")]
cw3 = (W - 64 - 32) / 3
for i, (hd, ls, tone) in enumerate(items):
    f.card(32 + i * (cw3 + 16), 96, cw3, 100, tone, ls, head=hd, size=13)
ask(f, 216, "只有余数为 0 时平方才能被 3 整除，所以 n 能被 3 整除。", tag="结论")
f.save()

# ---------------- L6 ----------------
f = Fig("02-L6-题", W, 0, "一次提高能说明什么", "分清看到的事实和别人下的结论")
f.card(32, 96, 352, 84, "blue", ["小明用了一种新的学习方法", "这次测验成绩提高了"], head="看到的事实", size=14)
f.card(416, 96, 352, 84, "red", ["这种方法对所有人都有效"], head="有人下的结论", size=14)
f.card(160, 204, 480, 56, "amber", ["证据够支持这个结论吗？"], size=15)
ask(f, 280, "结论说的是“所有人”，证据有几个人、几次？")
f.save()

f = Fig("02-L6-证据强度", W, 0, "证据从弱到强", "生活中的结论要和证据的强度相匹配；数学命题需要证明")
steps = [("一个案例", "只能说“这一次发生了”", "red"), ("多个案例", "可能有规律，但原因不确定", "amber"),
         ("有对照的比较", "其他条件相近，只差一个因素", "blue"), ("数学证明", "对所有对象都成立", "green")]
sw_ = (W - 64 - 3 * 12) / 4
for i, (hd, s, tone) in enumerate(steps):
    x = 32 + i * (sw_ + 12)
    y = 236 - i * 36
    f.rect(x, y, sw_, 300 - y, tone)
    f.text(x + sw_ / 2, y + 28, hd, 15, T[tone][0], bold=True)
    f.text(x + sw_ / 2, y + 54, s, 11, INK, maxw=sw_ - 12)
f.arrow(40, 316, W - 40, 316, color=MUTED)
f.text(W - 40, 340, "证据越强，能支持的结论越大", 12, MUTED, "end")
f.h = 360
f.save()

# ================= 例子配图：L1 =================
def nested(f, outer, inner, ocx, ocy, orx, ory, icx, icy, irx, iry):
    ellipse(f, ocx, ocy, orx, ory, "blue")
    ellipse(f, icx, icy, irx, iry, "green")
    f.text(ocx + orx * 0.45, ocy - ory + 30, outer, 15, T["blue"][0], bold=True)
    f.text(icx, icy - iry + 24, inner, 14, T["green"][0], bold=True)


def side(f, y, good, bad, x=520):
    w = W - 32 - x
    f.card(x, y, w, 70, "green", [good], head="正着推：成立", size=14)
    f.card(x, y + 82, w, 84, "red", bad, head="反过来：不一定", size=14)


f = Fig("02-L1-例1", W, 0, "正方形都在长方形里面", "大圈：所有长方形；小圈：所有正方形")
nested(f, "长方形", "正方形", 260, 200, 230, 100, 160, 212, 92, 62)
box(f, 140, 196, 40, 40, "green", rx=2)
box(f, 300, 192, 96, 48, "blue", rx=2)
f.text(348, 262, "长 4、宽 2", 13, T["blue"][0], bold=True)
side(f, 112, "是正方形 → 一定是长方形", ["是长方形 → 是正方形？", "反例：长 4、宽 2"])
f.h = 324
f.save()

f = Fig("02-L1-例2", W, 0, "下雨会让地面湿，地面湿不一定是下雨", "大圈：地面湿的情况；小圈：下雨的情况")
nested(f, "地面湿", "下雨了", 260, 200, 230, 100, 170, 212, 100, 62)
f.pill(170, 230, "雨后的马路", "green", 13, anchor="middle")
f.pill(380, 218, "洒水车开过", "blue", 13, anchor="middle")
side(f, 112, "下雨了 → 地面湿", ["地面湿 → 下雨了？", "可能是洒水车开过"])
f.h = 324
f.save()

f = Fig("02-L1-例3", W, 0, "能被 4 整除的数，都在偶数里面", "1 到 12 中：大圈是偶数，小圈是能被 4 整除的数")
nested(f, "偶数", "能被 4 整除", 260, 200, 230, 100, 165, 212, 100, 62)
for x, n in [(125, "4"), (165, "8"), (205, "12")]:
    circle(f, x, 236, 15, "green", solid=True)
    f.text(x, 241, n, 13, "#FFFFFF", bold=True)
for x, n, t in [(330, "2", "blue"), (380, "6", "red"), (430, "10", "blue")]:
    circle(f, x, 222, 15, t, solid=True)
    f.text(x, 227, n, 13, "#FFFFFF", bold=True)
f.text(380, 256, "反例", 12, T["red"][0], bold=True)
f.text(260, 320, "圈外：1、3、5、7、9、11（奇数）", 13, MUTED)
side(f, 112, "能被 4 整除 → 一定是偶数", ["是偶数 → 能被 4 整除？", "反例：6"])
f.h = 340
f.save()

f = Fig("02-L1-例4", W, 0, "进场的人一定买了票", "大圈：买了票的人；小圈：进场的人")
nested(f, "买了票", "进场了", 260, 200, 230, 100, 170, 212, 100, 62)
for x in (140, 200):
    circle(f, x, 232, 12, "green", solid=True)
for x in (350, 410):
    circle(f, x, 222, 12, "blue", solid=True)
f.text(380, 254, "买了票，没来", 13, T["blue"][0], bold=True)
side(f, 112, "进场了 → 一定买了票", ["买了票 → 进场了？", "他可能没来"])
f.h = 324
f.save()

# ================= 例子配图：L2 =================
def pairs(f, x, y, n, d=24, tone="blue", extra="red"):
    """把 n 个点两个一列排开，单出来的点用另一种颜色。返回宽度。"""
    cols = (n + 1) // 2
    for k in range(n):
        c, r = k // 2, k % 2
        t = extra if (n % 2 == 1 and k == n - 1) else tone
        circle(f, x + c * d, y + r * d, 8, t, solid=True)
    return (cols - 1) * d


f = Fig("02-L2-例1", W, 0, "两个奇数相加，多出来的两个 1 凑成一对", "两个点一列；奇数总会单出一个（红点）")
Y = 130
x = 60
w = pairs(f, x, Y, 7)
f.text(x + w / 2, Y + 66, "7 = 2×3 + 1", 15, INK, bold=True)
f.text(x + w + 50, Y + 18, "+", 24, INK, bold=True)
x2 = x + w + 90
w2 = pairs(f, x2, Y, 5)
f.text(x2 + w2 / 2, Y + 66, "5 = 2×2 + 1", 15, INK, bold=True)
f.text(x2 + w2 + 50, Y + 18, "=", 24, INK, bold=True)
x3 = x2 + w2 + 90
for k in range(10):
    circle(f, x3 + (k // 2) * 24, Y + (k % 2) * 24, 8, "blue", solid=True)
circle(f, x3 + 5 * 24, Y, 8, "red", solid=True)
circle(f, x3 + 5 * 24, Y + 24, 8, "red", solid=True)
f.text(x3 + 60, Y + 66, "12 = 2×6", 15, INK, bold=True)
ask(f, 230, "一般地：(2a+1) + (2b+1) = 2a + 2b + 2 = 2(a+b+1)，是偶数。", tag="用字母")
f.save()

f = Fig("02-L2-例2", W, 0, "47 − (4 + 7)：每个十拿走 1，剩下 9", "蓝色每条是一个 10，下面一排是个位的 7；红叉是减掉的部分")
c, X, Y = 20, 60, 104
for r in range(4):
    for k in range(10):
        xx, yy = X + k * c, Y + r * (c + 8)
        if k == 9:
            f.rect(xx, yy, c - 2, c - 2, "red", rx=2, fill="#FFFFFF", stroke=T["red"][0])
            line(f, xx + 3, yy + 3, xx + c - 5, yy + c - 5, T["red"][0], 1.5)
            line(f, xx + c - 5, yy + 3, xx + 3, yy + c - 5, T["red"][0], 1.5)
        else:
            f.rect(xx, yy, c - 2, c - 2, "blue", rx=2, fill=T["blue"][2], stroke=T["blue"][0])
    f.text(X + 10 * c + 12, Y + r * (c + 8) + 14, "剩 9", 12, T["blue"][0], "start", bold=True)
Y2 = Y + 4 * (c + 8) + 10
for k in range(7):
    xx = X + k * c
    f.rect(xx, Y2, c - 2, c - 2, "red", rx=2, fill="#FFFFFF", stroke=T["red"][0])
    line(f, xx + 3, Y2 + 3, xx + c - 5, Y2 + c - 5, T["red"][0], 1.5)
    line(f, xx + c - 5, Y2 + 3, xx + 3, Y2 + c - 5, T["red"][0], 1.5)
f.text(X + 7 * c + 12, Y2 + 14, "个位 7 全部减掉", 12, T["red"][0], "start", bold=True)
f.card(390, 104, 378, 130, "blue", ["减去十位数字 4：每个十各拿走 1", "减去个位数字 7：个位全部拿走", "剩下 4 个 9：9 × 4 = 36"], head="47 − (4 + 7) = 36", size=14)
ask(f, 262, "一般地：(10a + b) − (a + b) = 9a，一定是 9 的倍数。", tag="用字母")
f.save()

f = Fig("02-L2-例3", W, 0, "n² + n + 41：前 40 个都是质数，第 41 个不是", "例子再多，也只是例子")
heads = ["n", "0", "1", "2", "3", "4", "5", "…", "39", "40"]
vals = ["结果", "41", "43", "47", "53", "61", "71", "…", "1601", "1681"]
oks = ["质数？", "✓", "✓", "✓", "✓", "✓", "✓", "…", "✓", "✗"]
cw0, cw, X, Y, rh = 80, 72, 32, 100, 38
for c_ in range(10):
    x = X if c_ == 0 else X + cw0 + (c_ - 1) * cw
    w_ = cw0 if c_ == 0 else cw
    last = c_ == 9
    for r, row in enumerate([heads, vals, oks]):
        tone = "slate" if c_ == 0 else ("red" if last else ("blue" if r == 0 else "green" if r == 2 else "slate"))
        f.rect(x, Y + r * rh, w_ - 3, rh - 3, tone, rx=4, fill=None if (c_ == 0 or r != 1 or last) else "#FFFFFF")
        col = T["red"][0] if last else (T["green"][0] if r == 2 and c_ else INK)
        f.text(x + (w_ - 3) / 2, Y + r * rh + 24, row[c_], 14, col, bold=(c_ == 0 or r != 1 or last))
f.text(X + cw0 + 8.5 * cw - 1.5, Y + 3 * rh + 22, "1681 = 41 × 41", 13, T["red"][0], bold=True)
ask(f, Y + 3 * rh + 44, "前 40 个例子都对，结论还是错的：要说“所有”，必须证明。", tag="注意")
f.save()

print("done")
