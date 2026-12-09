import re,subprocess,sys,os
os.chdir('/home/user/Doubao/chats/38458672900327170/daokedao-ershisi')
D='docs/'
def head_of(tpl,title):
    s=open(tpl,encoding='utf-8').read(); h=s[s.index('<head>'):s.index('</head>')+7]
    return re.sub(r'<title>.*?</title>','<title>%s｜润泽说 道可道之读史</title>'%title,h)
def wrap(body):
    return '<body><div class="wrap">\n'+'\n'.join(body)+'\n</div></body></html>'
def ch(no,num_cn,name,role,person,slug,ver,note,sec,nine,fu=''):
    t=head_of(D+'juan8-18-yibi.html','第八卷 第%s章 %s'%(num_cn,name))
    b=['<div class="top">润泽说　道可道之读史　·　<a href="fanli.html">释读凡例</a>　·　<a href="gangmu8.html">第八卷纲目</a>　·　第%s章</div>'%num_cn,
    '<h1>%s　%s</h1>'%(num_cn,name),
    '<div class="sub">第八卷　第%s章　·　%s　%s　·　v%s</div>'%(num_cn,role,person,ver),
    '<div class="rule"></div>','<p class="note">%s</p>'%note,'<div class="band">见</div>']
    b+=[x if isinstance(x,str) else '\n'.join(x) for x in sec]
    b+=['<div class="band">人物综述</div>','<h2>%s　是怎样一个人</h2>'%person,
    '<p>综述另见：<a href="renwu-%s.html" style="color:var(--red);text-decoration:none">人物综述 · %s（五蕴皆空）</a></p>'%(slug,person),
    '<p>——<b>%s</b></p>'%nine,
    '<div class="band">附录</div>','<h2>附　五蕴模型</h2>','<p>%s</p>'%(fu or '本章之体（%s）属色。'%name),
    '<p>五蕴定义依《心经》通释：色为杯底，受想行识合围为壁；缘聚则相显，缘散则相消，有相可用而无体可执。此模型为润泽说自建譬喻，非经论原有名相。</p>',
    '<div class="rule"></div>',
    '<p class="end">润泽说　道可道之读史　v%s　第八卷　第%s章　%s（%s）　·　读事依九向，读人依五蕴</p>'%(ver,num_cn,name,role)]
    open(D+'juan8-%s-%s.html'%(no,slug),'w',encoding='utf-8').write(t+'\n'+wrap(b))
def ren(person,slug,ver,note,intro,sec,name,judge,talent,mats):
    t=head_of(D+'renwu-peiziye.html','人物综述 %s'%person)
    b=['<div class="top">润泽说　道可道之读史　·　<a href="fanli.html">释读凡例</a>　·　<a href="gangmu8.html">第八卷纲目</a>　·　人物综述</div>',
    '<h1>%s　是怎样一个人</h1>'%person,
    '<div class="sub">人物综述　·　五蕴皆空读法　·　依《心经》五蕴义理　·　v%s</div>'%ver,
    '<div class="rule"></div>',
    '<p class="note">%s</p>'%note,
    '<h2>引　%s</h2>'%intro,'<p>五蕴问：<b>%s</b></p>'%judge[0]]
    b+=[x if isinstance(x,str) else '\n'.join(x) for x in sec]
    b+=['<div class="band">材料补记</div>','<p class="note">按体例「人物综述·材料域」：逐条标层〔史〕〔文〕〔考〕。</p>']+[x if isinstance(x,str) else '\n'.join(x) for x in mats]
    b+=['<div class="rule"></div>',
    '<p class="note">五蕴定义依《心经》通释：色为杯底，受想行识合围为壁；缘聚则相显，缘散则相消，有相可用而无体可执。此模型为润泽说自建譬喻，非经论原有名相。</p>',
    '<p class="end">润泽说　道可道之读史　v%s　人物综述　%s（五蕴皆空）　·　读事依九向，读人依五蕴</p>'%(ver,person)]
    open(D+'renwu-%s.html'%slug,'w',encoding='utf-8').write(t+'\n'+wrap(b))
def book(no,name,num_cn,slug,chslug,person,pslug,ver,msg):
    g=open(D+'gangmu8.html',encoding='utf-8').read()
    g=re.sub(r'(<span class="no">%s</span>.*?)<span class="(?:no|done)">.*?</span>'%no,lambda m:m.group(1)+'<span class="done">已成</span>',g,count=1,flags=re.S)
    g=re.sub(r'已成[^　]*章　·　v0\.9\.\d\d','已成%s章　·　v%s'%(num_cn,ver),g)
    open(D+'gangmu8.html','w',encoding='utf-8').write(g)
    l=open('README.md',encoding='utf-8').read().split('\n')
    idx=max(i for i,x in enumerate(l) if 'juan8-%s-'%('%02d'%(int(no)-1)) in x)
    l[idx+1:idx+1]=['- [x] 第%s章 %s（%s·%s）juan8-%s-%s.html'%(num_cn,name,'','',no,chslug),'- [x] 人物综述 %s（五蕴皆空）renwu-%s.html'%(person,pslug)]
    open('README.md','w',encoding='utf-8').write('\n'.join(l))
    h=open(D+'index.html',encoding='utf-8').read()
    i=h.rindex('<a class="btn2"'); e=h.index('</a>',i)+4
    h=h[:e]+'\n<a class="btn2" href="juan8-%s-%s.html">第%s章 %s</a>\n<a class="btn2" href="renwu-%s.html" style="border-color:#994433;color:#994433">人物综述 · %s（五蕴皆空）</a>'%(no,chslug,num_cn,name,pslug,person)+h[e:]
    open(D+'index.html','w',encoding='utf-8').write(h)
    open('VERSION','w').write(ver)
    subprocess.run('git add -A && git commit -qm "%s" && git fetch -q origin main && (git rebase -q origin/main || true) && git push -q origin main && git log --oneline -1'%msg,shell=True)
