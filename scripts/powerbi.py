"""Generate PBIR and a self-contained aggregate-only import model."""
from pathlib import Path
import json,hashlib
import pandas as pd
out=Path('dashboard')
report=out/'Tutor.Report'
model=out/'Tutor.SemanticModel'
root=report/'definition'
def write(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def emit(path,kind,**fields):
    if '/' not in kind: kind='item/report/definition/'+kind+'/1.0.0'
    write(path,{'$schema':'https://developer.microsoft.com/json-schemas/fabric/'+kind+'/schema.json',**fields})
emit(out/'Tutor.pbip','pbip/pbipProperties/1.0.0',version='1.0',artifacts=[dict(report=dict(path=report.name))],settings=dict(enableAutoRecovery=True))
emit(report/'definition.pbir','item/report/definitionProperties/2.0.0',version='4.0',datasetReference=dict(byPath=dict(path='../'+model.name)))
emit(model/'definition.pbism','item/semanticModel/definitionProperties/1.0.0',version='1.0',settings={})
emit(root/'version.json','versionMetadata',version='2.0.0')
emit(root/'report.json','item/report/definition/report/2.1.0',themeCollection={})
tables=[]
def table(name,data,measures):
    cols=[];types=[]
    for k in data:
        kind='string' if data[k].dtype.kind=='O' else 'double'
        cols.append(dict(name=k,dataType=kind,sourceColumn=k,summarizeBy='none'))
        types.append(k+' = '+('text' if kind=='string' else 'number'))
    m='#table(type table ['+', '.join(types)+'], {'+', '.join('{'+', '.join(json.dumps(x,allow_nan=False) for x in row)+'}' for row in data.values.tolist())+'})'
    tables.append(dict(name=name,columns=cols,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=m))],measures=[dict(name=k,expression=v,formatString=f) for k,(v,f) in measures.items()]))
x=pd.read_csv('reports/experience.csv')
x['Arm']=x.arm.map({'control':'Control','augmented':'Tutor','vanilla':'Base'})
x['Lesson']='S'+x.lesson.astype(str)
x['PracticeSum']=x.observed*x.practice
x['ExamSum']=x.observed*x.exam
x.loc[x.arm=='control',['prompts','reached','continued']]=0
x['AIEligible']=x.observed.where(x.arm!='control',0)
x['AIMatched']=x.reached
x['AIPrompts']=x.prompts
x['AITurns']=x.continued
x['Sessions']=x.observed
pct='0.0%'
table('Lessons',x['Arm Lesson Sessions PracticeSum ExamSum AIEligible AIMatched AIPrompts AITurns'.split()],{
'Practice score':('DIVIDE(SUM(Lessons[PracticeSum]),SUM(Lessons[Sessions]))',pct),
'Exam score':('DIVIDE(SUM(Lessons[ExamSum]),SUM(Lessons[Sessions]))',pct),
'Prompt coverage':('DIVIDE(SUM(Lessons[AIMatched]),SUM(Lessons[AIEligible]))',pct),
'Follow-up share':('DIVIDE(SUM(Lessons[AITurns]),SUM(Lessons[AIMatched]))',pct),
'Prompts per session':('DIVIDE(SUM(Lessons[AIPrompts]),SUM(Lessons[AIEligible]))','0.00'),
'Scored sessions':('SUM(Lessons[Sessions])','#,0')})
z=pd.read_csv('reports/effects.csv')[['outcome','contrast','points','low','high','holm']]
z.columns=['Endpoint','Comparison','Estimate','Lower','Upper','Holm']
table('Effects',z,{k:('IF(COUNTROWS(Effects)=1, MAX(Effects['+v+']))','0.0000' if v=='Holm' else '0.00') for k,v in [('Points','Estimate'),('Low 95','Lower'),('High 95','Upper'),('Adjusted p','Holm')]})
ready=pd.read_csv('reports/readiness.csv')
ready['Threshold']=ready.cutoff.map(lambda x:f'{x:.0%}')
ready['Arm']=ready.arm.map({'augmented':'Tutor','vanilla':'Base','control':'Control'})
ready=ready.rename(columns={'flagged_ready':'Flags','missed':'Misses','scored':'Scored'})
table('Readiness',ready[['Arm','Threshold','Flags','Misses','Scored']],{
'Flagged sessions':('IF(HASONEVALUE(Readiness[Threshold]),SUM(Readiness[Flags]))','#,0'),
'Below half':('IF(HASONEVALUE(Readiness[Threshold]),SUM(Readiness[Misses]))','#,0'),
'Share of flags':('DIVIDE([Below half],[Flagged sessions])',pct),
'Share of sessions':('DIVIDE([Below half],SUM(Readiness[Scored]))',pct)})
write(model/'model.bim',dict(compatibilityLevel=1600,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',tables=tables)))
pages=[]
def uid(s):return hashlib.sha256(s.encode()).hexdigest()[:20]
def page(title):
    name=uid(title);pages.append(name)
    emit(root/'pages'/name/'page.json','item/report/definition/page/2.0.0',name=name,displayName=title,displayOption='FitToPage',height=720,width=1280)
def lit(x):return dict(expr=dict(Literal=dict(Value=x)))
def visual(title,typ,t,roles,x,y,w,h):
    name=uid(title)
    states={}
    for role,fields in roles.items():
        projs=[]
        for f in fields:
            kind='Column' if f in ['Endpoint','Comparison','Lesson','Arm','Threshold'] else 'Measure'
            projs.append(dict(field={kind:dict(Expression=dict(SourceRef=dict(Entity=t)),Property=f)},queryRef=t+'.'+f))
        states[role]=dict(projections=projs)
    obj=dict(visualType=typ,query=dict(queryState=states),visualContainerObjects=dict(title=[dict(properties=dict(show=lit('true'),text=lit("'"+title+"'"),fontSize=lit('15D')))]))
    emit(root/'pages'/pages[-1]/'visuals'/name/'visual.json','item/report/definition/visualContainer/2.1.0',name=name,position=dict(x=x,y=y,width=w,height=h,z=y+x,tabOrder=y+x),visual=obj)
page('01   Assignment effects')
visual('Adjusted differences in score points  |  95% intervals are individual','clusteredBarChart','Effects',dict(Category=['Comparison'],Series=['Endpoint'],Y=['Points']),25,15,925,355)
visual('Outcome','slicer','Effects',dict(Values=['Endpoint']),970,15,285,355)
visual('Classroom-clustered estimates  |  Holm correction across six tests','tableEx','Effects',dict(Values=['Endpoint','Comparison','Points','Low 95','High 95','Adjusted p']),25,390,1230,310)
page('02   Lesson experience')
visual('Assigned arm','slicer','Lessons',dict(Values=['Arm']),20,15,225,310)
for x,m,title in [(265,'Exam score','Independent exam  |  raw means'),(775,'Prompts per session','Student prompts  |  AI arms')]:
    visual(title,'lineChart','Lessons',dict(Category=['Lesson'],Series=['Arm'],Y=[m]),x,15,485,310)
visual('Observed sessions  |  Follow-up share uses matched sessions only','tableEx','Lessons',dict(Values=['Arm','Lesson','Scored sessions','Practice score','Exam score','Prompt coverage','Follow-up share','Prompts per session']),20,340,1240,365)
page('03   Progression risk')
visual('Below 50% on the exam among sessions flagged ready  |  illustrative cutoffs','clusteredColumnChart','Readiness',dict(Category=['Threshold'],Series=['Arm'],Y=['Share of flags']),25,20,935,350)
visual('Practice cutoff','slicer','Readiness',dict(Values=['Threshold']),980,20,270,350)
visual('Two denominators  |  flagged sessions and all scored sessions','tableEx','Readiness',dict(Values=['Threshold','Arm','Flagged sessions','Below half','Share of flags','Share of sessions']),25,390,1220,315)
emit(root/'pages/pages.json','pagesMetadata',pageOrder=pages,activePageName=pages[0])
