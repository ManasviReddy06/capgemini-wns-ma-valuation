from .cross_audit import R
import pandas as pd
import json
from pathlib import Path
d=pd.read_csv(R/'cross_after.csv')
e=d.Explanation
m=d.Metric
x=e.str.endswith('Acquisition')
groups={'Decision':d[x&e.str.startswith('Decision')],'Cash flows':d[x&e.str.startswith('D_')&~e.str.startswith('D_Sensitivity')],'History':d[x&e.str.startswith('H_')&m.str.contains('margin|growth| FCF$')],'Sensitivity':d[x&e.str.startswith('D_Sensitivity')],'Dashboard':d[e.str.startswith('Dashboard')],'Trading':d[x&e.str.startswith('R_')]}
for case in ['Midpoint','Downside','Low','High','Zero']:
    groups[case]=d[x&e.str.contains('independent')&m.str.startswith(case+' ')]
out={}
for k,v in groups.items():
    out[k]=[]
    for t in v.itertuples(index=False,name=None):
        label,a,b,_,_,_,note=t
        note=note.replace(' | Acquisition','').replace('independent','challenger').replace('m challenger','million • challenger')
        out[k].append([label,a,b,note])
Path('qa/reconcile.json').write_text(json.dumps(out,allow_nan=False),encoding='utf8')
for stage in ['before','after']:
    pd.read_csv(f'qa/cross/{stage}/probes.csv').to_csv(R/f'controls_{stage}.csv',index=False)
