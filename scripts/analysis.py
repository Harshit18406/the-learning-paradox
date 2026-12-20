"""Run from repository root. Each section is also an executable notebook cell."""
# %% Validate joins independently
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import t
from statsmodels.stats.multitest import multipletests

if Path.cwd().name=='notebooks':
    import os
    os.chdir('..')
def read(name):
    return pd.read_csv(name+'.csv')
raw=read('work/scores')
events=read('work/events')
d=read('work/sessions').sort_values(['student','lesson']).reset_index(drop=True)
summary=read('reports/outcomes').set_index('arm')
audit=read('reports/audit').iloc[0]
assert audit[['mixed_classes','movers','conflicts']].sum()==0
assert not raw.duplicated(['student','lesson']).any()
assert len(d)==raw.honors.eq(0).sum() and not d.duplicated(['student','lesson']).any()
p=events.query("actor=='user'")
keys=['student','lesson']
counts=p.groupby(keys).size().rename('n')
ind=raw.query('honors==0').join(counts,on=keys).fillna({'n':0}).sort_values(keys)
np.testing.assert_array_equal(d.prompts,ind.n)
assert len(p)-ind.n.sum()==audit.orphan_prompts
for arm,g in ind.groupby('arm'):
    r=summary.loc[arm]
    np.testing.assert_allclose([g.practice.mean(),g.exam.mean(),len(g),g.n.gt(0).sum(),g.n.sum(),g.student.nunique()],
                               r[['practice','exam','observed','reached','prompts','students']].values.astype(float))
print('Matched SQL to source aggregates across all arms.')
print(summary[['students','classrooms','observed','practice','exam','adjusted_n']].round(4).to_string())
# %% Check observation and exposure
coverage=read('reports/coverage').set_index('arm')
coverage['observed_fraction']=summary.observed/(4*summary.students)
coverage['four_fraction']=coverage.complete_four/summary.students
print(coverage[['baseline','known_gpa','observed_fraction','four_fraction']].round(4).to_string())
ai=summary.drop('control')
eng=pd.DataFrame(dict(match=ai.reached/ai.observed,follow_up=ai.continued/ai.reached,
                      prompts_per_observation=ai.prompts/ai.observed))
print(eng.round(4).to_string())
print(read('reports/transitions').round(3).to_string(index=False))
print(read('reports/opportunity').to_string(index=False))
# %% Estimate assignment contrasts
# Indicator coding gives directly interpretable contrasts against control.
d['base']=d.arm.eq('vanilla').astype(int)
d['tutor']=d.arm.eq('augmented').astype(int)
fixed=' + gpa + C(teacher) + C(lesson) + C(grader) + C(grade)'
def estimate(data,outcome,label,adjust=True,weights=False):
    sample=data.dropna(subset=['gpa','grader'] if adjust else [outcome]).copy()
    w=1/sample.groupby('student').lesson.transform('size') if weights else np.ones(len(sample))
    fit=smf.wls(outcome+' ~ base + tutor'+(fixed if adjust else ''),data=sample,weights=w).fit(
        cov_type='cluster',cov_kwds={'groups':sample.classroom,'use_correction':True},use_t=True)
    groups=sample.classroom.nunique()
    rows=[]
    for name,formula in [('Base - Control','base'),('Tutor - Control','tutor'),('Tutor - Base','tutor - base')]:
        test=fit.t_test(formula)
        effect=test.effect.item()*100
        se=test.sd.item()*100
        half=t.ppf(.975,groups-1)*se
        rows.append(dict(spec=label,outcome=outcome,contrast=name,n=len(sample),students=sample.student.nunique(),
                         classes=groups,points=effect,se=se,low=effect-half,high=effect+half,
                         p=2*t.sf(abs(effect/se),groups-1)))
    return pd.DataFrame(rows)
result=pd.concat([estimate(d,y,'adjusted') for y in ['exam','practice']],ignore_index=True)
result['holm']=multipletests(result.p,method='holm')[1]
result.to_csv('reports/effects.csv',index=False)
print(result[['outcome','contrast','points','low','high','p','holm']].round(5).to_string(index=False))
# %% Stress test conclusions
flagged=[('11S',2),('11S',4),('10A',2),('9J',1),('10B',3)]
clean=d[~pd.MultiIndex.from_frame(d[['classroom','lesson']]).isin(flagged)]
sens=pd.concat([estimate(d,'exam','unadjusted',False),
                estimate(d,'exam','equal student weight',weights=True),
                estimate(clean,'exam','omit flagged sessions'),
                estimate(d[d.lesson!=2],'exam','omit lesson two'),
                estimate(d[d.groupby('student').lesson.transform('size')==4],'exam','four observations')])
sens.to_csv('reports/sensitivity.csv',index=False)
print(sens[['spec','contrast','n','points','low','high']].round(2).to_string(index=False))
# %% Separate perceptions and observed outcomes
cal=read('reports/calibration')
print(cal.round(3).to_string(index=False))
# %% Test a practice-only progression rule
ready=read('reports/readiness')
for r in ready.itertuples():
    group=d[d.arm==r.arm]
    flag=group.practice.ge(r.cutoff)
    missed=(flag & group.exam.lt(.5)).sum()
    assert (flag.sum(),missed)==(r.flagged_ready,r.missed)
    np.testing.assert_allclose([missed/len(group),missed/flag.sum()],[r.missed_per_session,r.missed_per_flag])
print(ready.round(3).to_string(index=False))
