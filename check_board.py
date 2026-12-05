"""Validate a synthetic or local coordination board; never execute its instructions."""
import json
from pathlib import PurePosixPath
import sys

def check(board):
    errors=[]
    if not isinstance(board,dict) or not isinstance(board.get('lanes'),list):return ['Expected lanes array']
    lanes=board['lanes'];ids={};owned=[]
    for lane in lanes:
        if not isinstance(lane,dict) or not isinstance(lane.get('id'),str) or not lane['id'] or lane['id'] in ids:
            errors.append('Lane IDs must be unique nonempty strings');continue
        name=lane['id'];ids[name]=lane
        if lane.get('status') not in ['planned','building','review','accepted','blocked']:errors.append(name+': invalid status')
        if not isinstance(lane.get('owns'),list) or not lane['owns']:errors.append(name+': ownership required');continue
        for path in lane['owns']:
            if not isinstance(path,str) or not path or path.startswith('/') or any(c in path for c in '*?[]\\') or any(x in ['', '.', '..'] for x in path.split('/')):
                errors.append(name+': use literal relative path prefixes');continue
            parts=PurePosixPath(path).parts
            for other,prior in owned:
                if other!=name and (parts[:len(prior)]==prior or prior[:len(parts)]==parts):errors.append(name+': ownership overlaps '+other)
            owned.append((name,parts))
        deps=lane.get('depends_on',[])
        if not isinstance(deps,list) or not all(isinstance(x,str) for x in deps):errors.append(name+': invalid dependencies')
        if lane.get('status')=='accepted':
            evidence=lane.get('evidence')
            if not isinstance(evidence,list) or not evidence or not all(isinstance(x,str) and x.strip() for x in evidence):errors.append(name+': acceptance needs evidence references')
    visited=set();active=set()
    def visit(name):
        if name in active:errors.append('Dependency cycle');return
        if name in visited:return
        active.add(name)
        deps=ids[name].get('depends_on',[])
        for dep in deps if isinstance(deps,list) else []:
            if not isinstance(dep,str) or dep not in ids:errors.append(name+': unknown dependency');continue
            if ids[name].get('status') in ['building','accepted'] and ids[dep].get('status')!='accepted':errors.append(name+': dependency is not accepted')
            visit(dep)
        active.remove(name);visited.add(name)
    for name in ids:visit(name)
    return list(dict.fromkeys(errors))

if __name__=='__main__':
    try:
        with open(sys.argv[1]) as stream: errors=check(json.load(stream))
        print(json.dumps({'valid':not errors,'errors':errors},indent=2));sys.exit(bool(errors))
    except (OSError,ValueError,IndexError):
        print('Usage: python check_board.py board.json (valid JSON required)',file=sys.stderr);sys.exit(2)
