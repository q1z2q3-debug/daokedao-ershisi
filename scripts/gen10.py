STY=open('docs/juan6-11-beifa.html',encoding='utf-8').read().split('<style>')[1].split('</style>')[0]
def fix(c):
    out=[]
    for l in c.split('\n'):
        t=l.lstrip()
        if t and not t.startswith('<'): l='<p>'+l+'</p>'
        out.append(l)
    s='\n'.join(out)
    for a,b in [('」」','」'),('</p></p>','</p>'),('<p></p>',''),('</b></b>','</b>')]:
        while a in s: s=s.replace(a,b)
    return s
def save(fn,title,c):
    c=fix(c)
    open('docs/'+fn,'w',encoding='utf-8').write('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+'|润泽说 道可道之读史</title><style>'+STY+'</style></head><body><div class="wrap">'+c+'</div></body></html>')
    w=c; ok=all([w.count('<b>')==w.count('</b>'),w.count('<p')==w.count('</p>'),w.count('<h2')==w.count('</h2'),w.count('<span')==w.count('</span')])
    if not ok:
        print('BADTAG',fn,w.count('<b>'),w.count('</b>'),w.count('<p'),w.count('</p>'))
        for l in w.split('\n'):
            if l.count('<b>')!=l.count('</b>') or l.count('<p')!=l.count('</p>'): print('  >>',l[:160])
    return ok
def chap(d):
    P=['<div class="top">润泽说　道可道之读史　·　<a href="fanli.html">释读凡例</a>　·　<a href="'+d.get('gm','gangmu10.html')+'">第十卷纲目</a>　·　'+d['no_cn']+'</div>',
    '<h1>'+d['no_cn2']+'　'+d['ti']+'</h1>',
    '<div class="sub">第十卷　'+d['no_cn']+'　·　'+d['dir']+'　'+d['sub2']+'　·　'+d['ver']+'</div>',
    '<div class="rule"></div>','<p class="note">'+d['note']+'</p>','<div class="band">见</div>',
    '<h2>一　体<span class="k">'+d['ti']+'</span></h2>','<p>本章之体，是<b>'+d['ti']+'</b>。</p>']
    P+=['<p>'+x+'</p>' for x in d['ti_p']]
    P+=['<div class="band">事</div>','<h2>二　事<span class="k">五段</span></h2>']+['<p>'+x+'</p>' for x in d['shi']]
    P+=['<h2>三　文<span class="k">'+d.get('wen_k','「体」之笔')+'</span></h2>']+['<p>'+x+'</p>' for x in d['wen']]
    P+=['<h2>四　笔<span class="k">三处</span></h2>']+['<p>'+x+'</p>' for x in d['bi']]
    P+=['<h2>五　势<span class="k">三势</span></h2>']+['<p>'+x+'</p>' for x in d['shi2']]
    P+=['<h2>六　制<span class="k">三制</span></h2>']+['<p>'+x+'</p>' for x in d['zhi']]
    P+=['<h2>七　义<span class="k">义</span></h2>']+['<p>'+x+'</p>' for x in d['yi']]
    P+=['<h2>八　批<span class="k">暂缺</span></h2>','<p>本章毛批暂缺。</p>',
    '<p>——<b>批不证义：上节所断，皆从笔、势、制中出，不以批语为据。</b></p>',
    '<h2>九　疑<span class="k">回于体</span></h2>']+['<p>'+x+'</p>' for x in d['yi9']]
    P+=['<div class="band">人物综述</div>','<h2>'+d['rv_name']+'　是怎样一个人</h2>','<p>'+d['rv_line']+'</p>',
    '<p>——<b>'+d['rv_one']+'</b></p>','<div class="band">附录</div>','<h2>附　五蕴模型</h2>',
    '<p>本卷体例：<a href="wuyun.html" style="color:var(--red);text-decoration:none">五蕴模型说明</a>　·　<a href="models/wuyun-cup.html" style="color:var(--red);text-decoration:none">三维杯器（可拖动）</a></p>',
    '<p>色为杯底，受想行识合围为壁；缘聚则相显，缘散则相消，有相可用而无体可执。此为润泽说自建譬喻，非经论原有名相。</p>',
    '<div class="rule"></div>',
    '<p class="end">润泽说　道可道之读史　'+d['ver']+'　第十卷'+d['no_cn']+'　'+d['ti']+'　·　九向成环，末归于体</p>']
    return save(d['fn'],d['no_cn']+'　'+d['ti'],'\n'.join(P))
def review(d):
    c=('<div class="top">润泽说　道可道之读史　·　<a href="fanli.html">释读凡例</a>　·　<a href="'+d.get('gm','gangmu10.html')+'">第十卷纲目</a>　·　人物综述</div>\n'
     '<h1>'+d['name']+'　是怎样一个人</h1>\n<div class="sub">人物综述　·　五蕴皆空读法　·　依《心经》五蕴义理　·　'+d['ver']+'</div>\n<div class="rule"></div>\n'
     '<p class="note">'+d['note']+'</p>\n<div class="band">引</div><h2>引<span class="k">两句</span></h2>\n'
     '<p><b>'+d['yan1']+'</b>，'+d['src1']+'。</p>\n<p><b>'+d['yan2']+'</b>，'+d['src2']+'。</p>\n'
     '<p>——<b>'+d['yanx']+'</b></p>\n<h2>一　色　受想行识</h2>\n'
     '<p>'+d['se']+'</p>\n<p>'+d['shou']+'</p>\n<p>'+d['xiang']+'</p>\n<p>'+d['xing']+'</p>\n<p>'+d['shi']+'</p>\n'
     '<h2>空，五缘</h2>\n<p>'+d['ju']+'</p>\n'
     '<p>——<b>缘聚则相显，缘散则相消；「'+d['name']+'」非一物，是此五缘所成之相。</b></p>\n'
     '<p>——<b>'+d['kong1']+'</b></p>\n<p>——<b>断语一句：'+d['kong2']+'</b></p>\n'
     '<h2>二　是名</h2>\n<p>'+d['shiMing']+'</p>\n'
     '<p>——<b>名者，非断灭：其位在，其行在，其限在；然名不可执为其实。</b></p>\n'
     '<p>——<b>断语一句，不加第二句：'+d['mingduan']+'</b></p>\n'
     '<h2>三　其人何如<span class="k">四条</span></h2>\n'+d['si']+
     '<h2>四　附　三才之位</h2>\n<p>'+d['yi2']+'</p>\n<p>——<b>'+d['tz']+'</b></p>\n'
     '<h2>材料补记</h2>\n'+d['cailiao']+
     '<div class="rule"></div>\n<p class="note">五蕴之释：色为杯底，受想行识合围为壁；缘聚则相显，缘散则相消，有相可用而无体可执。此为润泽说自建譬喻，非经论原有名相。</p>\n'
     '<p class="end">润泽说　道可道之读史　'+d['ver']+'　人物综述　'+d['name']+'　·　五蕴皆空，是名而已</p>\n')
    return save(d['fn'],'人物综述 '+d['name'],c)
