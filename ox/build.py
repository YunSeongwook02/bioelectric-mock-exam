# ox/md(전체 문항)와 ox/md/핵심(핵심 문항)의 OX 문제은행을 읽어 template.html에 넣고 index.html을 만든다
# 문제·해설·정답표가 서로 맞지 않으면 index.html을 만들지 않고 멈춘다.
import json, re, pathlib, datetime, sys
here = pathlib.Path(__file__).resolve().parent
ORDER = ['Ch02', 'Ch03', 'Ch04', 'Ch05', 'Ch06', 'Ch07', 'Ch08', 'Ch09', 'Ch10', 'Ch11',
         'NGS', 'Immune_Profiling', 'In_silico_Protein_Design', 'Digital_Pathology_AI']

def parse(path):
    t = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    title = re.search(r'^# (.+)$', t, re.M).group(1).replace('OX 퀴즈', '').strip()
    secs = {s.split('\n', 1)[0].strip(): s.split('\n', 1)[1] for s in re.split(r'^## ', t, flags=re.M)[1:]}
    qs = {int(m[1]): re.sub(r'\s*\(\s*O\s*/\s*X\s*\)\s*$', '', m[2].strip())
          for m in re.finditer(r'^\*\*(\d+)\.\*\* (.*?)(?=^\*\*\d+\.\*\* |\Z)', secs['문제'], re.S | re.M)}
    ex = {int(m[1]): (m[2], m[3].strip())
          for m in re.finditer(r'^\*\*(\d+)\. ([OX])\*\* (.*?)(?=^\*\*\d+\. [OX]\*\* |\Z)', secs['해설'], re.S | re.M)}
    tab = {int(a): b for a, b in re.findall(r'\|\s*(\d+)\s*\|\s*([OX])\s*', secs.get('정답표', ''))}
    errs = [n for n in qs if n not in ex or (tab and tab.get(n) != ex[n][0])]
    if errs or set(qs) != set(ex) or not qs:
        sys.exit(f'{path.name}: 문제/해설/정답표 불일치 {errs}')
    return title, [{'n': n, 'q': qs[n], 'a': ex[n][0], 'e': ex[n][1]} for n in sorted(qs)]

units = []
for key in ORDER + sorted({p.stem[:-3] for p in (here / 'md').glob('*_OX.md')} - set(ORDER)):
    full = here / 'md' / f'{key}_OX.md'
    if not full.exists():
        continue
    title, qs = parse(full)
    core = here / 'md' / '핵심' / f'{key}_핵심_OX.md'
    units.append({'id': key, 'title': title, 'full': qs, 'core': parse(core)[1] if core.exists() else []})

kst = datetime.timezone(datetime.timedelta(hours=9))
data = {'built': datetime.datetime.now(kst).strftime('%Y-%m-%d %H:%M'), 'units': units}
pat = re.compile(r'(<script type="application/json" id="bank">)(.*?)(</script>)', re.S)
h = (here / 'template.html').read_text(encoding='utf-8')
assert len(pat.findall(h)) == 1
out = here / 'index.html'
if out.exists():  # 문제은행과 화면이 같으면 다시 쓰지 않는다 → 불필요한 자동 커밋 방지
    old = out.read_text(encoding='utf-8'); m = pat.search(old)
    if m:
        prev = json.loads(m.group(2).replace('<\\/', '</'))
        strip = lambda s: pat.sub(lambda x: x.group(1) + x.group(3), s)
        if prev.get('units') == units and strip(old) == strip(h):
            print('ox/index.html: 변경 없음'); raise SystemExit
blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
out.write_text(pat.sub(lambda m: m.group(1) + blob + m.group(3), h), encoding='utf-8')
(here / 'sw.js').write_text((here / 'sw.template.js').read_text(encoding='utf-8').replace('__VERSION__', data['built']), encoding='utf-8')
print(f"ox/index.html: {len(units)}개 단원, 전체 {sum(len(u['full']) for u in units)}문항 / 핵심 {sum(len(u['core']) for u in units)}문항, built {data['built']}")
