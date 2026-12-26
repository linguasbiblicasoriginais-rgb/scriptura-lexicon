"""BDB-H/PT: pacotes de conferência de homônimos nas remissões internas (prefixo S).
Uso: python3 -I scripts/bdbh-pt/homonimos.py <pasta> <primeiro> <último> <número do primeiro pacote S>"""
import sys,json,re,collections;import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
P,INI,FIM,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
from comum import *
D=json.load(open(P+'/dados.json'));F=D['fonte'];DS=D['destinos']
FIN=str.maketrans('ךםןףץ','כמנפצ')
cons=lambda s:re.sub('[^א-ת]','',re.sub('[\u05be]','',s)).translate(FIN)
nu=cons
pt=lambda s:re.sub('[^א-תְ-ׇּׁׂ]','',s.replace('BDB, ',''))
idx=collections.defaultdict(list);pos={}
for i,f in enumerate(F): idx[nu(f['ref'])].append(f['ref']);pos[f['ref']]=i+1
def gl(ref):
  i=pos[ref];return f"{ref} (art. {i}): "+re.sub(r'\s+',' ',re.sub('<[^>]*>','',F[i-1]['html']))[:70]
out=[];tot=0
for o in range(INI,FIM+1):
  if str(o) not in D['pt']: continue
  ls=links(F[o-1]['html']);tab={(x[0],x[1]):x for x in DS.get(str(o),[])};vis=collections.Counter();c=None;L=[]
  for n,(ref,lab) in enumerate(ls,1):
    vis[ref]+=1;d=tab.get((ref,vis[ref]));alvo=d[3] if d else ref
    if not ref.startswith('BDB') or not alvo or alvo not in pos: continue
    alt=[a for a in dict.fromkeys(idx[nu(lab)]+idx[nu(alvo)]) if a!=alvo]
    if alvo==F[o-1]['ref']: pass
    elif len(pt(lab))>len(cons(lab)) and pt(lab)==pt(alvo) and not any(pt(a)==pt(lab) for a in alt): continue
    elif not alt: continue
    if c is None:c=compacto(F[o-1]['html'])
    i=c.find(f'‹{n}›');ctx=re.sub(r'‹(\d+)›',lambda m:'‹'+m[1]+' '+ls[int(m[1])-1][1]+'›',c[max(0,i-80):i+45])
    L.append(f'LINK {n} «{lab}» → {gl(alvo)}\n  contexto: …{ctx}…\n  outros: '+' | '.join(gl(a) for a in alt[:6]));tot+=1
  if L:
    ini=re.sub(r'\s+',' ',re.sub('<[^>]*>','',F[o-1]['html']))[:70]
    out.append((o,f"### {o} {F[o-1]['headword']}  {ini}\n"+'\n'.join(L)))
print(tot,len(out),sum(len(x[1]) for x in out))
k=K;g=[];s=0
def fecha():
  global k,g,s
  nome=f'S{k:02d}';open(f'{P}/r/{nome}.txt','w').write(f'PEDIDO: conferência de homônimos {nome}\nSaída: {P}/r/{nome}.json\nValidar (na raiz do repositório): python3 -I scripts/bdbh-pt/aplicar.py {P} {P}/r/{nome}.json --validar\n\n'+'\n\n'.join(g)+'\n');print(nome,s);k+=1;g=[];s=0
for o,t in out:
  g.append(t);s+=len(t)
  if s>75000:fecha()
if g:fecha()
