#!/usr/bin/env python3
"""Project-local Feishu sync. Default: offline plan. --apply performs authorized writes."""
import argparse
import collections
import copy
import difflib
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'outputs/deepseek-strategy.original.md'
CACHE = ROOT / 'work/feishu-sync-cache'
RUNTIME = Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies'
NODE = RUNTIME / 'node/bin/node'
MARKED = RUNTIME / 'node/node_modules/marked/lib/marked.esm.js'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)

def parse(xml):
    return ET.fromstring('<root>' + xml + '</root>')

def norm(s):
    return re.sub(r'\s+', '', s)

def text(node):
    return norm(''.join(node.itertext()))

def cli(*args):
    env = dict(os.environ, LARKSUITE_CLI_NO_UPDATE_NOTIFIER='1', LARKSUITE_CLI_NO_SKILLS_NOTIFIER='1')
    r = subprocess.run(['lark-cli', *args, '--as', 'user'], cwd=ROOT,
                       capture_output=True, text=True, env=env)
    if r.returncode:
        # Never automatically retry an uncertain write or add --yes.
        raise RuntimeError(r.stderr[-2500:])
    result = json.loads(r.stdout)
    if not result.get('ok'):
        raise RuntimeError(str(result.get('error', result)))
    return result.get('data', {})

class FragmentParser(HTMLParser):
    VOID = {'img', 'br', 'hr', 'source'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ET.Element('root')
        self.stack = [self.root]
    def handle_starttag(self, tag, attrs):
        tag = {'strong': 'b', 'i': 'em'}.get(tag, tag)
        node = ET.SubElement(self.stack[-1], tag, {k: v or '' for k, v in attrs})
        if tag not in self.VOID:
            self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.handle_endtag(tag)
    def handle_endtag(self, tag):
        tag = {'strong': 'b', 'i': 'em'}.get(tag, tag)
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack = self.stack[:i]
                return
    def handle_data(self, value):
        node = self.stack[-1]
        if len(node):
            node[-1].tail = (node[-1].tail or '') + value
        else:
            node.text = (node.text or '') + value

def flatten(fragment):
    """Keep list headlines as bullets; promote following blocks to avoid CLI truncation."""
    parser = FragmentParser()
    parser.feed(fragment)
    out = ET.Element('root')
    blocks = {'p','table','ul','ol','pre','blockquote','img','html5-block','figure','hr'}
    def emit(raw):
        node = copy.deepcopy(raw)
        node.tail = None
        if node.tag in {'ul', 'ol'}:
            for li in node:
                first = True
                if li.text and li.text.strip():
                    item = ET.SubElement(ET.SubElement(out, node.tag), 'li')
                    item.text = li.text
                    first = False
                for child in li:
                    if first and child.tag == 'p':
                        item = ET.SubElement(ET.SubElement(out, node.tag), 'li')
                        item.text = child.text
                        item.extend(copy.deepcopy(list(child)))
                        first = False
                    elif child.tag in blocks:
                        emit(child)
                    else:
                        if first:
                            item = ET.SubElement(ET.SubElement(out, node.tag), 'li')
                            first = False
                        item.append(copy.deepcopy(child))
            return
        if node.tag == 'p' and any(c.tag in {'img','source','html5-block'} for c in node):
            # Split resource children without losing surrounding text/tails.
            part = ET.Element('p'); part.text = node.text
            for c in node:
                if c.tag in {'img','source','html5-block'}:
                    if text(part): out.append(part)
                    resource = copy.deepcopy(c); resource.tail = None; out.append(resource)
                    part = ET.Element('p'); part.text = c.tail
                else:
                    part.append(copy.deepcopy(c))
            if text(part): out.append(part)
            return
        if node.tag == 'pre':
            code = node.find('code')
            node.attrib = {'lang': code.get('class','').replace('language-','') or 'text'}
        if node.tag == 'table':
            cols = len(node.find('.//tr'))
            group = ET.Element('colgroup')
            ET.SubElement(group,'col', {'span':str(cols),'width':str(800//cols)})
            node.insert(0,group)
            for cell in node.findall('.//th'): cell.set('background-color','light-gray')
        for child in node.iter(): child.attrib.pop('class',None)
        out.append(node)
    for node in parser.root: emit(node)
    if text(out) != text(parser.root):
        raise ValueError('Conversion lost text; refusing write')
    return ''.join(ET.tostring(n, encoding='unicode') for n in out)

def inventory():
    md = SOURCE.read_text()
    paths = re.findall(r'!\[[^\]]*\]\((article-assets/[^)]+)\)', md)
    paths += ['speculative-drafters-comparison.html']
    paths += re.findall(r'<html5-block[^>]+path="@outputs/([^"]+)"', md)
    files = {'markdown': digest(SOURCE.read_bytes())}
    for p in dict.fromkeys(paths):
        f = ROOT/'outputs'/p
        if not f.is_file(): raise ValueError('Missing local asset: '+p)
        files[p] = digest(f.read_bytes())
    return files

def prepare(state):
    md = SOURCE.read_text()
    md = re.sub(r'^# [^\n]+', '<title>'+html.escape(state['title'])+'</title>', md, count=1)
    def image(m):
        item = state['media'][m[2]]
        return f'<img src="{item["token"]}" width="{item["width"]}" height="{item["height"]}"/>'
    md = re.sub(r'!\[([^\]]*)\]\((article-assets/[^)]+)\)', image, md)
    h = (ROOT/'outputs/speculative-drafters-comparison.html').read_text()
    if 'name="html-box-height-mode"' not in h:
        h = h.replace('</head>', '<meta name="use-iframe" content="true"><meta name="html-box-height-mode" content="auto"></head>')
    h = h.replace('</body>', '<style>#speculative-drafters-comparison{width:100%;max-width:100%;box-sizing:border-box}</style></body>')
    if len(h.encode()) > 500000: raise ValueError('HTML block exceeds 500KB')
    CACHE.mkdir(parents=True,exist_ok=True)
    (CACHE/'widget.html').write_text(h)
    link = r'\[([^\]]+)\]\(speculative-drafters-comparison\.html\)'
    md,count = re.subn(link,'下方的 MTP-1／DFlash／DSpark 对比演示',md)
    if count != 1: raise ValueError('Expected exactly one HTML entry point')
    anchor = '#### 3.4.2 CED：减少输入阶段的计算'
    if md.count(anchor) != 1: raise ValueError('HTML insertion anchor changed')
    md = md.replace(anchor, '<html5-block path="@work/feishu-sync-cache/widget.html"></html5-block>\n\n'+anchor)
    md = md.replace('[单独打开三种架构的 KV Cache 对比演示](kv-cache-comparison.html)', '三种架构的 KV Cache 对比演示见下方。')
    md = re.sub(r'(\*\*\d{4}-\d{2}-\d{2}\*\*)\*',r'\1\\*',md)
    # Preserve display equations as native Feishu math when converting Markdown to XML.
    md = re.sub(r'(?ms)^\$\$[ \t]*\n(.*?)\n\$\$[ \t]*$',
                lambda m: '<p align="center"><latex>'+html.escape(m[1].strip())+'</latex></p>', md)
    js = 'import{marked}from '+json.dumps(str(MARKED))+';process.stdin.setEncoding("utf8");let s="";for await(const c of process.stdin)s+=c;process.stdout.write(marked.parse(s));'
    r = subprocess.run([str(NODE),'--input-type=module','-e',js],input=md,text=True,capture_output=True,check=True)
    root=parse(flatten(r.stdout))
    for table in root.findall('.//table'):
        key='|'.join(text(c) for c in table.find('.//tr'))
        widths=state.get('table_widths',{}).get(key)
        if widths and len(widths)==len(table.find('.//tr')):
            group=table.find('colgroup')
            if group is not None:table.remove(group)
            group=ET.Element('colgroup')
            for width in widths:ET.SubElement(group,'col',{'width':str(width)})
            table.insert(0,group)
    return ''.join(ET.tostring(n,encoding='unicode') for n in root)

def signature(xml):
    root = parse(xml)
    links = collections.Counter(n.get('href') for n in root.findall('.//a'))
    tables = [[[text(c) for c in row] for row in t.findall('.//tr')] for t in root.findall('.//table')]
    return {'text':text(root),'links':dict(links),'tables':tables,
            'headings':[(n.tag,text(n)) for n in root.iter() if re.fullmatch('h[1-9]',n.tag)],
            'images':len(root.findall('.//img')),'files':len(root.findall('.//source')),
            'html':len(root.findall('.//html5-block'))}

def patch_plan(previous, desired, remote):
    before=list(parse(previous));after=list(parse(desired));actual=parse(remote)
    serialize=lambda n:ET.tostring(n,encoding='unicode')
    seq=difflib.SequenceMatcher(a=[serialize(n) for n in before],b=[serialize(n) for n in after],autojunk=False)
    edits=[]
    for kind,a,b,c,d in seq.get_opcodes():
        if kind=='equal':continue
        if kind!='replace' or b-a!=d-c:return None
        for old,new in zip(before[a:b],after[c:d]):
            if old.tag!=new.tag or not re.fullmatch(r'p|h[1-9]',old.tag):return None
            if any(n.tag in {'img','source','html5-block'} for n in old.iter()):return None
            hits=[n for n in actual.iter(old.tag) if text(n)==text(old) and n.get('id')]
            if len(hits)!=1:return None
            edits.append((hits[0].get('id'),serialize(new)))
    return edits if 0<len(edits)<=8 else None

def sync(apply=False):
    state_path=CACHE/'state.json'
    if not state_path.exists():raise ValueError('Missing cache. Follow scripts/FEISHU_SYNC.md bootstrap instructions.')
    state=json.loads(state_path.read_text());current=inventory()
    if state.get('pending'):raise ValueError('Previous write is pending verification; fetch/reconcile before retrying. No automatic replay.')
    if current==state.get('inputs'):
        print(json.dumps({'status':'unchanged','cli_calls':0,'uploads':0}));return
    changed=[p for p,h in current.items() if p!='markdown' and not p.endswith('.html') and state.get('media',{}).get(p,{}).get('sha256')!=h]
    if not apply:
        print(json.dumps({'status':'plan','changed_inputs':[p for p,h in current.items() if state.get('inputs',{}).get(p)!=h], 'uploads':changed,'next':'--apply only for an authorized sync'},ensure_ascii=False));return
    live=cli('docs','+fetch','--doc',state['document_id'],'--detail','full')['document']
    if live['revision_id']!=state['revision_id']:
        save(CACHE/'conflict.json',live);raise ValueError('Remote revision changed; saved conflict.json. Review before replacing online edits.')
    save(CACHE/'before.json',live)
    # Upload only changed assets, checkpoint each confirmed result.
    for path in changed:
        kind='image' if path.startswith('article-assets/') else 'file'
        args=['docs','+media-insert','--doc',state['document_id'],'--file','outputs/'+path,'--type',kind]
        if kind=='image':args+=['--width','800']
        state['pending']={'operation':'upload','path':path};save(state_path,state)
        result=cli(*args)
        state['media'][path]={'token':result['file_token'],'sha256':current[path],
                             'width':result.get('width'),'height':result.get('height')}
        state['revision_id']=cli('docs','+fetch','--doc',state['document_id'],'--scope','outline')['document']['revision_id']
        state['pending']=None;save(state_path,state)
        print('uploaded '+path,flush=True)
    xml=prepare(state);(CACHE/'payload.xml').write_text(xml)
    # Asset insertions change revisions; read once more only when assets changed.
    if changed:
        updated=cli('docs','+fetch','--doc',state['document_id'],'--detail','full')['document']
        original_nodes=list(parse(live['content']))
        current_nodes=list(parse(updated['content']))
        prefix=''.join(ET.tostring(n,encoding='unicode') for n in current_nodes[:len(original_nodes)])
        if signature(prefix)!=signature(live['content']):
            save(CACHE/'conflict.json',updated)
            raise ValueError('Remote body changed during uploads; refusing overwrite')
        live=updated
    desired=signature(xml)
    edits=None if changed or any(p.endswith('.html') and h!=state.get('inputs',{}).get(p) for p,h in current.items()) else patch_plan(state['xml'],xml,live['content'])
    if inventory()!=current:raise ValueError('Local inputs changed during preparation; rerun the plan')
    state['pending']={'operation':'write','desired':desired,'inputs':current};save(state_path,state)
    if edits:
        revision=live['revision_id']
        for block,content in edits:
            (CACHE/'patch.xml').write_text(content)
            result=cli('docs','+update','--doc',state['document_id'],'--command','block_replace','--block-id',block,'--content','@work/feishu-sync-cache/patch.xml','--revision-id',str(revision))
            if result.get('result')!='success':raise ValueError('Partial patch; cache remains pending')
            revision=result['document']['revision_id']
    else:
        result=cli('docs','+update','--doc',state['document_id'],'--command','overwrite','--revision-id',str(live['revision_id']),'--content','@work/feishu-sync-cache/payload.xml')
        if result.get('result')!='success':raise ValueError('Partial write; cache remains pending')
    final=cli('docs','+fetch','--doc',state['document_id'],'--detail','full')['document'];save(CACHE/'after.json',final)
    if any(not (n.get('src') or n.get('token')) for n in parse(final['content']).findall('.//img')):raise ValueError('Unbound image')
    if signature(final['content'])!=desired:raise ValueError('Readback mismatch; stop, do not retry overwrite. before.json retained.')
    refs=final.get('reference_map',{}).get('html5-block',{})
    html_nodes=parse(xml).findall('.//html5-block')
    if len(refs)!=len(html_nodes):raise ValueError('HTML count mismatch')
    actual_nodes=parse(final['content']).findall('.//html5-block')
    for node,expected in zip(actual_nodes,html_nodes):
        item=refs[node.get('data-ref')]
        h=(ROOT/item['path'].lstrip('@')).read_text() if 'path'in item else item['data']
        if h!=(ROOT/expected.get('path').lstrip('@')).read_text():raise ValueError('HTML readback mismatch')
    # Refresh tokens because Feishu may copy resources during overwrite.
    actual=parse(final['content'])
    paths=list(dict.fromkeys(re.findall(r'!\[[^\]]*\]\((article-assets/[^)]+)\)',SOURCE.read_text())))
    for path,node in zip(paths,actual.findall('.//img')):state['media'][path]['token']=node.get('src') or node.get('token')
    for node in actual.findall('.//source'):
        name=node.get('name')
        if name in state['media']:state['media'][name]['token']=node.get('token')
    state.update(inputs=current,revision_id=final['revision_id'],pending=None)
    state['xml']=prepare(state)  # Canonical payload uses freshly returned resource tokens.
    save(state_path,state)
    print(json.dumps({'status':'verified','mode':'patch' if edits else 'xml-rebuild','patches':len(edits or []),'uploads':len(changed),'revision':final['revision_id']},ensure_ascii=False))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    try:sync(args.apply)
    except Exception as e:print(str(e),file=sys.stderr);sys.exit(1)
