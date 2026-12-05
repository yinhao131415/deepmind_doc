"""精讲课 05 逆向思维：推导图、误区图和变式图。

在仓库根目录运行：python3 tools/figures/course05.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, chain

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-学科思维/数学", "images"))


def cells(f, x, y, vals, cw, ch, tones, size=15, sub=None):
    for i, v in enumerate(vals):
        f.rect(x + i * cw, y, cw - 4, ch, tones[i], rx=6)
        f.text(x + i * cw + (cw - 4) / 2, y + ch / 2 + 5, str(v), size, INK, bold=True)
        if sub:
            f.text(x + i * cw + (cw - 4) / 2, y + ch + 18, sub[i], 11, T[tones[i]][0])


def bars(f, x0, base, vals, labels, k, bw, gap, tones, vmin):
    for i, v in enumerate(vals):
        x = x0 + i * (bw + gap)
        h = (v - vmin) * k
        box(f, x, base - h, bw, h, tones[i], rx=3)
        f.text(x + bw / 2, base - h + 20, str(v), 13, INK, bold=True)
        f.text(x + bw / 2, base + 18, labels[i], 11, MUTED)
    line(f, x0 - 12, base, x0 + len(vals) * (bw + gap) - gap + 12, base, MUTED)


# ---------------- L1 ----------------
# ---------------- L2 ----------------
f = Fig("05-L2-枚举", W, 0, "有序枚举与停止条件", "宽 a 从 1 开始增加，a×a 超过 48 时停止")
heads = ["宽 a", "48 ÷ a", "长 b", "周长"]
rows = [("1", "48", "48", "98"), ("2", "24", "24", "52"), ("3", "16", "16", "38"), ("4", "12", "12", "32"),
        ("5", "9.6", "不整除", "—"), ("6", "8", "8", "28"), ("7", "7×7=49>48", "停止", "")]
cw, ch, X, Y = 150, 30, 60, 92
for c, hd in enumerate(heads):
    f.rect(X + c * cw, Y, cw, ch, "blue", rx=0)
    f.text(X + c * cw + cw / 2, Y + 20, hd, 13, INK, bold=True)
for r, row in enumerate(rows):
    tone = "red" if r == 6 else ("slate" if r == 4 else ("green" if r == 5 else "slate"))
    for c, s_ in enumerate(row):
        f.rect(X + c * cw, Y + (r + 1) * ch, cw, ch, tone, rx=0, fill="#FFFFFF" if tone == "slate" else None)
        col = MUTED if r == 4 else INK
        f.text(X + c * cw + cw / 2, Y + (r + 1) * ch + 20, s_, 13, col, bold=(r == 5 and c == 3))
f.text(X + 4 * cw + 12, Y + 6 * ch + 20, "← 周长最小", 12, T["green"][0], "start", bold=True)
f.h = Y + 8 * ch + 28
f.save()

# ---------------- L3 ----------------
f = Fig("05-L3-误区", W, 0, "比例倒推：画出原水量的三等份", "用掉原水量的 1/3，剩下的 2/3 是 28 升")
X, Y, u = 100, 112, 150
for i in range(3):
    tone = "slate" if i == 0 else "blue"
    box(f, X + i * u, Y, u, 48, tone, rx=0, dash="5 4" if i == 0 else None)
    f.text(X + i * u + u / 2, Y + 30, "用掉" if i == 0 else "14", 15, MUTED if i == 0 else INK, bold=True)
f.add(f'<path d="M{X + u},{Y + 60} v8 h{2 * u} v-8" fill="none" stroke="{T["blue"][0]}" stroke-width="1.5"/>')
f.text(X + 2 * u, Y + 88, "剩下 2/3 = 40 − 12 = 28，每份 14", 13, T["blue"][0], bold=True)
f.add(f'<path d="M{X},{Y - 8} v-8 h{3 * u} v8" fill="none" stroke="{INK}" stroke-width="1.5"/>')
f.text(X + 1.5 * u, Y - 22, "原水量 = 3 份 = 42", 13, INK, bold=True)
cw2 = (W - 64 - 16) / 2
f.card(32, 226, cw2, 70, "red", ["28 × 4/3 ≈ 37.3", "检验：37.3 → 24.9 → 36.9 ≠ 40"], head="错：把 1/3 当成剩下量的 1/3", size=13)
f.card(48 + cw2, 226, cw2, 70, "green", ["28 ÷ (2/3) = 42", "检验：42 → 28 → 40"], head="对：28 是原水量的 2/3", size=13)
f.h = 226 + 70 + 24
f.save()

f = Fig("05-L3-两天", W, 0, "两天卖苹果的倒推", "从最后剩下的 5 个往回走，每一天都先撤销“多卖 2 个”")
xs = [40, 300, 560]
labels = [("原有", "32"), ("第一天卖后", "14"), ("第二天卖后", "5")]
for x, (a, b) in zip(xs, labels):
    f.card(x, 110, 200, 70, "blue" if b != "5" else "green", [b], head=a, size=16)
for i, s_ in enumerate(["(14 + 2) × 2 = 32", "(5 + 2) × 2 = 14"]):
    xa, xb = xs[i] + 204, xs[i + 1] - 4
    f.arrow(xb, 145, xa, 145, color=T["amber"][0], sw=2)
    f.label((xa + xb) / 2, 128, "倒推", 12, T["amber"][0])
    f.text((xa + xb) / 2, 206, s_, 13, INK, bold=True)
ask(f, 232, "正向检验：32 卖出 16+2=18 剩 14，再卖出 7+2=9 剩 5。", tag="检验")
f.save()

# ---------------- L4 ----------------
f = Fig("05-L4-上界", W, 0, "和为 30 时积的变化", "两数写成 15+t 和 15−t，积 = 225 − t²（纵轴从 150 开始）")
vals = [225 - t * t for t in range(8)]
labels = [f"{15 + t}×{15 - t}" for t in range(8)]
tones = ["slate"] * 8
tones[3] = "green"
base, k = 320, 2.4
y230 = base - (230 - 150) * k
line(f, 50, y230, 760, y230, T["red"][0], 1.5, "6 4")
f.text(760, y230 - 6, "积 230：比最大值还大，不可能", 12, T["red"][0], "end")
bars(f, 70, base, vals, labels, k, 64, 24, tones, 150)
f.h = base + 44
f.save()

f = Fig("05-L4-周长", W, 0, "周长 40 米时面积的变化", "长 + 宽 = 20，面积 = 100 − t²（纵轴从 60 开始）")
vals = [100 - t * t for t in range(6)]
labels = [f"{10 + t}×{10 - t}" for t in range(6)]
tones = ["green", "green"] + ["slate"] * 4
base, k = 320, 4.6
y101 = base - (101 - 60) * k
line(f, 50, y101, 760, y101, T["red"][0], 1.5, "6 4")
f.text(760, y101 - 8, "101：超过最大值 100", 12, T["red"][0], "end")
bars(f, 90, base, vals, labels, k, 72, 36, tones, 60)
f.h = base + 44
f.save()

# ---------------- L5 ----------------
f = Fig("05-L5-状态表", W, 0, "从 0 枚往回判断每个状态", "红色：轮到的人必败；绿色：轮到的人能把对手送进红色")
n = 13
cw = (W - 64) / n
tones = ["red" if s % 4 == 0 else "green" for s in range(n)]
sub = ["必败" if s % 4 == 0 else "必胜" for s in range(n)]
cells(f, 32, 150, list(range(n)), cw, 46, tones, sub=sub)
x4 = 32 + 4 * cw + (cw - 4) / 2
for j in (1, 2, 3):
    xj = 32 + (4 - j) * cw + (cw - 4) / 2
    f.path(f"M{x4},146 Q{(x4 + xj) / 2},{112 - 8 * j} {xj},146", color=T["red"][0])
f.label(x4 - 1.5 * cw, 96, "4 枚：取 1、2、3 后对手都面对必胜", 12, T["red"][0])
ask(f, 236, "21 = 20 + 1：先取 1 枚留下 20，之后对手取 k 枚，你取 4 − k 枚。", tag="策略")
f.save()

f = Fig("05-L5-反规则", W, 0, "“取最后一枚者输”的状态表", "剩 1 枚时轮到的人只能取走它，所以 1 是必败")
n = 13
cw = (W - 64) / n
vals = list(range(1, n + 1))
tones = ["red" if s % 4 == 1 else "green" for s in vals]
sub = ["必败" if s % 4 == 1 else "必胜" for s in vals]
cells(f, 32, 110, vals, cw, 46, tones, sub=sub)
ask(f, 196, "必败状态是 1、5、9、13、17、21：21 枚时先手必败。", tag="结论")
f.save()

# ---------------- L6 ----------------
f = Fig("05-L6-三类", W, 0, "逆推的三种情况", "先判断属于哪一类，再决定能说“一定”还是只能说“可能”")
items = [("唯一", "green", ["×3 + 7 = 40 → 11", "某数加 9 得 20 → 11"], "可以说“一定”"),
         ("有几种可能", "amber", ["平方 = 25 → 5 或 −5", "绝对值 = 4 → 4 或 −4"], "列出全部可能"),
         ("无法确定", "red", ["× 0 + 3 = 3 → 任何数", "考了高分 → 原因很多"], "需要更多证据")]
pw = (W - 64 - 32) / 3
for i, (hd, tone, ls, tag) in enumerate(items):
    x0 = 32 + i * (pw + 16)
    f.card(x0, 92, pw, 120, tone, ls, head=hd, size=13)
    f.pill(x0 + pw / 2, 236, tag, tone, 13, anchor="middle", solid=True)
ask(f, 266, "补充条件（如“这个数是负数”）可以把“几种可能”变成“唯一”。", tag="记住")
f.save()

# ================= L1 例子图 =================
def twoway(f, y, states, fwd, back, h=52, gap=130, size=16):
    """上排正向（左→右），下排倒推（右→左）。"""
    n = len(states)
    bw = (W - 64 - (n - 1) * gap) / n
    xs = [32 + i * (bw + gap) for i in range(n)]
    f.text(32, y - 12, "正向：按顺序做", 13, T["blue"][0], "start", bold=True)
    for i, st in enumerate(states):
        f.card(xs[i], y, bw, h, "blue", [st], size=size, pad=8)
        if i < n - 1:
            f.arrow(xs[i] + bw + 6, y + h / 2, xs[i + 1] - 6, y + h / 2, color=T["blue"][0])
            f.label(xs[i] + bw + gap / 2, y + h / 2 - 14, fwd[i], 14, INK)
    y2 = y + h + 64
    f.text(32, y2 - 12, "倒推：从右往左，最后做的一步最先撤销", 13, T["amber"][0], "start", bold=True)
    for i, st in enumerate(states):
        f.card(xs[i], y2, bw, h, "green" if i == 0 else "amber", [st], size=size, pad=8)
    for k, i in enumerate(range(n - 2, -1, -1)):
        f.arrow(xs[i + 1] - 6, y2 + h / 2, xs[i] + bw + 6, y2 + h / 2, color=T["amber"][0])
        f.label(xs[i] + bw + gap / 2, y2 + h / 2 - 14, back[i], 14, INK)
        f.text(xs[i] + bw + gap / 2, y2 + h / 2 + 22, f"第 {k + 1} 步", 12, T["amber"][0])
    return y2 + h


f = Fig("05-L1-例1", W, 0, "乘 3 再加 7 得 40：倒着走回去", "下排从 40 出发：先撤销 +7，再撤销 ×3")
yb = twoway(f, 112, ["11", "33", "40"], ["× 3", "+ 7"], ["÷ 3", "− 7"])
ask(f, yb + 40, "检验：11 × 3 + 7 = 40，正好回到结果。", tag="检验")
f.save()

f = Fig("05-L1-例2", W, 0, "加 5 再乘 2 得 30：倒着走回去", "下排从 30 出发：先撤销 ×2，再撤销 +5")
yb = twoway(f, 112, ["10", "15", "30"], ["+ 5", "× 2"], ["− 5", "÷ 2"])
ask(f, yb + 40, "检验：(10 + 5) × 2 = 30，正好回到结果。", tag="检验")
f.save()

f = Fig("05-L1-例3", W, 0, "上学和回家的路线", "回家时把每一步反过来，顺序也反过来（按比例画）")
k = 1.6
hx, hy = 110, 300
cx, sy = hx + 200 * k, hy - 100 * k
f.path(f"M{hx},{hy} H{cx} V{sy + 14}", color=T["blue"][0], sw=3)
o = 16
f.path(f"M{cx + o},{sy} V{hy + o} H{hx + 14}", color=T["amber"][0], sw=3, dash="8 5")
circle(f, hx, hy, 12, "green", solid=True)
f.text(hx, hy + 38, "家", 15, INK, bold=True)
circle(f, cx, sy, 12, "blue", solid=True)
f.text(cx, sy - 20, "学校", 15, INK, bold=True)
f.text((hx + cx) / 2, hy - 14, "① 向东 200 米", 14, T["blue"][0], bold=True)
f.text(cx - 14, (hy + sy) / 2 + 5, "② 向北 100 米", 14, T["blue"][0], "end", bold=True)
f.text(cx + o + 14, (hy + sy) / 2 + 5, "① 向南 100 米", 14, T["amber"][0], "start", bold=True)
f.text((hx + cx) / 2, hy + o + 24, "② 向西 200 米", 14, T["amber"][0], bold=True)
f.arrow(740, 150, 740, 104, color=MUTED, sw=1.5)
f.text(740, 168, "北", 13, MUTED, bold=True)
f.card(590, 196, 180, 46, "blue", ["去：东 → 北"], size=14)
f.card(590, 254, 180, 46, "amber", ["回：南 → 西"], size=14)
f.h = hy + o + 50
f.save()

f = Fig("05-L1-例4", W, 0, "穿鞋袜和脱鞋袜", "穿的顺序是“先袜子、后鞋”，脱的顺序正好相反")
yb = twoway(f, 112, ["光脚", "穿着袜子", "穿好鞋"], ["穿袜子", "穿鞋"], ["脱袜子", "脱鞋"])
ask(f, yb + 40, "如果先脱袜子，鞋还在脚上，脱不下来。", tag="想一想")
f.save()

# ================= L2 更多例子图 =================
f = Fig("05-L2-例1", W, 0, "24 人排成长方形队伍", "行数从 1 开始试；每个点是一个人")
y = 104
d = 13
for r, c in [(1, 24), (2, 12), (3, 8), (4, 6)]:
    f.text(32, y + r * d / 2 + 5, f"{r} 行 × {c} 人", 14, INK, "start", bold=True)
    for i in range(r):
        for j in range(c):
            circle(f, 160 + j * d + d / 2, y + i * d + d / 2, 4.2, "blue", solid=True)
    y += r * d + 24
f.card(520, 214, 248, 60, "red", ["5 不能整除 24", "5 × 5 = 25 > 24，停止"], size=13)
f.card(520, 140, 248, 50, "green", ["共 4 种"], size=15)
ask(f, y + 6, "再往后试 6、8、12、24，只是把前面的队伍转过来。", tag="为什么停")
f.save()

f = Fig("05-L2-例2", W, 0, "积为 18 的两个正整数", "较小的数 a 从 1 开始试，a × a 超过 18 时停止")
heads = ["较小的数 a", "另一个数", "两数之和"]
rows = [("1", "18", "19"), ("2", "9", "11"), ("3", "6", "9"), ("4", "不能整除", "—"), ("5", "5×5=25>18", "停止")]
cw, ch, X, Y = 190, 34, 115, 96
for c, hd in enumerate(heads):
    f.rect(X + c * cw, Y, cw, ch, "blue", rx=0)
    f.text(X + c * cw + cw / 2, Y + 22, hd, 14, INK, bold=True)
for r, row in enumerate(rows):
    tone = "green" if r == 2 else ("red" if r == 4 else "slate")
    for c, s_ in enumerate(row):
        f.rect(X + c * cw, Y + (r + 1) * ch, cw, ch, tone, rx=0, fill="#FFFFFF" if tone == "slate" else None)
        f.text(X + c * cw + cw / 2, Y + (r + 1) * ch + 22, s_, 14, MUTED if r == 3 else INK, bold=(r == 2 and c == 2))
f.text(X + 3 * cw + 10, Y + 3 * ch + 22, "← 最小", 13, T["green"][0], "start", bold=True)
ask(f, Y + 6 * ch + 20, "两个数越接近，和越小：3 + 6 = 9。", tag="结论")
f.save()

f = Fig("05-L2-例3", W, 0, "17 是质数吗？", "只要试到 a × a 超过 17 为止")
items = [("2", "17 ÷ 2 = 8 余 1", "slate"), ("3", "17 ÷ 3 = 5 余 2", "slate"), ("4", "17 ÷ 4 = 4 余 1", "slate"),
         ("5", "5 × 5 = 25 > 17", "red")]
pw = (W - 64 - 3 * 12) / 4
for i, (a, s_, tone) in enumerate(items):
    x0 = 32 + i * (pw + 12)
    f.card(x0, 100, pw, 84, tone, [s_, "停止" if tone == "red" else "不能整除"], head=f"试 {a}", size=13)
f.text(W / 2, 222, "如果 17 = a × b，并且 a 不大于 b，那么 a × a 不会超过 17。", 14, INK)
f.text(W / 2, 248, "所以试到 4 就够了：2、3、4 都不行，17 只能写成 1 × 17。", 14, INK)
ask(f, 272, "17 是质数。", tag="结论")
f.save()

# ================= L3–L6 例子图 =================
def brace(f, x, y, w, up=True, color=INK):
    d = -8 if up else 8
    f.add(f'<path d="M{x:.1f},{y} v{d} h{w:.1f} v{-d}" fill="none" stroke="{color}" stroke-width="1.5"/>')


# ---- L3 ----
f = Fig("05-L3-例1", W, 0, "图书角：借出 2/5，又还回 6 本", "把原来的书平均分成 5 份：借出 2 份，剩 3 份")
X, Y, u = 70, 132, 104
for i in range(5):
    out = i < 2
    box(f, X + i * u, Y, u, 50, "slate" if out else "blue", rx=0, dash="5 4" if out else None)
    f.text(X + i * u + u / 2, Y + 31, "借出" if out else "8 本", 15, MUTED if out else INK, bold=True)
u6 = u * 6 / 8
box(f, X + 5 * u, Y, u6, 50, "amber", rx=0)
f.text(X + 5 * u + u6 / 2, Y + 31, "还回 6", 14, T["amber"][0], bold=True)
brace(f, X, Y - 10, 5 * u)
f.text(X + 2.5 * u, Y - 26, "原来：5 份 = 8 × 5 = 40 本", 14, INK, bold=True)
brace(f, X + 2 * u, Y + 60, 3 * u + u6, up=False, color=T["blue"][0])
f.text(X + 2 * u + (3 * u + u6) / 2, Y + 90, "现在 30 本 = 3 份 + 6 本", 14, T["blue"][0], bold=True)
ask(f, Y + 116, "倒推：30 − 6 = 24 是 3 份，每份 8 本，原来 8 × 5 = 40 本。", tag="倒推")
f.save()

f = Fig("05-L3-例2", W, 0, "先打八折、再减 20 元：倒推原价", "八折是“原价的 80%”，撤销它要除以 0.8")
yb = twoway(f, 112, ["200 元", "160 元", "140 元"], ["打八折", "减 20 元"], ["÷ 0.8", "+ 20"])
ask(f, yb + 40, "检验：200 × 0.8 − 20 = 140，正好是付的钱。", tag="检验")
f.save()

f = Fig("05-L3-例3", W, 0, "剪绳子：先剪 30%，再剪 2 米", "每一小格代表 1 米；30% 是“全长”的 30%")
X, Y, u = 70, 132, 66
for a, b, tone, txt in [(0, 3, "red", "剪去 30%（3 米）"), (3, 5, "amber", "剪去 2 米"), (5, 10, "green", "还剩 5 米")]:
    box(f, X + a * u, Y, (b - a) * u, 40, tone, rx=0, dash="5 4" if tone != "green" else None)
    f.text(X + (a + b) * u / 2, Y + 26, txt, 14, T[tone][0], bold=True)
for i in range(11):
    line(f, X + i * u, Y + 40, X + i * u, Y + 47, MUTED)
brace(f, X, Y - 10, 10 * u)
f.text(X + 5 * u, Y - 26, "全长 = 10 米", 14, INK, bold=True)
brace(f, X + 3 * u, Y + 56, 7 * u, up=False, color=T["blue"][0])
f.text(X + 6.5 * u, Y + 86, "剪去 30% 后剩 70% = 5 + 2 = 7 米", 14, T["blue"][0], bold=True)
ask(f, Y + 112, "倒推：5 + 2 = 7 米是全长的 70%，全长 7 ÷ 0.7 = 10 米。", tag="倒推")
f.save()

# ---- L4 ----
def pair_table(f, y, pairs, hit, unit=""):
    """因数对表：上行 a × b，下行 a + b；hit 是命中的那一列。"""
    cw = min(118, (W - 140) // len(pairs))
    x0 = 110
    f.text(x0 - 14, y + 27, "积", 13, MUTED, "end", bold=True)
    f.text(x0 - 14, y + 79, "和", 13, MUTED, "end", bold=True)
    for i, (a, b) in enumerate(pairs):
        tone = "green" if i == hit else "slate"
        x = x0 + i * cw
        f.rect(x, y, cw - 8, 42, tone, rx=6, fill=None if i == hit else "#FFFFFF")
        f.text(x + (cw - 8) / 2, y + 27, f"{a} × {b}", 14, INK, bold=True)
        f.rect(x, y + 52, cw - 8, 42, tone, rx=6, fill=None if i == hit else "#FFFFFF")
        f.text(x + (cw - 8) / 2, y + 79, f"{a + b}{unit}", 14, T[tone][0] if i == hit else INK, bold=True)


f = Fig("05-L4-例1", W, 0, "和是 16，积是 60", "从积出发：把 60 写成两个正整数相乘，按较小的数从 1 开始列，再看和")
pair_table(f, 110, [(1, 60), (2, 30), (3, 20), (4, 15), (5, 12), (6, 10)], 5)
f.text(110, 236, "较小的数再往上试：7、8 不能整除 60，到 8 × 8 = 64 已超过 60，停止。", 13, INK, "start")
ask(f, 262, "和是 16 的只有 6 × 10：两数是 10 和 6。检验：10 + 6 = 16，10 × 6 = 60。", tag="解")
f.save()

f = Fig("05-L4-例2", W, 0, "36 米栏杆围花坛，面积 77", "长 + 宽 = 36 ÷ 2 = 18；把 77 写成两个整数相乘，看哪一组的和是 18")
pair_table(f, 110, [(1, 77), (7, 11)], 1)
k = 13
bx, base = 400, 220
box(f, bx, base - 7 * k, 11 * k, 7 * k, "green", rx=0)
f.text(bx + 11 * k / 2, base - 7 * k / 2 + 6, "长 11 米，宽 7 米", 14, INK, bold=True)
f.text(bx + 11 * k / 2, base + 20, "按比例画", 11, MUTED)
ask(f, 262, "7 × 11 = 77，7 + 11 = 18：长 11 米，宽 7 米。检验：(11 + 7) × 2 = 36。", tag="解")
f.save()

f = Fig("05-L4-例3", W, 0, "和是 14，积能是 50 吗？", "两个正整数的和是 14：两数越接近，积越大（纵轴从 25 开始）")
base, k = 300, 8
y50 = base - (50 - 25) * k
line(f, 70, y50, 760, y50, T["red"][0], 1.5, "6 4")
f.text(760, y50 - 8, "积 50：比最大值 49 还大", 12, T["red"][0], "end")
tones = ["green"] + ["slate"] * 4
bars(f, 130, base, [49, 48, 45, 40, 33], ["7×7", "8×6", "9×5", "10×4", "11×3"], k, 80, 40, tones, 25)
ask(f, base + 40, "1 × 13 到 7 × 7 的积是 13、24、33、40、45、48、49：最大 49，积 50 的整数一定不存在。", tag="结论")
f.save()

# ---- L5 ----
f = Fig("05-L5-例1", W, 0, "抢报 20：从终点往回找关键数", "每次报 1 个或 2 个连续的数；绿色是要抢到的数")
n = 20
cw = (W - 64) / n
tones = ["green" if v % 3 == 2 else "slate" for v in range(1, n + 1)]
cells(f, 32, 150, list(range(1, n + 1)), cw, 44, tones, size=14)
keys = [v for v in range(1, n + 1) if v % 3 == 2]
for a, b in zip(keys, keys[1:]):
    xa = 32 + (a - 1) * cw + (cw - 4) / 2
    xb = 32 + (b - 1) * cw + (cw - 4) / 2
    f.path(f"M{xa:.1f},146 Q{(xa + xb) / 2:.1f},110 {xb:.1f},146", color=T["green"][0])
    f.label((xa + xb) / 2, 112, "+3", 11, T["green"][0])
f.text(W / 2, 226, "报到 17 的人，对手报 18 或 18、19，他都能接着报到 20。", 14, INK)
ask(f, 248, "先报“1、2”；对手报 1 个你报 2 个，对手报 2 个你报 1 个。", tag="策略")
f.save()

f = Fig("05-L5-例2", W, 0, "每次取 1 枚或 3 枚：重新列状态表", "红色：轮到的人必败；绿色：轮到的人必胜")
n = 13
cw = (W - 64) / n
tones = ["red" if s_ % 2 == 0 else "green" for s_ in range(n)]
sub = ["必败" if s_ % 2 == 0 else "必胜" for s_ in range(n)]
cells(f, 32, 110, list(range(n)), cw, 46, tones, sub=sub)
f.text(W / 2, 206, "取 1 或 3 枚都会把奇数变成偶数、偶数变成奇数。", 14, INK)
ask(f, 228, "9 枚时先手取 1 枚（或 3 枚），留下偶数枚，对手必败。", tag="策略")
f.save()

f = Fig("05-L5-例3", W, 0, "每次取 1、2 或 4 枚：必败状态是几的倍数？", "从 0 开始逐个判断，不要直接套“m+1 的倍数”")
n = 13
cw = (W - 64) / n
tones = ["red" if s_ % 3 == 0 else "green" for s_ in range(n)]
sub = ["必败" if s_ % 3 == 0 else "必胜" for s_ in range(n)]
cells(f, 32, 150, list(range(n)), cw, 46, tones, sub=sub)
x6 = 32 + 6 * cw + (cw - 4) / 2
for j in (1, 2, 4):
    xj = 32 + (6 - j) * cw + (cw - 4) / 2
    f.path(f"M{x6:.1f},146 Q{(x6 + xj) / 2:.1f},{116 - 6 * j} {xj:.1f},146", color=T["red"][0])
f.label(x6 - 2.5 * cw, 96, "6 枚：取 1、2、4 后对手面对 5、4、2，都是必胜", 12, T["red"][0])
ask(f, 236, "必败状态是 3 的倍数，不是 5 的倍数：规则变了，要从终点重新列表。", tag="结论")
f.save()

# ---- L6 ----
f = Fig("05-L6-例1", W, 0, "两个骰子点数和是 4：有几种可能？", "横行是第一个骰子，竖列是第二个骰子，格子里是点数和")
c, X, Y = 36, 90, 120
for j in range(6):
    f.text(X + j * c + c / 2, Y - 10, str(j + 1), 13, T["blue"][0], bold=True)
    f.text(X - 14, Y + j * c + c / 2 + 5, str(j + 1), 13, T["blue"][0], bold=True)
for i in range(6):
    for j in range(6):
        sm = i + j + 2
        tone = "green" if sm == 4 else "slate"
        box(f, X + j * c, Y + i * c, c - 3, c - 3, tone, rx=4, fill=None if sm == 4 else "#FFFFFF")
        f.text(X + j * c + (c - 3) / 2, Y + i * c + c / 2 + 3, str(sm), 13, INK if sm == 4 else MUTED, bold=(sm == 4))
f.card(400, 130, 360, 130, "green", ["1 和 3", "2 和 2", "3 和 1"], head="和为 4 的三种可能", size=15)
ask(f, Y + 6 * c + 22, "一个结果对应几种原因时，要把可能全部列出来，不能只说一种。", tag="记住")
f.save()

f = Fig("05-L6-例2", W, 0, "补充一个条件，逆推变成唯一", "已知点数和是 4，再知道“第一个骰子比第二个大”")
cw3 = (W - 64 - 32) / 3
for i, (a, b) in enumerate([(1, 3), (2, 2), (3, 1)]):
    ok = a > b
    x0 = 32 + i * (cw3 + 16)
    f.card(x0, 104, cw3, 96, "green" if ok else "red",
           [f"第一个 {a}，第二个 {b}", "符合" if ok else "不符合：第一个不比第二个大"], head=f"{a} + {b} = 4", size=13)
ask(f, 224, "加上条件后只剩“3 和 1”：条件越多，可能的原因越少。", tag="结论")
f.save()

f = Fig("05-L6-例3", W, 0, "灯不亮了：用证据一个个排除", "一个结果可能对应多个原因")
cw3 = (W - 64 - 32) / 3
items = [("停电了", "red", "看别的灯：亮着", "可能性降低"), ("开关坏了", "red", "换上好灯泡：灯亮了", "可能性降低"),
         ("灯泡坏了", "green", "换上好灯泡：灯亮了", "支持该解释")]
for i, (cause, tone, ev, tag) in enumerate(items):
    x0 = 32 + i * (cw3 + 16)
    f.card(x0, 100, cw3, 56, "slate", [cause], size=16)
    f.arrow(x0 + cw3 / 2, 162, x0 + cw3 / 2, 194, color=MUTED)
    f.card(x0, 200, cw3, 56, "blue", [ev], size=13)
    f.pill(x0 + cw3 / 2, 284, tag, tone, 13, anchor="middle", solid=True)
ask(f, 312, "可靠证据可以缩小原因范围，但未必完全排除其他解释。", tag="记住")
f.save()

print("done")
