"""Jekyll 없이 사이트를 미리 보기 위한 간이 빌더. 사용법: python tools/preview.py <출력폴더> [포트]
실제 레이아웃·include·CSS·데이터를 읽어 만들며, 공식 빌드는 GitHub Pages가 한다."""
import re, shutil, sys, http.server, socketserver, functools
from pathlib import Path

root = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]); port = int(sys.argv[2]) if len(sys.argv) > 2 else 8765

def front(text):
    m = re.match(r'---\r?\n(.*?)\r?\n---\r?\n(.*)', text, re.S)
    meta = {}
    if not m: return meta, text
    for line in m.group(1).splitlines():
        k, _, v = line.partition(':'); v = v.split('  #')[0].strip()
        meta[k.strip()] = [x.strip() for x in v[1:-1].split(',')] if v.startswith('[') else v
    return meta, m.group(2)

def md(body):
    out_, ol, para = [], False, []
    def flush():  # 이어진 일반 줄은 Jekyll처럼 한 문단으로 묶는다
        if para: out_.append('<p>%s</p>' % '\n'.join(para)); para.clear()
    for l in body.splitlines():
        if not l.strip() or re.match(r'\d+\. |##+ |<', l): flush()
        if re.match(r'\d+\. ', l):
            if not ol: out_.append('<ol>'); ol = True
            out_.append('<li>%s</li>' % re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', l.split('. ', 1)[1]))
            continue
        if ol: out_.append('</ol>'); ol = False
        if l.startswith('## '): out_.append('<h2>%s</h2>' % l[3:])
        elif l.startswith('### '): out_.append('<h3>%s</h3>' % l[4:])
        elif l.startswith('<'): out_.append(l)
        elif l.strip(): para.append(l)
    flush()
    if ol: out_.append('</ol>')
    return '\n'.join(out_)

def includes(s):
    def one(m):
        name = m.group(1)
        if '{{' in name:  # 링크 아이콘 include는 아래에서 처리
            return m.group(0)
        return (root / '_includes' / name).read_text(encoding='utf-8')
    return re.sub(r'{%\s*include\s+([^%}]+?)\s*%}', one, s)

def render_vars(s, page):
    s = re.sub(r"{%\s*if page\.(\w+)\s*%}(.*?){%\s*endif\s*%}", lambda m: m.group(2) if page.get(m.group(1)) else '', s, flags=re.S)
    s = re.sub(r"{{\s*(?:page\.(\w+)|'([^']*)')\s*\|\s*relative_url\s*}}", lambda m: page.get(m.group(1), '') if m.group(1) else m.group(2), s)
    s = re.sub(r"{{\s*page\.(\w+)[^}]*}}", lambda m: page.get(m.group(1), ''), s)
    return s

def layout(name, page, content):
    meta, body = front((root / '_layouts' / f'{name}.html').read_text(encoding='utf-8'))
    body = includes(body)
    body = re.sub(r"{%\s*for link in site\.data\.links\s*%}.*?{%\s*endfor\s*%}",
                  lambda m: '<a href="https://github.com/2remind" title="GitHub">%s</a>' % (root / '_includes/icons/github.svg').read_text(encoding='utf-8'), body, flags=re.S)
    body = re.sub(r"{{\s*site\.title\s*}}", "2remind", body)
    body = re.sub(r"{{\s*page\.title[^}]*}}", page.get('title', ''), body)
    body = re.sub(r"{%\s*if page\.title and.*?{%\s*endif\s*%}", '', body, flags=re.S) if name == 'default' else body
    body = re.sub(r"{{\s*page\.(?:summary|description)[^}]*}}", '', body)
    body = body.replace('{{ content }}', content)
    return render_vars(body, page)

def write(path, html):
    f = out / path; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html, encoding='utf-8')

if out.exists(): shutil.rmtree(out)
shutil.copytree(root / 'assets', out / 'assets')

programs = []
for f in sorted((root / '_programs').glob('*.md')):
    meta, body = front(f.read_text(encoding='utf-8'))
    # Jekyll의 :name처럼 글자·숫자가 아닌 것(밑줄 포함)은 하이픈으로 바꾼다
    meta['slug'] = re.sub(r'[\W_]+', '-', f.stem).strip('-').lower()
    meta['url'] = f"/programs/{meta['slug']}/"; programs.append((meta, body))
programs.sort(key=lambda p: int(p[0].get('order', 99)))

cards = ''.join('<a class="box card" href="%s"><img class="icon" src="%s" alt=""><h3>%s</h3></a>' % (
    m['url'], m['icon'], ' '.join('<span>%s</span>' % t for t in m['card_title']) if 'card_title' in m else m['title']) for m, _ in programs)
write('index.html', layout('default', {'title': '2remind'}, '<div class="grid">%s</div>' % cards))

for m, body in programs:
    inner = layout_body = front((root / '_layouts/program.html').read_text(encoding='utf-8'))[1]
    inner = re.sub(r"{%\s*if page\.(\w+)\s*%}(.*?){%\s*endif\s*%}", lambda x: x.group(2) if m.get(x.group(1)) else '', inner, flags=re.S)
    inner = render_vars(inner, m).replace('{{ content }}', md(body))
    write(f"programs/{m['slug']}/index.html", layout('bare', m, inner))

pm, pb = front((root / 'profile.html').read_text(encoding='utf-8'))
write('profile/index.html', layout('bare', pm, render_vars(pb, pm)))

print(f'미리보기: http://localhost:{port}/')
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out))
socketserver.TCPServer.allow_reuse_address = True
socketserver.TCPServer(('127.0.0.1', port), handler).serve_forever()
