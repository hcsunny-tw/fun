"""由 McBopomofo (MIT) 詞庫產生 words.csv / chars.csv。用法: python3 build_words.py <McBopomofo/Source/Data> <輸出資料夾>"""
import sys,re,collections as C
src,out=sys.argv[1:3]
han=re.compile(r'^[\u3400-\u9fff\U00020000-\U0003ffff]+$'); syl=re.compile(r'^[\u3105-\u3129]+[ˊˇˋ˙]?$')
occ={}
for l in open(f'{src}/phrase.occ',encoding='utf8'):
    p=l.split()
    if len(p)==2 and p[1].lstrip('-').isdigit(): occ[p[0]]=int(p[1])
words=C.OrderedDict(); use=C.defaultdict(C.Counter)
for l in open(f'{src}/BPMFMappings.txt',encoding='utf8'):
    w,*r=l.split()
    if len(w)<2 or len(w)>8 or not han.match(w) or len(r)!=len(w) or not all(map(syl.match,r)): continue
    words.setdefault(w,[]).append(r)
    for c,s in zip(w,r): use[c][s]+=1
chars=C.OrderedDict()
for l in open(f'{src}/BPMFBase.txt',encoding='utf8'):
    p=l.split()
    if len(p)<5 or p[4]!='big5' or not syl.match(p[1]) or not han.match(p[0]): continue
    chars.setdefault(p[0],[])
    if p[1] not in chars[p[0]]: chars[p[0]].append(p[1])
for c in use:
    chars.setdefault(c,[])
    for s in use[c]:
        if s not in chars[c]: chars[c].append(s)
for c in chars: chars[c].sort(key=lambda s:-use[c][s])
# 提示詞：hints.txt 人工精選；多音詞把教學時要顯示的讀音排到最前面
PREF={k:v.split() for k,v in (x.split('=') for x in """蛤蜊=ㄍㄜˊ ㄌㄧˊ|蝙蝠=ㄅㄧㄢ ㄈㄨˊ|尾巴=ㄨㄟˇ ㄅㄚ|爪子=ㄓㄨㄚˇ ㄗ˙|姊妹=ㄐㄧㄝˇ ㄇㄟˋ|巫婆=ㄨ ㄆㄛˊ|主角=ㄓㄨˇ ㄐㄩㄝˊ|耳朵=ㄦˇ ㄉㄨㄛ|下巴=ㄒㄧㄚˋ ㄅㄚ|手臂=ㄕㄡˇ ㄅㄧˋ|肚子=ㄉㄨˋ ㄗ˙|骨頭=ㄍㄨˇ ㄊㄡ˙|背包=ㄅㄟ ㄅㄠ|骰子=ㄊㄡˊ ㄗ˙|一起=ㄧˋ ㄑㄧˇ|大家=ㄉㄚˋ ㄐㄧㄚ|怎麼=ㄗㄣˇ ㄇㄜ˙|怎樣=ㄗㄣˇ ㄧㄤˋ|波浪=ㄅㄛ ㄌㄤˋ""".split('|'))}
hints=[w for l in open(__file__.replace('build_words.py','hints.txt'),encoding='utf8') if l[0]!='#' for w in l.split()]
lost=[w for w in hints if w not in words]; assert not lost,lost
for w in set(hints):
    rs=words[w]; p=PREF.get(w) or next((r for r in reversed(rs) if '˙' in r[-1]),rs[0])
    assert p in rs,(w,rs); rs.remove(p); rs.insert(0,p)
common=set(hints)
with open(f'{out}/chars.csv','w',encoding='utf8') as f:
    f.write('char,readings\n'); [f.write(f"{c},{';'.join(r)}\n") for c,r in chars.items()]
with open(f'{out}/words.csv','w',encoding='utf8') as f:
    f.write('word,readings_if_not_default,hint\n')
    for w,rs in words.items():
        d=[chars[c][0] for c in w]
        r='' if rs==[d] else ';'.join(' '.join(x) for x in rs)
        f.write(f"{w},{r},{1 if w in common else ''}\n")
print(len(words),'詞',len(common),'提示詞')
