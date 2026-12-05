"""Rebuild original English thinking diagrams."""
from pathlib import Path
import json
DATA=json.loads(r'''[{"name":"01-what","title":"语境如何决定解释","labels":["词语","上下文","可能意义","回到原文核对"],"kind":0},{"name":"01-why","title":"孤立翻译与语境理解","labels":["单词中文义","套用固定解释","句子与场景","核对实际含义"],"kind":1},{"name":"01-how","title":"语义判断方法","labels":["了解场景","找词句线索","比较解释","核实意义"],"kind":2},{"name":"02-what","title":"句子结构：主干与补充信息","labels":["谁","主要动作或状态","对象与补充信息","完整意义"],"kind":0},{"name":"02-why","title":"为什么先找主干","labels":["逐词翻译","容易丢失关系","抓住核心","再连接细节"],"kind":1},{"name":"02-how","title":"读懂复杂句","labels":["找主要动作","确定相关人物","连接修饰信息","复述并核对"],"kind":2},{"name":"03-what","title":"语言规律从实例到迁移","labels":["正确实例","比较变化","暂时规律","新例句检验"],"kind":0},{"name":"03-why","title":"规则不是无条件公式","labels":["只背一个例句","换情境容易出错","理解条件","检查例外"],"kind":1},{"name":"03-how","title":"归纳语言规律","labels":["收集对照","找共同变化","说明适用条件","换情境检验"],"kind":2},{"name":"04-what","title":"从句子到语篇","labels":["人物与场景","句间关系","核心主线","证据与边界"],"kind":0},{"name":"04-why","title":"读懂句子不等于读懂文章","labels":["逐句理解","信息仍然零散","组织关系","形成整体理解"],"kind":1},{"name":"04-how","title":"阅读语篇的方法","labels":["通读抓目的","整理信息","检查文本证据","概括并复核"],"kind":2},{"name":"05-what","title":"表达是为了让人理解","labels":["交际目的","选择信息","组织语言","对方反馈"],"kind":0},{"name":"05-why","title":"从知识到实际使用","labels":["背词与规则","不一定会表达","明确对象目的","选择合适语言"],"kind":1},{"name":"05-how","title":"表达与反馈","labels":["确定目的","列关键词","说或写出来","根据反馈修改"],"kind":2}]''')
def esc(x):
    return x.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def num(n):
    return str(int(n)) if int(n)==n else str(n)
def svg(o):
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="260" viewBox="0 0 800 260" font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',f'<title>{esc(o["title"])}</title>','<rect x="1" y="1" width="798" height="258" rx="14" fill="#FFFFFF" stroke="#DCE1E8"/>',f'<text x="32" y="42" font-size="22" font-weight="700" fill="#1F2937">{esc(o["title"])}</text>']
    for i in range(4):
        x=32+i*190
        y=(85 if i<2 else 155) if o["kind"]==1 else 105
        xx=32+(i%2)*390 if o["kind"]==1 else x
        w=346 if o["kind"]==1 else 166
        bg=("#FCEDEA" if i<2 else "#EAF6EF") if o["kind"]==1 else ["#EEF3FC","#F2EEFB","#FBF3E4","#EAF6EF"][i]
        fg=("#C2412D" if i<2 else "#23845A") if o["kind"]==1 else ["#2F5FC4","#6B4FBF","#B26F12","#23845A"][i]
        a.extend([f'<rect x="{xx}" y="{y}" width="{w}" height="56" rx="8" fill="{bg}" stroke="{fg}"/>',f'<text x="{num(xx+w/2)}" y="{y+34}" text-anchor="middle" font-size="16" fill="{fg}">{esc(o["labels"][i])}</text>'])
        if (o["kind"]==1 and i%2==0) or (o["kind"]!=1 and i<3):
            end=422 if o["kind"]==1 else x+190
            start=xx+w
            cy=y+28
            a.append(f'<path d="M{start} {cy} H{end-3} m-7 -5 l7 5 -7 5" fill="none" stroke="#94A3B8" stroke-width="2"/>')
    a.append("</svg>")
    return "\n".join(a)+"\n"
if __name__=="__main__":
    out=Path(__file__).resolve().parents[2]/"06-英语思维"/"images"
    out.mkdir(parents=True,exist_ok=True)
    for o in DATA:
        (out/(o["name"]+".svg")).write_text(svg(o),encoding="utf-8")
    print(f"Generated {len(DATA)} English thinking diagrams")
