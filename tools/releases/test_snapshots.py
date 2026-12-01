"""Snapshot regression checks: date revisions must not manufacture data changes."""
import importlib.util,unittest,json,hashlib,subprocess,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('snapshot_builder',Path(__file__).with_name('build-snapshot.py'))
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)
class Snapshots(unittest.TestCase):
 def test_incremental_context_changes_and_removals_are_visible(self):
  before={'datasets':{'stats':[{'id':'a','value':7,'gear':'unknown'},{'id':'b','value':8},{'id':'c','value':9}]}}
  after={'stats':[{'id':'a','value':7,'gear':'unequipped'},{'id':'b','value':8},{'id':'d','value':10}]}
  self.assertEqual(builder.compare(after,before)['stats'],{'added':1,'removed':1,'changed':1,'unchanged':1})
 def test_november_evidence_against_october_publication(self):
  previous=ROOT/'releases/2026-10-17/BLUSTONE-Stats.json'
  with tempfile.TemporaryDirectory() as folder:
   out=Path(folder)/'november'
   subprocess.run([sys.executable,builder.__file__,'--date','2026-11-23','--previous-json',str(previous),'--out',str(out)],check=True,capture_output=True)
   data=builder.load(out/'BLUSTONE-Stats.json')
  heroes=data['derivations']['hero_at_draw_estimates']
  old={r['id']:r for r in builder.load(previous)['derivations']['hero_at_draw_estimates']}
  self.assertEqual(data['changes']['hero_at_draw_estimates']['changed'],62)
  for row in heroes:
   before=old[row['id']]
   if row['tier']=='A':
    self.assertEqual(row['class'],'[DERIVED-ESTIMATE]')
    self.assertEqual({k for k in row if row[k]!=before[k]},{'class','confidence','method'})
   else:
    self.assertEqual(row,before)
  hermes=next(r for r in data['datasets']['hunter_level_one_panels'] if r['hunter']=='Hermes')
  self.assertEqual([hermes[k] for k in ('level','stars','hp','atk','def','attack_speed','filename_date')],[1,3,637,507,358,8,'2019-04-25'])
  self.assertIsNone(hermes['upload_month'])
  turns=data['datasets']['snowfields_gameplay']
  self.assertEqual([(r['protagonist_hp'],r['tyltyl_hp'],r['collected_rupees']) for r in turns],[(173,156,56),(175,157,54),(177,158,54),(179,159,54),(222,180,56),(224,181,52),(224,181,52)])
  quotes=data['datasets']['historical_market_quotes']
  akasha=[(r['era'],r['quantity'],r['lot_price']) for r in quotes if r['item']=='Akasha Trace']
  self.assertEqual(akasha,[('Blustone 1',2,150),('Blustone 1',4,300),('Blustone 1',5,375),('Blustone 2',5,375)])
  self.assertEqual({r['item'] for r in quotes if r['image_id']==3020},{'Beckhen Trace','Natalia Trace','Juno Trace'})
  self.assertEqual(len(quotes),58)
  repeat=next(r for r in data['datasets']['balance_followup'] if r['id']=='snowfields-area4-tutorial-dispatch')['values']
  self.assertEqual(repeat['total_rupees'],1098)
  self.assertEqual(repeat['total_rupees']/repeat['runs'],repeat['mean_rupees_per_dispatch'])
  self.assertIsNone(repeat['individual_rupees'])
  followup={r['id']:r['values'] for r in data['datasets']['balance_followup']}
  self.assertEqual(followup['snowfields-area5-battle-hp']['full_battle_hp'],[222,180,331])
  self.assertEqual([followup[f'snowfields-area{n}-first-clear']['settled_rupees'] for n in range(4,8)],[54,56,52,52])
  self.assertIsNone(next(r for r in quotes if r['item']=='1-star Trainer')['quantity'])
 def test_same_day_revision_preserves_data_and_pins_documents(self):
  with tempfile.TemporaryDirectory() as folder:
   out=Path(folder)/'second';previous=ROOT/'releases/2026-10-10/BLUSTONE-Stats.json'
   subprocess.run([sys.executable,str(Path(__file__).with_name('build-snapshot.py')),'--date','2026-10-10','--revision','2','--previous-json',str(previous),'--out',str(out)],check=True,capture_output=True)
   data=json.loads((out/'BLUSTONE-Stats.json').read_text(encoding='utf-8'))
   self.assertEqual(data['version'],'2026-10-10.2');self.assertEqual(data['previous_version'],'2026-10-10')
   for name in ('hunter_identities','hunter_stat_observations','hunter_skill_reference','monster_identities','campaign_identifiers','episode_story_graph','episode_rewards','hunter_gear_identities'):
    self.assertEqual((data['changes'][name]['added'],data['changes'][name]['changed'],data['changes'][name]['removed']),(0,0,0))
   curated=data['changes']['curated_source_tables']
   self.assertEqual((curated['changed'],curated['removed']),(0,0))
   self.assertEqual(curated['added'],len([t for t in data['curated_source_tables'] if t['source'].endswith(('scrape-consolidation-2026-10-14.md','panel-adjudication-2026-10-17.md'))]))
   self.assertEqual({k:(data['changes'][k]['added'],data['changes'][k]['changed'],data['changes'][k]['removed']) for k in
     ('hero_at_draw_estimates','accessory_stat_estimates','monster_stat_estimates','skill_magnitude_estimates')},
    {'hero_at_draw_estimates':(113,0,0),'accessory_stat_estimates':(100,0,0),'monster_stat_estimates':(22,0,0),'skill_magnitude_estimates':(565,0,0)})
   self.assertEqual(len(data['derivations']['hero_at_draw_estimates']),113)
   self.assertTrue(any(t['source'].endswith('jewel-help-locales-2026-10-05.md') for t in data['curated_source_tables']))
   for line in (out/'SHA256SUMS.txt').read_text().splitlines():
    h,name=line.split('  ',1);self.assertEqual(hashlib.sha256((out/name).read_bytes()).hexdigest(),h)
   out2=Path(folder)/'third'
   subprocess.run([sys.executable,str(Path(__file__).with_name('build-snapshot.py')),'--date','2026-10-10','--revision','3','--previous-json',str(out/'BLUSTONE-Stats.json'),'--out',str(out2)],check=True,capture_output=True)
   data2=json.loads((out2/'BLUSTONE-Stats.json').read_text(encoding='utf-8'))
   self.assertTrue(all(v['added']==v['changed']==v['removed']==0 for v in data2['changes'].values()))
   rerun=subprocess.run([sys.executable,str(Path(__file__).with_name('build-snapshot.py')),'--date','2026-10-10','--out',str(out)],capture_output=True)
   self.assertNotEqual(rerun.returncode,0,'Existing immutable snapshots cannot be overwritten')
if __name__=='__main__':unittest.main()
