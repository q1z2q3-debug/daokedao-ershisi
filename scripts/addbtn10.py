import sys,json,re
p='docs/index.html'; L=open(p,encoding='utf-8').read().split('\n')
prev=sys.argv[1]; pos=None
for i,l in enumerate(L):
    if prev in l: pos=i+1
assert pos,'prev not found: '+prev
new=[]
for a in json.loads(sys.argv[2]):
    if any(a[0] in l for l in L): continue
    new.append('<a class="btn2" href="%s"%s>%s</a>'%(a[0],' style="border-color:#994433;color:#994433"' if a[2] else '',a[1]))
L[pos:pos]=new
open(p,'w',encoding='utf-8').write('\n'.join(L))
p='docs/gangmu10.html'; s=open(p,encoding='utf-8').read()
for no,t in [(x[0],x[1]) for x in json.loads(sys.argv[3])]:
    k='<b>《%s》</b>'%t; i=s.index(k); j=s.index('</p>',i)
    if 'done' not in s[i:j]: s=s[:j]+'<span class="done">已成</span>'+s[j:]
cnt=s.count('class="done"'); cn={1:'一',2:'两',3:'三',4:'四',5:'五',6:'六',7:'七',8:'八',9:'九',10:'十',11:'十一',12:'十二',13:'十三',14:'十四',15:'十五',16:'十六',17:'十七',18:'十八',19:'十九',20:'二十',25:'二十五',30:'三十'}
s=re.sub(r'class="sub">已成[^　]*章　·　v0\.9\.\d+','class="sub">已成%s章　·　v0.9.107'%cn.get(cnt,str(cnt)),s)
open(p,'w',encoding='utf-8').write(s); print('done',cnt)
