"""Deterministic, self-contained German HTML report; --check is read-only."""
from __future__ import annotations
import argparse
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote,urlsplit

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
NAME='CST_DUST_Sechsargument_Abhaengigkeit.html'


def inline(text):
    pattern=r'(\[[^\]\n]+\]\([^)]+\)|\*\*[^*]+\*\*|`[^`]+`)'
    parts=[]
    for part in re.split(pattern,text):
        if part.startswith('[') and re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)',part):
            label,url=re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)',part).groups()
            assert not urlsplit(url).scheme or urlsplit(url).scheme=='https'
            parts.append('<a href="'+escape(url,quote=True)+'">'+escape(label)+'</a>')
        elif part.startswith('**') and part.endswith('**'):
            parts.append('<strong>'+escape(part[2:-2])+'</strong>')
        elif part.startswith('`') and part.endswith('`'):
            parts.append('<code>'+escape(part[1:-1])+'</code>')
        else:parts.append(escape(part))
    return ''.join(parts)


def markdown(text):
    """Render the deliberately small, fixed Markdown subset in this report."""
    lines=text.splitlines();out=[];i=0;heading=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        if line.startswith('```'):
            language=line[3:].strip();chunk=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):chunk.append(lines[i]);i+=1
            assert i<len(lines),'Unclosed code block';i+=1
            out.append('<pre class="'+('command' if language=='bash' else 'formula')+'"><code>'+escape('\n'.join(chunk))+'</code></pre>');continue
        if line.startswith('#'):
            m=re.fullmatch(r'(#{1,6}) (.+)',line);assert m
            level=len(m[1]);heading+=1
            out.append(f'<h{level} id="section-{heading}">'+inline(m[2])+f'</h{level}>');i+=1;continue
        if line.startswith('|'):
            table=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[v.strip() for v in lines[i].strip().strip('|').split('|')]
                table.append(cells);i+=1
            assert len(table)>1 and all(re.fullmatch(r':?-+:?',v) for v in table[1])
            columns=len(table[0]);assert all(len(row)==columns for row in table)
            out.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+inline(v)+'</th>' for v in table[0])+'</tr></thead><tbody>')
            for row in table[2:]:out.append('<tr>'+''.join('<td>'+inline(v)+'</td>' for v in row)+'</tr>')
            out.append('</tbody></table></div>');continue
        if line.startswith('- '):
            out.append('<ul>')
            while i<len(lines) and lines[i].startswith('- '):out.append('<li>'+inline(lines[i][2:])+'</li>');i+=1
            out.append('</ul>');continue
        paragraph=[]
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','```','|','- ')):
            paragraph.append(lines[i].strip());i+=1
        assert paragraph
        out.append('<p>'+inline(' '.join(paragraph))+'</p>')
    return '\n'.join(out)


class Inspect(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.links=[];self.stack=[];self.h1=0;self.tables=0;self.text=[];self.ids=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        assert tag not in ('script','iframe','object','embed'),'External executable content forbidden'
        assert not any(key.startswith('on') for key in attrs),'Event attributes forbidden'
        if tag=='a':self.links.append(attrs.get('href',''))
        if 'id' in attrs:self.ids.append(attrs['id'])
        if tag=='h1':self.h1+=1
        if tag=='table':self.tables+=1
        if tag not in ('meta','link','br','hr','img','input'):self.stack.append(tag)
    def handle_endtag(self,tag):
        assert self.stack and self.stack.pop()==tag,('Malformed HTML end tag',tag)
    def handle_data(self,data):self.text.append(data)


CSS='''
:root{color-scheme:light;--ink:#16313a;--muted:#52656b;--accent:#006d70;--line:#cddbdd;--paper:#fff;--bg:#edf3f3}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
.masthead{padding:28px max(22px,calc((100vw - 980px)/2));background:#143c45;color:#fff}.masthead p{margin:0}.kicker{font-weight:700;letter-spacing:.12em;font-size:.78rem;text-transform:uppercase}.stamp{font-size:.9rem;opacity:.85}
main{max-width:980px;margin:28px auto;padding:36px 46px;background:var(--paper);border:1px solid var(--line);border-radius:12px}
h1{font-size:clamp(1.65rem,3.3vw,2.5rem);line-height:1.2;margin:0 0 28px;letter-spacing:-.02em}h2{font-size:1.4rem;line-height:1.3;margin:46px 0 14px;padding-top:10px;border-top:2px solid var(--line)}p{margin:14px 0}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px;overflow-wrap:anywhere}a:focus-visible{outline:3px solid #edbd53;outline-offset:3px}strong{font-weight:700}
code{font-family:ui-monospace,"Cascadia Code",Consolas,monospace;font-size:.88em;overflow-wrap:anywhere}p code{padding:1px 4px;background:#f0f5f5;border-radius:3px}pre{margin:22px 0;padding:18px 20px;border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:5px;background:#f6f9f9;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.6}pre.command{background:#eaf2f4}
.table-wrap{overflow-x:auto;margin:22px 0}table{width:100%;border-collapse:collapse;min-width:490px;font-size:.92rem}th{text-align:left;background:#e8f1f1}th,td{padding:11px 13px;border:1px solid var(--line);vertical-align:top}tbody tr:nth-child(even){background:#f8fbfb}td:last-child{font-variant-numeric:tabular-nums}footer{max-width:980px;margin:22px auto 48px;padding:0 24px;font-size:.84rem;color:var(--muted)}.notice{padding:14px 18px;border-left:4px solid #b27b20;background:#fcf6e9}
@media(max-width:650px){body{font-size:16px}.masthead{padding:22px 20px}main{margin:0;border-radius:0;border-left:0;border-right:0;padding:28px 20px}h2{margin-top:36px}pre{padding:14px}table{font-size:.85rem}}
@media print{body{background:white;font-size:11pt}.masthead{background:white;color:#16313a;padding:0 0 10pt}main{max-width:none;margin:0;padding:0;border:0}h2{break-after:avoid}tr,pre{break-inside:avoid}a{color:inherit}footer{padding:0;margin:20pt 0}.table-wrap{overflow:visible}table{min-width:0}}
'''


def build():
    source=(ROOT/'README.md').read_text()
    integration=json.loads((ROOT/'Integrationsregister.json').read_text())
    assert integration['execution_status']=='PASS'
    content=markdown(source)
    html='<!doctype html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Exakte Prüfung der sechs späten/terminalen Eingaben für N25 und N26; generischer Rang sechs, 32 stationäre Versuche offen."><title>CST-DUST · Sechsargument-Abhängigkeit</title><style>'+CSS+'</style></head><body><header class="masthead"><p class="kicker">X6 · RAX-CQG · CST-DUST</p><p class="stamp">Exakter Rang- und Intervalltest · 9. Dezember 2026 · Europe/Zurich</p></header><main>'+content+'</main><footer><p>Dieser Bericht ist ohne externe Skripte, Schriftdateien oder Netzwerkverbindung lesbar. Die relativen Beleglinks verweisen auf Dateien im vollständig entpackten Prüfpaket.</p><p>Darstellung: strukturell und inhaltlich geprüft. Visuelle Browserprüfung: NOT_RUN. Wissenschaftliche Nachweise stehen in den referenzierten Registern; die tatsächlichen vollständigen Replays werden gesondert protokolliert.</p></footer></body></html>\n'
    raw=html.encode();parser=Inspect();parser.feed(html);parser.close()
    assert not parser.stack and parser.h1==1 and parser.tables==3
    assert len(parser.ids)==len(set(parser.ids))
    text=' '.join(parser.text)
    for required in ('396','182','32','OPEN','P3 HOLD','NOT_DERIVED','NOT_PROVED','NEXT_CONTRACT_NOT_RUN','tau','18'):
        assert required in text,required
    local=[];external=[]
    for url in parser.links:
        parts=urlsplit(url)
        if parts.scheme:
            assert parts.scheme=='https';external.append(url)
        else:
            assert not parts.netloc and not parts.query
            path=unquote(parts.path);assert path and not Path(path).is_absolute() and '..' not in Path(path).parts
            local.append(path)
    qa={'structural_status':'PASS','h1_count':1,'table_count':3,'local_link_occurrences':len(local),
        'local_link_targets':sorted(set(local)),'external_reference_urls':sorted(set(external)),
        'external_assets':0,'external_scripts':0,'responsive_viewport':True,
        'visual_browser_review':'NOT_RUN','source_readme_sha256':sha256((ROOT/'README.md').read_bytes()).hexdigest(),
        'html_sha256':sha256(raw).hexdigest()}
    return raw,qa


def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group()
    g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args()
    if a.write:assert not (ROOT/'SHA256SUMS').exists()
    raw,qa=build();target=ROOT/NAME
    if a.write:target.write_bytes(raw)
    else:
        assert target.read_bytes()==raw,'HTML bytes differ'
        for name in qa['local_link_targets']:assert (ROOT/name).is_file(),('Missing report link',name)
    print(json.dumps({'execution_status':'PASS','mode':'WRITE_ASSEMBLY' if a.write else 'READ_ONLY_CHECK',
      'bytes':len(raw),'html_sha256':sha256(raw).hexdigest(),'local_link_targets':len(qa['local_link_targets']),
      'visual_browser_review':'NOT_RUN'},sort_keys=True))


if __name__=='__main__':main()
