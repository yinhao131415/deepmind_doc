"""精讲课 05 逆向思维：推导图、误区图和变式图。

在仓库根目录运行：python3 tools/figures/course05.py
"""
import os
import figlib
from figlib import Fig, T, INK, MUTED, LINE, W
from figlib import ask, circle, box, line, chain

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
figlib.set_out(os.path.join(ROOT, "02-数学思维", "images"))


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
f = Fig("05-L1-误区", W, 0, "倒推顺序弄反会怎样", "正向是“先 ×3，再 +7”；倒推必须先撤销 +7")
f.text(32, 104, "错：先除后减", 13, T["red"][0], "start", bold=True)
chain(f, 114, ["40", "约 13.33", "约 6.33"], ["÷ 3", "− 7"], tones=["slate", "slate", "red"], gap=120)
f.text(W - 32, 192, "检验：6.33 × 3 + 7 ≈ 26 ≠ 40", 13, T["red"][0], "end")
f.text(32, 222, "对：先减后除", 13, T["green"][0], "start", bold=True)
chain(f, 232, ["40", "33", "11"], ["− 7", "÷ 3"], tones=["slate", "slate", "green"], gap=120)
f.text(W - 32, 310, "检验：11 × 3 + 7 = 40", 13, T["green"][0], "end")
f.h = 336
f.save()

f = Fig("05-L1-不唯一", W, 0, "有些操作不能唯一撤销", "左边是可能的原数，右边是运算结果")
pw = (W - 64 - 32) / 3
panels = [("× 3 + 7", ["11"], "40", "green", "唯一"), ("平方", ["5", "−5"], "25", "amber", "两个"),
          ("× 0 + 3", ["1", "2", "−7", "…"], "3", "red", "无法确定")]
for i, (op, ins, out_, tone, tag) in enumerate(panels):
    x0 = 32 + i * (pw + 16)
    f.rect(x0, 92, pw, 216, "slate")
    f.pill(x0 + pw / 2, 114, op, tone, 13, anchor="middle", solid=True)
    n = len(ins)
    ys = [200 + (j - (n - 1) / 2) * 40 for j in range(n)]
    for y, s_ in zip(ys, ins):
        circle(f, x0 + 50, y, 16, "slate")
        f.text(x0 + 50, y + 5, s_, 13, INK, bold=True)
        f.arrow(x0 + 68, y, x0 + pw - 72, 200, color=T[tone][0], sw=1.5)
    circle(f, x0 + pw - 50, 200, 20, tone, solid=True)
    f.text(x0 + pw - 50, 205, out_, 14, "#FFFFFF", bold=True)
    f.text(x0 + pw / 2, 292, f"原数：{tag}", 14, T[tone][0], bold=True)
f.h = 336
f.save()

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

print("done")
