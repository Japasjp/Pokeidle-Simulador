# Gera laboratorio-de-hunts.html (para publicar) e standalone.html (para abrir direto no navegador)
import json,os,re,sys,glob,hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
read=lambda f:open(f,encoding='utf8').read()
strip=lambda f:read(f).split('if(typeof module')[0]
write=lambda f,s:open(f,'w',encoding='utf8').write(s)
# histórico: "## v6 · AAAA-MM-DD · Título" seguido de linhas "- mudança"
log=[]
for block in re.split(r'^## ',read('CHANGELOG.md'),flags=re.M)[1:]:
    head,*lines=block.strip().split('\n')
    v,date,title=head.split(' · ',2)
    log.append({'v':v[1:],'d':'/'.join(reversed(date.split('-')))+' · '+title,'i':[l[2:] for l in lines if l.startswith('- ')]})
assert log,'CHANGELOG.md sem versões'
# pasta mapas/ (collision.json + um arquivo por mapa) e hunts.txt vão dentro do app
def key(name): return re.sub(r'-[0-9a-f]{6,}$','',re.sub(r' \(\d+\)$','',re.sub(r'\.json$','',name,flags=re.I))).strip()
blocking,worlds=None,[]
for f in sorted(glob.glob('mapas/**/*.json',recursive=True)):
    try: j=json.loads(read(f))
    except ValueError: sys.exit(f+': não é um JSON válido (baixe o arquivo de novo)')
    if isinstance(j,dict) and isinstance(j.get('blocking'),list): blocking=set(j['blocking'])
    elif isinstance(j,dict) and isinstance(j.get('tiles'),list): worlds.append((f,j))
    else: print('Ignorado (não é mapa nem collision):',f)
if worlds and blocking is None: sys.exit('Falta o collision.json na pasta mapas/')
maps={}
for f,w in worlds:
    meta=w.get('_meta') or {}; gz=meta.get('groundZ',7)
    floor=[t for t in w['tiles'] if t[2]==gz]
    walk=meta.get('walk')
    if not walk and floor: walk=[min(t[0] for t in floor),min(t[1] for t in floor),max(t[0] for t in floor),max(t[1] for t in floor)]
    if not floor: print('Ignorado (mapa sem chão):',f); continue
    bx,by,W,H=walk[0],walk[1],walk[2]-walk[0]+1,walk[3]-walk[1]+1
    if W*H>90000: print('Ignorado (mapa grande demais):',f); continue
    g=['0']*(W*H)
    for t in floor:
        x,y=t[0]-bx,t[1]-by
        if 0<=x<W and 0<=y<H and t[3] and t[3] not in blocking and not any((i[0] if isinstance(i,list) else i) in blocking for i in (t[4] if len(t)>4 and t[4] else [])): g[y*W+x]='1'
    name=key(os.path.basename(f))
    if name in maps: print('Atenção: há dois arquivos para o mapa',name,'- vale',f)
    maps[name]={'name':name,'box':[bx,by,W,H],'W':W,'H':H,'g':''.join(g)}
hunts=read('hunts.txt') if os.path.exists('hunts.txt') else ''
cited={key(m.strip()) for m in re.findall(r'^\s*mapa\s*[:=]([^#\n]*)',hunts,flags=re.M|re.I) if m.strip()}
missing=sorted(n for n in cited if n.lower() not in {m.lower() for m in maps})
stones=read('precos-pedras.txt') if os.path.exists('precos-pedras.txt') else ''
bundle={'maps':maps,'hunts':hunts,'stones':stones}
bundle['id']=hashlib.sha1(json.dumps(bundle,sort_keys=True).encode()).hexdigest()[:12]
p=read('page.html')
for key,val in (('__VERSION__',str(log[0]['v'])),('__CHANGELOG__',json.dumps(log,ensure_ascii=False).replace('<','\\u003c')),
                ('__BUNDLE__',json.dumps(bundle,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')),
                ('__DEX__',read('dex.json')),('__TORRE__',read('torre.json')),('__GAMEMAPS__',read('mapas-do-jogo.json').strip()),('__ENGINE__',strip('engine.js')),('__CONFIG__',strip('config.js'))):
    assert key in p,key+' não encontrado em page.html'
    p=p.replace(key,val)
write('laboratorio-de-hunts.html',p)
write('standalone.html','<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>'+p+'</body></html>')
print('Versão',log[0]['v'],'gerada com',len(maps),'mapa(s) da pasta')
if missing: print('Citados no hunts.txt e ausentes em mapas/:',', '.join(missing))
