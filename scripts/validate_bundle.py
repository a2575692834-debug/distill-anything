#!/usr/bin/env python3
"""Validate provenance and capability contracts, not the truth of a book's claims."""
import argparse
import json
import re
from pathlib import Path

ID = re.compile(r'^[a-zA-Z0-9][a-zA-Z0-9-]{0,79}$')
NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')

def validate(data):
    def require(ok, message):
        if not ok: raise ValueError(message)
    def strings(value): return isinstance(value, list) and all(isinstance(x, str) for x in value)
    require(data.get('format') == 'zhiyu-knowledge-library' and data.get('version') == 1, 'Unsupported bundle format/version')
    require(isinstance(data.get('books'), list) and data['books'], 'Missing books')
    reports = []; book_ids = set()
    for b in data['books']:
        require(isinstance(b.get('id'), str) and ID.fullmatch(b['id']) and b['id'] not in book_ids, 'Invalid/duplicate book id')
        book_ids.add(b['id']); require(isinstance(b.get('title'), str) and b['title'].strip(), 'Missing title')
        for field in ['chapters', 'knowledge', 'audit', 'methods', 'terms']:
            require(isinstance(b.get(field), list), 'Missing array: ' + field)
        require(b['chapters'], 'No readable source units')
        require(all(isinstance(b.get('documents', {}).get(k), str) for k in ['sources', 'boundaries', 'cheatsheet']), 'Missing source/boundary documents')
        chapters = {}; paragraphs = {}; method_ids = [m.get('id') for m in b['methods']]
        require(len(set(method_ids)) == len(method_ids) and all(isinstance(x,str) and ID.fullmatch(x) for x in method_ids), 'Invalid/duplicate method ids')
        for c in b['chapters']:
            cid = c.get('id'); require(isinstance(cid,str) and re.fullmatch(r'ch\d{2,4}',cid) and cid not in chapters, 'Invalid/duplicate chapter id')
            require(isinstance(c.get('title'),str) and isinstance(c.get('markdown'),str) and isinstance(c.get('paragraphs'),list), 'Incomplete chapter')
            chapters[cid] = c
            for p in c['paragraphs']:
                pid = p.get('id'); require(isinstance(pid,str) and ID.fullmatch(pid) and pid not in paragraphs and isinstance(p.get('text'),str), 'Invalid/duplicate paragraph')
                paragraphs[pid] = (cid,p['text'])
        kids = set(); all_ids = set(); quotes = 0
        for collection in ['knowledge','audit']:
            for k in b[collection]:
                kid = k.get('id'); require(isinstance(kid,str) and ID.fullmatch(kid) and kid not in all_ids, 'Invalid/duplicate knowledge id'); all_ids.add(kid)
                require(all(isinstance(k.get(x),str) for x in ['title','claim','disposition','source_status']), 'Incomplete knowledge text')
                require(k['disposition'] in (['retain','qualified'] if collection=='knowledge' else ['context','reject']), 'Knowledge/audit disposition mismatch')
                if collection == 'knowledge': kids.add(kid)
                require(k.get('chapter') in chapters and strings(k.get('methods')) and set(k['methods']) <= set(method_ids), 'Invalid knowledge relationships')
                for field in ['actions','conditions','boundaries']: require(strings(k.get(field)), 'Invalid '+field)
                require(isinstance(k.get('source_evidence'),list) and k['source_evidence'], 'Missing evidence: '+kid)
                for e in k['source_evidence']:
                    p = paragraphs.get(e.get('paragraph_id')); quote = e.get('quote')
                    require(p and p[0] == k['chapter'] and isinstance(quote,str) and quote.strip() and quote in p[1], 'Unmatched source excerpt: '+kid)
                    quotes += 1
        skills = []; names = set()
        def check_skill(s):
            name = s.get('skillName'); require(isinstance(name,str) and NAME.fullmatch(name) and len(name)<64 and name not in names, 'Invalid/duplicate skillName'); names.add(name)
            require(all(isinstance(s.get(x),str) and s[x].strip() for x in ['title','trigger']), 'Missing capability purpose')
            for key in ['inputs','procedure','outputs','limits','sourceKnowledgeIds']: require(strings(s.get(key)), 'Invalid skill '+key)
            require(s['inputs'] and s['procedure'] and s['outputs'] and s['sourceKnowledgeIds'], 'Empty execution contract or evidence')
            require(set(s['sourceKnowledgeIds']) <= kids, 'Skill refers to missing knowledge')
            skills.append(name)
        if b.get('framework'):
            f=b['framework']; require(f.get('id')=='framework' and isinstance(f.get('markdown'),str), 'Invalid main framework'); check_skill(f)
            require(isinstance(f.get('lenses', []),list), 'Invalid capability themes')
            lens_ids=set()
            for lens in f.get('lenses', []):
                require(lens.get('id') not in lens_ids and isinstance(lens.get('title'),str), 'Duplicate/invalid lens'); lens_ids.add(lens['id'])
                require(strings(lens.get('knowledgeIds')) and set(lens['knowledgeIds']) <= kids and strings(lens.get('chapters')) and set(lens['chapters']) <= set(chapters), 'Invalid lens relations')
        for m in b['methods']:
            require(isinstance(m.get('title'),str) and isinstance(m.get('markdown'),str) and strings(m.get('chapters')) and set(m['chapters']) <= set(chapters), 'Invalid application guide')
            if m.get('skill'): check_skill(m['skill'])
        for t in b['terms']:
            require(isinstance(t.get('term'),str) and isinstance(t.get('meaning'),str) and t.get('chapter') in chapters and t.get('paragraph_id') in paragraphs and paragraphs[t['paragraph_id']][0]==t['chapter'], 'Invalid term provenance')
        if 'skillFiles' in b:
            paths=set()
            for f in b['skillFiles']:
                name=f.get('path',''); parts=name.split('/')
                require(len(parts)>1 and all(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_.-]*',p) and p not in ['.','..'] for p in parts) and name not in paths and name.endswith(('.md','.json','.yaml')) and isinstance(f.get('content'),str), 'Unsafe/duplicate skill file path'); paths.add(name)
        reports.append({'id':b['id'],'chapters':len(chapters),'knowledge':len(kids),'audit':len(b['audit']),'paragraphs':len(paragraphs),'verifiedExcerpts':quotes,'skills':skills})
    return {'status':'pass','books':reports,'scope':'structure, exact excerpts and references; not fact-checking or behavioral validation'}

if __name__ == '__main__':
    ap=argparse.ArgumentParser();ap.add_argument('bundle',type=Path);args=ap.parse_args()
    try: print(json.dumps(validate(json.loads(args.bundle.read_text(encoding='utf-8'))),ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as e: raise SystemExit('Validation failed: '+str(e))
