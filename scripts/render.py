"""Render one knowledge map as a printable local page and an editable outline."""
import argparse
import hashlib
import json
from html import escape
from pathlib import Path
from urllib.parse import urlsplit


def require(ok, label):
    if not ok:
        raise ValueError('请检查 ' + label)


def text(s):
    return isinstance(s, str) and bool(s.strip())


def pairs(rows, label):
    require(isinstance(rows, list) and rows and all(
        isinstance(r, list) and len(r) == 2 and all(map(text, r)) for r in rows), label)


def validate(d):
    require(all(text(d[k]) for k in ('title', 'scope', 'entry', 'later', 'question')), '标题、范围、线索、选学和追问')
    modules = d['modules']
    require(isinstance(modules, list) and len(modules) >= 2, 'modules 至少两个模块')
    for i, m in enumerate(modules, 1):
        require(all(text(m[k]) for k in ('name', 'role', 'example', 'check')), '模块 %d' % i)
        pairs(m['terms'], '模块 %d 的 terms' % i)
    ids = set(range(1, len(modules) + 1))
    require(type(d['start']) is int and d['start'] in ids, 'start 从 1 开始')
    used = set()
    for a, b, verb, why in d['links']:
        require(all(type(x) is int and x in ids for x in (a, b)) and a != b and text(verb) and text(why), 'links 起点、终点与关系')
        used.update((a, b))
    require(used == ids, '未连接的模块 ' + str(ids - used))
    pairs(d['tasks'], 'tasks')
    if d.get('sources'):
        pairs(d['sources'], 'sources')
        for _, url in d['sources']:
            parsed = urlsplit(url)
            require(parsed.scheme in ('http', 'https') and parsed.netloc and not any(c.isspace() or c in '<>' for c in url), '来源 URL')


def markdown(d):
    def md(s):
        return escape(s, quote=False).replace('\n', ' ').replace('[', r'\[').replace(']', r'\]')
    out = ['# ' + md(d['title']), md(d['scope']), '> ' + md(d['entry']), '## 01 全局地图']
    names = [''] + [md(m['name']) for m in d['modules']]
    for i, m in enumerate(d['modules'], 1):
        out.append(f"{i}. **{names[i]}** · {md(m['role'])}" + (' ← 从这里开始' if i == d['start'] else ''))
    out.append('## 02 知识清单')
    for i, m in enumerate(d['modules'], 1):
        out.append(f'### {i}. {names[i]}')
        out.extend(f'- **{md(t)}**：{md(s)}' for t, s in m['terms'])
        out.extend(['例子：' + md(m['example']), '- [ ] ' + md(m['check'])])
    out.append('## 03 关联机制')
    for a, b, verb, why in d['links']:
        out.extend([f'**{names[a]} → {names[b]}** · {md(verb)}', md(why)])
    out.append('## 04 行动路径')
    out.extend(f"- [ ] **{md(t)}** — {md(c)}" for t, c in d['tasks'])
    out.extend(['**按需再学**：' + md(d['later']), '**下一问**：' + md(d['question'])])
    if d.get('sources'):
        out.append('## 参考资料')
        out.extend(f'- [{md(t)}](<{u}>)' for t, u in d['sources'])
    return '\n\n'.join(out) + '\n'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('json', type=Path)
    p.add_argument('output_prefix')
    args = p.parse_args()
    d = json.loads(args.json.read_text(encoding='utf-8'))
    validate(d)
    data = json.dumps(d, ensure_ascii=False, allow_nan=False).replace('<', r'\u003c')
    template = (Path(__file__).resolve().parents[1] / 'assets/map.html').read_text(encoding='utf-8')
    page = template.replace('@@KEY@@', hashlib.sha256(data.encode()).hexdigest()[:20]).replace('@@DATA@@', data)
    files = {Path(args.output_prefix + '.md'): markdown(d), Path(args.output_prefix + '.html'): page}
    if any(f.exists() for f in files):
        p.error('目标已存在，请使用新前缀')
    for path, body in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('x', encoding='utf-8') as f:
            f.write(body)
        print(path.resolve())


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as e:
        raise SystemExit('知识地图：' + str(e))
