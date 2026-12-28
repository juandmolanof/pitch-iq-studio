import datetime as dt
import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import pipeline as p

class PipelineTests(unittest.TestCase):
    def test_seed_valid(self): p.validate()
    def test_iso_year_rollover(self): self.assertEqual(p.next_week(dt.date(2026,12,31)), '2027-W01')
    def test_next_monday(self): self.assertEqual(p.next_week(dt.date(2026,12,10)), '2026-W51')
    def test_seed_gate(self):
        row=p.load_registry()[0]
        if row['status']=='PLANNED' and p.read_json(p.ROOT/'editorial/weekly'/row['week_id']/'calendar.json')['planning_status']=='SEED_REQUIRES_CODEX_REVIEW':
            with self.assertRaises(ValueError): p.get_prompt('claude',row['episode_id'])
    def test_visual_technique_reaches_agents(self):
        self.assertTrue((p.ROOT/'docs/TECNICA_VISUAL.md').is_file()); self.assertIn('AGENTS.md',p.get_prompt('codex'))
        for f in ('AGENTS.md','CLAUDE.md','GEMINI.md','01_CODEX_EDITOR.md','02_CLAUDE_CREATIVE.md','03_ANTIGRAVITY_PRODUCTION.md'):
            self.assertIn('docs/TECNICA_VISUAL.md',(p.ROOT/f).read_text(encoding='utf-8'),f)
    def test_bad_id(self):
        with self.assertRaises(ValueError): p.lookup('EP999999')
    def test_coordinates(self):
        self.assertTrue(p.pos({'x':0,'y':100})); self.assertFalse(p.pos({'x':-1,'y':20})); self.assertFalse(p.pos({'x':True,'y':20}))
    def test_production_reject_wrong_episode(self):
        with self.assertRaises(ValueError): p.validate_production({'episode_id':'EP002'},'EP001')
if __name__=='__main__': unittest.main()

class V3Tests(unittest.TestCase):
    def setUp(self):
        import tempfile, csv, json
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.oldroot,self.oldreg=p.ROOT,p.REG
        p.ROOT=Path(self.tmp.name); p.REG=p.ROOT/'editorial/episode_registry.csv'
        self.addCleanup(lambda: setattr(p,'ROOT',self.oldroot)); self.addCleanup(lambda: setattr(p,'REG',self.oldreg))
        (p.ROOT/'editorial/weekly/2027-W01').mkdir(parents=True)
        self.calendar={'schema_version':3,'channel_config_version':'3.0','week_id':'2027-W01','timezone':'America/Bogota','planning_status':'SEED_REQUIRES_CODEX_REVIEW','start_date':'2027-01-04','end_date':'2027-01-10','backup_ideas':[{'channel_id':'football'},{'channel_id':'multisport-en'}],'episodes':[]}
        self.rows=[]
        for n in range(6):
            fb=n<3; id=f'EP{n+4:03}'; loc=['EN','ES'] if fb else ['EN']; stream='football' if fb else 'multisport-en'; sport='football' if fb else ['basketball','american_football','formula_1'][n-3]
            e=dict(episode_id=id,channel_id=stream,channel_targets=['football-en','football-es'] if fb else ['multisport-en'],required_locales=loc,sport=sport,title_en=f'Topic {n}',hook_en='Hook',learning_objective_en='Learn',proposed_publish_date='2027-01-04')
            if fb: e.update(title_es=f'Tema {n}',hook_es='Gancho',learning_objective_es='Aprender')
            self.calendar['episodes'].append(e)
            self.rows.append(dict(episode_id=id,sport=sport,title_en=e['title_en'],title_es=e.get('title_es',''),week_id='2027-W01',status='PLANNED',qa_en='PENDING',qa_es='PENDING' if fb else '',published_en='',published_es='',updated_at='',notes='',channel_id='football-en' if fb else 'multisport-en',required_locales=','.join(loc)))
        self.save()
    def save(self):
        import csv,json
        (p.ROOT/'editorial/weekly/2027-W01/calendar.json').write_text(json.dumps(self.calendar))
        with p.REG.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=self.rows[0]);w.writeheader();w.writerows(self.rows)
    def test_six_concepts_nine_outputs(self): p.validate()
    def test_reject_wrong_quota(self):
        self.calendar['episodes'].pop();self.save()
        with self.assertRaises(ValueError):p.validate()
    def test_reject_duplicate_id(self):
        self.calendar['episodes'][5]['episode_id']='EP004';self.save()
        with self.assertRaises(ValueError):p.validate()
    def test_reject_spanish_multisport(self):
        self.calendar['episodes'][3]['title_es']='No';self.save()
        with self.assertRaises(ValueError):p.validate()
    def test_reject_wrong_routing(self):
        self.calendar['episodes'][3]['channel_targets']=['football-en'];self.save()
        with self.assertRaises(ValueError):p.validate()
    def test_reject_premature_approval(self):
        self.rows[3]['status']='SCRIPT_APPROVED';self.save()
        with self.assertRaises(ValueError):p.validate()
    def test_required_package(self):
        self.assertEqual(len(p.script_paths('EP004')),7)
        self.assertEqual(len(p.script_paths('EP007')),6)
    def test_manifest_locale_and_routing(self):
        import json
        folder=p.ROOT/'renders/EP007';folder.mkdir(parents=True)
        v={'media_path':'renders/EP007/EP007_EN_v01.mp4','sha256':'a'*64,'duration_sec':35}
        data={'schema_version':3,'required_locales':['EN'],'episode_id':'EP007','visual_master_id':'EP007-base','channel_targets':['multisport-en'],'versions':{'EN':v}}
        (folder/'manifest.json').write_text(json.dumps(data));p.manifest('EP007')
        data['versions']['ES']=v;(folder/'manifest.json').write_text(json.dumps(data))
        with self.assertRaises(ValueError):p.manifest('EP007')
    def test_en_only_production(self):
        import copy
        scene=dict(id='s1',start_sec=0,end_sec=30,camera={},initial_state={},events=[],overlays=[dict(start_sec=0,end_sec=1,type='label',text_en='Go',target='court')],voiceover_en='Go',caption_cues_en=[dict(start_sec=0,end_sec=1,text='Go')],transition='cut',sfx=[])
        d=dict(schema_version=3,episode_id='EP007',sport='basketball',required_locales=['EN'],channel_targets=['multisport-en'],coordinate_system='court 0-100',width=1080,height=1920,fps=30,duration_sec=30,teams=[dict(id='a')],players=[dict(id='p',team='a',role_en='guard',initial_position=dict(x=50,y=50))],initial_state={},audio={},assets=[],qa_checks=['review'],scenes=[scene])
        p.validate_production(d,'EP007')
        d['scenes'][0]['voiceover_es']='Hola'
        with self.assertRaises(ValueError):p.validate_production(d,'EP007')

class RequiredAssetTests(V3Tests):
    def test_football_missing_spanish_script_fails(self):
        import json
        self.calendar['planning_status']='REVIEWED'
        for e in self.calendar['episodes']: e['sources']=[{'title':'source','url':'https://example.org','accessed_on':'2026-12-10'}];e['score']=4
        self.rows[0]['status']='SCRIPT_READY';self.save()
        folder=p.ROOT/'episodes/EP004';folder.mkdir(parents=True)
        for name in ('research.md','script_EN.md','storyboard.md','publishing.md','handoff.md'): (folder/name).write_text('draft')
        (folder/'production.json').write_text('{}')
        with self.assertRaises(ValueError):p.validate()
