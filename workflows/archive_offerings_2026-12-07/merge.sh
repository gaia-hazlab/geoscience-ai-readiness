# Quoted from the session record of 7 December 2026 (main Claude Code session, Claude Opus 5.5), run from the repository root:
# copies the three subagent outputs into the gitignored run folder and merges them into merged.json.
git check-ignore -v runs/archive_offerings_2026-12-07/x.json; mkdir -p runs/archive_offerings_2026-12-07 && cp <scratch>/archives_*_2026-12-07.json runs/archive_offerings_2026-12-07/ && python3 -I -c "
import json,glob,collections
rows=[]
for f in sorted(glob.glob('runs/archive_offerings_2026-12-07/archives_*.json')):
  d=json.load(open(f)); s=d['scope']
  for r in d['rows']: r['scope']=s; rows.append(r)
print(len(rows),'rows;',sum(r.get('read_in_source') is True for r in rows),'read in source')
c=collections.Counter((r['scope'],r['kind']) for r in rows)
kinds=['ml_ready_labeled','sample_or_tutorial','analysis_ready_cloud_copy','ai_ready_program_or_label','model_or_pretrained','api_or_service','none_found']
print('scope|'+'|'.join(kinds))
for s in sorted({r['scope'] for r in rows}): print(s+'|'+'|'.join(str(c[(s,k)]) for k in kinds))
print('provider',collections.Counter(r.get('provider') for r in rows))
lab=[r for r in rows if r['kind']=='ml_ready_labeled']
for r in lab: print('L|',r['scope'],'|',r['archive'][:45],'|',r['offering'][:70],'|',r.get('provider'),'|',r.get('size_stated'))
json.dump({'retrieved':'2026-12-07','rows':rows},open('runs/archive_offerings_2026-12-07/merged.json','w'),indent=1)
"
