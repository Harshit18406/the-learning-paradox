"""Project only required fields from the upstream archive, without extracting it."""
from zipfile import ZipFile
import hashlib,sys,json
from pathlib import Path
import pandas as pd

work=Path('work')
work.mkdir(exist_ok=True)
meta={}
def table(path,cols):
    name,=[n for n in z.namelist() if n.endswith('/'+path)]
    meta[path]=hashlib.sha256(z.read(name)).hexdigest()
    with z.open(name) as f:
        return pd.read_csv(f,usecols=cols)[cols]
with ZipFile(sys.argv[1]) as z:
    meta['archive_comment']=z.comment.decode()
    a=table('main_regressions/final_data.csv',['Student ID','Class','Year','Session','Grader','Part2Tot','Part3Tot','Survey Q1','gpa_prev','Treatment arm','teacher','Honors'])
    b=table('text_analysis/data/raw/valid_student_data_w_time_stamp.csv',['Unnamed: 0','username','session_id','role','conversation_id','problem_id','grade','time_stamp','treatment'])
a.columns='student classroom grade lesson grader practice exam perception gpa arm teacher honors'.split()
b.columns='event_id student lesson actor thread problem grade logged arm'.split()
b.arm=b.arm.replace({'aug':'augmented'})
b.logged=pd.to_datetime(b.logged,format='mixed')
for name,t in [('scores',a),('events',b)]:
    t.to_csv(work/(name+'.csv'),index=False)
    meta[name]=len(t)
Path('reports/source.json').write_text(json.dumps(meta,indent=2))
