"""Check cached planner formulas, generated model inputs and PBIR field references."""
import json, re
from pathlib import Path
import pandas as pd
import numpy as np
import openpyxl
import nbformat
nbformat.validate(nbformat.read('notebooks/01_experiment.ipynb',as_version=4))
book=openpyxl.load_workbook('excel/pilot_planner.xlsx',data_only=True)
assert book['Power']['B15'].value==2680
o=pd.read_csv('reports/outcomes.csv').set_index('arm')
t=o.loc['augmented']
for c in 'BCD':
    s=book['Cost']
    total=s[c+'5'].value*t.prompts/t.observed*s[c+'7'].value+s[c+'8'].value
    np.testing.assert_allclose([total,total/s[c+'5'].value],[s[c+'10'].value,s[c+'11'].value])
root=Path('dashboard')
tables=json.loads((root/'Tutor.SemanticModel/model.bim').read_text())['model']['tables']
fields={}
for table in tables:
    name=table['name']
    cols=[c['name'] for c in table['columns']]
    fields[name]=cols+[m['name'] for m in table['measures']]
    text=table['partitions'][0]['source']['expression']
    data=pd.DataFrame(json.loads(text.split('], ',1)[1][:-1].replace('{','[').replace('}',']')),columns=cols)
    if name=='Lessons':
        for k,g in data.groupby('Arm'):
            r=o.loc[dict(Tutor='augmented',Control='control',Base='vanilla')[k]]
            np.testing.assert_allclose([g.PracticeSum.sum()/g.Sessions.sum(),g.ExamSum.sum()/g.Sessions.sum(),g.AIMatched.sum(),g.AITurns.sum(),g.AIPrompts.sum()],[r.practice,r.exam,r.reached,r.continued,r.prompts])
    if name=='Effects':
        np.testing.assert_allclose(data.iloc[:,2:],pd.read_csv('reports/effects.csv')[['points','low','high','holm']])
    if name=='Readiness':
        np.testing.assert_allclose(data.Misses/data.Flags,pd.read_csv('reports/readiness.csv').missed_per_flag)
visuals=list(root.rglob('visual.json'))
assert len(visuals)==10
for f in visuals:
    for role in json.loads(f.read_text())['visual']['query']['queryState'].values():
        for p in role['projections']:
            t,m=p['queryRef'].split('.')
            assert m in fields[t]
print('PASS: notebook structure, Excel caches, aggregate inputs and 10 visual field bindings.')
