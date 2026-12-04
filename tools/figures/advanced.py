"""核心思维图（04–08、高阶专题）、进阶综合训练与高阶专题的题图和解析图，以及 03、04 目录的说明图。

核心图只讲通用方法，不出现任何题目的答案；题图放在题干旁边；解析图放在折叠的解析里。
在仓库根目录运行：python3 tools/figures/advanced.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W, width
from figlib import ask, circle, box, line, chain, axis_x, frame_axes

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def out(section):
    figlib.set_out(os.path.join(ROOT, section, "images"))


def flow(f, y, items, h=96, gap=36, size=13):
    """items: (head, [lines], tone)；一行卡片，用箭头相连。返回各卡片中心 x 和宽度。"""
    n = len(items)
    cw = (W - 64 - (n - 1) * gap) / n
    cs = []
    for i, (hd, ls, tone) in enumerate(items):
        x = 32 + i * (cw + gap)
        f.card(x, y, cw, h, tone, ls, size=size, head=hd, pad=10)
        cs.append(x + cw / 2)
        if i < n - 1:
            f.arrow(x + cw + 4, y + h / 2, x + cw + gap - 4, y + h / 2)
    return cs, cw


def grid_cards(f, y, items, cols=3, h=92, gap=16, size=13):
    cw = (W - 64 - (cols - 1) * gap) / cols
    for i, (hd, ls, tone) in enumerate(items):
        r, c = divmod(i, cols)
        f.card(32 + c * (cw + gap), y + r * (h + gap), cw, h, tone, ls, size=size, head=hd, pad=10)
    rows = (len(items) + cols - 1) // cols
    return y + rows * (h + gap) - gap


def table(f, x, y, rows, cw, rh=40, first=96, size=14, tones=None, bold_first=True):
    for r, row in enumerate(rows):
        for c, s in enumerate(row):
            xx = x + (0 if c == 0 else first + (c - 1) * cw)
            ww = first if c == 0 else cw
            tone = (tones[r] if tones else ("blue" if r == 0 else "slate"))
            if isinstance(tone, dict):
                tone = tone.get(c, tone.get("*", "slate"))
            f.rect(xx, y + r * rh, ww, rh, tone, rx=0)
            f.text(xx + ww / 2, y + r * rh + rh / 2 + size * 0.36, s, size, INK, bold=(bold_first and c == 0))


def bars(f, x0, base, vals, labels, k, bw, gap, tones, vmin=0, fmt=str):
    for i, v in enumerate(vals):
        x = x0 + i * (bw + gap)
        h = (v - vmin) * k
        box(f, x, base - h, bw, h, tones[i], rx=3)
        f.text(x + bw / 2, base - h - 8, fmt(v), 13, INK, bold=True)
        f.text(x + bw / 2, base + 18, labels[i], 12, MUTED)
    line(f, x0 - 16, base, x0 + len(vals) * (bw + gap) - gap + 16, base, MUTED)


def signs(f, x0, y, neg, total=12, d=34, r=13):
    for i in range(total):
        tone = "red" if i < neg else "green"
        circle(f, x0 + i * d, y, r, tone)
        f.text(x0 + i * d, y + 6, "−" if i < neg else "+", 17, T[tone][0], bold=True)


# =====================================================================
out("02-数学思维")

# ---------------- 核心图：八门课程中的 04–08 ----------------
f = Fig("04-核心", W, 0, "整体与分解：不漏、不重、选好分法", "把整体拆成部分时，先检查前两条，再比较不同的分法")
pw = (W - 64 - 2 * 16) / 3
for i, (nm, tone) in enumerate([("① 不漏", "blue"), ("② 不重", "red"), ("③ 换一种分法", "green")]):
    x0 = 32 + i * (pw + 16)
    f.rect(x0, 92, pw, 220, tone)
    f.pill(x0 + pw / 2, 114, nm, tone, 13, anchor="middle", solid=True)
x0 = 32
for j, tone in enumerate(["blue", "purple", "amber"]):
    box(f, x0 + 30 + j * 58, 146, 58, 80, tone, rx=2)
f.text(x0 + pw / 2, 258, "各部分合起来 = 整体", 14, INK, bold=True)
f.text(x0 + pw / 2, 282, "没有被遗漏的部分", 12, MUTED)
x0 = 32 + pw + 16
circle(f, x0 + 92, 186, 44, "blue", fill="#EEF3FCcc")
circle(f, x0 + 142, 186, 44, "green", fill="#EAF6EFcc")
f.text(x0 + 74, 191, "A", 15, T["blue"][0], bold=True)
f.text(x0 + 160, 191, "B", 15, T["green"][0], bold=True)
f.text(x0 + 117, 191, "重叠", 11, T["red"][0], bold=True)
f.text(x0 + pw / 2, 258, "合并 = A + B − 重叠", 14, INK, bold=True)
f.text(x0 + pw / 2, 282, "每个对象只数一次", 12, MUTED)
x0 = 32 + 2 * (pw + 16)
L = [(0, 0), (60, 0), (60, 30), (90, 30), (90, 70), (0, 70)]


def lshape(f, ox, oy, s=0.9):
    d = "M" + " L".join(f"{ox + a * s:.1f},{oy + b * s:.1f}" for a, b in L) + " Z"
    f.add(f'<path d="{d}" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')


lshape(f, x0 + 22, 156)
f.add(f'<rect x="{x0+22+54:.1f}" y="156" width="27" height="27" fill="none" stroke="{T["red"][0]}" stroke-dasharray="4 3"/>')
f.text(x0 + 63, 238, "整体减缺口", 12, MUTED)
lshape(f, x0 + 128, 156)
line(f, x0 + 128 + 54, 156 + 27, x0 + 128 + 54, 156 + 63, T["green"][0], 1.5, "4 3")
f.text(x0 + 168, 238, "分块相加", 12, MUTED)
f.text(x0 + pw / 2, 268, "选计算更简单的结构", 14, INK, bold=True)
ask(f, 330, "每个对象是否恰好被数了一次？有没有更省事的分法？", tag="检查")
f.save()

f = Fig("05-核心", W, 0, "逆向思维：从结果往回走", "正向过程看清每一步，逆推时倒序撤销，最后检查可行与唯一")
f.text(32, 104, "正向", 13, MUTED, "start", bold=True)
chain(f, 114, ["起点 ?", "中间状态", "结果"], ["操作 1", "操作 2"], tones=["purple", "slate", "green"], gap=120)
f.text(32, 206, "逆推", 13, MUTED, "start", bold=True)
chain(f, 216, ["结果", "中间状态", "起点"], ["撤销操作 2", "撤销操作 1"], tones=["green", "slate", "purple"], gap=120)
y = 300
for i, (hd, s, tone) in enumerate([("倒序", "最后一步最先撤销", "blue"), ("逆运算", "× 与 ÷、+ 与 − 互相撤销", "amber"),
                                    ("检查", "逆推可行吗？答案唯一吗？", "red")]):
    cw = (W - 64 - 32) / 3
    f.card(32 + i * (cw + 16), y, cw, 70, tone, [s], head=hd, size=13)
f.h = y + 70 + 28
f.save()

f = Fig("06-核心", W, 0, "变化与函数：输入、规则、输出", "同一种对应关系可以用表格、式子、图像表示；重点看变化方式")
chain(f, 96, ["输入 x", "对应规则", "输出 y"], ["", ""], tones=["blue", "purple", "green"], gap=110)
pw = (W - 64 - 32) / 3
y0 = 172
for i, (nm, tone) in enumerate([("表格", "slate"), ("式子", "slate"), ("图像", "slate")]):
    x0 = 32 + i * (pw + 16)
    f.rect(x0, y0, pw, 130, tone)
    f.pill(x0 + 14, y0 + 20, nm, "blue", 12)
x0 = 32
for r, row in enumerate([["x", "0", "1", "2", "3"], ["y", "b", "…", "…", "…"]]):
    for c, s in enumerate(row):
        f.rect(x0 + 20 + c * 40, y0 + 44 + r * 34, 40, 34, "blue" if r == 0 else "slate", rx=0, fill="#FFFFFF" if r else None)
        f.text(x0 + 40 + c * 40, y0 + 66 + r * 34, s, 13, INK)
x0 = 32 + pw + 16
f.text(x0 + pw / 2, y0 + 78, "y = kx + b", 22, INK, bold=True)
f.text(x0 + pw / 2, y0 + 108, "k：变化速度  b：起点", 12, MUTED)
x0 = 32 + 2 * (pw + 16)
gx, gy = x0 + 40, y0 + 116
f.arrow(gx, gy, gx + 170, gy, color=MUTED, sw=1.2)
f.arrow(gx, gy, gx, y0 + 34, color=MUTED, sw=1.2)
f.add(f'<polyline points="{gx},{gy-14} {gx+70},{gy-24} {gx+150},{gy-74}" fill="none" stroke="{T["blue"][0]}" stroke-width="2"/>')
circle(f, gx + 70, gy - 24, 4, "red", solid=True)
f.text(gx + 76, gy - 6, "临界点", 11, T["red"][0], "start")
y = 324
x = 32
f.pill(x, y + 14, "关注", "amber", 12, solid=True)
x += 60
for s in ["变化速度", "分段边界", "临界点", "取值范围", "模型适用范围"]:
    x += f.pill(x, y + 14, s, "amber", 13) + 10
f.h = y + 56
f.save()

f = Fig("07-核心", W, 0, "数据与概率：从数据到有边界的结论", "每一步都要问：这些数据能说明什么，不能说明什么")
cs, cw = flow(f, 96, [("提出问题", ["要回答什么？", "总体是谁？"], "blue"),
                      ("收集数据", ["样本能代表", "总体吗？"], "green"),
                      ("描述分布", ["中心、波动、", "异常值"], "purple"),
                      ("得出结论", ["说明范围和", "不确定性"], "amber")])
y = 222
f.text(32, y + 4, "常见陷阱", 13, T["red"][0], "start", bold=True)
cw3 = (W - 64 - 32) / 3
for i, (hd, s) in enumerate([("样本偏差", "只问一部分人，结论偏向一方"), ("随机波动", "小样本的差别可能只是偶然"),
                              ("相关≠因果", "一起变化，不一定是谁导致谁")]):
    f.card(32 + i * (cw3 + 16), y + 16, cw3, 74, "red", [s], head=hd, size=12)
f.h = y + 16 + 74 + 28
f.save()

f = Fig("08-核心", W, 0, "数学建模：在现实与数学之间往返", "模型是为了决策而做的简化；检验不合格就回到假设修改")
cs, cw = flow(f, 100, [("现实问题", ["目标是什么？"], "slate"), ("假设与变量", ["忽略什么？", "单位、约束"], "blue"),
                       ("数学关系", ["式子、表格、", "图像"], "purple"), ("求解", ["算出结果"], "green"),
                       ("检验", ["符合实际吗？", "误差多大？"], "amber")], h=96, gap=28)
f.path(f"M{cs[4]:.0f},196 L{cs[4]:.0f},226 L{cs[1]:.0f},226 L{cs[1]:.0f},202", color=T["amber"][0])
f.label((cs[1] + cs[4]) / 2, 226, "不符合：修改假设或关系，再来一轮", 12, T["amber"][0])
ask(f, 254, "模型给出的是在假设成立时的结果；说明假设和适用范围。", tag="记住")
f.save()

# ---------------- 核心图：高阶专题 01–06 ----------------
f = Fig("高阶-01", W, 0, "不变量：操作在变，某个量不变", "先找出每次操作都保持不变的量，再比较起点和目标")
cs = chain(f, 100, ["状态 A", "状态 B", "状态 C …"], ["操作", "操作"], tones=["blue", "blue", "blue"], gap=110)
for c in cs:
    f.pill(c, 180, "不变量 = I", "purple", 13, anchor="middle")
cw2 = (W - 64 - 16) / 2
f.card(32, 214, cw2, 78, "red", ["目标的不变量 ≠ I", "→ 一定到不了"], size=14, head="可以下结论")
f.card(32 + cw2 + 16, 214, cw2, 78, "amber", ["目标的不变量 = I", "→ 还要构造操作才能说明可达"], size=14, head="还不能下结论")
ask(f, 312, "常见的不变量：总和、奇偶性、余数、颜色计数。", tag="试试")
f.save()

f = Fig("高阶-02", W, 0, "递推：把大问题变成同结构的小问题", "按某个标准分类，保证不重不漏，每一类都是规模更小的同类问题")
f.card(280, 92, 240, 50, "blue", ["规模为 n 的问题"], size=16)
f.text(536, 122, "按最后一步（或第一步）分类", 12, MUTED, "start")
for i, s in enumerate(["更小的同类问题 ①", "更小的同类问题 ②", "……"]):
    x = 72 + i * 232
    f.path(f"M400,148 C400,172 {x + 96:.0f},168 {x + 96:.0f},186")
    f.card(x, 190, 192, 46, "green", [s], size=14)
items = [("① 定义状态", ["f(n) 表示什么？"], "slate"), ("② 写出转移", ["f(n) 怎样由", "更小的推出？"], "purple"),
         ("③ 初始与检验", ["初始值是多少？", "小规模手算核对"], "amber")]
cs, cw = flow(f, 260, items, h=92)
f.h = 260 + 92 + 28
f.save()

f = Fig("高阶-03", W, 0, "算法：明确、有限的步骤，并比较效率", "同一个任务，不同的步骤设计，最坏情况下的步数可以相差很多")
chain(f, 96, ["输入", "明确的步骤", "输出"], ["", ""], tones=["slate", "blue", "green"], gap=110)
items = [("逐个检查", ["候选有 N 个", "最坏要 N 步"], "slate"), ("每次排除一半", ["范围每次减半", "步数增长很慢"], "green"),
         ("消除重复", ["算过的结果记下来", "不再重算"], "purple"), ("证明下界", ["任何方法至少要", "几步？"], "amber")]
grid_cards(f, 172, items, cols=4, h=96, gap=16)
ask(f, 288, "效率来自缩小搜索范围或消除重复，而不是更快地猜。", tag="记住")
f.save()

f = Fig("高阶-04", W, 0, "计数之前先问三个问题", "先把“数的是什么对象”说清楚，再选方法")
qs = [("顺序重要吗？", "组长+记录员 ≠ 两个组员"), ("可以重复吗？", "数字能否重复使用"), ("有特殊限制吗？", "首位不为 0、某两人不同时")]
cw3 = (W - 64 - 32) / 3
for i, (q, e) in enumerate(qs):
    f.card(32 + i * (cw3 + 16), 92, cw3, 70, "blue", [e], head=q, size=12)
ms = [("分类 → 加法", "各类互不重叠，相加"), ("分步 → 乘法", "每步选择数相乘"), ("正面难 → 补集", "总数减去不符合的")]
for i, (q, e) in enumerate(ms):
    x = 32 + i * (cw3 + 16)
    f.arrow(x + cw3 / 2, 168, x + cw3 / 2, 190)
    f.card(x, 194, cw3, 70, "green", [e], head=q, size=12)
ask(f, 284, "用小规模枚举检查公式：结果对得上吗？", tag="检验")
f.save()

f = Fig("高阶-05", W, 0, "极端情况与边界：结论在什么范围成立", "检查下面六种情况，再写出结论的适用范围")
f.card(300, 150, 200, 70, "purple", ["结论成立的范围"], size=16)
pos = [(150, 112, "最小值"), (400, 112, "最大值"), (650, 112, "零值"), (150, 258, "相等"), (400, 258, "退化"),
       (650, 258, "取整")]
for x, y, s in pos:
    f.pill(x, y, s, "amber", 14, anchor="middle")
    f.arrow(x + (400 - x) * 0.25, y + (185 - y) * 0.25, x + (400 - x) * 0.62, y + (185 - y) * 0.62, dash="4 3")
f.card(32, 290, W - 64, 56, "slate", ["n 个盒子放 n+1 个物品，必有一个盒子至少 2 个；只放 n 个则不能保证"], size=13,
       head="抽屉原理：“一定”与“紧”")
f.h = 290 + 56 + 28
f.save()

f = Fig("高阶-06", W, 0, "最优化：先可行，再比较，再证明", "最优解必须先满足所有约束；“最好”需要覆盖全部可能")
cs, cw = flow(f, 96, [("所有方案", ["列出变量的", "全部取值"], "slate"), ("满足约束", ["人数、容量、", "预算、整数"], "blue"),
                      ("比较目标", ["费用最低？", "面积最大？"], "purple"), ("得到最优", ["说明为什么", "不会更好"], "green")])
cw2 = (W - 64 - 16) / 2
f.card(32, 216, cw2, 70, "amber", ["有限种情况：逐一列出并比较"], head="证明方法一：枚举", size=13)
f.card(32 + cw2 + 16, 216, cw2, 70, "amber", ["先证明“不可能更好”，再给出达到的方案"], head="证明方法二：界", size=13)
f.h = 216 + 70 + 28
f.save()

f = Fig("高阶-总览", W, 0, "高阶思维的三层结构", "八种基础思维是主干；三层回答的问题不同，不放在一起比较")
f.card(32, 92, W - 64, 46, "slate", ["八种基础思维（L1–L6 主干课程）"], size=15)
layers = [("第一层 · 解题策略", "遇到题目时用的工具", ["不变量与染色", "递推与递归", "极端情况与边界"], "blue"),
          ("第二层 · 问题领域", "一类题型，综合运用策略", ["组合计数", "最优化", "算法与搜索", "博弈", "空间与结构"], "green"),
          ("第三层 · 思维品质", "评价任何一次思考的标准", ["批判性", "系统性", "探究性", "创造性"], "purple")]
cw = (W - 64 - 32) / 3
for i, (hd, sub, ts, tone) in enumerate(layers):
    x = 32 + i * (cw + 16)
    f.arrow(x + cw / 2, 142, x + cw / 2, 160)
    f.rect(x, 164, cw, 250, tone)
    f.text(x + cw / 2, 192, hd, 15, T[tone][0], bold=True)
    f.text(x + cw / 2, 216, sub, 12, MUTED)
    for j, t in enumerate(ts):
        f.pill(x + cw / 2, 248 + j * 34, t, tone, 13, anchor="middle")
f.h = 414 + 28
f.save()

# ---------------- 进阶应用（课程 01–03 末尾）的题图 ----------------
f = Fig("进阶-01-题", W, 0, "网格与立体框架要用多少根木棒？", "每条单位边只用一根木棒；立方体框架的内部单位棱也保留")
s = 40
gx, gy = 70, 110
for r in range(4):
    line(f, gx, gy + r * s, gx + 5 * s, gy + r * s, T["blue"][0], 3)
for c in range(6):
    line(f, gx + c * s, gy, gx + c * s, gy + 3 * s, T["blue"][0], 3)
f.text(gx + 2.5 * s, gy + 3 * s + 30, "例：3 行 5 列 → m 行 n 列共几根？", 13, INK)
ox, oy, s3 = 470, 250, 56


def P(i, j, k):
    return ox + i * s3 + k * s3 * 0.5, oy - j * s3 - k * s3 * 0.45


for a in range(3):
    for b in range(3):
        for (p, q) in [((0, a, b), (2, a, b)), ((a, 0, b), (a, 2, b)), ((a, b, 0), (a, b, 2))]:
            x1, y1 = P(*p)
            x2, y2 = P(*q)
            line(f, x1, y1, x2, y2, T["green"][0], 2)
f.text(560, 290, "例：2×2×2 → n×n×n 共几根？", 13, INK)
ask(f, 314, "逐个方格相加会重复；能不能按方向分类来数？")
f.save()

f = Fig("进阶-02-题", W, 0, "去掉两个对角格的棋盘", "能否用 31 块 1×2 骨牌不重叠地完整覆盖？")
c, X, Y = 26, 70, 92
for r in range(8):
    for k in range(8):
        removed = (r, k) in [(0, 0), (7, 7)]
        f.rect(X + k * c, Y + r * c, c, c, "slate", rx=0, fill="#F1F5F9" if removed else "#FFFFFF")
        if removed:
            f.text(X + k * c + c / 2, Y + r * c + c / 2 + 6, "×", 17, T["red"][0], bold=True)
box(f, 380, 150, 2 * c, c, "amber", rx=4)
line(f, 380 + c, 150, 380 + c, 150 + c, T["amber"][0], 1.2)
f.text(380 + c, 200, "一块骨牌盖住相邻两格", 12, MUTED)
f.card(520, 100, 248, 100, "slate", ["8×8 棋盘去掉两个对角格", "剩 62 格", "骨牌 31 块"], size=14)
f.card(520, 214, 248, 86, "red", ["格数刚好够，", "就一定能覆盖吗？"], size=14)
ask(f, 318, "每块骨牌放下去时，盖住的两格有什么共同规律？")
f.save()

f = Fig("进阶-03-题", W, 0, "24 米围栏围长方形", "左：四边都围；右：借一面足够长的墙，只围三边")
box(f, 80, 110, 200, 120, "green", rx=2)
f.text(180, 102, "长 a", 13, INK)
f.text(70, 176, "宽 b", 13, INK, "end")
f.text(180, 260, "2a + 2b = 24，面积 ab 最大是多少？", 13, INK)
line(f, 440, 110, 720, 110, INK, 6)
f.text(580, 100, "墙", 13, MUTED)
f.add(f'<path d="M470,110 L470,210 L690,210 L690,110" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')
f.text(462, 166, "x", 13, INK, "end")
f.text(580, 232, "平行于墙的边", 13, INK)
f.text(580, 260, "三边共 24 米，面积最大是多少？", 13, INK)
ask(f, 284, "不用二次函数：边长的“增加”和“减少”在面积里怎样相互抵消？")
f.save()

# ---------------- 进阶综合训练 ----------------
f = Fig("综合-P1-题", W, 0, "项目一：校园活动运力", "两种车，三个约束；先找出所有可行方案，再证明最省")


def vehicle(f, x, y, seats, tone, w_):
    box(f, x, y, w_, 64, tone, rx=14)
    for i in range(seats):
        r, c_ = divmod(i, (seats + 1) // 2)
        f.rect(x + 14 + c_ * 22, y + 12 + r * 22, 16, 16, tone, rx=3, fill=T[tone][0])


vehicle(f, 50, 100, 6, "blue", 100)
vehicle(f, 50, 186, 10, "green", 144)
f.text(212, 138, "小车 6 座，180 元", 15, T["blue"][0], "start", bold=True)
f.text(212, 224, "大车 10 座，260 元", 15, T["green"][0], "start", bold=True)
items = [("58 名学生", "slate"), ("至少留 2 个空位", "slate"), ("预算 1600 元", "red"), ("变式：大车最多 4 辆", "amber")]
for i, (s_, tone) in enumerate(items):
    f.card(452, 96 + i * 46, 316, 38, tone, [s_], size=14)
ask(f, 290, "一共需要多少座？按大车数量分类，能不能列全？")
f.save()

f = Fig("综合-P1-解", W, 0, "按大车数量枚举：需求 60 座", "柱高为总费用（纵轴从 1400 元开始）；红线为预算 1600 元")
vals = [1800, 1880, 1780, 1680, 1760, 1660, 1560]
labels = ["0大10小", "1大9小", "2大7小", "3大5小", "4大4小", "5大2小", "6大0小"]
tones = ["slate"] * 7
tones[6] = "green"
tones[3] = "amber"
base, k = 304, 0.34
yb = base - (1600 - 1400) * k
line(f, 50, yb, 740, yb, T["red"][0], 1.5, "6 4")
bars(f, 70, base, vals, labels, k, 70, 26, tones, vmin=1400)
f.text(744, yb + 4, "1600", 12, T["red"][0], "start")
f.add(f'<rect x="58" y="{base - 196}" width="{5 * 96 - 4}" height="196" fill="{T["amber"][1]}" fill-opacity="0.35" stroke="{T["amber"][0]}" stroke-dasharray="4 3" rx="6"/>')
f.text(58 + 5 * 96 - 12, base - 180, "大车 ≤ 4", 12, T["amber"][0], "end", bold=True)
f.card(32, 334, 360, 58, "green", ["6 辆大车 1560 元，唯一在预算内"], size=14, head="无限制")
f.card(408, 334, 360, 58, "amber", ["最低 1680 元，超预算 80 元"], size=14, head="大车 ≤ 4 辆")
f.h = 334 + 58 + 24
f.save()

f = Fig("综合-P2-题", W, 0, "项目二：棋盘覆盖", "去掉同色两格时能否覆盖？去掉异色两格时又如何？")
c, X, Y = 24, 60, 92
for r in range(8):
    for k in range(8):
        removed = (r, k) in [(2, 1), (5, 6)]
        f.rect(X + k * c, Y + r * c, c, c, "slate", rx=0, fill="#475569" if (r + k) % 2 == 0 else "#FFFFFF")
        if removed:
            f.rect(X + k * c + 2, Y + r * c + 2, c - 4, c - 4, "red", rx=2, fill=T["red"][1])
            f.text(X + k * c + c / 2, Y + r * c + c / 2 + 6, "×", 16, T["red"][0], bold=True)
f.text(X + 4 * c, Y + 8 * c + 22, "任意两个同色格被去掉", 12, MUTED)
f.card(340, 96, 428, 80, "blue", ["证明：去掉任意两个同色格后，", "一定不能用骨牌完整覆盖"], size=14, head="任务 1")
f.card(340, 190, 428, 80, "amber", ["去掉两个异色格：", "尝试构造覆盖，或找出额外的约束"], size=14, head="任务 2")
ask(f, 312, "“颜色数相等”是必要条件还是充分条件？")
f.save()

f = Fig("综合-P3-题", W, 0, "项目三：两个饮水点的等待时间", "各观察 5 次，单位：分钟；红线为 7 分钟（来得及回教室）")
X0, k = 140, 40
axis_x(f, X0 - 10, X0 + 14.5 * k, 250, [(X0 + v * k, str(v)) for v in range(0, 15)], size=11)


def stack(f, vals, y, tone):
    seen = {}
    for v in vals:
        n = seen.get(v, 0)
        seen[v] = n + 1
        circle(f, X0 + v * k, y - n * 18, 7, tone, solid=True)


stack(f, [2, 3, 3, 4, 13], 140, "blue")
stack(f, [4, 4, 5, 5, 6], 210, "green")
f.text(120, 145, "饮水点 A", 13, T["blue"][0], "end", bold=True)
f.text(120, 215, "饮水点 B", 13, T["green"][0], "end", bold=True)
line(f, X0 + 7 * k, 96, X0 + 7 * k, 244, T["red"][0], 1.5, "6 4")
ask(f, 290, "要在 7 分钟内回教室，选哪个？只关心典型等待时间呢？")
f.save()

f = Fig("综合-P3-解", W, 0, "不同的目标，选不同的指标", "两组均值相同，但中位数和超时次数不同")
rows = [["", "均值", "中位数", "超过 7 分钟", "适合的目标"],
        ["饮水点 A", "5", "3", "1 次", "典型等待更短"],
        ["饮水点 B", "5", "5", "0 次", "超时风险更低"]]
table(f, 32, 92, rows, 160, rh=44, first=96, tones=["blue", {"*": "slate", 0: "blue"}, {"*": "slate", 0: "green"}])
f.card(32, 240, W - 64, 56, "amber", ["5 次观察是小样本：增加不同时段的随机观察，并记录队伍长度"], size=14)
f.h = 240 + 56 + 24
f.save()

f = Fig("综合-P4-题", W, 0, "项目四：围栏与空间", "24 米围栏；比较四边围和借墙三边围；再考虑墙只有 10 米")
box(f, 70, 116, 200, 120, "green", rx=2)
f.text(170, 108, "四边共 24 米", 13, INK)
line(f, 380, 116, 740, 116, INK, 6)
f.text(560, 104, "墙（先当作足够长，再改为只有 10 米）", 12, MUTED)
f.add(f'<path d="M430,116 L430,226 L690,226 L690,116" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')
f.text(560, 250, "平行于墙的边 y", 13, INK)
f.text(422, 176, "垂直边", 12, INK, "end")
ask(f, 276, "两种围法的最大面积各是多少？墙长限制会改变最优解吗？")
f.save()

f = Fig("综合-P4-解", W, 0, "借墙三边围：面积随平行边 y 的变化", "面积 S = y(24 − y)/2；墙长 10 米时 y 只能取 0 < y ≤ 10")
gx, gy, sx, sy = 90, 300, 26, 2.6
f.arrow(gx, gy, gx + 24.5 * sx, gy, color=MUTED, sw=1.5)
f.arrow(gx, gy, gx, gy - 82 * sy, color=MUTED, sw=1.5)
for v in range(0, 25, 4):
    f.text(gx + v * sx, gy + 18, str(v), 11, MUTED)
for v in (36, 72):
    f.text(gx - 8, gy - v * sy + 4, str(v), 11, MUTED, "end")
f.text(gx + 24.5 * sx, gy + 38, "y（米）", 12, MUTED, "end")
f.text(gx + 6, gy - 82 * sy + 4, "S（平方米）", 12, MUTED, "start")
f.add(f'<rect x="{gx}" y="{gy - 80*sy:.1f}" width="{10*sx}" height="{80*sy:.1f}" fill="{T["green"][1]}" opacity="0.6"/>')
f.text(gx + 5 * sx, gy - 60 * sy, "墙长限制内", 12, T["green"][0])
pts = " ".join(f"{gx + y_ * sx:.1f},{gy - y_ * (24 - y_) / 2 * sy:.1f}" for y_ in [i / 4 for i in range(0, 97)])
f.add(f'<polyline points="{pts}" fill="none" stroke="{T["blue"][0]}" stroke-width="2"/>')
line(f, gx, gy - 36 * sy, gx + 24 * sx, gy - 36 * sy, T["slate"][0], 1.2, "5 4")
f.text(gx + 24 * sx, gy - 36 * sy - 6, "四边围最大 36", 12, T["slate"][0], "end")
circle(f, gx + 12 * sx, gy - 72 * sy, 5, "slate", fill="#FFFFFF")
f.label(gx + 12 * sx + 50, gy - 72 * sy - 12, "无墙长限制 72", 12, MUTED)
circle(f, gx + 10 * sx, gy - 70 * sy, 6, "red", solid=True)
f.label(gx + 10 * sx - 4, gy - 70 * sy + 22, "y = 10 时 70", 12, T["red"][0])
f.h = gy + 60
f.save()

# ---------------- 高阶专题：题图与迁移解析 ----------------
f = Fig("高阶-01-题", W, 0, "翻转符号：能否全部变成正号？", "黑板上有 7 个正号、5 个负号；每次任选两个，同时翻转")
signs(f, 120, 120, 5)
f.text(120 + 5.5 * 34, 164, "起点：7 个 +，5 个 −", 14, INK)
f.arrow(320, 190, 320, 222)
f.label(400, 206, "每次任选两个符号翻转", 12, INK)
signs(f, 120, 250, 0)
f.text(120 + 5.5 * 34, 294, "目标：12 个 +", 14, INK)
f.card(560, 110, 208, 160, "slate", ["+ 变 −，− 变 +", "两个可以同号", "也可以异号"], size=14, head="规则")
ask(f, 312, "翻转一次后，负号的个数可能怎样变化？什么没有变？")
f.save()

f = Fig("高阶-01-迁移", W, 0, "负号为偶数时可以全部变正", "初始 6 个负号：每次选两个负号翻转")
for i, n in enumerate([6, 4, 2, 0]):
    y = 108 + i * 52
    signs(f, 90, y, n, d=30, r=11)
    f.text(470, y + 5, f"负号 {n} 个", 14, T["red"][0] if n else T["green"][0], "start", bold=True)
    if i < 3:
        f.arrow(600, y + 8, 600, y + 44)
f.label(660, 160, "翻两个 −", 12, INK)
f.card(32, 316, W - 64, 50, "green", ["在这个规则下：负号个数为偶数 ⇔ 能变成全正"], size=14)
f.h = 316 + 50 + 24
f.save()

f = Fig("高阶-02-题", W, 0, "10 级楼梯，不能连续两次走 2 级", "每次走 1 级或 2 级；下面是一条走法的开头")
sx, sy, ox, oy = 40, 18, 60, 300
pts = []
for i in range(11):
    pts += [(ox + i * sx, oy - i * sy), (ox + (i + 1) * sx, oy - i * sy)]
d = "M" + " L".join(f"{a},{b}" for a, b in pts)
f.add(f'<path d="{d}" fill="none" stroke="{T["slate"][0]}" stroke-width="2"/>')
for i in (0, 5, 10):
    f.text(ox + i * sx + sx / 2, oy - i * sy + 18, f"{i}", 12, MUTED)
jumps = [(0, 1, "green"), (1, 3, "green"), (3, 4, "green"), (4, 6, "green"), (6, 8, "red")]
for a, b, tone in jumps:
    xa, ya = ox + a * sx + sx / 2, oy - a * sy - 8
    xb, yb = ox + b * sx + sx / 2, oy - b * sy - 8
    f.path(f"M{xa},{ya} Q{(xa + xb) / 2},{min(ya, yb) - 26} {xb},{yb}", color=T[tone][0])
f.label(ox + 7 * sx + sx / 2, oy - 8 * sy - 34, "连续两次 2 级 ✗", 12, T["red"][0])
f.card(560, 100, 208, 130, "slate", ["每次走 1 或 2 级", "不能连续两次走 2 级", "到第 10 级有几种？"], size=14, head="规则")
ask(f, 324, "只记“到第 n 级”不够：还需要记住最后一步是什么？")
f.save()

f = Fig("高阶-02-迁移", W, 0, "每次走 1 级或 3 级：g(n) = g(n−1) + g(n−3)", "按最后一步分类；g(0) = 1，负下标记为 0")
vals = [1, 1, 1, 2, 3, 4, 6, 9, 13]
rows = [["n"] + [str(i) for i in range(9)], ["g(n)"] + [str(v) for v in vals]]
cw = (W - 64 - 96) / 9
table(f, 32, 100, rows, cw, rh=44, first=96, tones=["blue", {"*": "slate", 9: "green", 8: "amber", 6: "amber"}])
x8 = 32 + 96 + 8 * cw + cw / 2
x7 = 32 + 96 + 7 * cw + cw / 2
x5 = 32 + 96 + 5 * cw + cw / 2
f.path(f"M{x7},{190} Q{(x7 + x8) / 2},{216} {x8 - 6},{192}", color=T["amber"][0])
f.path(f"M{x5},{190} Q{(x5 + x8) / 2},{240} {x8 - 4},{194}", color=T["amber"][0])
f.text(W / 2, 262, "g(8) = g(7) + g(5) = 9 + 4 = 13", 15, INK, bold=True)
f.h = 290
f.save()

f = Fig("高阶-03-题", W, 0, "猜 1 到 1000 中的一个整数", "每次说一个数，对方回答“大了”“小了”或“猜中”")
X0, X1 = 70, 730
f.rect(X0, 112, X1 - X0, 30, "blue", rx=6)
f.text(X0, 162, "1", 13, MUTED)
f.text(X1, 162, "1000", 13, MUTED)
xm = (X0 + X1) / 2
line(f, xm, 104, xm, 150, T["red"][0], 2)
f.pill(xm, 96, "先猜 500", "red", 12, anchor="middle")
for i, (hd, s, tone) in enumerate([("小了", "候选：1–499", "blue"), ("猜中", "结束", "green"), ("大了", "候选：501–1000", "blue")]):
    cx = 140 + i * 260
    f.arrow(xm, 152, cx, 186, dash="4 3")
    f.card(cx - 110, 190, 220, 66, tone, [s], head=hd, size=14)
ask(f, 276, "每猜一次，候选数量最多剩多少？最坏要几次才能确定？")
f.save()

f = Fig("高阶-03-迁移", W, 0, "最坏情况下的提问次数", "每次提问 1 元；统一规则：最后一次也要说出答案")
f.text(150, 128, "逐个猜", 14, INK, "end", bold=True)
box(f, 170, 108, 560, 32, "slate", rx=4)
f.text(450, 130, "最坏 1000 次 → 1000 元", 14, INK, bold=True)
f.text(150, 188, "二分猜", 14, INK, "end", bold=True)
box(f, 170, 168, 6, 32, "green", rx=2)
f.text(190, 190, "最坏 10 次 → 10 元", 14, T["green"][0], "start", bold=True)
f.card(32, 226, W - 64, 50, "amber", ["规则要统一：如果“只剩一个可直接报告”，两种方法都各少一次"], size=14)
f.h = 226 + 50 + 24
f.save()

f = Fig("高阶-04-题", W, 0, "用 0–4 组成三位偶数", "从 0、1、2、3、4 中取三个不同的数字")
for i in range(5):
    f.card(70 + i * 70, 100, 54, 54, "blue", [str(i)], size=20, pad=4)
for i, (nm, note) in enumerate([("百位", "不能是 0"), ("十位", ""), ("个位", "必须是偶数")]):
    x = 470 + i * 100
    box(f, x, 100, 80, 80, "slate", rx=8)
    f.text(x + 40, 150, "?", 24, MUTED)
    f.text(x + 40, 200, nm, 13, INK, bold=True)
    if note:
        f.text(x + 40, 222, note, 12, T["red"][0])
f.card(70, 186, 334, 48, "amber", ["三个数字互不相同"], size=14)
ask(f, 254, "先排哪一位？个位是不是 0，会不会影响百位的选择数？")
f.save()

f = Fig("高阶-04-迁移", W, 0, "允许重复时：分三步相乘", "仍要求三位偶数，数字可以重复使用")
data = [("百位", "4 种", "1、2、3、4"), ("十位", "5 种", "0–4 都可以"), ("个位", "3 种", "0、2、4")]
for i, (nm, n, ex) in enumerate(data):
    x = 70 + i * 230
    f.card(x, 100, 170, 100, "blue", [n, ex], head=nm, size=14)
    if i < 2:
        f.text(x + 200, 158, "×", 24, INK, bold=True)
f.card(200, 222, 400, 52, "green", ["4 × 5 × 3 = 60"], size=18)
f.text(W / 2, 300, "每一步的选择数不受前面选法影响，才能直接相乘", 13, MUTED)
f.h = 324
f.save()

f = Fig("高阶-05-题", W, 0, "从 1–20 中任选 11 个数", "证明：一定有两个数的和是 21")
for i in range(20):
    r, c = divmod(i, 10)
    circle(f, 80 + c * 66, 120 + r * 60, 22, "slate")
    f.text(80 + c * 66, 126 + r * 60, str(i + 1), 15, INK)
ask(f, 232, "先试着选 10 个数，使任意两个的和都不是 21；第 11 个呢？")
f.save()

f = Fig("高阶-05-迁移", W, 0, "推广：1 到 2n 中任选 n+1 个", "把 2n 个数配成 n 个“盒子”，每个盒子内两数之和都是 2n+1")
items = ["1 与 2n", "2 与 2n−1", "3 与 2n−2", "……", "n 与 n+1"]
for i, s in enumerate(items):
    x = 40 + i * 148
    box(f, x, 108, 128, 70, "blue" if s != "……" else "slate", rx=10)
    f.text(x + 64, 150, s, 15, INK, bold=True)
f.text(W / 2, 204, "n 个盒子", 13, MUTED)
cw2 = (W - 64 - 16) / 2
f.card(32, 224, cw2, 64, "green", ["选 n+1 个 → 必有一个盒子里的两个数都被选"], size=13)
f.card(32 + cw2 + 16, 224, cw2, 64, "amber", ["只选前 n 个数 1, 2, …, n → 没有一对"], size=13, head="为什么 n 个不够")
f.h = 224 + 64 + 24
f.save()

f = Fig("高阶-06-题", W, 0, "40 人租桌子，至少留 2 个空位", "两种桌子，数量都是整数；求最低租金")


def tbl(f, x, y, seats, tone):
    w_ = 34 * (seats // 2) + 20
    box(f, x, y + 18, w_, 36, tone, rx=6)
    for i in range(seats // 2):
        circle(f, x + 27 + i * 34, y + 6, 9, tone, solid=True)
        circle(f, x + 27 + i * 34, y + 66, 9, tone, solid=True)
    return w_


tbl(f, 60, 100, 4, "blue")
tbl(f, 60, 200, 6, "green")
f.text(230, 142, "小桌：4 人，36 元", 15, T["blue"][0], "start", bold=True)
f.text(230, 242, "大桌：6 人，50 元", 15, T["green"][0], "start", bold=True)
f.card(520, 110, 248, 150, "slate", ["40 人", "至少留 2 个空位", "租金最低？"], size=15, head="需求")
ask(f, 296, "需要多少个座位？按大桌数量分类，每一类最少要几张小桌？")
f.save()

# =====================================================================
out("03-学习与测评")
f = Fig("学习测评闭环", W, 0, "一次学习的完整闭环", "不只看做对没有，还要记录提示次数和解释证据")
cs, cw = flow(f, 96, [("独立尝试", ["先不看答案"], "blue"), ("记录", ["提示次数", "卡在哪一步"], "slate"),
                      ("解释", ["用自己的话", "说依据、举反例"], "purple"), ("一周后复测", ["换一个新任务"], "amber"),
                      ("迁移", ["改一个条件", "再独立完成"], "green")], h=92, gap=24)
f.path(f"M{cs[4]:.0f},188 L{cs[4]:.0f},214 L{cs[0]:.0f},214 L{cs[0]:.0f},194", color=T["green"][0])
f.label((cs[0] + cs[4]) / 2, 214, "进入下一个阶段或补强", 12, T["green"][0])
levels = [("0", "未掌握", "red"), ("1", "提示后完成", "amber"), ("2", "独立完成", "blue"), ("3", "能够迁移", "green")]
cw4 = (W - 64 - 3 * 12) / 4
for i, (n, s, tone) in enumerate(levels):
    x = 32 + i * (cw4 + 12)
    f.rect(x, 262, cw4, 52, tone)
    f.badge(x + 26, 288, n, tone, 13)
    f.text(x + cw4 / 2 + 14, 293, s, 14, INK, bold=True)
f.text(32, 252, "掌握等级", 13, MUTED, "start", bold=True)
f.h = 314 + 28
f.save()

f = Fig("AI导师四步", W, 0, "AI 导师：四步引导，不直接给答案", "学生还没尝试时，不展示完整解答")
cs, cw = flow(f, 96, [("① 先问", ["你理解了什么？", "卡在哪里？"], "blue"), ("② 方向提示", ["只指方向", "不给步骤"], "purple"),
                      ("③ 拆小步", ["仍有困难时", "拆成小问题"], "amber"), ("④ 学生解释", ["说出依据", "完成一道变式"], "green")],
             h=96)
ask(f, 216, "每次提示都记入“提示次数”，用于判断掌握等级。", tag="记录")
f.save()

out("04-实施路线")
f = Fig("三年路线", W, 0, "初中三年：载体与重点阶段", "每周 2 次，每次 20–30 分钟；按真实掌握情况调整")
steps = [("七年级", "代数、方阵、数轴", "L1–L3", "blue"), ("八年级", "几何和函数", "强化 L4", "green"),
         ("九年级", "综合建模", "探索 L5–L6", "purple")]
sw_ = (W - 64 - 2 * 16) / 3
for i, (g, c_, l, tone) in enumerate(steps):
    x = 32 + i * (sw_ + 16)
    y = 196 - i * 48
    f.rect(x, y, sw_, 300 - y, tone)
    f.text(x + sw_ / 2, y + 32, g, 17, T[tone][0], bold=True)
    f.text(x + sw_ / 2, y + 58, c_, 14, INK)
    f.pill(x + sw_ / 2, y + 88, l, tone, 13, anchor="middle", solid=True)
f.h = 300 + 28
f.save()

print("done")
