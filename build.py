# md/ 폴더의 문제은행을 template.html에 넣어 index.html을 만든다 (GitHub Actions와 PC에서 공용)
import json, re, pathlib, datetime
here = pathlib.Path(__file__).resolve().parent
files = {p.name: p.read_text(encoding='utf-8-sig') for p in sorted((here / 'md').glob('*.md'))}
kst = datetime.timezone(datetime.timedelta(hours=9))
data = {'built': datetime.datetime.now(kst).strftime('%Y-%m-%d %H:%M'), 'files': files}
blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
h = (here / 'template.html').read_text(encoding='utf-8')
pat = re.compile(r'(<script type="application/json" id="embedded-md">)(.*?)(</script>)', re.S)
out = here / 'index.html'
if out.exists():  # 내용(문제은행·화면)이 같으면 다시 쓰지 않는다 → 불필요한 자동 커밋 방지
    old = out.read_text(encoding='utf-8'); m = pat.search(old)
    if m:
        prev = json.loads(m.group(2).replace('<\\/', '</'))
        if prev.get('files') == files and pat.sub(lambda x: x.group(1) + x.group(3), old) == pat.sub(lambda x: x.group(1) + x.group(3), h):
            print('index.html: 변경 없음'); raise SystemExit
pat = re.compile(r'(<script type="application/json" id="embedded-md">)(.*?)(</script>)', re.S)
assert len(pat.findall(h)) == 1
(here / 'index.html').write_text(pat.sub(lambda m: m.group(1) + blob + m.group(3), h), encoding='utf-8')
ver = data['built']
sw = (here / 'sw.template.js').read_text(encoding='utf-8').replace('__VERSION__', ver)
(here / 'sw.js').write_text(sw, encoding='utf-8')
print(f'index.html: {len(files)} files, built {ver}')
