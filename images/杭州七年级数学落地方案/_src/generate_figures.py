"""生成《杭州七年级数学落地方案》的全部示意图（统一风格）。

用法：在本目录运行  python3 generate_figures.py ..
修改图中文字后重新运行即可覆盖上一级目录中的 SVG。
"""
import math, os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = "PingFang SC, Hiragino Sans GB, Microsoft YaHei, Noto Sans CJK SC, sans-serif"
INK, MUTED, LINE = "#1F2937", "#6B7280", "#94A3B8"
T = {  # tone: (fg, bg, border)
    "blue": ("#2F5FC4", "#EEF3FC", "#C9D8F5"),
    "green": ("#23845A", "#EAF6EF", "#BFE3CF"),
    "amber": ("#B26F12", "#FBF3E4", "#F0D9AE"),
    "red": ("#C2412D", "#FCEDEA", "#F3C9C0"),
    "purple": ("#6B4FBF", "#F2EEFB", "#D9CEF3"),
    "slate": ("#475569", "#F4F6F9", "#DCE1E8"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def width(s, size):
    w = 0
    for ch in s:
        if ch == " ":
            w += 0.32 * size
        elif ord(ch) < 128:
            w += 0.6 * size
        else:
            w += 1.0 * size
    return w


class Fig:
    def __init__(self, name, w, h, title, sub=None):
        self.name, self.w, self.h, self.title, self.sub = name, w, h, title, sub
        self.el = []

    def add(self, s):
        self.el.append(s)

    def text(self, x, y, s, size=14, color=INK, anchor="middle", bold=False, maxw=None):
        if maxw is not None and width(s, size) > maxw + 0.5:
            raise ValueError(f"{self.name}: text too wide ({width(s,size):.0f}>{maxw}): {s}")
        fw = ' font-weight="600"' if bold else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{fw}>{esc(s)}</text>')

    def rect(self, x, y, w, h, tone="slate", rx=12, fill=None, stroke=None, sw=1.5, dash=None):
        fg, bg, bd = T[tone]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill or bg}" stroke="{stroke or bd}" stroke-width="{sw}"{d}/>')

    def card(self, x, y, w, h, tone, lines, size=14, head=None, align="middle", pad=14):
        """lines: list of str; head: bold first line in tone color."""
        fg, bg, bd = T[tone]
        self.rect(x, y, w, h, tone)
        rows = ([(head, size + 1, fg, True)] if head else []) + [(l, size, INK, False) for l in lines]
        lh = [r[1] * 1.5 for r in rows]
        total = sum(lh)
        cy = y + h / 2 - total / 2
        tx = x + w / 2 if align == "middle" else x + pad
        for (s, sz, col, b), l in zip(rows, lh):
            self.text(tx, cy + l / 2 + sz * 0.36, s, sz, col, align if align != "start" else "start", b, maxw=w - 2 * pad)
            cy += l

    def pill(self, x, y, s, tone, size=12, anchor="start", solid=False):
        fg, bg, bd = T[tone]
        w = width(s, size) + 16
        h = size + 10
        x0 = x if anchor == "start" else (x - w / 2 if anchor == "middle" else x - w)
        self.add(f'<rect x="{x0:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{fg if solid else bg}" stroke="{fg if solid else bd}" stroke-width="1"/>')
        self.text(x0 + w / 2, y + size * 0.36, s, size, "#FFFFFF" if solid else fg, bold=True)
        return w

    def badge(self, cx, cy, s, tone, r=12):
        fg = T[tone][0]
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fg}"/>')
        self.text(cx, cy + 4.5, s, 13, "#FFFFFF", bold=True)

    def arrow(self, x1, y1, x2, y2, color=LINE, sw=2, dash=None, both=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-start="url(#ah)"' if both else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}{m} marker-end="url(#ah)"/>')

    def path(self, d, color=LINE, sw=2, dash=None, arrow=True, fill="none"):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#ah)"' if arrow else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}"{da}{m} stroke-linejoin="round"/>')

    def label(self, x, y, s, size=12, color=MUTED):
        """Text with a white backing so it can sit on a line."""
        w = width(s, size) + 10
        self.add(f'<rect x="{x - w/2:.1f}" y="{y - size*0.75:.1f}" width="{w:.1f}" height="{size*1.5:.1f}" rx="4" fill="#FFFFFF"/>')
        self.text(x, y + size * 0.36, s, size, color)

    def compare(self, y, without, with_, h=None):
        """Bottom row: '没有' vs '有' comparison cards."""
        w = (self.w - 64 - 16) / 2
        n = max(len(without), len(with_))
        h = h or 44 + n * 21
        for i, (tag, tone, lines) in enumerate([("没有这种思维", "red", without), ("有这种思维", "green", with_)]):
            x = 32 + i * (w + 16)
            self.rect(x, y, w, h, "slate" if i == 0 else "green")
            self.pill(x + 14, y + 20, tag, tone, 12)
            for j, s in enumerate(lines):
                self.text(x + 14, y + 50 + j * 21, s, 14, INK, "start", maxw=w - 28)
        self.h = y + h + 28
        return y + h

    def save(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">\n'
                f'<title>{esc(self.title)}</title>\n'
                f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">'
                f'<path d="M0,0.5 L10,5 L0,9.5 z" fill="{LINE}"/></marker></defs>\n'
                f'<rect x="0.5" y="0.5" width="{self.w-1}" height="{self.h-1}" rx="16" fill="#FFFFFF" stroke="#E5E7EB"/>\n')
        t = [f'<text x="32" y="44" font-size="20" font-weight="700" fill="{INK}">{esc(self.title)}</text>']
        if self.sub:
            t.append(f'<text x="32" y="70" font-size="14" fill="{MUTED}">{esc(self.sub)}</text>')
        with open(os.path.join(OUT, self.name + ".svg"), "w", encoding="utf-8") as f:
            f.write(head + "\n".join(t + self.el) + "\n</svg>\n")


W = 800

# ---------------- fig01 三层目标 ----------------
f = Fig("fig01-三层目标", W, 340, "三层目标", "知识打底，思维是核心，学习能力决定长期上限")
levels = [("学习层", "长期", "purple", "养成五种学习习惯", "提问、自我解释、结构化、监控调整、反思迁移"),
          ("思维层", "核心", "blue", "形成五种数学思维", "抽象、逻辑推理、数形结合、逆向、建模"),
          ("知识层", "底线", "green", "教材内容扎实掌握", "校内成绩稳定，不以牺牲基础为代价")]
top, bot, cx = 100, 310, 230
def wid(y): return 150 + (y - top) * (420 - 150) / (bot - top)
rh, gap = 64, 9
for i, (name, tag, tone, goal, desc) in enumerate(levels):
    y0 = top + i * (rh + gap); y1 = y0 + rh
    w0, w1 = wid(y0), wid(y1)
    fg, bg, bd = T[tone]
    f.add(f'<polygon points="{cx-w0/2:.1f},{y0} {cx+w0/2:.1f},{y0} {cx+w1/2:.1f},{y1} {cx-w1/2:.1f},{y1}" fill="{bg}" stroke="{bd}" stroke-width="1.5" stroke-linejoin="round"/>')
    f.text(cx, y0 + rh / 2 - 3, name, 16, fg, bold=True)
    f.text(cx, y0 + rh / 2 + 17, tag, 12, MUTED)
    ym = y0 + rh / 2
    f.add(f'<line x1="{cx + (w0+w1)/4 + 10:.1f}" y1="{ym}" x2="470" y2="{ym}" stroke="#D1D5DB" stroke-width="1.5" stroke-dasharray="3 4"/>')
    f.add(f'<circle cx="474" cy="{ym}" r="4" fill="{fg}"/>')
    f.text(490, ym - 5, goal, 15, INK, "start", True, maxw=280)
    f.text(490, ym + 17, desc, 13, MUTED, "start", maxw=282)
f.save()

# ---------------- fig02 两类思维 ----------------
f = Fig("fig02-两类思维", W, 440, "两类思维", "数学思维决定“会不会想”，学习思维决定“能不能自己想下去”")
panels = [("数学思维", "面对问题时怎么想", "blue", 32,
           [("抽象", "抓住规律，用符号表示"), ("逻辑推理", "每一步都有依据"), ("数形结合", "数、式、图、表互相转换"),
            ("逆向", "从目标往回推"), ("数学建模", "现实问题变成数学问题")]),
          ("学习思维", "学习时怎么管理自己的想法", "purple", 446,
           [("提问", "发现自己哪里不懂"), ("自我解释", "用自己的话讲清为什么"), ("结构化", "把知识连成网络"),
            ("监控与调整", "方法没效就换"), ("反思迁移", "一道题带走一种方法")])]
pw, py, ph = 322, 96, 320
for name, sub, tone, x, items in panels:
    fg, bg, bd = T[tone]
    f.rect(x, py, pw, ph, tone, rx=14)
    f.text(x + 18, py + 32, name, 17, fg, "start", True)
    f.text(x + 18 + width(name, 17) + 10, py + 32, sub, 13, MUTED, "start")
    for i, (n, d) in enumerate(items):
        cy = py + 52 + i * 52
        f.add(f'<rect x="{x+14}" y="{cy}" width="{pw-28}" height="42" rx="10" fill="#FFFFFF" stroke="{bd}" stroke-width="1.2"/>')
        f.text(x + 30, cy + 26, n, 14, fg, "start", True)
        f.text(x + 124, cy + 26, d, 13.5, INK, "start", maxw=pw - 28 - 110 - 10)
mx = (32 + pw + 446) / 2
f.arrow(446 - 6, py + ph / 2, 32 + pw + 8, py + ph / 2, T["purple"][0], 2.5)
f.text(mx, py + ph / 2 - 14, "管理", 13, T["purple"][0], bold=True)
f.text(mx, py + ph / 2 + 26, "推动", 13, T["purple"][0], bold=True)
f.save()

# ---------------- fig03 抽象 ----------------
f = Fig("fig03-抽象", W, 400, "抽象思维", "去掉不重要的细节，抓住共同规律，用符号表示出来")
cols = [120, 260, 430, 560, 680]
def matches(n, cx, y0, s=36):
    x0 = cx - n * s / 2
    segs = []
    for i in range(n):
        x = x0 + i * s
        segs += [(x, y0, x + s, y0), (x, y0 + s, x + s, y0 + s), (x + s, y0, x + s, y0 + s)]
        if i == 0: segs.append((x, y0, x, y0 + s))
    for a, b, c, d in segs:
        f.add(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#D08A2E" stroke-width="5" stroke-linecap="round"/>')
for n, c in zip([1, 2, 3], cols):
    matches(n, c, 104)
f.text(cols[3], 128, "……", 18, MUTED)
f.text(cols[4], 127, "搭 100 个要几根？", 13, MUTED)
f.add(f'<line x1="32" y1="160" x2="{W-32}" y2="160" stroke="#E5E7EB"/>')
f.text(40, 190, "正方形", 13, MUTED, "start")
f.text(40, 230, "火柴", 13, MUTED, "start")
for c, a, b in zip(cols, ["1", "2", "3", "…", "n"], ["4", "7", "10", "…", None]):
    f.text(c, 190, a, 16, INK, bold=(a == "n"))
    if b: f.text(c, 231, b, 18, T["amber"][0], bold=True)
f.pill(cols[4], 225, "3n + 1", "green", 15, "middle", solid=True)
for a, b in [(0, 1), (1, 2)]:
    f.pill((cols[a] + cols[b]) / 2, 226, "+3", "blue", 12, "middle")
f.compare(262, ["一根根画、一根根数，", "搭到 100 个就做不下去"],
          ["看出“每多一个正方形 +3 根”，", "写出 3n+1，n=100 时是 301 根"])
f.save()

# ---------------- fig04 逻辑推理 ----------------
f = Fig("fig04-逻辑推理", W, 410, "逻辑推理", "从已知条件出发，每一步都有依据地得到结论")
O = (64, 250); L = 160
def pt(deg, l=L):
    r = math.radians(deg); return (O[0] + l * math.cos(r), O[1] - l * math.sin(r))
for deg, lab, col, sw in [(0, "A", INK, 2.5), (70, "C", INK, 2.5), (35, "B", T["blue"][0], 2.5)]:
    P = pt(deg)
    f.add(f'<line x1="{O[0]}" y1="{O[1]}" x2="{P[0]:.1f}" y2="{P[1]:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>')
    Q = pt(deg, L + 14) if deg < 60 else (P[0] + 14, P[1] + 6)
    f.text(Q[0], Q[1] + 5, lab, 15, col, bold=True)
f.text(O[0] - 14, O[1] + 6, "O", 15, INK, bold=True)
for r, a1, a2 in [(44, 0, 35), (52, 35, 70)]:
    p1, p2 = pt(a1, r), pt(a2, r)
    f.add(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 0 0 {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{T["blue"][0]}" stroke-width="1.8"/>')
q = pt(17.5, 66); f.text(q[0] + 8, q[1] + 5, "35°", 13, T["blue"][0], bold=True)
f.text(160, 290, "OB 平分 ∠AOC，∠BOC = 35°，求 ∠AOC", 13, MUTED)
steps = [("因为 OB 平分 ∠AOC", "已知", "slate"), ("所以 ∠AOC = 2∠BOC", "角平分线的定义", "amber"), ("= 2 × 35° = 70°", "计算", "green")]
x0, cw = 340, 428
for i, (s, why, tone) in enumerate(steps):
    y = 98 + i * 66
    f.rect(x0, y, cw, 48, "green" if i == 2 else "slate")
    f.text(x0 + 16, y + 30, s, 15, INK, "start", bold=(i == 2))
    f.pill(x0 + cw - 14, y + 24, "依据：" + why, tone, 12, "end")
    if i < 2: f.arrow(x0 + 40, y + 50, x0 + 40, y + 64)
f.text(x0 + cw / 2, 304, "右边的“依据”就是推理和“答案对”的区别", 13, T["amber"][0])
f.compare(322, ["直接写 70°，", "或者用量角器量出来"], ["每一步都写出依据：", "已知 → 定义 → 结论"])
f.save()

# ---------------- fig05 数形结合 ----------------
f = Fig("fig05-数形结合", W, 380, "数形结合", "在数、式子、图形、表格之间来回转换，用一种表示帮助理解另一种")
f.pill(W / 2, 102, "|x − 2| = 3  ⇔  数轴上到 2 的距离为 3 的点", "blue", 14, "middle")
y = 210
X = lambda v: 100 + (v + 3) * 60
f.arrow(X(-3.5), y, X(7.6), y, INK, 2)
for v in range(-3, 8):
    f.add(f'<line x1="{X(v)}" y1="{y-5}" x2="{X(v)}" y2="{y+5}" stroke="{INK}" stroke-width="1.5"/>')
    if v not in (-1, 5): f.text(X(v), y + 26, str(v) if v >= 0 else "−" + str(-v), 13, MUTED)
for v in (-1, 5):
    f.path(f"M{X(2)},{y-10} Q{(X(2)+X(v))/2},{y-78} {X(v)},{y-12}", T["amber"][0], 2.2)
    f.label((X(2) + X(v)) / 2, y - 46, "距离 3", 12, T["amber"][0])
f.add(f'<circle cx="{X(2)}" cy="{y}" r="7" fill="{T["blue"][0]}"/>')
for v in (-1, 5):
    f.add(f'<circle cx="{X(v)}" cy="{y}" r="8" fill="{T["green"][0]}"/>')
    f.pill(X(v), y + 30, f"x = {'−1' if v < 0 else '5'}", "green", 13, "middle", solid=True)
f.compare(268, ["死记“分两种情况讨论”，", "经常漏掉一个解"], ["画在数轴上，", "两个解一眼看出来"])
f.save()

# ---------------- fig06 逆向 ----------------
f = Fig("fig06-逆向", W, 420, "逆向思维", "从目标或结论出发往回推，或者把一个过程反过来想")
f.text(32, 104, "例：一个数先乘 3 再减 5，结果是 16，求这个数。", 14, INK, "start")
xs = [150, 380, 610]; bw = 120
for row, (lab, tone, vals, ops, y) in enumerate([("顺着想", "slate", ["?", "?", "16"], ["× 3", "− 5"], 132),
                                                ("倒着想", "blue", ["7", "21", "16"], ["÷ 3", "+ 5"], 214)]):
    f.pill(32, y + 24, lab, tone, 13)
    for i, (x, v) in enumerate(zip(xs, vals)):
        t = "green" if (row == 1 and i == 0) else ("blue" if row == 1 else "slate")
        f.rect(x, y, bw, 48, t)
        f.text(x + bw / 2, y + 31, v, 20, INK, bold=True)
    for i, op in enumerate(ops):
        a, b = xs[i] + bw, xs[i + 1]
        if row == 0: f.arrow(a + 6, y + 24, b - 6, y + 24)
        else: f.arrow(b - 6, y + 24, a + 6, y + 24, T["blue"][0])
        f.label((a + b) / 2, y + 24, op, 14, T["blue"][0] if row else INK)
f.text(W / 2, 290, "每一步换成反操作：× 变 ÷，− 变 +，顺序也倒过来", 13, T["amber"][0])
f.compare(306, ["一个数一个数地试，", "试到 7 才对上"], ["从 16 倒着走：+5 得 21，÷3 得 7。", "证明题也是：先想“要证它，需要什么”"])
f.save()

# ---------------- fig07 建模 ----------------
f = Fig("fig07-建模", W, 400, "数学建模", "把现实问题变成数学问题，求解后回到现实检验")
steps = [((32, 96), "① 读懂情境", ["两种套餐", "怎么选？"], "amber"),
         ((206, 96), "② 列成数学问题", ["A = 30 + 2x", "B = 10 + 4x"], "blue"),
         ((206, 232), "③ 求解", ["30+2x = 10+4x", "x = 10"], "purple"),
         ((32, 232), "④ 回到现实检验", ["少于 10 GB 选 B", "多于 10 GB 选 A"], "green")]
for (x, y), h, ls, tone in steps:
    f.card(x, y, 156, 106, tone, ls, 13, head=h)
f.arrow(190, 149, 204, 149); f.arrow(284, 204, 284, 230); f.arrow(204, 285, 190, 285); f.arrow(110, 230, 110, 204)
f.text(196, 372, "④ 不能省：答案合理吗？流量每月不固定怎么办？", 13, T["amber"][0])
gx, gy, gw, gh = 448, 108, 300, 210
X = lambda v: gx + v / 25 * gw; Y = lambda v: gy + gh - v / 120 * gh
f.add(f'<rect x="{X(0)}" y="{gy}" width="{X(10)-X(0)}" height="{gh}" fill="{T["blue"][1]}"/>')
f.add(f'<rect x="{X(10)}" y="{gy}" width="{X(25)-X(10)}" height="{gh}" fill="{T["amber"][1]}"/>')
for v in (40, 80, 120):
    f.add(f'<line x1="{gx}" y1="{Y(v)}" x2="{gx+gw}" y2="{Y(v)}" stroke="#E5E7EB"/>')
f.arrow(gx, gy + gh, gx + gw + 14, gy + gh, INK, 1.5); f.arrow(gx, gy + gh, gx, gy - 14, INK, 1.5)
for v in (0, 5, 10, 15, 20, 25): f.text(X(v), gy + gh + 20, str(v), 12, MUTED)
for v in (40, 80, 120): f.text(gx - 8, Y(v) + 4, str(v), 12, MUTED, "end")
f.text(gx + gw / 2, gy + gh + 42, "每月流量（GB）", 12, MUTED)
f.text(gx - 8, gy - 20, "费用（元）", 12, MUTED, "start")
f.add(f'<line x1="{X(0)}" y1="{Y(30)}" x2="{X(25)}" y2="{Y(80)}" stroke="{T["amber"][0]}" stroke-width="3" stroke-linecap="round"/>')
f.add(f'<line x1="{X(0)}" y1="{Y(10)}" x2="{X(25)}" y2="{Y(110)}" stroke="{T["blue"][0]}" stroke-width="3" stroke-linecap="round"/>')
f.text(X(25) + 8, Y(80) + 5, "A", 14, T["amber"][0], "start", True)
f.text(X(25) + 8, Y(110) + 5, "B", 14, T["blue"][0], "start", True)
f.add(f'<circle cx="{X(10)}" cy="{Y(50)}" r="6" fill="{T["red"][0]}" stroke="#fff" stroke-width="2"/>')
f.text(X(10) + 10, Y(50) + 22, "(10, 50)", 12, T["red"][0], "start", True)
f.text(X(5), gy + 22, "B 更省", 13, T["blue"][0], bold=True)
f.text(X(17.5), gy + 22, "A 更省", 13, T["amber"][0], bold=True)
f.save()

# ---------------- fig08 提问 ----------------
f = Fig("fig08-提问", W, 350, "提问思维", "主动发现自己哪里不懂，问题要一级一级往上走")
steps = [("第 1 级", "求答案", "“这题怎么做？”", "slate", 214),
         ("第 2 级", "求理解", "“这一步为什么要变号？”", "blue", 164),
         ("第 3 级", "求联系", "“条件变了，结论还成立吗？”", "green", 114)]
sw_ = 236
for i, (lv, name, q, tone, y) in enumerate(steps):
    x = 32 + i * (sw_ + 14)
    f.rect(x, y, sw_, 306 - y, tone, rx=12)
    f.pill(x + 14, y + 24, lv, tone, 12)
    f.text(x + 14 + width(lv, 12) + 26, y + 29, name, 16, T[tone][0], "start", True)
    f.text(x + 14, y + 60, q, 14, INK, "start", maxw=sw_ - 28)
f.path("M150,206 C250,118 420,92 650,96", T["amber"][0], 2.2, "6 5")
f.text(560, 86, "目标：往上走", 13, T["amber"][0], bold=True)
f.text(W / 2, 332, "“都不懂”不算问题；能指向具体某一步、某个概念，才是好问题", 13, MUTED)
f.save()

# ---------------- fig09 自我解释 ----------------
f = Fig("fig09-自我解释", W, 330, "自我解释", "不是背原话，而是用自己的话讲清“为什么”")
for i, (tag, tone, lines) in enumerate([("复述", "red", ["“移项要变号。”", "（课本原话，一问为什么就答不上）"]),
                                         ("自我解释", "green", ["“两边同时减 3，左边的 +3 没了，", "右边多出 −3，看起来像 3 换边变了号。”"])]):
    x = 32 + i * 376; w = 360
    f.pill(x, 104, tag, tone, 13)
    fg, bg, bd = T["slate" if i == 0 else "green"]
    f.add(f'<path d="M{x+12},124 h{w-24} a12,12 0 0 1 12,12 v74 a12,12 0 0 1 -12,12 h-{w-74} l-16,16 l-4,-16 h-30 a12,12 0 0 1 -12,-12 v-74 a12,12 0 0 1 12,-12 z" fill="{bg}" stroke="{bd}" stroke-width="1.5"/>')
    for j, s in enumerate(lines):
        f.text(x + 20, 162 + j * 26, s, 14, INK, "start", maxw=w - 20)
f.text(32, 272, "怎么检验：", 13, MUTED, "start", True)
xx = 32 + width("怎么检验：", 13) + 10
for s in ["合上书能讲出来", "被追问“为什么”接得住", "能举出书上没有的例子"]:
    xx += f.pill(xx, 268, "✓ " + s, "green", 12) + 10
f.save()

# ---------------- fig10 结构化 ----------------
f = Fig("fig10-结构化", W, 430, "结构化思维", "把零散知识连成网络，每条连线都要说得出含义")
lanes = [("方程", 96, 66), ("数轴", 170, 150), ("运算", 328, 66)]
for lab, y, h in lanes:
    f.add(f'<rect x="24" y="{y}" width="{W-48}" height="{h}" rx="12" fill="#FAFBFC" stroke="#EEF0F3"/>')
    f.text(56, y + h / 2 + 5, lab, 13, MUTED, bold=True)
# lane 1
y = 107
for x, w, s, tone in [(110, 140, "等式的性质", "blue"), (340, 160, "解一元一次方程", "blue"), (600, 150, "方程应用题", "blue")]:
    f.card(x, y, w, 44, tone, [s], 14)
f.arrow(252, 129, 338, 129); f.label(295, 129, "提供依据", 12)
f.arrow(502, 129, 598, 129); f.label(550, 129, "用来建模", 12)
# lane 2
f.card(110, 223, 120, 44, "amber", ["数轴"], 15)
for i, (s, d) in enumerate([("相反数", "关于原点对称的两个数"), ("绝对值", "到原点的距离"), ("比较大小", "右边的数总比左边大")]):
    yy = 180 + i * 46
    f.card(340, yy, 120, 38, "amber", [s], 14)
    f.path(f"M232,245 C285,245 285,{yy+19} 338,{yy+19}")
    f.text(478, yy + 24, d, 13, MUTED, "start")
# lane 3
f.card(110, 339, 140, 44, "purple", ["整式乘法"], 14)
f.card(340, 339, 140, 44, "purple", ["因式分解"], 14)
f.arrow(254, 361, 336, 361, both=True); f.label(295, 361, "互逆", 12)
f.text(500, 366, "（七下）一个是乘开，一个是拆回去", 13, MUTED, "start")
f.text(W / 2, 414, "例：“因为有等式性质 2，所以解方程可以去分母”——这就是一条说得出含义的连线", 13, T["amber"][0])
f.save()

# ---------------- fig11 监控与调整 ----------------
f = Fig("fig11-监控与调整", W, 380, "监控与调整", "卡住时不发呆、不翻答案，而是按步骤换办法")
f.card(32, 150, 116, 72, "red", ["超过 5 分钟"], 13, head="卡住了")
f.arrow(150, 186, 176, 186)
f.card(178, 150, 132, 72, "slate", ["卡在哪一步？"], 13, head="① 先说出")
f.arrow(312, 186, 338, 186)
f.rect(340, 96, 250, 186, "blue", rx=14)
f.text(356, 124, "② 打开策略工具箱", 15, T["blue"][0], "start", True)
for i, s in enumerate(["画图或列表", "举个特例试试", "从结论倒推", "找没用到的条件"]):
    cx, cy = 354 + (i % 2) * 114, 142 + (i // 2) * 64
    f.add(f'<rect x="{cx}" y="{cy}" width="108" height="52" rx="10" fill="#FFFFFF" stroke="{T["blue"][2]}" stroke-width="1.2"/>')
    f.text(cx + 54, cy + 31, s, 13, INK, maxw=100)
f.path("M592,160 C610,160 610,130 626,130")
f.path("M592,220 C610,220 610,250 626,250")
f.card(628, 96, 140, 70, "green", ["继续做"], 13, head="有进展")
f.card(628, 214, 140, 70, "amber", ["带着具体问题求助"], 12.5, head="还不行")
f.rect(32, 304, W - 64, 50, "slate")
f.text(48, 334, "③ 做完检查：重点查自己常错的步骤，比如去括号时的符号", 14, INK, "start")
f.save()

# ---------------- fig12 反思迁移 ----------------
f = Fig("fig12-反思迁移", W, 370, "反思迁移", "表面不同的题，本质可能是同一个结构")
f.card(32, 96, 320, 96, "blue", ["甲每小时走 5 km，3 小时走多远？"], 14, head="行程问题")
f.card(448, 96, 320, 96, "amber", ["每天完成工程的 1/10，3 天完成多少？"], 14, head="工程问题")
f.card(220, 232, 360, 56, "green", ["共同结构：速度 × 时间 = 总量"], 16)
f.path("M192,194 C192,214 300,214 300,230")
f.path("M608,194 C608,214 500,214 500,230")
f.text(W / 2, 330, "错题反思写“下次遇到____，我先____”，而不是“下次要细心”", 14, T["amber"][0])
f.save()

# ---------------- fig13 两类思维配合 ----------------
f = Fig("fig13-两类思维配合", W, 400, "两类思维怎么配合", "以做一道应用题为例：学习思维（紫）管理数学思维（蓝）")
cw, ch = 220, 70
row1 = [(32, "提问", "purple", "这题问的是什么？"), (290, "数学思维", "blue", "画线段图、设未知数"), (548, "监控", "purple", "做得下去吗？")]
row2 = [(548, "自我解释", "purple", "讲清每一步为什么"), (290, "反思迁移", "purple", "这题教会了我什么？"), (32, "结构化", "purple", "和以前哪类题一样？")]
for y, row in [(100, row1), (262, row2)]:
    for x, tag, tone, s in row:
        f.rect(x, y, cw, ch, tone)
        f.pill(x + 14, y + 22, tag, tone, 12)
        f.text(x + 14, y + 54, s, 14, INK, "start", maxw=cw - 28)
f.arrow(254, 135, 286, 135); f.arrow(512, 135, 544, 135)
f.arrow(544, 297, 512, 297); f.arrow(286, 297, 254, 297)
f.path("M600,172 C600,212 400,212 400,174", T["amber"][0], 2, "5 4")
f.label(500, 206, "卡住了就换办法", 12, T["amber"][0])
f.arrow(710, 172, 710, 258, T["green"][0], 2)
f.label(710, 214, "做出来", 12, T["green"][0])
f.text(W / 2, 372, "没有监控和反思，数学思维的进步很难稳定下来", 13, MUTED)
f.save()

# ---------------- fig14 实现闭环 ----------------
f = Fig("fig14-实现闭环", W, 370, "实现思路：一个按月调整的闭环", "跟着课本走，换一种学法，用证据看成长")
items = [("学校进度", "浙教版每一章", "slate"), ("章节思维任务", "每章 1～2 种主思维", "blue"),
         ("每周固定节奏", "每天 15 分钟 + 周末项目", "green"), ("错题与能力画像", "每月看证据", "amber")]
cw = 166; gap = (W - 64 - 4 * cw) / 3
for i, (h, s, tone) in enumerate(items):
    x = 32 + i * (cw + gap)
    f.card(x, 108, cw, 84, tone, [s], 12.5, head=h)
    f.badge(x + 16, 108, str(i + 1), tone, 11)
    if i < 3: f.arrow(x + cw + 3, 150, x + cw + gap - 3, 150)
x2 = 32 + 1 * (cw + gap) + cw / 2; x4 = 32 + 3 * (cw + gap) + cw / 2
f.path(f"M{x4},194 V236 H{x2} V196", T["amber"][0], 2)
f.label((x2 + x4) / 2, 236, "每月调整下个月的重点", 12, T["amber"][0])
f.rect(32, 272, 360, 64, "purple")
f.text(48, 298, "贯穿全程：学习思维习惯", 14, T["purple"][0], "start", True)
f.text(48, 322, "提问、讲清为什么、做完复盘", 13, INK, "start")
f.rect(408, 272, 360, 64, "slate")
f.text(424, 298, "辅助工具：AI 导师", 14, T["slate"][0], "start", True)
f.text(424, 322, "只启发、不代劳，最后让孩子讲给它听", 13, INK, "start")
f.save()

# ---------------- fig15 路线图 ----------------
f = Fig("fig15-路线图", W, 400, "七年级路线图（2026 年 12 月 — 2027 年 6 月）", "家长从“示范者”逐步退到“顾问”")
ms = [("2026.12", "启动", ["方程 4 周专题", "建立错题标签", "首次能力画像"], "blue"),
      ("2027.1", "七上收尾", ["图形初步重推理", "用关联图复习"], "blue"),
      ("寒假", "整理与迁移", ["七上知识图谱", "综合建模项目", "七下直观预习"], "amber"),
      ("2027.2—6", "七下推进", ["几何证明", "方程组建模", "孩子自排项目"], "green"),
      ("2027.6", "学年评估", ["对照六条标准", "定八年级计划"], "purple")]
cw = (W - 64) / 5
ly = 142
f.add(f'<line x1="44" y1="{ly}" x2="{W-44}" y2="{ly}" stroke="#D1D5DB" stroke-width="3" stroke-linecap="round"/>')
for i, (d, t, ls, tone) in enumerate(ms):
    cx = 32 + cw * i + cw / 2
    f.text(cx, ly - 22, d, 13, MUTED, bold=True)
    f.add(f'<circle cx="{cx}" cy="{ly}" r="9" fill="#FFFFFF" stroke="{T[tone][0]}" stroke-width="3"/>')
    f.rect(32 + cw * i + 6, 168, cw - 12, 138, tone)
    f.text(cx, 196, t, 15, T[tone][0], bold=True)
    for j, s in enumerate(ls):
        f.text(cx, 226 + j * 24, s, 13, INK, maxw=cw - 24)
roles = [(0, 2, "示范者：家长先问，孩子回答", "slate"), (2, 3, "陪伴者", "slate"), (3, 5, "顾问：孩子求助时才介入", "slate")]
f.text(32, 334, "家长角色", 12, MUTED, "start", True)
for a, b, s, tone in roles:
    x = 32 + cw * a + 6; w = cw * (b - a) - 12
    f.add(f'<rect x="{x:.1f}" y="344" width="{w:.1f}" height="34" rx="17" fill="{["#E2E8F0","#CBD5E1","#94A3B8"][a//2 if a<3 else 2]}"/>')
    f.text(x + w / 2, 366, s, 13, INK if a < 3 else "#FFFFFF", bold=True, maxw=w - 16)
f.save()

# ---------------- fig16 每周节奏 ----------------
f = Fig("fig16-每周节奏", W, 330, "每周节奏", "换学法、不加题量，每周额外投入约 2～3 小时")
days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
cw = (W - 64) / 7
for i, d in enumerate(days):
    f.text(32 + cw * i + cw / 2, 104, d, 13, MUTED, bold=True)
def block(a, b, y, h, tone, head, line):
    x = 32 + cw * a + 4; w = cw * (b - a) - 8
    f.card(x, y, w, h, tone, [line] if line else [], 13, head=head, pad=8)
block(0, 4, 118, 120, "blue", "每天 15～20 分钟", "挑 1 个知识点追问“为什么”")
block(4, 5, 118, 120, "amber", "错题归因", "20 分钟")
block(5, 7, 118, 60, "green", "探索项目 60 分钟", "情境任务或动手探索")
block(6, 7, 184, 54, "purple", "讲题", "10 分钟")
f.rect(32, 258, W - 64, 48, "slate")
f.text(48, 287, "学校作业优先；孩子累了先减周末项目，“周日讲题”尽量保留", 14, INK, "start")
f.save()

# ---------------- fig17 知识点四步 ----------------
f = Fig("fig17-知识点四步", W, 344, "每个知识点走四步（约 30～40 分钟）", "以“移项为什么要变号”为例")
steps = [("一个问题", "5 分钟", "不先给定义", "“移项为什么变号？”", "amber"),
         ("自己试", "10 分钟", "画图、列表、举例", "用天平摆一摆", "blue"),
         ("说清为什么", "10 分钟", "用自己的话写 2～3 句", "“两边同减 3 的结果”", "purple"),
         ("换个条件", "10 分钟", "改数字、反过来问", "改成 x − 3 = 8 再试", "green")]
cw = 170; gap = (W - 64 - 4 * cw) / 3
for i, (t, tm, how, ex, tone) in enumerate(steps):
    x = 32 + i * (cw + gap)
    f.rect(x, 100, cw, 186, tone)
    f.badge(x + 26, 128, str(i + 1), tone, 13)
    f.text(x + 46, 134, t, 16, T[tone][0], "start", True)
    f.pill(x + 14, 168, tm, tone, 12)
    f.text(x + 14, 208, how, 13, INK, "start", maxw=cw - 24)
    f.add(f'<line x1="{x+14}" y1="226" x2="{x+cw-14}" y2="226" stroke="{T[tone][2]}"/>')
    f.text(x + 14, 254, "例：", 12, MUTED, "start")
    f.text(x + 14, 274, ex, 12.5, INK, "start", maxw=cw - 24)
    if i < 3: f.arrow(x + cw + 3, 193, x + cw + gap - 3, 193)
f.text(W / 2, 320, "简单的知识点（如有理数的分类）只做第 1、4 步", 13, MUTED)
f.save()
print("ok")
