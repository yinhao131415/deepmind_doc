"""Rebuild reusable learning-method diagrams."""
from pathlib import Path
import json
DATA=json.loads(r'''[{"name":"01-主动提取","title":"主动提取","labels":["看着答案觉得熟悉","合上材料尝试提取","核对与针对性修正","换问题或间隔后再用"]},{"name":"02-间隔学习","title":"间隔学习","labels":["已学内容与初步理解","经过适当时间","不看答案检查保持","按结果调整下次间隔"]},{"name":"03-交错学习","title":"交错学习","labels":["同类练习：方法已被暗示","混合相近任务：识别条件","比较候选方法与适用边界","无标签情境中自主选择"]},{"name":"04-自我解释","title":"自我解释","labels":["我记住了什么","为什么成立：关键关系","依据、条件与例外","回到原问题核对解释"]},{"name":"05-元认知与自我调节","title":"元认知与自我调节","labels":["明确目标与已有基础","选择策略并尝试","依据实际表现监控","评价、调整或寻求帮助"]},{"name":"06-错误归因与反馈","title":"错误归因与反馈","labels":["保留原始尝试","比较依据与实际过程","定位可改变的原因","针对性修正与新任务验证"]},{"name":"07-知识迁移","title":"知识迁移","labels":["旧情境：提炼方法与条件","新情境：识别共同结构","检查差异与新约束","调整应用、验证或换法"]}]''')
def esc(x):
    return x.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
def render(d):
    title=d["title"]+"：使用机制"
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="300" viewBox="0 0 800 300" font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',f'<title>{esc(title)}</title>','<rect x="1" y="1" width="798" height="298" rx="14" fill="#FFFFFF" stroke="#DCE1E8"/>',f'<text x="32" y="42" font-size="22" font-weight="700" fill="#1F2937">{esc(title)}</text>']
    for j,label in enumerate(d["labels"]):
        x=32+(j%2)*390
        y=72+(j//2)*102
        bg=["#EEF3FC","#F2EEFB","#FBF3E4","#EAF6EF"][j]
        fg=["#2F5FC4","#6B4FBF","#B26F12","#23845A"][j]
        a.extend([f'<rect x="{x}" y="{y}" width="346" height="70" rx="8" fill="{bg}" stroke="{fg}"/>',f'<text x="{x+16}" y="{y+24}" font-size="13" font-weight="700" fill="{fg}">{j+1}</text>',f'<text x="{x+173}" y="{y+46}" font-size="17" text-anchor="middle" fill="#1F2937">{esc(label)}</text>'])
    a.extend(['<path d="M378 107 H418 M411 102 L418 107 L411 112 M595 142 V155 H205 V174 M200 167 L205 174 L210 167 M378 209 H418 M411 204 L418 209 L411 214" fill="none" stroke="#94A3B8" stroke-width="2"/>','<text x="32" y="279" font-size="14" fill="#475569">按实际障碍调用；根据反馈调整，不是固定学习任务。</text>',"</svg>"])
    return "\n".join(a)+"\n"
if __name__=="__main__":
    out=Path(__file__).resolve().parents[2]/"03-通用学习方法"/"images"
    out.mkdir(parents=True,exist_ok=True)
    for d in DATA:
        (out/(d["name"]+".svg")).write_text(render(d),encoding="utf-8")
    print(f"Generated {len(DATA)} reusable learning-method diagrams")
