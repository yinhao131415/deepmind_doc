"""课程 04–08 的题图：放在题干旁边，只呈现情境和条件，不出现答案。

在仓库根目录运行：python3 tools/figures/problems.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W, width
from figlib import ask, circle, box, line, chain, axis_x, frame_axes

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


# ================= 04 整体与分解 =================
f = Fig("04-L1-题", W, 0, "篮球、足球两项活动的报名情况", "全班 40 人，每人可以报一项、两项或都不报")
box(f, 56, 96, 420, 210, "slate", rx=12)
f.pill(70, 116, "全班 40 人", "slate", 12)
circle(f, 215, 205, 88, "blue", fill="#EEF3FCcc")
circle(f, 322, 205, 82, "green", fill="#EAF6EFcc")
f.text(174, 210, "篮球 23", 15, T["blue"][0], bold=True)
f.text(360, 210, "足球 19", 15, T["green"][0], bold=True)
f.text(268, 200, "两项", 12, INK)
f.text(268, 218, "8 人", 12, INK)
f.text(462, 294, "都不参加：?", 13, MUTED, "end")
f.card(496, 108, 272, 58, "blue", ["至少参加一项：? 人"], size=16)
f.card(496, 180, 272, 58, "green", ["两项都不参加：? 人"], size=16)
f.card(496, 252, 272, 54, "slate", ["23 + 19 = 42，比 40 还多"], size=14)
ask(f, 324, "42 比全班人数还多，说明哪些人被数了不止一次？")
f.save()

f = Fig("04-L2-题", W, 0, "一张 12×8 的纸，三种剪拼方式", "每格代表 1 个单位；原来的面积是 96")
pw = (W - 64 - 2 * 16) / 3
names = [("剪开后平移拼好", "blue"), ("拼的时候有重叠", "red"), ("把纸拉宽变形", "purple")]
for i, (nm, tone) in enumerate(names):
    x0 = 32 + i * (pw + 16)
    f.rect(x0, 96, pw, 200, "slate")
    f.pill(x0 + pw / 2, 118, nm, tone, 12, anchor="middle")
    box(f, x0 + 16, 150, 72, 48, "slate")
    f.text(x0 + 52, 218, "12×8", 12, MUTED)
    f.arrow(x0 + 94, 174, x0 + 120, 174)
    if i == 0:
        line(f, x0 + 52, 150, x0 + 52, 198, T["red"][0], 1.5, "4 3")
        box(f, x0 + 128, 150, 36, 48, "blue")
        box(f, x0 + 172, 150, 36, 48, "blue")
    elif i == 1:
        box(f, x0 + 128, 150, 36, 48, "blue")
        box(f, x0 + 150, 150, 36, 48, "blue", fill="#EEF3FCaa")
        box(f, x0 + 150, 150, 14, 48, "red", fill=T["red"][2])
    else:
        box(f, x0 + 128, 150, 84, 48, "purple")
        box(f, x0 + 128, 150, 72, 48, "slate", fill="none", dash="4 3")
    f.text(x0 + pw / 2, 268, "面积还是 96 吗？", 14, INK, bold=True)
ask(f, 314, "剪拼前后面积一定不变，需要满足哪些条件？")
f.save()

f = Fig("04-L3-题", W, 0, "庭院里的两条小路", "长 20 m、宽 15 m 的长方形庭院，两条小路互相垂直并贯通")
s = 12
X, Y = 90, 112
box(f, X, Y, 20 * s, 15 * s, "green", rx=3)
box(f, X, Y + 6.5 * s, 20 * s, 2 * s, "amber", rx=0)
box(f, X + 9 * s, Y, 2 * s, 15 * s, "amber", rx=0)
f.text(X + 10 * s, Y - 10, "20 m", 14, INK)
f.text(X - 10, Y + 7.5 * s + 5, "15 m", 14, INK, "end")
f.text(X + 4.5 * s, Y + 3.5 * s, "草地", 13, T["green"][0])
f.label(X + 20 * s + 44, Y + 7.5 * s, "路宽 2 m", 12, T["amber"][0])
f.arrow(X + 20 * s + 14, Y + 7.5 * s, X + 20 * s + 2, Y + 7.5 * s, color=T["amber"][0], sw=1.2)
f.card(440, 112, 328, 54, "slate", ["庭院面积 20 × 15"], size=15)
f.card(440, 178, 328, 54, "amber", ["两条小路宽都是 2 m"], size=15)
f.card(440, 244, 328, 48, "green", ["剩下的草地面积 = ?"], size=15)
ask(f, 316, "两条路的面积能直接相加吗？交叉处被算了几次？")
f.save()

f = Fig("04-L4-题", W, 0, "能被 2 或 3 整除的数", "先在 1–30 上动手标记，再推广到 1–100")
cw, chh = 50, 40
for n in range(1, 31):
    r, c = divmod(n - 1, 10)
    x, y = 32 + c * cw, 100 + r * (chh + 6)
    f.rect(x + 2, y, cw - 4, chh, "slate", rx=6)
    f.text(x + cw / 2, y + 26, str(n), 15, INK)
f.rect(32, 250, 496, 56, "slate", rx=10, fill="#FFFFFF")
f.text(48, 274, "任务：把 2 的倍数涂蓝，把 3 的倍数画圈。", 14, INK, "start")
f.text(48, 296, "有的数既涂蓝又画圈，计数时要注意它们。", 14, MUTED, "start")
f.card(548, 100, 220, 96, "blue", ["1–100 中，", "能被 2 或 3 整除的", "有多少个？"], size=15)
f.card(548, 208, 220, 98, "slate", ["“或”表示至少满足", "一个条件"], size=14)
ask(f, 324, "按 2 的倍数、3 的倍数分别计数后，哪些数要处理？")
f.save()

f = Fig("04-L5-题", W, 0, "求 1 + 2 + … + 100：三种分解方式", "比较三种方法需要的操作次数")
pw = (W - 64 - 2 * 16) / 3
heads = [("逐项累加", "slate"), ("首尾配对", "blue"), ("三角形拼接", "green")]
for i, (nm, tone) in enumerate(heads):
    x0 = 32 + i * (pw + 16)
    f.rect(x0, 96, pw, 220, tone)
    f.pill(x0 + pw / 2, 118, nm, tone, 12, anchor="middle", solid=True)
cx = 32 + pw / 2
for j, s in enumerate(["1 + 2 = 3", "3 + 3 = 6", "6 + 4 = 10", "……"]):
    f.text(cx, 160 + j * 28, s, 15, INK)
f.text(cx, 296, "一共要加几次？", 13, MUTED)
cx = 32 + pw + 16 + pw / 2
for j, (a, b) in enumerate([("1", "100"), ("2", "99"), ("3", "98")]):
    yy = 158 + j * 30
    f.text(cx - 40, yy, a, 15, INK)
    f.text(cx + 40, yy, b, 15, INK)
    line(f, cx - 26, yy - 5, cx + 22, yy - 5, T["blue"][0], 1.5, "3 3")
f.text(cx, 250, "……", 15, INK)
f.text(cx, 296, "能配成几对？每对和是多少？", 13, MUTED)
x0 = 32 + 2 * (pw + 16)
d = 14
for col in range(5):
    for row in range(col + 1):
        circle(f, x0 + 60 + col * d * 1.6, 250 - row * d * 1.6, 6, "green", solid=True)
f.text(x0 + pw / 2, 296, "两个这样的阶梯能拼成什么？", 13, MUTED)
ask(f, 334, "哪种方法最省事？能推广到 1 + 2 + … + n 吗？")
f.save()

f = Fig("04-L6-题", W, 0, "校园活动预算拆分", "30 人参加；把总预算拆成互不重叠、合起来完整的三类")
f.card(280, 96, 240, 52, "purple", ["活动总预算 = ?"], size=16)
kids = [("固定成本", ["场地 120 元"], "blue"), ("每人成本", ["材料 8 元/人 × 30 人"], "green"),
        ("备用金", ["前两项之和的 10%"], "amber")]
kw = (W - 64 - 2 * 24) / 3
for i, (hd, ls, tone) in enumerate(kids):
    x = 32 + i * (kw + 24)
    f.path(f"M400,148 C400,170 {x + kw/2:.0f},164 {x + kw/2:.0f},186")
    f.card(x, 190, kw, 76, tone, ls, size=14, head=hd)
    f.text(x + kw / 2, 290, "= ? 元", 15, INK, bold=True)
ask(f, 310, "人数从 30 变成 45 时，哪一类会变？备用金为什么要最后算？")
f.save()


# ================= 05 逆向思维 =================
f = Fig("05-L1-题", W, 0, "一个数经过两步运算得到 40", "上面是正向过程；下面倒着走回去，每一步该怎么做？")
chain(f, 100, ["原数 ?", "□", "40"], ["× 3", "+ 7"], tones=["purple", "slate", "green"], gap=130)
chain(f, 196, ["40", "□", "原数"], ["?", "?"], tones=["green", "slate", "purple"], gap=130)
f.text(W / 2, 182, "倒推", 13, MUTED)
ask(f, 274, "倒推时先撤销哪一步？“× 3”要用什么运算撤销？")
f.save()

f = Fig("05-L2-题", W, 0, "面积为 48 的长方形", "边长都是正整数，形状可以不同")
for i, (w_, h_) in enumerate([(176, 30), (120, 44), (88, 60), (60, 88)]):
    x = [40, 240, 392, 512][i]
    box(f, x, 110, w_, h_, "blue", rx=3)
    f.text(x + w_ / 2, 110 + h_ + 22, "? × ?", 14, INK)
f.card(612, 104, 156, 112, "slate", ["面积都是 48", "边长是正整数"], size=14)
f.text(W / 2, 246, "图中只是示意，长宽比例不代表真实边长", 12, MUTED)
ask(f, 264, "怎样一组不漏地列出所有边长？哪一种周长最小？")
f.save()

f = Fig("05-L3-题", W, 0, "水箱的水量变化", "先用掉原水量的 1/3，再加入 12 升，最后是 40 升")


def tank(f, x, y, lvl, s, tone="blue"):
    box(f, x, y, 90, 110, "slate", rx=6, fill="#FFFFFF")
    fg = T[tone][2]
    hh = 110 * lvl
    f.add(f'<rect x="{x+1.5:.1f}" y="{y + 110 - hh:.1f}" width="87" height="{hh - 1.5:.1f}" rx="4" fill="{fg}"/>')
    f.text(x + 45, y + 136, s, 14, INK, bold=True)


xs = [70, 330, 590]
tank(f, xs[0], 100, 0.8, "原有 ? 升")
tank(f, xs[1], 100, 0.53, "剩下 ? 升")
tank(f, xs[2], 100, 0.72, "最后 40 升", "green")
for a, b, s in [(xs[0], xs[1], "用掉原水量的 1/3"), (xs[1], xs[2], "再加入 12 升")]:
    f.arrow(a + 100, 155, b - 10, 155)
    f.label((a + b + 90) / 2, 140, s, 13, INK)
ask(f, 270, "倒推时先撤销哪一步？“1/3”是哪个量的 1/3？")
f.save()

f = Fig("05-L4-题", W, 0, "构造两个整数：和是 30，积是 216", "先想清楚：和固定时，两个数之间有什么联系？")
f.card(64, 100, 300, 60, "blue", ["□ + □ = 30"], size=20)
f.card(436, 100, 300, 60, "green", ["□ × □ = 216"], size=20)
X0, X1 = 80, 720
axis_x(f, X0 - 20, X1 + 30, 230, [(X0 + i * (X1 - X0) / 30, str(i)) for i in range(0, 31, 5)])
m = (X0 + X1) / 2
pa, pb = m - 5 * (X1 - X0) / 30, m + 5 * (X1 - X0) / 30
circle(f, m, 230, 6, "amber", solid=True)
f.label(m, 200, "一半：15", 13, T["amber"][0])
for px, s_ in [(pa, "15 − t"), (pb, "15 + t")]:
    circle(f, px, 230, 7, "blue", solid=True)
    f.label(px, 200, s_, 13, T["blue"][0])
f.text(W - 40, 196, "点的位置只是示意", 12, MUTED, "end")
ask(f, 270, "如果两个数离 30 的一半一样远，积会怎样随距离变化？")
f.save()

f = Fig("05-L5-题", W, 0, "取棋子游戏：桌上有 21 枚", "两人轮流取 1–3 枚，取到最后一枚的人获胜；你先手")
for i in range(21):
    r, c = divmod(i, 7)
    circle(f, 90 + c * 52, 118 + r * 52, 18, "amber", solid=False, sw=2)
f.card(500, 100, 268, 130, "slate", ["每次只能取 1、2 或 3 枚", "不能不取", "取走最后一枚者胜"], size=14,
       head="规则")
ask(f, 270, "从结尾想：剩几枚时轮到谁行动，谁就一定输？")
f.save()

f = Fig("05-L6-题", W, 0, "从结果反推原因", "同学考了高分，能确定他用了某种学习方法吗？")
f.card(560, 140, 208, 64, "green", ["结果：考了高分"], size=16)
causes = ["用了某种学习方法？", "复习时间更多？", "原来基础就好？", "这次题目较简单？"]
for i, s in enumerate(causes):
    y = 96 + i * 50
    f.card(64, y, 260, 40, "slate", [s], size=14)
    f.arrow(330, y + 20, 552, 172, color=LINE, dash="5 4")
ask(f, 310, "从一个结果能唯一推出原因吗？什么情况下逆推是唯一的？")
f.save()


# ================= 06 变化与函数 =================
f = Fig("06-L1-题", W, 0, "买笔记本：总价跟着数量变", "每本 6 元，买 x 本")
cols = ["数量 x（本）", "0", "1", "2", "3", "4", "…", "x"]
vals = ["总价 y（元）", "0", "6", "12", "?", "?", "…", "?"]
cw0, cw = 160, 72
for r, row in enumerate([cols, vals]):
    for c, s in enumerate(row):
        x = 32 + (0 if c == 0 else cw0 + (c - 1) * cw)
        w_ = cw0 if c == 0 else cw
        f.rect(x, 100 + r * 46, w_, 46, "blue" if r == 0 else "slate", rx=0)
        f.text(x + w_ / 2, 100 + r * 46 + 29, s, 15, INK, bold=(c == 0))
f.card(32, 214, 352, 48, "slate", ["哪个量在变？哪个量不变？"], size=14)
f.card(400, 214, 368, 48, "slate", ["x 能取 2.5 吗？能取 −1 吗？"], size=14)
ask(f, 280, "用一个式子写出 y 与 x 的关系，并写出 x 的取值范围。")
f.save()

f = Fig("06-L2-题", W, 0, "出租车计价", "前 3 公里共 10 元，超过部分每公里 2 元（按连续计价）")
X0, k = 80, 76
axis_x(f, X0 - 10, X0 + 8.4 * k, 210, [(X0 + i * k, f"{i}") for i in range(0, 9)])
f.text(X0 + 8.4 * k, 250, "公里", 12, MUTED, "end")
f.add(f'<rect x="{X0}" y="186" width="{3*k}" height="14" rx="3" fill="{T["amber"][2]}" stroke="{T["amber"][0]}"/>')
f.add(f'<rect x="{X0+3*k}" y="186" width="{5*k}" height="14" rx="3" fill="{T["blue"][2]}" stroke="{T["blue"][0]}"/>')
f.text(X0 + 1.5 * k, 174, "起步价 10 元", 13, T["amber"][0], bold=True)
f.text(X0 + 5.5 * k, 174, "每公里 2 元", 13, T["blue"][0], bold=True)
for km, py in ((2, 108), (3, 140), (7, 108)):
    f.pill(X0 + km * k, py, f"{km} 公里：? 元", "purple", 12, anchor="middle")
    line(f, X0 + km * k, py + 12, X0 + km * k, 184, T["purple"][0], 1.2, "3 3")
ask(f, 270, "先找分界点：3 公里属于哪一段？两段的式子分别是什么？")
f.save()

f = Fig("06-L3-题", W, 0, "三种收费方案，用量多少时谁最便宜？", "x 为用量（x ≥ 0），费用单位：元")
frame_axes(f, 70, 100, 380, 200, "用量 x", "费用 y")
for i in range(1, 6):
    xx = 70 + i * 70
    line(f, xx, 100, xx, 300, "#E5E7EB", 1)
    f.text(xx, 318, str(i * 5), 11, MUTED)
for j in range(1, 5):
    yy = 300 - j * 45
    line(f, 70, yy, 440, yy, "#E5E7EB", 1)
    f.text(62, yy + 4, str(j * 20), 11, MUTED, "end")
f.text(260, 200, "在这里画出三条线", 14, MUTED)
for i, (nm, ex, tone) in enumerate([("A", "30 + 2x", "blue"), ("B", "10 + 4x", "green"), ("C", "50 + x", "purple")]):
    f.card(492, 104 + i * 66, 276, 54, tone, [f"方案 {nm}：y = {ex}"], size=15)
ask(f, 336, "两条线的交点不一定是切换点：每一段要比较全部三条线。")
f.save()

f = Fig("06-L4-题", W, 0, "追及问题：甲先走，乙后追", "两人从家出发，沿同一条路同向而行")
f.card(32, 104, 100, 120, "slate", ["家"], size=16)
f.arrow(140, 132, 560, 132, color=T["blue"][0], sw=2.5)
f.arrow(140, 196, 700, 196, color=T["green"][0], sw=2.5)
f.label(330, 132, "甲：80 米/分，第 0 分钟出发", 13, T["blue"][0])
f.label(420, 196, "乙：120 米/分，第 5 分钟出发", 13, T["green"][0])
axis_x(f, 140, 720, 262, [(140, "t = 0"), (240, "t = 5")])
f.text(720, 290, "时间 t（分钟）", 12, MUTED, "end")
ask(f, 304, "用同一个 t 写出两人离家的距离；“追上”在式子里是什么意思？")
f.save()

f = Fig("06-L5-题", W, 0, "周长 24 m 的长方形，面积怎样变？", "一边长 x m，另一边就是 (12 − x) m")
s = 12
xs_ = [40, 230, 410]
for (a, b), x in zip([(2, 10), (3, 9), (5, 7)], xs_):
    box(f, x, 100, b * s, a * s, "green", rx=2)
    f.text(x + b * s / 2, 100 + a * s + 20, f"{a} × {b}", 13, INK)
heads = ["x", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]
cw = (W - 64 - 80) / 11
for r, row in enumerate([heads, ["面积"] + ["?"] * 11]):
    for c, s_ in enumerate(row):
        x = 32 + (0 if c == 0 else 80 + (c - 1) * cw)
        w_ = 80 if c == 0 else cw
        f.rect(x, 200 + r * 40, w_, 40, "blue" if r == 0 else "slate", rx=0)
        f.text(x + w_ / 2, 200 + r * 40 + 26, s_, 14, INK, bold=(c == 0))
ask(f, 298, "相邻两列面积的差一样吗？面积在哪里最大？")
f.save()

f = Fig("06-L6-题", W, 0, "一周气温记录与预测", "每天同一时间记录；用前几天的数据预测下一天")
days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日", "下周一"]
cw = (W - 64 - 96) / 8
for r, row in enumerate([["日期"] + days, ["气温 °C"] + ["  "] * 7 + ["预测 ?"]]):
    for c, s_ in enumerate(row):
        x = 32 + (0 if c == 0 else 96 + (c - 1) * cw)
        w_ = 96 if c == 0 else cw
        tone = "blue" if r == 0 else ("amber" if c == 8 else "slate")
        f.rect(x, 100 + r * 42, w_, 42, tone, rx=0)
        f.text(x + w_ / 2, 100 + r * 42 + 27, s_, 13, INK, bold=(c == 0))
frame_axes(f, 128, 200, 600, 100, "日期", "气温")
for c in range(8):
    xx = 128 + 37 + c * cw
    line(f, xx, 296, xx, 304, MUTED)
f.text(440, 256, "把记录画成点；点之间的连线只是示意，不是测量值", 13, MUTED)
ask(f, 324, "预测依据是什么？等真实数据出来后，怎样记录误差？")
f.save()


# ================= 07 数据与概率 =================
f = Fig("07-L1-题", W, 0, "两组成绩", "第一组：60、70、80、90、100；第二组：78、79、80、81、82")
X0, k = 130, 11.5
axis_x(f, X0 - 10, X0 + 52 * k, 250, [(X0 + (v - 55) * k, str(v)) for v in range(55, 106, 5)])
for v in [60, 70, 80, 90, 100]:
    circle(f, X0 + (v - 55) * k, 130, 5, "blue", solid=True)
for v in [78, 79, 80, 81, 82]:
    circle(f, X0 + (v - 55) * k, 200, 5, "green", solid=True)
f.text(110, 135, "第一组", 14, T["blue"][0], "end", bold=True)
f.text(110, 205, "第二组", 14, T["green"][0], "end", bold=True)
ask(f, 292, "两组的平均数相同吗？哪组更稳定？用什么量来描述？")
f.save()

f = Fig("07-L2-题", W, 0, "只调查篮球社，能代表全校吗？", "目标：估计全校喜欢篮球的同学比例")
box(f, 32, 96, 460, 200, "slate", rx=14)
f.pill(46, 116, "全校同学", "slate", 12)
import random
rnd = random.Random(7)
pts = []
while len(pts) < 70:
    x, y = rnd.uniform(60, 470), rnd.uniform(136, 282)
    if all((x - a) ** 2 + (y - b) ** 2 > 22 ** 2 for a, b in pts) and not (330 < x < 470 and 136 < y < 240):
        pts.append((x, y))
for x, y in pts:
    circle(f, x, y, 6, "slate", fill="#CBD5E1", sw=0)
box(f, 340, 140, 136, 96, "amber", rx=40, fill=T["amber"][1])
for i in range(6):
    circle(f, 368 + (i % 3) * 40, 172 + (i // 3) * 34, 6, "amber", solid=True)
f.text(408, 160, "篮球社", 12, T["amber"][0], bold=True)
f.card(512, 104, 256, 84, "amber", ["只问篮球社的同学", "得到的比例会偏高还是偏低？"], size=14)
f.card(512, 204, 256, 92, "slate", ["七年级 100 人", "八年级 300 人"], size=14, head="各年级人数不同")
ask(f, 314, "样本应该怎样选？各年级的结果怎样合并？")
f.save()

f = Fig("07-L3-题", W, 0, "五次通勤时间", "单位：分钟；有一次明显比其他几次长")
data = [20, 22, 23, 25, 90]
base, k = 290, 2.0
for i, v in enumerate(data):
    x = 120 + i * 110
    box(f, x, base - v * k, 60, v * k, "red" if v == 90 else "blue", rx=3)
    f.text(x + 30, base - v * k - 8, str(v), 14, INK, bold=True)
    f.text(x + 30, base + 20, f"第{i+1}次", 12, MUTED)
line(f, 100, base, 700, base, MUTED)
ask(f, 324, "用平均数还是中位数描述“通常要多久”？90 要不要删掉？")
f.save()

f = Fig("07-L4-题", W, 0, "两个班合在一起的平均分", "方块宽度表示人数")
k = 12
box(f, 60, 110, 20 * k, 90, "blue", rx=6)
box(f, 60 + 20 * k + 12, 110, 30 * k, 90, "green", rx=6)
f.text(60 + 10 * k, 150, "甲班 20 人", 15, T["blue"][0], bold=True)
f.text(60 + 10 * k, 176, "平均 85 分", 14, INK)
f.text(72 + 35 * k, 150, "乙班 30 人", 15, T["green"][0], bold=True)
f.text(72 + 35 * k, 176, "平均 75 分", 14, INK)
f.card(60, 224, 612, 48, "red", ["(85 + 75) ÷ 2 = 80，这样算对吗？"], size=15)
ask(f, 292, "两个班人数不同，合并后谁对平均分的影响更大？")
f.save()

f = Fig("07-L5-题", W, 0, "掷两枚骰子：和为 7 与和为 8", "两枚骰子分开记录，36 种结果等可能")
c, X, Y = 40, 140, 96
f.rect(X, Y, c, c, "slate", rx=0)
f.text(X + c / 2, Y + 26, "+", 15, MUTED)
for i in range(6):
    f.rect(X + (i + 1) * c, Y, c, c, "blue", rx=0)
    f.text(X + (i + 1.5) * c, Y + 26, str(i + 1), 15, T["blue"][0], bold=True)
    f.rect(X, Y + (i + 1) * c, c, c, "green", rx=0)
    f.text(X + c / 2, Y + (i + 1) * c + 26, str(i + 1), 15, T["green"][0], bold=True)
    for j in range(6):
        f.rect(X + (j + 1) * c, Y + (i + 1) * c, c, c, "slate", rx=0, fill="#FFFFFF")
f.text(X + 3.5 * c + c / 2, Y - 8, "第一枚", 12, T["blue"][0])
f.text(X - 10, Y + 4 * c, "第二枚", 12, T["green"][0], "end")
f.card(470, 110, 298, 120, "slate", ["在空格里填点数和", "数一数和为 7、和为 8", "各有几格"], size=14, head="任务")
ask(f, Y + 7 * c + 20, "(3,4) 和 (4,3) 算一种还是两种？为什么？")
f.save()

f = Fig("07-L6-题", W, 0, "用了学习软件后，平均分提高了 5 分", "这能证明软件有效吗？")
base = 280
for i, (nm, v, tone) in enumerate([("使用前", 76, "slate"), ("使用后", 81, "blue")]):
    x = 100 + i * 140
    h = (v - 50) * 4
    box(f, x, base - h, 80, h, tone, rx=3)
    f.text(x + 40, base - h - 8, f"{v}", 14, INK, bold=True)
    f.text(x + 40, base + 20, nm, 13, MUTED)
line(f, 80, base, 340, base, MUTED)
f.text(210, 108, "示意数据（纵轴从 50 开始）", 12, MUTED)
for i, s in enumerate(["复习时间有没有变？", "两次测试难度一样吗？", "有没有不用软件的班级作比较？"]):
    f.card(400, 110 + i * 58, 368, 46, "amber", [s], size=14)
ask(f, 318, "要说明“软件有效”，还需要哪些证据？")
f.save()


# ================= 08 数学建模 =================
f = Fig("08-L1-题", W, 0, "学校义卖：从情境中找变量", "先区分哪些是已知量、哪些是变量、目标是什么")
for i, (s, tone) in enumerate([("售价 5 元/份", "green"), ("成本 3 元/份", "red"), ("固定费用 60 元", "amber")]):
    f.card(32 + i * 248, 100, 232, 54, tone, [s], size=16)
f.card(32, 176, 360, 70, "blue", ["售出 x 份（按需制作）"], head="变量", size=15)
f.card(408, 176, 360, 70, "purple", ["利润 = ?"], head="目标", size=15)
ask(f, 268, "写出利润与 x 的关系；x 能取哪些值？")
f.save()

f = Fig("08-L2-题", W, 0, "水箱的进水与出水", "容量 300 升，现有 120 升；流速保持不变")
X, Y, w_, h_ = 300, 100, 200, 200
box(f, X, Y, w_, h_, "slate", rx=6, fill="#FFFFFF")
lv = h_ * 120 / 300
f.add(f'<rect x="{X+1.5}" y="{Y + h_ - lv:.1f}" width="{w_-3}" height="{lv-1.5:.1f}" rx="4" fill="{T["blue"][2]}"/>')
line(f, X - 10, Y + 6, X + w_ + 10, Y + 6, T["red"][0], 1.5, "6 4")
f.text(X + w_ + 16, Y + 11, "容量 300 升", 13, T["red"][0], "start")
f.text(X + w_ / 2, Y + h_ - lv / 2 + 5, "现有 120 升", 15, T["blue"][0], bold=True)
f.arrow(160, 130, X - 4, 130, color=T["green"][0], sw=2.5)
f.text(150, 135, "流入 8 升/分", 14, T["green"][0], "end", bold=True)
f.arrow(X + w_ + 4, 270, 640, 270, color=T["amber"][0], sw=2.5)
f.text(650, 275, "流出 5 升/分", 14, T["amber"][0], "start", bold=True)
ask(f, 320, "多少分钟后装满？装满以后水量还会按原来的式子变化吗？")
f.save()

f = Fig("08-L3-题", W, 0, "46 人出游租车", "座位都是乘客座；车辆数只能是整数")


def vehicle(f, x, y, seats, tone, w_):
    box(f, x, y, w_, 64, tone, rx=14)
    for i in range(seats):
        r, c = divmod(i, (seats + 1) // 2)
        f.rect(x + 14 + c * 22, y + 12 + r * 22, 16, 16, tone, rx=3, fill=T[tone][0])


vehicle(f, 60, 110, 6, "blue", 100)
vehicle(f, 60, 200, 10, "green", 144)
f.text(230, 140, "小车：6 座，180 元/辆", 16, T["blue"][0], "start", bold=True)
f.text(230, 230, "大车：10 座，260 元/辆", 16, T["green"][0], "start", bold=True)
f.card(540, 110, 228, 154, "slate", ["46 人", "每人一个座位", "总费用最少？"], size=16, head="需求")
ask(f, 286, "怎样保证没有漏掉更便宜的组合？")
f.save()

f = Fig("08-L4-题", W, 0, "6 小时的水池补水计划", "初始 200 升，容量 240 升；每小时用掉 30 升；可在每小时开始补 40 升")
cw = (W - 64 - 96) / 6
for r, row in enumerate([["小时"] + [f"第{i}小时" for i in range(1, 7)],
                         ["补水?"] + ["□"] * 6, ["消耗"] + ["−30"] * 6, ["结束时"] + ["?"] * 6]):
    for c, s_ in enumerate(row):
        x = 32 + (0 if c == 0 else 96 + (c - 1) * cw)
        w_ = 96 if c == 0 else cw
        tone = "blue" if r == 0 else ("amber" if r == 1 else "slate")
        f.rect(x, 100 + r * 42, w_, 42, tone, rx=0)
        f.text(x + w_ / 2, 100 + r * 42 + 27, s_, 14, INK, bold=(c == 0))
f.card(32, 280, 352, 48, "red", ["任何时刻都不能超过 240 升"], size=14)
f.card(400, 280, 368, 48, "green", ["6 小时后至少剩 100 升"], size=14)
ask(f, 346, "最少补几次？在哪几个小时补，才能每一步都不越界？")
f.save()

f = Fig("08-L5-题", W, 0, "人数不确定时的预算", "预计 40–60 人；场地 200 元，材料每人 8 元，预算 650 元")
X0, k = 100, 30
axis_x(f, X0 - 20, X0 + 21 * k, 210, [(X0 + i * k, str(40 + i)) for i in range(0, 21, 5)])
f.add(f'<rect x="{X0}" y="186" width="{20*k}" height="14" rx="3" fill="{T["blue"][2]}" stroke="{T["blue"][0]}"/>')
f.text(X0 + 10 * k, 176, "可能的人数区间", 13, T["blue"][0], bold=True)
f.text(X0 + 21 * k, 250, "人数", 12, MUTED, "end")
f.card(100, 110, 280, 46, "slate", ["费用 = 200 + 8 × 人数"], size=15)
f.card(420, 110, 280, 46, "red", ["预算上限 650 元"], size=15)
ask(f, 270, "应该用哪种人数检查预算？超了要怎么调整？")
f.save()

f = Fig("08-L6-题", W, 0, "午间饮水点排队", "先确定观测什么，再建立简单模型并用新数据检验")
box(f, 40, 120, 70, 110, "blue", rx=10)
f.text(75, 180, "饮水点", 13, T["blue"][0], bold=True)
for i in range(9):
    circle(f, 140 + i * 34, 175, 12, "slate", fill="#CBD5E1", sw=0)
f.arrow(450, 206, 128, 206, color=MUTED, dash="4 4")
f.text(290, 230, "队伍向饮水点移动", 12, MUTED)
for i, s in enumerate(["前面有几人？", "每分钟能服务几人？", "实际等了多久？"]):
    f.card(500, 100 + i * 56, 268, 44, "amber", [s], size=14)
ask(f, 286, "你的模型能预测几分钟？用哪些新数据检验它？")
f.save()

print("done")
