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

# Example-level diagrams, kept separate from the conceptual overview.
EXAMPLES=json.loads(r'''[["01-chunks","同一个词与不同词块",[["look for my book","寻找我的书"],["look after my dog","照顾我的狗"],["The room is clean.","clean 描述状态"],["I clean my room.","clean 表示动作"]],"先识别词块和句中作用，再确定实际意义。"],["01-context","失物招领通知：寻找意义线索",[["my blue pencil case","物品与特征"],["two pens and a ruler","里面的物品"],["it is not there today","it 指笔袋；there 指书桌上"],["please tell me","请求提供信息"]],"通知没有说明物品是谁拿走的。"],["02-groups","句子主干与修饰信息",[["The students","主语核心"],["in our music club","修饰 students"],["practise together","主要动作与方式"],["after school","时间"]],"完整主语包括修饰信息；主谓搭配看主语核心。"],["02-clauses","转折与原因：句子关系",[["My friend likes the art club","喜欢社团"],["but she cannot join it","转折：不能参加"],["because she has a class","原因：已有课程"],["on Tuesday","补充课程时间"]],"it 指 art club；不能遗漏 cannot。"],["03-contrast","比较同一动词在不同条件下的变化",[["I read books.","第一人称肯定句"],["She reads books.","第三人称单数肯定句"],["She doesn't read books.","否定句：动词原形"],["Does she read books?","疑问句：动词原形"]],"这里只比较一般现在时实义动词句。"],["03-transfer","纠错之后怎样迁移",[["Does your brother likes basketball?","找出错误：likes"],["Does your brother like basketball?","does 后用原形"],["Does Mia plays tennis?","新例句：检查条件"],["Does Mia play tennis?","同一条件下迁移"]],"重点不是背答案，而是解释规则适用条件。"],["04-passage","社团短文的信息结构",[["The reading club meets on Wednesday.","社团安排"],["Anna wants to join.","兴趣与选择"],["Jack has football practice on Wednesday.","时间冲突"],["He asks about another meeting time.","仍在寻找其他选择"]],"不能断定 Jack 一定不参加。"],["04-evidence","结论必须与文本证据相匹配",[["It meets on Wednesday.","文中明确写出"],["Jack has a time conflict.","根据原文可合理推断"],["Jack will never join the club.","缺少证据"],["Is there another meeting time?","仍需要了解的信息"]],"合理推断需要依据，也要保留不确定性。"],["05-compose","从关键词到连贯表达",[["activity: basketball","核心活动"],["time: after school","补充时间"],["I play basketball with my friends after school.","组织完整句"],["I like it because it is fun.","补充理由"]],"表达要服务真实意思，不强行追求长句。"],["05-dialogue","听不清楚时主动确认",[["A: Our club meets at a quarter to five.","提供时间"],["B: Do you mean four forty-five?","确认理解"],["A: Yes. We meet in Room 203.","确认并补充地点"],["B: Can I bring a friend?","询问参与条件"]],"真实交流需要听、理解、回应和确认。"],["01-retrieval","一个单词如何变成能主动使用的语言",[["join","识别意义：加入"],["join the music club","理解常见词块"],["I want to join the music club.","遮住材料，尝试回忆"],["Can I join your art club?","换交际目的，主动使用"]],"先回忆再核对；用新情境判断是否真正会用。"],["04-reading","遇到阅读困难时选择对应动作",[["borrow books","词义不清：查关键意义"],["The club meets there.","指代不清：返回前文找地点"],["but / even if / not","关系不清：检查转折、条件和否定"],["What is the passage about?","主线不清：组织信息并概括"]],"根据障碍选择方法，而不是每次重新逐词翻译。"],["05-listening","听力理解中的关键信息",[["Our club meets ...","先听活动与场景"],["not on Tuesday, but on Thursday","听清否定与转折"],["at four thirty, in Room 205","记录时间和地点"],["Do you mean Thursday?","不确定时确认"]],"图中例句为方法示意；真实听力需从声音获得信息。"],["05-repair","表达受阻时用已会的语言重新组织",[["I want to join the club.","先表达目标"],["I have a class on Friday.","补充具体限制"],["Can I join on another day?","提出需要确认的问题"],["Listen, check and reply.","听取回答，再修正理解"]],"不必先学复杂句才可以完成真实交流。"],["06-club","社团选择：兴趣、时间与目标",[["Lily likes science and music.","已知兴趣"],["She is free on Wednesday.","时间条件"],["The science club meets on Wednesday.","条件匹配"],["I think the science club is a good choice.","有依据的建议，仍需确认细节"]],"推荐并非唯一答案；需要考虑尚未提供的报名与活动信息。"],["06-listen","听力通知：区分通常安排和本周变化",[["usually ... on Tuesday","通常安排"],["this week ... on Thursday","本周最终日期"],["four thirty / Room 205","时间与地点"],["bring a book / do not need to buy a new one","要求与非必要条件"]],"先听后看图；看过脚本不能作为独立听力证据。"],["06-audience","根据不同读者选择信息",[["Where is the music room?","读者一需要位置"],["On the second floor of the classroom building.","选择有关地点的信息"],["Where can I read after school?","读者二需要活动与时间"],["The library, next to the classroom building.","选择相关设施与位置"]],"同一材料不必每次复述全部内容；不要添加原文没有的信息。"],["06-opinion","把阅读理解转化成自己的表达",[["forget new words","理解作者的困难"],["read, recall and use the word","提取方法"],["my own learning method","选择真实的个人经验"],["I ... because ...","组织观点与具体理由"]],"个人经验不是普遍证据；表达内容应真实且符合交际目的。"]]''')
def example_svg(d):
    name,title,rows,foot=d
    a=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="340" viewBox="0 0 800 340" font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',f'<title>{esc(title)}</title>','<rect x="1" y="1" width="798" height="338" rx="14" fill="#FFFFFF" stroke="#DCE1E8"/>',f'<text x="32" y="38" font-size="21" font-weight="700" fill="#1F2937">{esc(title)}</text>']
    for i,r in enumerate(rows):
        y=62+i*60
        bg=["#EEF3FC","#F2EEFB","#FBF3E4","#EAF6EF"][i]
        fg=["#2F5FC4","#6B4FBF","#B26F12","#23845A"][i]
        a.extend([f'<rect x="32" y="{y}" width="736" height="53" rx="7" fill="{bg}" stroke="{fg}"/>',f'<text x="48" y="{y+21}" font-size="17" font-weight="600" fill="#1F2937">{esc(r[0])}</text>',f'<text x="48" y="{y+42}" font-size="14" fill="{fg}">{esc(r[1])}</text>'])
    a.extend([f'<text x="32" y="322" font-size="14" fill="#475569">{esc(foot)}</text>',"</svg>"])
    return "\n".join(a)+"\n"
if __name__=="__main__":
    for d in EXAMPLES:
        (out/(d[0]+".svg")).write_text(example_svg(d),encoding="utf-8")
    print(f"Generated {len(EXAMPLES)} English example diagrams")
