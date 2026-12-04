"""知识库示意图的公共绘图工具：统一的配色、字体、卡片、箭头和对比栏。"""
import math, os

OUT = "."


def set_out(path):
    global OUT
    OUT = path
    os.makedirs(path, exist_ok=True)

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


# ---------- 题图常用的小工具 ----------
def ask(f, y, s, tag="想一想"):
    """底部的提问栏；同时确定图高。"""
    f.rect(32, y, W - 64, 44, "amber")
    pw = f.pill(46, y + 22, tag, "amber", 12, solid=True)
    f.text(46 + pw + 12, y + 27, s, 14, INK, "start", maxw=W - 64 - pw - 40)
    f.h = y + 44 + 24


def circle(f, cx, cy, r, tone="blue", solid=False, fill=None, sw=1.5, dash=None):
    fg, bg, bd = T[tone]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill or (fg if solid else bg)}" '
          f'stroke="{fg}" stroke-width="{sw}"{d}/>')


def box(f, x, y, w, h, tone="slate", rx=4, fill=None, dash=None, sw=1.5):
    fg, bg, bd = T[tone]
    f.rect(x, y, w, h, tone, rx=rx, fill=fill, stroke=fg, sw=sw, dash=dash)


def line(f, x1, y1, x2, y2, color=LINE, sw=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}/>')


def chain(f, y, boxes, ops, h=56, gap=100, tones=None, size=16):
    """一行等宽方框，方框之间用带标注的箭头连接。返回各框中心 x。"""
    n = len(boxes)
    bw = (W - 64 - (n - 1) * gap) / n
    cs = []
    for i, b in enumerate(boxes):
        x = 32 + i * (bw + gap)
        tone = tones[i] if tones else "blue"
        f.card(x, y, bw, h, tone, [b], size=size, pad=8)
        cs.append(x + bw / 2)
        if i < n - 1:
            f.arrow(x + bw + 6, y + h / 2, x + bw + gap - 6, y + h / 2)
            f.label(x + bw + gap / 2, y + h / 2 - 14, ops[i], 13, INK)
    return cs


def axis_x(f, x0, x1, y, ticks, size=12):
    """横向数轴，ticks: [(px, 标签)]"""
    f.arrow(x0, y, x1, y, color=MUTED, sw=1.5)
    for px, s in ticks:
        line(f, px, y - 5, px, y + 5, MUTED)
        f.text(px, y + 20, s, size, MUTED)


def frame_axes(f, x0, y0, w, h, xlab, ylab):
    """坐标轴：原点 (x0, y0+h)。"""
    f.arrow(x0, y0 + h, x0 + w, y0 + h, color=MUTED, sw=1.5)
    f.arrow(x0, y0 + h, x0, y0, color=MUTED, sw=1.5)
    f.text(x0 + w, y0 + h - 10, xlab, 12, MUTED, "end")
    f.text(x0 + 8, y0 + 4, ylab, 12, MUTED, "start")
