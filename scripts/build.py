"""Run at repository root with the upstream ZIP as the only argument."""
import sys,subprocess,os
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
assert Path('sql/01_schema.sql').exists(), 'Run from project root'
def run(*args):
    subprocess.run(args,check=True)
run(sys.executable,'scripts/prepare.py',sys.argv[1])
run('node','scripts/run.mjs')
for step in ['notebook','preview','planning','powerbi','verify']:
    run(sys.executable,'scripts/'+step+'.py')
