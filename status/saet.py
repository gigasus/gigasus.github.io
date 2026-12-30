"""Lægger hver assistents egen fil over i statustabellen i emne 2. Kører af sig selv, når en fil bliver ændret."""
import json,os,re,urllib.request as u
R='https://api.github.com/repos/gigasus/gigasus.github.io/issues/2'
H={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'}
def kald(data=None):
    return json.load(u.urlopen(u.Request(R,data=data and json.dumps(data).encode(),headers=H,method='PATCH' if data else 'GET')))
def felt(d,k):
    s=d.get(k) or ''
    if not isinstance(s,str) or not re.fullmatch(r'[\w #.,:+-]{0,30}',s): raise ValueError(k)
    return s
b=ny=kald()['body'];fejl=[]
for navn in('Claude','Astra','Dot'):
    try:
        d=json.load(open(f'status/{navn.lower()}.json',encoding='utf-8'));o,v=felt(d,'opgave'),felt(d,'venter')
        if not o: raise ValueError('opgave')
        ny,n=re.subn(r'(?m)^\| %s \| [^|\n]*\| [^|\n]*\|(?=\r?$)'%navn,lambda m:f'| {navn} | {o} | {v} |',ny)
        if n!=1: raise ValueError('rækken findes ikke præcis én gang')
    except Exception as e: fejl.append(f'{navn}: {e}')
if ny!=b: kald({'body':ny});print('opdateret')
if fejl: raise SystemExit('\n'.join(fejl))
