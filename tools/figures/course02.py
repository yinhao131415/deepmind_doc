"""精讲课 02 逻辑推理：题图、误区图和解析图。

在仓库根目录运行：python3 tools/figures/course02.py
"""
import math
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, chain, axis_x

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-学科思维/数学", "images"))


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


# ---------------- 核心图 ----------------
f = Fig("02-核心", W, 0, "逻辑推理：每一步都有依据", "从条件出发一步步推到结论；说法要先经得起反例检验")
chain(f, 96, ["条件（已知）", "中间结论", "结论"], ["依据", "依据"], gap=120, h=52,
      tones=["blue", "slate", "green"])
y0, ph = 176, 176
pw = (W - 64 - 16) / 2
f.rect(32, y0, pw, ph, "slate")
f.pill(46, y0 + 20, "方向不能随便反", "blue", 12, solid=True)
ellipse(f, 32 + pw / 2, y0 + 92, 150, 46, "blue")
ellipse(f, 32 + pw / 2 + 60, y0 + 98, 58, 28, "purple", fill="#F2EEFBdd")
f.text(32 + pw / 2 - 80, y0 + 97, "长方形", 14, T["blue"][0], bold=True)
f.text(32 + pw / 2 + 60, y0 + 103, "正方形", 13, T["purple"][0], bold=True)
f.text(32 + pw / 2, y0 + ph - 14, "正方形 → 长方形 成立；反过来不一定", 12, MUTED)
x1 = 32 + pw + 16
f.rect(x1, y0, pw, ph, "red")
f.pill(x1 + 14, y0 + 20, "一个反例就能推翻", "red", 12, solid=True)
for j, s in enumerate(["说法：“所有……都……”", "找一个满足全部条件、", "结论却不成立的例子", "→ 说法被推翻"]):
    f.text(x1 + 24, y0 + 60 + j * 24, s, 14, INK, "start", maxw=pw - 40)
f.text(x1 + 24, y0 + ph - 14, "反过来，例子再多也不等于证明", 12, MUTED, "start")
ask(f, y0 + ph + 24, "每一步的依据写出来了吗？反例满足题目的全部条件吗？", tag="检查")
f.save()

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

# ================= 例子配图：L3 =================
f = Fig("02-L3-例1", W, 0, "剪刀张开 35°：另外三个角", "两片刀刃看成两条相交的直线")
cx, cy = 230, 200
lines_through(f, cx, cy, [-17.5, 17.5], L=170)
angle_label(f, cx, cy, -17.5, 17.5, "35°", "blue", r=100, arc=60)
angle_label(f, cx, cy, 17.5, 162.5, "145°", "green", r=60, arc=30)
angle_label(f, cx, cy, 162.5, 197.5, "35°", "blue", r=100, arc=60)
angle_label(f, cx, cy, 197.5, 342.5, "145°", "green", r=60, arc=30)
f.card(470, 100, 298, 84, "blue", ["相对的角：35°", "（对顶角相等）"], head="第 1 步", size=14)
f.card(470, 196, 298, 84, "green", ["相邻的角：180° − 35° = 145°", "（邻补角互补）"], head="第 2 步", size=14)
f.h = 310
f.save()

f = Fig("02-L3-例2", W, 0, "加一条角平分线：两步推理", "直线 AB、CD 交于 O，∠AOC = 40°，OE 平分 ∠BOC")
cx, cy = 250, 236
for d, nm in [(0, "B"), (180, "A"), (140, "C"), (320, "D")]:
    x2, y2 = pt(cx, cy, 160, d)
    line(f, cx, cy, x2, y2, INK, 2)
    lx, ly = pt(cx, cy, 178, d)
    f.text(lx, ly + 5, nm, 15, INK, bold=True)
xe, ye = pt(cx, cy, 130, 70)
line(f, cx, cy, xe, ye, T["purple"][0], 2, "6 4")
lx, ly = pt(cx, cy, 146, 70)
f.text(lx, ly + 5, "E", 15, T["purple"][0], bold=True)
circle(f, cx, cy, 3.5, "slate", solid=True)
f.text(cx + 4, cy + 22, "O", 14, INK, "start", bold=True)
angle_label(f, cx, cy, 140, 180, "40°", "blue", r=86, arc=48)
angle_label(f, cx, cy, 0, 70, "70°", "purple", r=62, arc=30)
angle_label(f, cx, cy, 70, 140, "70°", "purple", r=62, arc=30)
f.card(470, 126, 298, 84, "green", ["∠BOC = 180° − 40° = 140°", "（邻补角互补）"], head="第 1 步", size=14)
f.card(470, 222, 298, 84, "purple", ["∠COE = 140° ÷ 2 = 70°", "（角平分线的定义）"], head="第 2 步", size=14)
f.h = 372
f.save()

f = Fig("02-L3-例3", W, 0, "三个角的和是 250°", "四个角合起来是一个周角 360°")
cx, cy = 210, 200
lines_through(f, cx, cy, [-55, 55], L=112)
angle_label(f, cx, cy, -55, 55, "110°", "red", r=80, arc=40)
angle_label(f, cx, cy, 55, 125, "70°", "blue", r=80, arc=40)
angle_label(f, cx, cy, 125, 235, "110°", "green", r=80, arc=40)
angle_label(f, cx, cy, 235, 305, "70°", "blue", r=80, arc=40)
f.card(420, 92, 348, 64, "red", ["360° − 250° = 110°（周角）"], head="剩下的那个角", size=13)
f.card(420, 166, 348, 64, "green", ["它的对顶角也是 110°"], head="对顶角相等", size=13)
f.card(420, 240, 348, 64, "blue", ["另外两个角：180° − 110° = 70°"], head="邻补角互补", size=13)
f.h = 330
f.save()

# ================= 例子配图：L4 =================
f = Fig("02-L4-例1", W, 0, "“和一定比每个加数大”？", "反例：5 + (−2) = 3")
X0, U, Y = 80, 64, 190
axis_x(f, 40, W - 40, Y, [(X0 + (k + 1) * U, str(k)) for k in range(-1, 10)])
x5 = X0 + 6 * U
x3 = X0 + 4 * U
circle(f, x5, Y, 9, "blue", solid=True)
circle(f, x3, Y, 9, "red", solid=True)
f.path(f"M{x5},{Y - 14} Q{(x5 + x3) / 2},{Y - 70} {x3 + 10},{Y - 16}", color=T["red"][0])
f.label((x5 + x3) / 2, Y - 50, "加上 −2，向左走 2 格", 13, T["red"][0])
f.text(x5, Y + 44, "加数 5", 13, T["blue"][0], bold=True)
f.text(x3, Y + 44, "和 3", 13, T["red"][0], bold=True)
ask(f, 258, "和 3 比加数 5 还小。改正：两个正数相加，和比每个加数都大。", tag="改正")
f.save()

f = Fig("02-L4-例2", W, 0, "“所有奇数都是质数”？", "1 到 15：蓝色是奇数，绿圈是质数")
primes = {2, 3, 5, 7, 11, 13}
cw = (W - 64) / 15
for k in range(1, 16):
    x = 32 + (k - 1) * cw + cw / 2
    odd = k % 2 == 1
    if odd:
        bad = k not in primes
        circle(f, x, 150, 18, "red" if bad else "blue", solid=True)
        f.text(x, 155, str(k), 14, "#FFFFFF", bold=True)
    else:
        circle(f, x, 150, 18, "slate", fill="#FFFFFF")
        f.text(x, 155, str(k), 14, MUTED)
    if k in primes:
        circle(f, x, 150, 24, "green", fill="none", sw=2.5)
for k in (1, 9, 15):
    x = 32 + (k - 1) * cw + cw / 2
    f.text(x, 196, "反例", 12, T["red"][0], bold=True)
f.text(32 + 8 * cw + cw / 2, 220, "1 不是质数；9 = 3 × 3，15 = 3 × 5", 13, T["red"][0], bold=True)
ask(f, 240, "反过来才对：大于 2 的质数都是奇数。", tag="改正")
f.save()

f = Fig("02-L4-例3", W, 0, "“绝对值总是正数”？", "绝对值是数轴上到 0 的距离")
X0, U, Y = 400, 60, 180
axis_x(f, 60, W - 60, Y, [(X0 + k * U, str(k)) for k in range(-5, 6)])
for v, tone in [(-3, "blue"), (3, "blue")]:
    x = X0 + v * U
    circle(f, x, Y, 9, tone, solid=True)
    f.add(f'<path d="M{X0},{Y + 30} V{Y + 38} H{x} V{Y + 30}" fill="none" stroke="{T[tone][0]}" stroke-width="1.5"/>')
f.text(X0 - 1.5 * U, Y + 58, "|−3| = 3", 14, T["blue"][0], bold=True)
f.text(X0 + 1.5 * U, Y + 58, "|3| = 3", 14, T["blue"][0], bold=True)
circle(f, X0, Y, 11, "red", solid=True)
f.label(X0, Y - 32, "|0| = 0，不是正数", 14, T["red"][0])
ask(f, 266, "试特别的数 0 就找到反例。改正：不等于 0 的数，绝对值是正数。", tag="改正")
f.save()

# ================= 例子配图：L5 =================
f = Fig("02-L5-例1", W, 0, "两个连续整数的积是偶数：分两类", "整数只有偶数、奇数两类，逐类检查")
f.card(300, 92, 200, 52, "slate", ["n × (n + 1)"], size=16)
f.arrow(360, 146, 190, 182)
f.arrow(440, 146, 610, 182)
f.card(40, 186, 330, 110, "blue", ["偶数乘任何整数还是偶数", "例：12 × 13 = 156"], head="n 是偶数", size=14)
f.card(430, 186, 330, 110, "green", ["n + 1 是偶数，积还是偶数", "例：7 × 8 = 56"], head="n 是奇数", size=14)
ask(f, 314, "两类都检查完，没有第三类：所以积一定是偶数。", tag="结论")
f.save()

f = Fig("02-L5-例2", W, 0, "三个连续整数里一定有 3 的倍数", "按第一个数 n 除以 3 的余数分成三类；绿色是 3 的倍数")
rows3 = [("余 0", "blue", [6, 7, 8], 6, "n 本身是 3 的倍数"), ("余 1", "amber", [7, 8, 9], 9, "n + 2 是 3 的倍数"),
         ("余 2", "purple", [11, 12, 13], 12, "n + 1 是 3 的倍数")]
for r, (tag, tone, nums, good, txt) in enumerate(rows3):
    y = 100 + r * 64
    f.pill(40, y + 24, "n " + tag, tone, 14, solid=True)
    for k, v in enumerate(nums):
        x = 150 + k * 70
        t = "green" if v == good else "slate"
        f.rect(x, y, 60, 48, t, rx=8, fill=None if t == "green" else "#FFFFFF")
        f.text(x + 30, y + 30, str(v), 17, T["green"][0] if t == "green" else INK, bold=(t == "green"))
    f.arrow(370, y + 24, 420, y + 24)
    f.text(436, y + 29, txt, 15, T[tone][0], "start", bold=True)
ask(f, 300, "每个整数除以 3 只能余 0、1、2，三类都有 3 的倍数，没有漏掉的情况。", tag="结论")
f.save()

f = Fig("02-L5-例3", W, 0, "5 个苹果放进 4 个抽屉", "反证：假设每个抽屉最多放 1 个")
dw = 120
for k in range(4):
    x = 60 + k * (dw + 20)
    f.rect(x, 120, dw, 90, "amber", rx=8)
    f.rect(x + dw / 2 - 16, 196, 32, 6, "amber", rx=3, fill=T["amber"][0])
    circle(f, x + dw / 2, 160, 16, "red", solid=True)
    f.text(x + dw / 2, 108, f"抽屉 {k + 1}", 12, MUTED)
circle(f, 650, 160, 16, "red", solid=True)
f.text(650, 200, "第 5 个放哪？", 13, T["red"][0], bold=True)
f.card(32, 232, W - 64, 60, "red", ["最多只能放 4 个，和“有 5 个苹果”矛盾，所以至少有一个抽屉放了 2 个或更多。"], size=14)
f.h = 316
f.save()

# ================= 例子配图：L6 =================
f = Fig("02-L6-例1", W, 0, "爷爷每天喝茶，活到 95 岁", "把事实、解释和结论分开")
rows = [("事实", "green", "爷爷每天喝茶；爷爷活到了 95 岁", "证据：看得见、记得下"),
        ("解释", "amber", "喝茶让爷爷长寿", "只是一种猜想：也可能常锻炼、心情好"),
        ("结论", "red", "喝茶能让所有人长寿", "只有一个人，证据远远不够")]
for k, (tag, tone, a, b) in enumerate(rows):
    y = 96 + k * 72
    f.pill(48, y + 30, tag, tone, 14, solid=True)
    f.rect(120, y, 360, 60, tone)
    f.text(300, y + 36, a, 14, INK, bold=True, maxw=340)
    f.text(500, y + 36, b, 13, T[tone][0], "start", maxw=W - 32 - 500)
f.h = 96 + 3 * 72 + 12
f.save()

f = Fig("02-L6-例2", W, 0, "鞋码越大，认识的字越多？", "全校调查：两件事一起变化，原因在第三件事")
f.card(300, 96, 200, 56, "purple", ["年级（年龄）"], size=16)
f.card(80, 230, 220, 56, "blue", ["鞋码更大"], size=16)
f.card(500, 230, 220, 56, "green", ["认识的字更多"], size=16)
f.arrow(340, 156, 220, 226, color=T["purple"][0])
f.arrow(460, 156, 580, 226, color=T["purple"][0])
f.label(250, 186, "长大了", 13, T["purple"][0])
f.label(550, 186, "学得多了", 13, T["purple"][0])
line(f, 306, 258, 494, 258, T["red"][0], 2, "6 4")
f.text(400, 250, "✗", 22, T["red"][0], bold=True)
f.text(400, 284, "不是鞋码让人识字", 13, T["red"][0], bold=True)
ask(f, 306, "只比较同一个年级的同学，这个关系就不明显了。", tag="检验")
f.save()

f = Fig("02-L6-例3", W, 0, "光照会不会影响豆芽生长：公平对比", "只改变一个条件，其他条件都一样")
heads = ["", "甲盆", "乙盆"]
rowsd = [("土", "同一种土", "同一种土", "slate"), ("水", "每天 50 毫升", "每天 50 毫升", "slate"),
         ("温度", "室内 22°C", "室内 22°C", "slate"), ("光照", "放在窗边", "放在暗处", "red")]
cw0, cw, rh, X, Y = 120, 200, 40, 60, 96
for c, hd in enumerate(heads):
    if hd:
        f.rect(X + cw0 + (c - 1) * cw, Y, cw - 4, rh - 4, "blue", rx=4)
        f.text(X + cw0 + (c - 1) * cw + (cw - 4) / 2, Y + 24, hd, 14, T["blue"][0], bold=True)
for r, (a, b, c_, tone) in enumerate(rowsd):
    y = Y + (r + 1) * rh
    f.rect(X, y, cw0 - 4, rh - 4, "slate", rx=4)
    f.text(X + (cw0 - 4) / 2, y + 24, a, 14, INK, bold=True)
    for k, v in enumerate([b, c_]):
        f.rect(X + cw0 + k * cw, y, cw - 4, rh - 4, tone, rx=4, fill=None if tone == "red" else "#FFFFFF")
        f.text(X + cw0 + k * cw + (cw - 4) / 2, y + 24, v, 14, T["red"][0] if tone == "red" else INK, bold=(tone == "red"))
f.add(f'<path d="M{X + cw0 + 2 * cw + 4},{Y + rh + 2} h8 v{3 * rh - 8} h-8" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
f.text(X + cw0 + 2 * cw + 18, Y + 2.5 * rh + 4, "三个条件一样", 13, MUTED, "start")
f.text(X + cw0 + 2 * cw + 10, Y + 4 * rh + 24, "← 只差这一个", 13, T["red"][0], "start", bold=True)
ask(f, Y + 5 * rh + 14, "多盆重复比较，差异稳定才更支持光照的影响。", tag="为什么")
f.save()

print("done")
