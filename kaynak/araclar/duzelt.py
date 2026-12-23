"""Yazım düzeltmelerini ve örnek değişikliklerini uygular (tekrar çalıştırılabilir).
duzelt.py <yokdil|yds> <html> [veri-uygulama.json]"""
import json,pathlib,re,sys
app,html=sys.argv[1],pathlib.Path(sys.argv[2]);R=json.load(open(pathlib.Path(__file__).with_name('duzeltmeler.json'),encoding='utf8'))
rx=[(re.compile(r'(?<![\wâîûç])'+re.escape(a)+r'(?!\w)'),b) for a,b in R['yazim']];n=[0,0,0,0]
def sp(s):
    s=re.sub(r'\s+([,;])',r'\1',s);s=re.sub(r',(\s*,)+',',',s);s=re.sub(r'([,;])(?=[^\s\d,;])',r'\1 ',s);return re.sub(r'  +',' ',s).strip()
def fix(s,tr):
    t=s
    for r,b in rx:t=r.sub(b,t)
    if tr:t=sp(t)
    n[0]+=t!=s;return t
def walk(o,skip=('id','w','en')):
    if isinstance(o,str):return fix(o,True)
    if isinstance(o,list):return [walk(v) for v in o]
    if isinstance(o,dict):return {k:(v if k in skip else walk(v)) for k,v in o.items()}
    return o
def ex(E):
    for k,(en,tr) in R['ornek'].items():
        k,_,a=k.partition('@')
        if a and a!=app:continue
        if k not in E:print('YOK',k);continue
        if E[k]['en']!=en or E[k]['tr']!=tr:E[k]['en'],E[k]['tr']=en,tr;n[1]+=1
    for k,(syn,conf) in R['es'].items():
        k,_,a=k.partition('@')
        if a and a!=app or k not in E:continue
        if [E[k].get('syn'),E[k].get('conf')]!=[syn,conf]:E[k]['syn'],E[k]['conf']=syn,conf;n[2]+=1
    return E
tk=lambda m:{x.strip() for x in re.split(r'[;,/]',re.sub(r'\(.*?\)','',m.lower())) if x.strip()}
def own(D,E):   # kelimenin kendisi, kartta zaten yazan anlamla "karıştırılan" listesinde durmasın
    for c in D:
        for i in D[c]:
            e=E.get(c+':'+i['w']);T=tk(i['m'])
            if e and e.get('conf'):
                k=[x for x in e['conf'] if not(x[0].lower()==i['w'].lower() and tk(x[1])<=T)]
                if len(k)!=len(e['conf']):e['conf']=k;n[3]+=1
L=html.read_text(encoding='utf8').split('\n')
for pre in('const DATA = ','const EXAMPLES='):
    i=next(k for k,l in enumerate(L) if l.startswith(pre));v=json.loads(L[i][len(pre):].rstrip().rstrip(';'));v=walk(v)
    if 'EX' in pre:v=ex(v);own(D,v)
    else:D=v
    L[i]=pre+json.dumps(v,ensure_ascii=False,separators=(',',':'))+';'
html.write_text('\n'.join(L),encoding='utf8');print(app,'yazım',n[0],'örnek',n[1],'eş/karıştırılan',n[2],'yinelenen anlam',n[3])
if len(sys.argv)>3:
    p=pathlib.Path(sys.argv[3]);V=json.load(open(p,encoding='utf8'));V['DATA']=walk(V['DATA']);V['EXAMPLES']=ex(walk(V['EXAMPLES']));own(V['DATA'],V['EXAMPLES'])
    raw=p.read_text(encoding='utf8');p.write_text(json.dumps(V,ensure_ascii=False,**({'indent':1} if raw[:3].count('\n') else {'separators':(',',':')})),encoding='utf8')
