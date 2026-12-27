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
        self.assertTrue((p.ROOT/'docs/TECNICA_VISUAL.md').is_file()); self.assertIn('docs/TECNICA_VISUAL.md',p.get_prompt('codex'))
        for f in ('AGENTS.md','CLAUDE.md','GEMINI.md','01_CODEX_EDITOR.md','02_CLAUDE_CREATIVE.md','03_ANTIGRAVITY_PRODUCTION.md'):
            self.assertIn('docs/TECNICA_VISUAL.md',(p.ROOT/f).read_text(encoding='utf-8'),f)
    def test_bad_id(self):
        with self.assertRaises(ValueError): p.lookup('EP999999')
    def test_coordinates(self):
        self.assertTrue(p.pos({'x':0,'y':100})); self.assertFalse(p.pos({'x':-1,'y':20})); self.assertFalse(p.pos({'x':True,'y':20}))
    def test_production_reject_wrong_episode(self):
        with self.assertRaises(ValueError): p.validate_production({'episode_id':'EP002'},'EP001')
if __name__=='__main__': unittest.main()
