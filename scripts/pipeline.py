#!/usr/bin/env python3
"""Local studio controls; no network calls or agent credentials."""
import argparse, csv, datetime as dt, hashlib, json, math, re, subprocess, sys
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT = Path(__file__).resolve().parents[1]
REG = ROOT/'editorial/episode_registry.csv'
STATES = ['IDEA','PLANNED','SCRIPT_READY','SCRIPT_APPROVED','RENDERED','QA_PASSED','APPROVED','PUBLISHED']
PACKAGE = ['research.md','script_EN.md','script_ES.md','storyboard.md','production.json','publishing.md','handoff.md']
ROLES = {'IDEA':'codex','PLANNED':'claude','SCRIPT_READY':'Juan','SCRIPT_APPROVED':'antigravity','RENDERED':'antigravity','QA_PASSED':'Juan','APPROVED':'Juan','PUBLISHED':'codex'}

def require(ok, msg):
    if not ok: raise ValueError(msg)
def read_json(p): return json.loads(p.read_text(encoding='utf-8'))
def load_registry():
    with REG.open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def write_registry(rows):
    p=REG.with_suffix('.tmp')
    with p.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    p.replace(REG)
def next_week(today=None):
    today=today or dt.datetime.now(ZoneInfo('America/Bogota')).date()
    iso=(today+dt.timedelta(days=7-today.weekday())).isocalendar()
    return f'{iso.year}-W{iso.week:02d}'
def hash_file(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()
def digest(paths): return {str(p.relative_to(ROOT)):hash_file(p) for p in paths}
def text_ok(v): return isinstance(v,str) and bool(v.strip())
def num(v): return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v)
def pos(v): return isinstance(v,dict) and all(num(v.get(k)) and 0<=v[k]<=100 for k in ('x','y'))
def validate_production(d,eid):
    require(d['episode_id']==eid, 'episode_id mismatch')
    require(text_ok(d['sport']) and text_ok(d['coordinate_system']), 'sport/coordinates required')
    require((d['width'],d['height'],d['fps'])==(1080,1920,30), 'bad video settings')
    duration=d['duration_sec']; require(num(duration) and 20<=duration<=60,'duration out of range')
    teams=[t['id'] for t in d['teams']]; players=[p['id'] for p in d['players']]
    require(teams and players and len(set(teams))==len(teams) and len(set(players))==len(players) and all(map(text_ok,teams+players)), 'duplicate/empty IDs')
    for p in d['players']:
        require(p['team'] in teams and pos(p['initial_position']) and text_ok(p['role_en']) and text_ok(p['role_es']), 'invalid player')
    require(isinstance(d['initial_ball_state'],dict) and isinstance(d['audio'],dict) and isinstance(d['assets'],list) and isinstance(d['qa_checks'],list) and d['qa_checks'], 'missing production details')
    end=0; ids=set()
    for s in d['scenes']:
        a,b=s['start_sec'],s['end_sec']; require(num(a) and num(b) and abs(a-end)<1e-6 and a<b<=duration,'noncontiguous or invalid scene')
        require(text_ok(s['id']) and s['id'] not in ids,'duplicate scene'); ids.add(s['id']); end=b
        require(isinstance(s['camera'],dict) and isinstance(s['initial_state'],dict) and isinstance(s['transition'],(str,dict)) and isinstance(s['sfx'],list),'scene detail missing')
        def interval(c):
            x,y=c['start_sec'],c['end_sec']; require(num(x) and num(y) and a<=x<y<=b,'cue outside scene'); return x,y
        for event in s['events']:
            t,span=event['time_sec'],event['duration_sec']; require(num(t) and num(span) and a<=t<=b and 0<=span and t+span<=b+1e-6,'invalid event timing')
            require(event['actor_id'] is None or event['actor_id'] in players,'unknown actor')
            require(event.get('target_id') is None or event['target_id'] in players,'unknown target')
            require(text_ok(event['type']) and isinstance(event['notes'],str),'event details missing')
            for k in ('from','to'):
                if k in event: require(pos(event[k]),'invalid event position')
        for c in s['overlays']:
            interval(c); require(text_ok(c['type']) and isinstance(c['text_en'],str) and isinstance(c['text_es'],str) and bool(c['text_en'].strip())==bool(c['text_es'].strip()) and 'target' in c,'overlay language mismatch')
        require(all(isinstance(s['voiceover_'+lang],str) for lang in ('en','es')) and bool(s['voiceover_en'].strip())==bool(s['voiceover_es'].strip()),'narration parity missing')
        for lang in ('en','es'):
            last=a
            for c in s['caption_cues_'+lang]:
                x,y=interval(c); require(x>=last and text_ok(c['text']),'caption overlap/empty'); last=y
            require(not s['voiceover_'+lang].strip() or bool(s['caption_cues_'+lang]),'captions missing')
    require(abs(end-duration)<1e-6,'timeline duration mismatch')
def manifest(eid):
    p=ROOT/'renders'/eid/'manifest.json'; d=read_json(p)
    require(d['episode_id']==eid and text_ok(d['visual_master_id']) and set(d['versions'])=={'EN','ES'},'manifest must contain EN/ES and shared master')
    for lang,v in d['versions'].items():
        m=Path(v['media_path']); require(not m.is_absolute() and '..' not in m.parts and m.parent==Path('renders')/eid and re.fullmatch(fr'{eid}_{lang}_v\d+\.mp4',m.name),'invalid render path')
        require(re.fullmatch('[a-f0-9]{64}',v['sha256']) and num(v['duration_sec']) and 20<=v['duration_sec']<=60,'invalid media metadata')
    return d

def script_paths(eid): return [ROOT/'episodes'/eid/n for n in PACKAGE]
def final_paths(eid): return script_paths(eid)+[ROOT/'renders'/eid/n for n in ('manifest.json','qa_report.md')]
def approval_path(eid): return ROOT/'episodes'/eid/'approvals.json'
def check_approval(eid,kind):
    d=read_json(approval_path(eid)); a=d[kind]
    require(a['by']=='Juan' and text_ok(a['at']) and a['hashes']==digest(script_paths(eid) if kind=='script' else final_paths(eid)),f'{eid}: {kind} approval missing/stale')
def validate():
    rows=load_registry(); ids=set(); calendar={}
    for p in sorted((ROOT/'editorial/weekly').glob('*/calendar.json')):
        d=read_json(p); week=d['week_id']; require(week==p.parent.name and d['timezone']=='America/Bogota','calendar ID/timezone mismatch')
        require(d['planning_status'] in ('SEED_REQUIRES_CODEX_REVIEW','REVIEWED'),'unknown planning status')
        start=dt.date.fromisoformat(d['start_date']); end=dt.date.fromisoformat(d['end_date']); require(start.weekday()==0 and end-start==dt.timedelta(days=6) and week==f'{start.isocalendar().year}-W{start.isocalendar().week:02d}','calendar dates')
        require(len(d['episodes'])==3 and len(d['backup_ideas'])>=2,'calendar needs three episodes + two reserves')
        for e in d['episodes']:
            eid=e['episode_id']; require(eid not in calendar,'duplicate calendar episode '+eid)
            require(all(text_ok(e[k]) for k in ('title_en','title_es','hook_en','hook_es','learning_objective_en','learning_objective_es')),'bilingual calendar fields missing')
            date=dt.date.fromisoformat(e['proposed_publish_date']); require(start<=date<=end,'publish date outside week')
            if d['planning_status']=='REVIEWED': require(bool(e['sources']) and num(e['score']),'reviewed entry requires sources and score')
            calendar[eid]=(week,d['planning_status'],e)
    for r in rows:
        eid=r['episode_id']; state=r['status']; require(re.fullmatch(r'EP\d{3,}',eid) and eid not in ids,'duplicate/invalid episode id'); ids.add(eid)
        require(state in STATES+['BLOCKED'],'unknown status '+state)
        require(all(text_ok(r[k]) for k in ('sport','title_en','title_es')),'missing registry fields')
        require(all(r['qa_'+lang] in ('PENDING','PASS','FAIL') for lang in ('en','es')),'invalid QA state')
        if state=='BLOCKED': require(text_ok(r['notes']),'missing blocked reason'); continue
        level=STATES.index(state)
        if level>=1:
            require(eid in calendar,'planned episode missing calendar'); week,review,e=calendar[eid]
            require(r['week_id']==week and all(r[k]==e[k] for k in ('sport','title_en','title_es')),'calendar mismatch '+eid)
        if level>=2:
            require(review=='REVIEWED','seed must be reviewed before scripting')
            require(all(p.is_file() and p.stat().st_size>0 for p in script_paths(eid)),eid+' incomplete package')
            validate_production(read_json(ROOT/'episodes'/eid/'production.json'),eid)
        if level>=3: check_approval(eid,'script')
        if level>=4: manifest(eid)
        if level>=5:
            require(all(r['qa_'+l]=='PASS' for l in ('en','es')) and (ROOT/'renders'/eid/'qa_report.md').stat().st_size>0,'QA incomplete')
        if level>=6: check_approval(eid,'final')
        if level>=7: require(all(r['published_'+l].startswith('https://') for l in ('en','es')),'publication URLs missing')
    require(set(calendar)<=ids,'calendar IDs missing registry')
    print(f'PASS: {len(rows)} registry rows, {len(calendar)} scheduled concepts; structural validation only.')
def lookup(eid):
    rows=load_registry(); r=next((r for r in rows if r['episode_id']==eid),None); require(r is not None,'unknown episode'); return rows,r
def media_check(eid):
    d=manifest(eid)
    for lang,v in d['versions'].items():
        p=ROOT/v['media_path']; require(p.is_file() and hash_file(p)==v['sha256'],'missing/hash mismatch '+lang)
        raw=subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],text=True); data=json.loads(raw)
        video=next(s for s in data['streams'] if s['codec_type']=='video'); require((video['width'],video['height'],video['codec_name'])==(1080,1920,'h264'),'invalid resolution/codec')
        from fractions import Fraction
        require(abs(float(Fraction(video['avg_frame_rate']))-30)<0.05,'invalid fps')
        require(any(s['codec_type']=='audio' for s in data['streams']),'audio missing')
        require(abs(float(data['format']['duration'])-v['duration_sec'])<0.2,'duration mismatch')
        print(f'{lang}: PASS media metadata/hash (not visual or audio QA)')
def approve(eid,kind,by):
    require(by=='Juan','only owner approval supported'); validate(); rows,r=lookup(eid)
    expected,new=('SCRIPT_READY','SCRIPT_APPROVED') if kind=='script' else ('QA_PASSED','APPROVED')
    require(r['status']==expected,'wrong approval state')
    if kind=='final': media_check(eid)
    p=approval_path(eid); d=read_json(p) if p.exists() else {}; now=dt.datetime.now(dt.timezone.utc).isoformat()
    d[kind]={'by':by,'at':now,'hashes':digest(script_paths(eid) if kind=='script' else final_paths(eid))}
    tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(d,indent=2)+'\n'); tmp.replace(p); r['status']=new; r['updated_at']=now; write_registry(rows); validate()
def get_prompt(role,eid=None):
    common='Read AGENTS.md, 00_PROJECT_BRIEF.md, docs/OPERATIONS.md, docs/AUTOMATION.md and docs/TECNICA_VISUAL.md (mandatory visual technique, apply your role section). Check git status and latest main; create a role branch, validate and open a PR; do not self-approve, publish, spend or change privacy. '
    if role=='codex': return common+f'Read 01_CODEX_EDITOR.md. Prepare or resume next ISO week {next_week()}; preserve existing episode IDs, verify sources, mark missing data, review seed if pending, write calendar and registry. Handoff to Claude after merge.'
    require(eid,'--episode is required'); _,r=lookup(eid)
    if role=='claude':
        require(r['status']=='PLANNED','Claude requires PLANNED'); d=read_json(ROOT/'editorial/weekly'/r['week_id']/'calendar.json'); require(d['planning_status']=='REVIEWED','Codex must review calendar first')
        return common+f'Read 02_CLAUDE_CREATIVE.md and docs/PRODUCTION_CONTRACT.md. Prepare all seven bilingual files for {eid}, verify sources and reference, set SCRIPT_READY. Stop for Juan review.'
    require(r['status'] in ('SCRIPT_APPROVED','RENDERED'),'Antigravity requires approved script'); check_approval(eid,'script')
    return common+f'Read 03_ANTIGRAVITY_PRODUCTION.md, docs/PRODUCTION_CONTRACT.md, docs/RENDER_MANIFEST.md. Produce or resume {eid} with shared master EN/ES, media checks and real QA. Stop for Juan review.'
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    for name in ('validate','next-week','next'): sub.add_parser(name)
    for name in ('prompt','run'):
        x=sub.add_parser(name); x.add_argument('role',choices=['codex','claude','antigravity']); x.add_argument('--episode')
    x=sub.add_parser('approve'); x.add_argument('episode'); x.add_argument('kind',choices=['script','final']); x.add_argument('--by',required=True)
    x=sub.add_parser('media-check'); x.add_argument('episode')
    a=p.parse_args()
    if a.cmd=='validate': validate()
    elif a.cmd=='next-week': print(next_week())
    elif a.cmd=='next':
        for r in load_registry():
            state=r['status']; role=ROLES.get(state,'blocked: '+r['notes'])
            if state=='PLANNED' and read_json(ROOT/'editorial/weekly'/r['week_id']/'calendar.json')['planning_status']!='REVIEWED': role='codex (seed review)'
            print(r['episode_id'],state,'→',role)
    elif a.cmd=='approve': approve(a.episode,a.kind,a.by)
    elif a.cmd=='media-check': media_check(a.episode)
    elif a.cmd=='prompt': print(get_prompt(a.role,a.episode))
    elif a.cmd=='run':
        prompt=get_prompt(a.role,a.episode); local=ROOT/'.local'; local.mkdir(exist_ok=True); cfg=read_json(local/'agents.json'); cmd=cfg[a.role]; require(isinstance(cmd,list) and cmd and all(text_ok(c) for c in cmd),'configure a trusted local adapter first')
        lock=local/'agent.lock'; lock.mkdir() # exclusive on this machine and checkout
        try: subprocess.run(cmd,input=prompt,text=True,cwd=ROOT,check=True); validate()
        finally: lock.rmdir()
if __name__=='__main__':
    try: main()
    except (ValueError,KeyError,TypeError,OSError,StopIteration,subprocess.CalledProcessError) as e: sys.exit(f'BLOCKED: {e}')
