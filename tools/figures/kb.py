"""知识库正文的示意图：00-顶层设计/images 与 02-学科思维/数学/images。

用法（在仓库根目录运行）：python3 tools/figures/kb.py
"""
import math, os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W, width

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def out(section):
    figlib.set_out(os.path.join(ROOT, section, "images"))


def flow(f, y, items, h=84, size=13, x0=32, x1=W - 32):
    """Horizontal row of cards (head, [lines], tone) joined by arrows. Returns card centers."""
    n = len(items)
    gap = 26
    cw = (x1 - x0 - gap * (n - 1)) / n
    xs = []
    for i, (head, lines, tone) in enumerate(items):
        x = x0 + i * (cw + gap)
        f.card(x, y, cw, h, tone, lines, size, head=head, pad=10)
        if i < n - 1:
            f.arrow(x + cw + 3, y + h / 2, x + cw + gap - 3, y + h / 2)
        xs.append(x + cw / 2)
    return xs, cw


def ret(f, xa, xb, ytop, ydown, text, tone="amber"):
    """Return arrow from card bottom at xa back to card bottom at xb."""
    f.path(f"M{xa},{ytop} V{ydown} H{xb} V{ytop + 2}", T[tone][0], 2)
    f.label((xa + xb) / 2, ydown, text, 12, T[tone][0])


def note(f, y, s, color=MUTED, size=13):
    f.text(W / 2, y, s, size, color, maxw=W - 64)


# =================== 00-顶层设计 ===================
out("00-顶层设计")

f = Fig("学习闭环", W, 280, "学习闭环", "每个知识点尽量完整走一遍：从真实问题出发，再回到新问题")
xs, cw = flow(f, 100, [("真实问题", ["生活或课本情境"], "amber"), ("观察与表示", ["画图、列表、举例"], "blue"),
                       ("解释和推理", ["说清为什么"], "purple"), ("验证", ["换例子、找反例"], "slate"),
                       ("迁移", ["用到新问题上"], "green")])
ret(f, xs[-1], xs[0], 186, 236, "迁移中又发现新问题")
f.save()

f = Fig("六阶段", W, 410, "六阶段成长体系", "从认识一个概念，到主动选择方法并反思；不设固定年级门槛")
stages = [("L1", "认知与理解", "辨认概念与反例"), ("L2", "原理与方法", "解释方法和条件"), ("L3", "独立应用", "独立解决典型任务"),
          ("L4", "拓展与迁移", "迁移到陌生情境"), ("L5", "综合与创新", "比较并改进方案"), ("L6", "内化与反思", "主动选择并反思")]
tones = ["slate", "blue", "blue", "green", "green", "purple"]
sw = (W - 64 - 5 * 8) / 6
base = 360
for i, ((lv, name, goal), tone) in enumerate(zip(stages, tones)):
    h = 120 + i * 28
    x = 32 + i * (sw + 8)
    f.rect(x, base - h, sw, h, tone, rx=10)
    f.pill(x + 10, base - h + 22, lv, tone, 12, solid=True)
    f.text(x + 10, base - h + 58, name, 14, T[tone][0], "start", True, maxw=sw - 16)
    f.text(x + 10, base - h + 82, goal, 12, INK, "start", maxw=sw - 14)
note(f, 388, "每个阶段用多次观察来判断，不以一次分数给孩子贴标签")
f.save()

# =================== 02-学科思维/数学 ===================
out("02-学科思维/数学")

# ---- 抽象 L1 ----
f = Fig("抽象-L1-相同结构", W, 380, "不同事物，相同结构", "保留和问题有关的信息，忽略无关的细节")
scenes = [("学生方阵", "dots"), ("地砖排列", "tiles"), ("棋盘交叉点", "grid")]
for i, (name, kind) in enumerate(scenes):
    y = 96 + i * 82
    f.rect(32, y, 330, 70, "slate")
    gx, gy = 52, y + 14
    for r in range(3):
        for c in range(6):
            cx, cy = gx + c * 16, gy + r * 16
            if kind == "dots":
                f.add(f'<circle cx="{cx+6}" cy="{cy+6}" r="5" fill="{T["blue"][0]}"/>')
            elif kind == "tiles":
                f.add(f'<rect x="{cx}" y="{cy}" width="13" height="13" rx="2" fill="{T["amber"][1]}" stroke="{T["amber"][0]}"/>')
    if kind == "grid":
        for r in range(3):
            f.add(f'<line x1="{gx}" y1="{gy+6+r*16}" x2="{gx+86}" y2="{gy+6+r*16}" stroke="{INK}" stroke-width="1.2"/>')
        for c in range(6):
            f.add(f'<line x1="{gx+6+c*16}" y1="{gy}" x2="{gx+6+c*16}" y2="{gy+44}" stroke="{INK}" stroke-width="1.2"/>')
            for r in range(3):
                f.add(f'<circle cx="{gx+6+c*16}" cy="{gy+6+r*16}" r="3" fill="{T["green"][0]}"/>')
    f.text(170, y + 32, name, 15, INK, "start", True)
    f.text(170, y + 54, "3 行，每行 6 个", 13, MUTED, "start")
    f.path(f"M364,{y+35} C440,{y+35} 440,211 520,211")
f.card(524, 176, 244, 70, "green", ["3 × 6 = 18"], 15, head="行数 × 列数")
note(f, 358, "问人数时，衣服颜色无关；如果要按颜色分组，颜色就变成有关的信息")
f.save()

# ---- 抽象 L2 ----
f = Fig("抽象-L2-木棒", W, 344, "连续拼正方形需要几根木棒？", "第一个正方形 4 根，之后每个和前一个共用一条边，只多 3 根")
def sticks(n, cx, y0, s=44):
    x0 = cx - n * s / 2
    for i in range(n):
        x = x0 + i * s
        segs = [(x, y0, x + s, y0, False), (x, y0 + s, x + s, y0 + s, False), (x + s, y0, x + s, y0 + s, False)]
        segs.append((x, y0, x, y0 + s, i > 0))
        for a, b, c, d, shared in segs:
            col = T["blue"][0] if shared else "#D08A2E"
            f.add(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{6 if shared else 5}" stroke-linecap="round"/>')
for n, cx, cnt, expr in [(1, 120, "4", "4"), (2, 330, "7", "4 + 3"), (3, 590, "10", "4 + 3 + 3")]:
    sticks(n, cx, 100)
    f.text(cx, 176, f"{n} 个正方形", 13, MUTED)
    f.text(cx, 204, expr, 15, INK)
    f.text(cx, 230, f"= {cnt} 根", 16, T["amber"][0], bold=True)
f.add(f'<line x1="32" y1="268" x2="58" y2="268" stroke="{T["blue"][0]}" stroke-width="6" stroke-linecap="round"/>')
f.text(66, 273, "蓝色是和前一个正方形共用的边", 13, MUTED, "start")
f.pill(W / 2, 308, "n 个正方形：4 + 3(n − 1) = 3n + 1 根", "green", 15, "middle", solid=True)
f.save()

# ---- 抽象 L3 ----
f = Fig("抽象-L3-方阵", W, 330, "正方形方阵的规律", "第 n 组有 n 行、每行 n 块，所以总数是 n²")
cell, gap = 22, 4
xs_ = [90, 220, 380, 580]
for n, cx in zip([1, 2, 3, 4], xs_):
    size = n * cell + (n - 1) * gap
    x0, y0 = cx - size / 2, 236 - size
    for r in range(n):
        for c in range(n):
            f.add(f'<rect x="{x0 + c*(cell+gap):.1f}" y="{y0 + r*(cell+gap):.1f}" width="{cell}" height="{cell}" rx="3" fill="{T["blue"][0]}" opacity="0.85"/>')
    f.text(cx, 262, f"{n} × {n} = {n*n}", 15, INK, bold=True)
f.text(700, 190, "……", 20, MUTED)
f.pill(W / 2, 302, "第 n 组：n × n = n²　　第 12 组：144 块", "green", 14, "middle", solid=True)
f.save()

# ---- 抽象 L4 ----
f = Fig("抽象-L4-迁移", W, 300, "把规律迁移到新问题", "先判断结构是否相同，再检查有没有新的限制条件")
f.card(32, 96, 180, 64, "slate", ["12 排，每排 15 座"], 13, head="礼堂座位")
f.card(32, 176, 180, 64, "slate", ["12 条横线 × 15 条竖线"], 12.5, head="棋盘交叉点")
f.path("M214,128 C236,128 236,168 254,168"); f.path("M214,208 C236,208 236,168 254,168")
f.card(258, 136, 196, 64, "blue", ["12 组，每组 15 个"], 13, head="相同结构")
f.arrow(456, 168, 482, 168)
f.card(486, 136, 96, 64, "green", ["180"], 20)
f.arrow(584, 168, 606, 168)
f.card(610, 104, 158, 128, "amber", ["两排各少 3 座", "180 − 6 = 174"], 13, head="有缺失要修正")
note(f, 274, "迁移不是照搬答案：结构相同才能用，条件变了就要修改模型")
f.save()

# ---- 抽象 L5 ----
f = Fig("抽象-L5-外框", W, 360, "同一圈方块，三种数法", "以 6 × 6 方阵为例，数最外面一圈蓝色方块（n ≥ 2）")
cs, cg = 30, 4
for r in range(6):
    for c in range(6):
        edge = r in (0, 5) or c in (0, 5)
        f.add(f'<rect x="{40 + c*(cs+cg)}" y="{100 + r*(cs+cg)}" width="{cs}" height="{cs}" rx="4" fill="{T["blue"][0] if edge else "#E2E8F0"}"/>')
methods = [("整体减内部", "n² − (n − 2)²", "36 − 16 = 20", "blue"), ("四边减重复的角", "4n − 4", "24 − 4 = 20", "purple"),
           ("上下两边 + 左右剩余", "2n + 2(n − 2)", "12 + 8 = 20", "green")]
for i, (m, expr, val, tone) in enumerate(methods):
    y = 100 + i * 70
    f.rect(290, y, 478, 58, tone)
    f.pill(304, y + 29, m, tone, 12)
    f.text(480, y + 34, expr, 16, INK, "start", True)
    f.text(752, y + 34, val, 14, T[tone][0], "end", True)
note(f, 334, "三个式子数的是同一批方块，所以一定相等；n = 1 时没有“内部”，不能套用")
f.save()

# ---- 抽象 L6 ----
f = Fig("抽象-L6-模型循环", W, 290, "把抽象变成习惯：建模循环", "以“为校园活动安排座位”为例")
xs, cw = flow(f, 100, [("确定目标", ["安排座位"], "amber"), ("选取变量", ["排数、每排座数"], "blue"),
                       ("建立关系", ["8 × 12 = 96"], "purple"), ("检查假设", ["通道扣除了吗？"], "slate"),
                       ("修正模型", ["每排留 2 空位", "可用 80 座"], "green")], h=92)
ret(f, xs[-1], xs[1], 194, 240, "条件变了，回到选取变量")
f.save()

# ---- 逻辑 L1 ----
f = Fig("逻辑-L1-条件方向", W, 380, "条件推出结论，方向不能反过来", "参加决赛的学生都通过了初赛。小林通过了初赛，他一定参加决赛吗？")
cx, cy = 210, 230
f.add(f'<circle cx="{cx}" cy="{cy}" r="130" fill="{T["blue"][1]}" stroke="{T["blue"][2]}" stroke-width="1.5"/>')
f.add(f'<circle cx="{cx+30}" cy="{cy+30}" r="62" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')
f.text(cx, cy - 92, "通过初赛", 15, T["blue"][0], bold=True)
f.text(cx + 30, cy + 34, "参加决赛", 15, T["green"][0], bold=True)
f.add(f'<circle cx="{cx-62}" cy="{cy-24}" r="7" fill="{T["amber"][0]}"/>')
f.text(cx - 62, cy - 38, "小林？", 13, T["amber"][0], bold=True)
for i, (s, ok, tip) in enumerate([("参加决赛 ⇒ 通过初赛", True, "绿圈都在蓝圈里，一定成立"),
                                   ("通过初赛 ⇒ 参加决赛", False, "蓝圈里还有绿圈外的部分，不一定"),
                                   ("正方形 ⇒ 矩形", True, "反过来不成立：长 4 宽 2 的矩形")]):
    y = 100 + i * 86
    tone = "green" if ok else "red"
    f.rect(392, y, 376, 70, "slate" if ok else "red")
    f.pill(406, y + 22, "✓ 成立" if ok else "✗ 不一定", tone, 12, solid=True)
    f.text(406 + 80, y + 27, s, 15, INK, "start", True)
    f.text(406, y + 54, tip, 13, MUTED, "start", maxw=350)
f.save()

# ---- 逻辑 L2 ----
f = Fig("逻辑-L2-证明链", W, 320, "从猜想到证明", "几个例子只能提出猜想；用一般表示推导，才能覆盖所有情况")
f.text(32, 110, "观察", 14, MUTED, "start", True)
xx = 80
for s in ["2 + 4 = 6", "4 + 6 = 10", "8 + 10 = 18"]:
    xx += f.pill(xx, 105, s, "slate", 13) + 10
f.text(xx + 6, 110, "→ 猜想：两个偶数的和是偶数", 14, T["amber"][0], "start", True)
f.text(32, 168, "证明", 14, MUTED, "start", True)
flow(f, 186, [("任意两个偶数", ["a、b 是整数"], "slate"), ("写成一般形式", ["2a 和 2b"], "blue"),
              ("提出公因数 2", ["2a + 2b = 2(a + b)"], "purple"), ("得出结论", ["和仍是偶数"], "green")], h=80)
note(f, 298, "证明要覆盖全部符合条件的对象；只检查三个例子不够")
f.save()

# ---- 逻辑 L3 ----
f = Fig("逻辑-L3-对顶角", W, 330, "两条直线相交：列式并写出依据", "相邻两个角分别是 3x 和 2x，求四个角")
cx, cy, L = 210, 200, 170
for deg in (36, -36):
    r = math.radians(deg)
    f.add(f'<line x1="{cx - L*math.cos(r):.1f}" y1="{cy + L*math.sin(r):.1f}" x2="{cx + L*math.cos(r):.1f}" y2="{cy - L*math.sin(r):.1f}" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
for (lx, ly, s, tone) in [(cx + 70, cy + 5, "2x", "blue"), (cx - 70, cy + 5, "2x", "blue"), (cx, cy - 52, "3x", "amber"), (cx, cy + 62, "3x", "amber")]:
    f.text(lx, ly, s, 17, T[tone][0], bold=True)
f.text(cx, 316, "左右两个角是对顶角，上下两个角也是对顶角", 12.5, MUTED)
steps = [("3x + 2x = 180°", "邻补角的和是 180°", "slate"), ("x = 36°", "解方程", "slate"),
         ("3x = 108°，2x = 72°", "代入计算", "green"), ("另外两个角也是 108°、72°", "对顶角相等", "green")]
for i, (s, why, tone) in enumerate(steps):
    y = 96 + i * 54
    f.rect(420, y, 348, 44, tone)
    f.text(434, y + 28, s, 14, INK, "start", True)
    f.pill(754, y + 22, why, "amber", 11.5, "end")
f.save()

# ---- 逻辑 L4 ----
f = Fig("逻辑-L4-反例", W, 300, "用反例检验一个说法", "说法：两个数的乘积为正，那么这两个数都是正数")
xs, cw = flow(f, 100, [("① 确认条件", ["乘积为正"], "slate"), ("② 试负数和边界", ["(−2) × (−3)"], "blue"),
                       ("③ 条件满足吗？", ["乘积 = 6，为正 ✓"], "blue"), ("④ 结论成立吗？", ["两数都是负数 ✗"], "red")], h=84)
f.card(32, 210, W - 64, 50, "green", ["找到一个反例，就能推翻“所有……都……”的说法"], 14)
note(f, 284, "反例必须满足原来的条件；用不满足条件的例子反驳，是无效的")
f.save()

# ---- 逻辑 L5 ----
f = Fig("逻辑-L5-两种证明", W, 390, "同一个结论，两种证明", "题目：一个整数的平方是奇数，证明这个整数是奇数")
for col, (name, tone, steps) in enumerate([("分类讨论", "blue", ["整数要么是偶数，要么是奇数", "偶数的平方是偶数，奇数的平方是奇数", "平方是奇数，只能属于奇数这一类"]),
                                            ("反证法", "purple", ["假设这个整数是偶数，记为 2k", "它的平方是 4k²，是偶数", "和“平方是奇数”矛盾，假设不成立"])]):
    x = 32 + col * 376
    f.pill(x, 104, name, tone, 14, solid=True)
    for i, s in enumerate(steps):
        y = 126 + i * 70
        f.rect(x, y, 360, 52, tone)
        f.text(x + 16, y + 32, s, 14, INK, "start", maxw=330)
        if i < 2: f.arrow(x + 40, y + 54, x + 40, y + 68)
    f.arrow(x + 180, 322, x + 180, 344, T[tone][0])
f.card(32, 346, W - 64, 34, "green", ["结论：这个整数是奇数"], 14)
f.save()

# ---- 逻辑 L6 ----
f = Fig("逻辑-L6-证据", W, 300, "形成证据意识", "小明用了某种方法后成绩提高了，能说明这个方法对所有人都有效吗？")
flow(f, 100, [("观察事实", ["用了新方法", "这次成绩提高"], "slate"), ("提出解释", ["也许方法有效"], "blue"),
              ("寻找其他证据", ["复习时间？", "题目难度？"], "amber"), ("修正结论", ["只能说：这次", "成绩有提高"], "green")], h=96)
note(f, 236, "一个案例不能支持“对所有人都有效”这种普遍结论", INK, 14)
note(f, 264, "两件事一起出现（相关），不等于一件导致另一件（因果）")
f.save()

# ---- 数形 L1 ----
f = Fig("数形-L1-数轴", W, 300, "让数字和图形互相解释", "温度从 −3°C 升到 2°C，变化了多少？")
y = 190
X = lambda v: 120 + (v + 5) * 56
f.arrow(X(-5.6), y, X(5.7), y, INK, 2)
for v in range(-5, 6):
    f.add(f'<line x1="{X(v)}" y1="{y-5}" x2="{X(v)}" y2="{y+5}" stroke="{INK}" stroke-width="1.5"/>')
    f.text(X(v), y + 26, str(v) if v >= 0 else "−" + str(-v), 13, MUTED)
f.path(f"M{X(-3)},{y-10} Q{(X(-3)+X(2))/2},{y-90} {X(2)},{y-12}", T["amber"][0], 2.5)
f.label((X(-3) + X(2)) / 2, y - 50, "向右走 5 格：升高 5°C", 13, T["amber"][0])
f.add(f'<circle cx="{X(-3)}" cy="{y}" r="8" fill="{T["blue"][0]}"/>')
f.add(f'<circle cx="{X(2)}" cy="{y}" r="8" fill="{T["green"][0]}"/>')
f.pill(X(-3), y - 102 + 30, "起点 −3", "blue", 12, "middle")
f.pill(X(2), y - 102 + 30, "终点 2", "green", 12, "middle")
note(f, 262, "变化量 = 终点 − 起点 = 2 − (−3) = 5；距离是变化量的绝对值", INK, 14)
f.save()

# ---- 数形 L2 ----
f = Fig("数形-L2-面积", W, 384, "用面积图看 (a + b)²", "边长为 a + b 的正方形，可以分成四块（a、b 为正数）")
x0, y0, A, B = 70, 110, 150, 90
blocks = [(x0, y0, A, A, "blue", "a²"), (x0 + A, y0, B, A, "amber", "ab"), (x0, y0 + A, A, B, "amber", "ab"), (x0 + A, y0 + A, B, B, "green", "b²")]
for x, y, w, h, tone, s in blocks:
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{T[tone][1]}" stroke="{T[tone][0]}" stroke-width="1.5"/>')
    f.text(x + w / 2, y + h / 2 + 6, s, 18, T[tone][0], bold=True)
f.text(x0 + A / 2, y0 - 10, "a", 15, INK, bold=True); f.text(x0 + A + B / 2, y0 - 10, "b", 15, INK, bold=True)
f.text(x0 - 14, y0 + A / 2 + 5, "a", 15, INK, bold=True); f.text(x0 - 14, y0 + A + B / 2 + 5, "b", 15, INK, bold=True)
f.card(380, 110, 388, 56, "green", ["(a + b)² = a² + 2ab + b²"], 17)
f.card(380, 182, 388, 56, "slate", ["a = 3，b = 2：25 = 9 + 6 + 6 + 4"], 15)
f.card(380, 254, 388, 76, "red", ["不是 a² + b²", "漏掉了两块 ab"], 14, head="常见错误")
f.save()

# ---- 数形 L3 ----
f = Fig("数形-L3-线段图", W, 330, "用线段图找数量关系", "甲、乙共有 84 本书，甲比乙多 12 本")
bx, bl, ex = 90, 300, 80
for i, (name, extra) in enumerate([("甲", True), ("乙", False)]):
    y = 104 + i * 64
    f.text(bx - 18, y + 24, name, 16, INK, "end", True)
    f.add(f'<rect x="{bx}" y="{y}" width="{bl}" height="36" rx="6" fill="{T["blue"][1]}" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
    f.text(bx + bl / 2, y + 24, "同样长的一段", 13, T["blue"][0])
    if extra:
        f.add(f'<rect x="{bx+bl}" y="{y}" width="{ex}" height="36" rx="6" fill="{T["amber"][1]}" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
        f.text(bx + bl + ex / 2, y + 24, "12", 15, T["amber"][0], bold=True)
f.path(f"M{bx+bl+ex+16},104 h10 V204 h-10", INK, 1.5, arrow=False)
f.text(bx + bl + ex + 34, 160, "合计 84", 15, INK, "start", True)
for i, s in enumerate(["84 − 12 = 72，剩下两段一样长", "乙 = 72 ÷ 2 = 36，甲 = 36 + 12 = 48", "也可以列方程：2x + 12 = 84"]):
    f.text(40, 262 + i * 24, ("①②③"[i]) + " " + s, 14, INK, "start")
f.save()

# ---- 数形 L4 ----
f = Fig("数形-L4-图像", W, 366, "从方程到图像：两种套餐怎么选", "A：每月 30 元 + 每 GB 2 元；B：每月 10 元 + 每 GB 4 元")
gx, gy, gw, gh = 80, 130, 380, 180
X = lambda v: gx + v / 20 * gw; Y = lambda v: gy + gh - v / 90 * gh
f.add(f'<rect x="{X(0)}" y="{gy}" width="{X(10)-X(0)}" height="{gh}" fill="{T["blue"][1]}"/>')
f.add(f'<rect x="{X(10)}" y="{gy}" width="{X(20)-X(10)}" height="{gh}" fill="{T["amber"][1]}"/>')
for v in (30, 60, 90):
    f.add(f'<line x1="{gx}" y1="{Y(v)}" x2="{gx+gw}" y2="{Y(v)}" stroke="#E5E7EB"/>')
    f.text(gx - 8, Y(v) + 4, str(v), 12, MUTED, "end")
f.arrow(gx, gy + gh, gx + gw + 14, gy + gh, INK, 1.5); f.arrow(gx, gy + gh, gx, gy - 14, INK, 1.5)
for v in (0, 5, 10, 15, 20): f.text(X(v), gy + gh + 20, str(v), 12, MUTED)
f.text(gx + gw / 2, gy + gh + 40, "每月流量 x（GB）", 12, MUTED)
f.text(gx - 8, gy - 20, "费用 y（元）", 12, MUTED, "start")
f.add(f'<line x1="{X(0)}" y1="{Y(30)}" x2="{X(20)}" y2="{Y(70)}" stroke="{T["amber"][0]}" stroke-width="3" stroke-linecap="round"/>')
f.add(f'<line x1="{X(0)}" y1="{Y(10)}" x2="{X(20)}" y2="{Y(90)}" stroke="{T["blue"][0]}" stroke-width="3" stroke-linecap="round"/>')
f.text(X(20) + 8, Y(70) + 5, "A", 14, T["amber"][0], "start", True)
f.text(X(20) + 8, Y(90) + 5, "B", 14, T["blue"][0], "start", True)
f.add(f'<circle cx="{X(10)}" cy="{Y(50)}" r="6" fill="{T["red"][0]}" stroke="#fff" stroke-width="2"/>')
f.text(X(10) + 10, Y(50) + 22, "(10, 50)", 12, T["red"][0], "start", True)
f.text(X(5), gy + 20, "B 更省", 13, T["blue"][0], bold=True)
f.text(X(15), gy + 20, "A 更省", 13, T["amber"][0], bold=True)
for i, (s, tone) in enumerate([("A：y = 30 + 2x", "amber"), ("B：y = 10 + 4x", "blue"), ("交点：x = 10 时都是 50 元", "red"), ("少于 10 GB 选 B，多于 10 GB 选 A", "green")]):
    y = 116 + i * 50
    f.rect(500, y, 268, 40, tone)
    f.text(514, y + 25, s, 13.5, INK, "start", maxw=244)
f.save()

# ---- 数形 L5 ----
f = Fig("数形-L5-切角", W, 340, "同一个图形，两种算面积的方法", "长 12、宽 8 的长方形，切掉角上一个长 5、宽 3 的长方形")
s = 18
for col, (name, tone) in enumerate([("整体减部分", "blue"), ("分割成两块", "green")]):
    x0, y0 = 60 + col * 380, 120
    f.pill(x0, 100, name, tone, 13, solid=True)
    cutx, cuty = x0 + 7 * s, y0
    if col == 0:
        f.add(f'<rect x="{x0}" y="{y0}" width="{12*s}" height="{8*s}" fill="{T["blue"][1]}" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
        f.add(f'<rect x="{cutx}" y="{cuty}" width="{5*s}" height="{3*s}" fill="#FFFFFF" stroke="{T["red"][0]}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        f.text(cutx + 2.5 * s, cuty + 1.5 * s + 5, "5 × 3", 13, T["red"][0], bold=True)
        f.text(x0 + 6 * s, y0 + 8 * s - 16, "12 × 8", 15, T["blue"][0], bold=True)
        expr = "12 × 8 − 5 × 3 = 81"
    else:
        f.add(f'<rect x="{x0}" y="{y0 + 3*s}" width="{12*s}" height="{5*s}" fill="{T["green"][1]}" stroke="{T["green"][0]}" stroke-width="1.5"/>')
        f.add(f'<rect x="{x0}" y="{y0}" width="{7*s}" height="{3*s}" fill="{T["amber"][1]}" stroke="{T["amber"][0]}" stroke-width="1.5"/>')
        f.text(x0 + 6 * s, y0 + 5.5 * s + 5, "12 × 5", 15, T["green"][0], bold=True)
        f.text(x0 + 3.5 * s, y0 + 1.5 * s + 5, "7 × 3", 13, T["amber"][0], bold=True)
        expr = "12 × 5 + 7 × 3 = 81"
    f.text(x0 + 6 * s, y0 + 8 * s + 34, expr, 16, INK, bold=True)
note(f, 326, "两种方法结果相同；分割时要检查：不重叠、不遗漏")
f.save()

# ---- 数形 L6 ----
f = Fig("数形-L6-选图", W, 352, "根据问题选择合适的图", "图是思考工具，不是装饰：先看问题类型，再选表示方法")
cards = [("顺序或距离", "数轴", "blue"), ("数量的多少关系", "线段图", "amber"), ("乘积与分解", "面积图", "green"), ("两个变量的关系", "坐标图", "purple")]
cw = (W - 64 - 3 * 16) / 4
for i, (q, rep, tone) in enumerate(cards):
    x = 32 + i * (cw + 16); fg = T[tone][0]
    f.rect(x, 96, cw, 210, tone)
    f.text(x + cw / 2, 124, q, 13, MUTED, maxw=cw - 16)
    ix, iy = x + 24, 150
    if i == 0:
        f.add(f'<line x1="{ix}" y1="{iy+40}" x2="{ix+cw-48}" y2="{iy+40}" stroke="{fg}" stroke-width="2"/>')
        for k in range(5):
            f.add(f'<line x1="{ix+10+k*30}" y1="{iy+34}" x2="{ix+10+k*30}" y2="{iy+46}" stroke="{fg}" stroke-width="2"/>')
        f.add(f'<circle cx="{ix+40}" cy="{iy+40}" r="6" fill="{fg}"/><circle cx="{ix+130}" cy="{iy+40}" r="6" fill="{fg}"/>')
    elif i == 1:
        f.add(f'<rect x="{ix}" y="{iy+14}" width="90" height="20" rx="4" fill="#fff" stroke="{fg}" stroke-width="2"/>')
        f.add(f'<rect x="{ix+90}" y="{iy+14}" width="40" height="20" rx="4" fill="{fg}" opacity="0.5"/>')
        f.add(f'<rect x="{ix}" y="{iy+46}" width="90" height="20" rx="4" fill="#fff" stroke="{fg}" stroke-width="2"/>')
    elif i == 2:
        f.add(f'<rect x="{ix+20}" y="{iy}" width="80" height="80" fill="#fff" stroke="{fg}" stroke-width="2"/>')
        f.add(f'<line x1="{ix+70}" y1="{iy}" x2="{ix+70}" y2="{iy+80}" stroke="{fg}" stroke-width="2"/>')
        f.add(f'<line x1="{ix+20}" y1="{iy+50}" x2="{ix+100}" y2="{iy+50}" stroke="{fg}" stroke-width="2"/>')
    else:
        f.add(f'<line x1="{ix+10}" y1="{iy+80}" x2="{ix+130}" y2="{iy+80}" stroke="{INK}" stroke-width="1.5"/>')
        f.add(f'<line x1="{ix+10}" y1="{iy+80}" x2="{ix+10}" y2="{iy}" stroke="{INK}" stroke-width="1.5"/>')
        f.add(f'<line x1="{ix+10}" y1="{iy+55}" x2="{ix+125}" y2="{iy+15}" stroke="{fg}" stroke-width="2.5"/>')
        f.add(f'<line x1="{ix+10}" y1="{iy+72}" x2="{ix+125}" y2="{iy+5}" stroke="{T["amber"][0]}" stroke-width="2.5"/>')
    f.text(x + cw / 2, 270, rep, 17, fg, bold=True)
note(f, 334, "画完检查：单位、比例、适用范围有没有标清楚")
f.save()
print("ok")
