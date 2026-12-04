"""Rebuild provenance-linked datasets from immutable migrated sources (stdlib only)."""
from pathlib import Path
import csv, hashlib, json

ROOT = Path(__file__).resolve().parents[2]
def load(name): return json.loads((ROOT/name).read_text(encoding='utf-8-sig'))
def save(name,value, *, newline='\r\n'):
    # The published legacy JSON files use CRLF and are pinned by byte hash.
    dest=ROOT/name;dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('w', encoding='utf-8', newline=newline) as stream:
        stream.write(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def provenance(source,locator,label,**context):
    file=ROOT/source
    return {'source_id':'src-'+hashlib.sha256(source.encode()).hexdigest()[:16],
            'path':source,'sha256':hashlib.sha256(file.read_bytes()).hexdigest(),
            'locator':locator,'label':label,**context}

def build_balance_observations():
    inputs = [
        ('findings/campaign/snowfields-gameplay-2026-11-23.tsv', 'datasets/campaign/snowfields-gameplay.json',
         'area entry_level protagonist_hp tyltyl_hp fuel hunter_levels_gained collected_rupees'),
        ('findings/hunters/level-one-panels-2026-11-23.tsv', 'datasets/hunters/level-one-panels.json',
         'level stars hp atk def attack_speed strength'),
        ('findings/economy/market-quotes-2026-11-23.tsv', 'datasets/economy/market-quotes.json',
         'quantity lot_price image_id transcript_line'),
    ]
    for source, destination, numeric_columns in inputs:
        records = []
        with (ROOT/source).open(encoding='utf-8', newline='') as stream:
            for line, raw in enumerate(csv.DictReader(stream, delimiter='\t'), 2):
                row = {key: value or None for key, value in raw.items()}
                for key in numeric_columns.split():
                    if row[key] is not None:
                        row[key] = int(row[key])
                row['provenance'] = provenance(source, f'line:{line}', 'COMMUNITY-SOURCED')
                if 'transcript_path' in row:
                    row['transcription'] = {'provenance': provenance(
                        row['transcript_path'], f"line:{row['transcript_line']}", 'COMMUNITY-SOURCED')}
                else:
                    row.update(counts_as_base_stat=False, gear_state=None, client_build=None)
                records.append(row)
        if destination == 'datasets/campaign/snowfields-gameplay.json':
            records.extend(later_snowfields_rows())
        if destination == 'datasets/hunters/level-one-panels.json':
            records.append(hermes_level_one_panel())
        save(destination, records, newline='\n')

def hermes_level_one_panel():
    observation = next(row for row in load('datasets/gameplay/balance-observations.json')
                       if row['id'] == 'hermes-3star-l1')
    values = observation['values']
    source = observation['sources'][0]
    return {
        'id': observation['id'], 'hunter': 'Hermes', 'era': observation['era'],
        'upload_month': None, 'filename_date': observation['source_date'],
        'level': values['level'], 'stars': values['stars'], 'hp': values['hp'], 'atk': values['atk'],
        'def': values['defense'], 'attack_speed': values['speed'], 'strength': None,
        'detail_url': None, 'strength_url': None, 'transcript_path': source['transcript_path'],
        'transcript_line': source['transcript_line'], 'provenance': source['provenance'],
        'counts_as_base_stat': False, 'gear_state': values['gear_state'], 'client_build': None,
    }

def later_snowfields_rows():
    entries = 'findings/campaign/snowfields-entry-quotes-2026-12-01.json'
    followup = {row['id']: row for row in load('datasets/gameplay/balance-observations.json')}
    for index, entry in enumerate(load(entries)):
        area = entry['area']
        key = f'snowfields-area{area}'
        battle = followup[key + '-battle-hp']
        clear = followup[key + '-first-clear']
        roster = battle['values']
        hp = dict(zip(roster['party'], roster['full_battle_hp'], strict=True))
        levels = dict(zip(roster['party'], roster['hunter_levels'], strict=True))
        yield {
            'id': f'snowfields-{area}', 'era': battle['era'], 'footage_month': battle['source_date'],
            'area': area, 'entry_level': None, 'entry_levels': levels,
            'protagonist_hp': hp['Protagonist'], 'tyltyl_hp': hp['Tyltyl'], 'scar_hp': hp['Scar'],
            'fuel': entry['fuel'], 'hunter_levels_gained': None,
            'collected_rupees': clear['values']['settled_rupees'],
            'formation_url': entry['formation_url'], 'spawn_url': battle['sources'][0]['url'],
            'result_url': clear['sources'][-1]['url'],
            'counts_as_base_stat': False, 'gear_state': None, 'client_build': None,
            'provenance': provenance(entries, f'/{index}', 'COMMUNITY-SOURCED'),
            'battle': {'provenance': battle['provenance']}, 'clear': {'provenance': clear['provenance']},
        }

def build_followup_observations():
    records = []
    for source in ('findings/gameplay/balance-observations-2026-11-23.json',
                   'findings/campaign/opening-party-strength-2026-12-04.json',
                   'findings/campaign/snowfields-opponents-2026-12-04.json',
                   'findings/campaign/later-expedition-observations.json',
                   'findings/gameplay/hunter-search-results.json'):
        for index, row in enumerate(load(source)):
            row['provenance'] = provenance(source, f'/{index}', 'COMMUNITY-SOURCED')
            for ref in row['sources']:
                if 'transcript_path' in ref:
                    ref['provenance'] = provenance(ref['transcript_path'], f"line:{ref['transcript_line']}", 'COMMUNITY-SOURCED')
                elif 'document' in ref:
                    ref['provenance'] = provenance(ref['document'], ref['locator'], 'RECOVERED')
            records.append(row)
    save('datasets/gameplay/balance-observations.json', records, newline='\n')

def main():
    build_followup_observations()
    build_balance_observations()
    source='catalog/legacy-catalogue-data/cards.json';cards=load(source)
    char_source='sources/client-tables/reference/CHAR_STR.json';char=load(char_source)
    hunters=[];gear=[]
    fields={'title':'TITLE','summary':'SUMMARY','weapon':'WEAPON','armor':'ARMOR','accessory':'ACCESSORY','victory':'VICTORY'}
    for index,row in enumerate(cards):
        cid=row['card_id'];claims={}
        for field,key in fields.items():
            record_key=cid+'|'+key;original=char.get(record_key,{}).get('EN')
            claims[field]={'value':original,'provenance':provenance(char_source,record_key+'/EN','RECOVERED' if original is not None else 'UNKNOWN',locale='EN')}
        for field in ['name','rarity','role','element','gender','race']:
            claims[field]={'value':row.get(field) or None,'provenance':provenance(source,f'/{index}/{field}','COMMUNITY-SOURCED',
              corroboration_path=f'datasets/hunters/catalogue/{cid}.md',original_url='https://blustone.miraheze.org/wiki/'+row.get('wiki_page',''))}
        hunters.append({'id':cid,'namespace':'character-reference','is_noncard':bool(row.get('is_noncard')),
          'claims':claims,'base_stats':{'hp':None,'atk':None,'def':None},
          'base_stat_status':'UNKNOWN; consult observed-stat claims, which are not base values',
          'detail_path':f'datasets/hunters/catalogue/{cid}.md'})
        gear.append({'id':cid,'namespace':'character-reference','weapon':claims['weapon'],'armor':claims['armor'],'accessory':claims['accessory'],
                     'meaning':'Recovered named equipment identities; no numeric upgrades or set bonuses implied'})
    save('datasets/hunters/identities.json',hunters);save('datasets/equipment/hunter-gear-identities.json',gear)
    monster_source='catalog/legacy-catalogue-data/monsters.json'
    monsters=[{'id':r['monster_id'],'art_packages':r['art'],'base_stats':{'hp':None,'atk':None,'def':None},
      'provenance':provenance(monster_source,f'/{i}','RECOVERED'),'detail_path':f'datasets/monsters/catalogue/{r["monster_id"]}.md'}
      for i,r in enumerate(load(monster_source))]
    save('datasets/monsters/identities.json',monsters)
    archive='findings/hunters/base-stats-visual-hunt/archived-hunter-database-2019.tsv'
    with (ROOT/archive).open(encoding='utf-8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    measures=['combat_power','hp','atk','def','speed','crit','crit_damage','penetration','block','block_damage_reduction','element_enhance','element_resistance','hp_regen']
    observations=[]
    for index,row in enumerate(rows,2):
        for measure in measures:
            raw=row.get(measure,'');value=None
            try:value=float(raw.replace(',',''));value=int(value) if value.is_integer() else value
            except ValueError:pass
            observations.append({'id':f'archive2019-row{index}-{measure}','entity_id':row.get('catalog_id') or None,
              'namespace':'character-reference','measure':measure,'value':value,'raw':raw,
              'units':'source display units; native conversion not established','value_kind':'historical-profile-observation',
              'context':{'level':row.get('level') or None,'gear_state':row.get('gear_state') or None,'rank':None,'buffs':None,
                         'capture_timestamp':row.get('capture_timestamp') or None,'identity_match':row.get('identity_match') or None},
              'counts_as_base_stat':False,'provenance':provenance(archive,f'line:{index};column:{measure}',
                'COMMUNITY-SOURCED' if value is not None else 'UNKNOWN',original_url=row.get('source_url'))})
    save('datasets/hunters/stat-observations.json',observations)
    skill_source='sources/client-tables/reference/SKILL_REF.json'
    skills=load(skill_source)
    save('datasets/hunters/skill-reference.json',[
        {'id':key,'raw_record':value,'provenance':provenance(skill_source,key,'RECOVERED'),
         'limitation':'Original symbolic formulas/placeholders; no invented effect magnitude'}
        for key,value in skills.items()])
    stage_source='sources/client-tables/recovered-data/campaign-stages.csv'
    with (ROOT/stage_source).open(encoding='utf-8') as f:stages=list(csv.DictReader(f))
    save('datasets/campaign/stage-identifiers.json',[
        {'id':r.get('stage') or r.get('stage_id'),'raw_record':r,
         'provenance':provenance(stage_source,f'line:{i}','RECOVERED'),
         'limitation':'CMGE analytics enumeration only; no original AP cost, difficulty or monster metadata recovered'}
        for i,r in enumerate(stages,2)])
    ep_source='sources/client-tables/reference/EPISODE_S01.json';nodes=[];rewards=[]
    def visit(node,loc=''):
        nodes.append({'id':node['id'],'raw_record':{k:v for k,v in node.items() if k!='childs'},
                      'provenance':provenance(ep_source,loc or '/','RECOVERED')})
        if 'reward' in node:rewards.append({'id':node['id'],'raw_reward':node['reward'],
                       'provenance':provenance(ep_source,loc+'/reward','RECOVERED'),
                       'limitation':'Original reward identifiers; server currency/item mappings remain a separate policy'})
        for i,child in enumerate(node.get('childs',[])):visit(child,loc+f'/childs/{i}')
    visit(load(ep_source));save('datasets/episodes/story-graph.json',nodes);save('datasets/economy/episode-rewards.json',rewards)
    exports=[]
    for src in ['sources/client-tables/reference/EPISODE_S01.json','sources/client-tables/reference/EPISODE_STAT_ACTORS.json',
                'sources/client-tables/recovered-data/campaign-stages.csv','sources/client-tables/recovered-data/environments.csv',archive]:
        target=ROOT/'exports/server'/Path(src).name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes((ROOT/src).read_bytes())
        exports.append({'destination':target.relative_to(ROOT).as_posix(),'provenance':provenance(src,'whole-file','RECOVERED' if src!=archive else 'COMMUNITY-SOURCED')})
    save('exports/server/manifest.json',{'version':1,'files':exports,'note':'Immutable export inputs; archive2019 is a historical projection source, not recovered final-version base balance'})
    coverage={'character_rows':len(hunters),'playable_character_rows':sum(not h['is_noncard'] for h in hunters),
              'monster_identities':len(monsters),'archive_rows':len(rows),
              'numeric_historical_stat_claims':sum(o['value'] is not None for o in observations),
              'historical_rows_with_numeric_hp':sum(bool(r.get('hp')) and r['hp'].replace(',','').isdigit() for r in rows),
              'archive_claims_counted_as_base':0,'campaign_identifiers':len(stages),'episode_graph_nodes':len(nodes),
              'skill_reference_records':len(skills),'warning':'Identity and observation coverage are separate from complete base-stat coverage. See preserved findings/hunters/base-stats-visual-hunt/coverage.md.'}
    save('catalog/coverage.json',coverage)
    print(json.dumps(coverage))

if __name__=='__main__':main()
