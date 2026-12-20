from pathlib import Path
import nbformat as nb,contextlib,io,base64
nbk=nb.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
def md(s):
    nbk.cells.append(nb.v4.new_markdown_cell(s))
md("""# The Learning Paradox
Should a school pilot a guided AI tutor? The decision hinges on performance after help is withdrawn. Practice is an immediate product outcome. An independent exam in the same lesson measures short-term transfer. Neither outcome measures long-term learning.

Run the preparation and SQL steps in the README first. This notebook uses private local inputs and prints only aggregates. The experiment and primary specification belong to Bastani et al. (2025). The comparison family, product metrics, sensitivity checks and rollout criteria are case-study choices.""")
notes=[
"""The 356 honors observations stay outside the main comparison following the study specification. Scores are counted once per student and lesson even when a student sends dozens of messages. The join check independently reconstructs that count from the events.""",
"""The four-lesson observation rate uses only students seen at least once. Control students appear in all four lessons less often, a reason to inspect sensitivity to missing outcomes. A high prompt match in a scheduled lesson says little about voluntary adoption. One extra turn may be encouraged by the tutor itself. Only 14 of the 17 control classrooms appear in lesson two. Compare estimates after omitting that lesson in every arm.""",
"""All three practice contrasts pass Holm correction. The Base exam estimate suggests harm, though the adjusted p-value is 0.059. The Tutor interval includes meaningful loss and some benefit. Individual intervals and adjusted tests answer different questions. This is a reanalysis with a chosen six-test family, not a change to the authors’ registered hypothesis.""",
"""The direction of the Base comparison is stable, while magnitude and precision vary. Equal student weighting prevents frequent attendees from dominating. Complete attendance and compliance are post-assignment selections. Use them as diagnostics only.""",
"""Students reporting high learning scored higher within each arm on average. A subjective learning rating does not predict an exact score, so this comparison cannot measure overconfidence. The guided tutor warrants a delayed-test pilot before any rollout. See the decision memo and planning workbook."""]
intro=['Check source totals against SQL','Compare coverage and observed interaction','Estimate effects of assignment','Vary weighting and exclusions','Compare self-reports and exam performance']
intro.append('Stress-test a hypothetical progression rule')
notes.append('At 70% practice, 354 of 542 flagged Tutor sessions scored below 50% unaided. Raising the rule to 80% still leaves 318 of 477. These illustrative thresholds carry no formal pass status. The flagged subsets differ across arms, and exams may be harder than practice. Use an independent checkpoint before allowing a learner to skip material.')
env={}
for i,block in enumerate(Path('scripts/analysis.py').read_text().split('# %% ')[1:]):
    md('## '+str(i+1)+'  /  '+intro[i])
    if i==2:
        md("""For each outcome, test a zero mean score difference against a two-sided alternative. A linear model expresses the result in points. Prior GPA and categorical teacher, grade, grader and lesson terms follow the source analysis. Do not control for prompts, which assignment may change.

Cluster the covariance by classroom to allow dependence among students and repeated lessons within a classroom. Use a finite-sample adjustment and a t reference with 43 degrees of freedom. This relies on independent classrooms and adequate cluster counts. Shared teachers and the small number of classes per arm limit precision. Holm controls family-wise error across the six comparisons.""")
    code=block.split('\n',1)[1].strip()
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code,env)
    nbk.cells.append(nb.v4.new_code_cell(code,execution_count=i+1,outputs=[nb.v4.new_output('stream',name='stdout',text=buf.getvalue())]))
    md(notes[i])
md('## Decision summary\n![Adjusted contrasts](../dashboard/preview.png)')
nb.validate(nbk)
nb.write(nbk,'notebooks/01_experiment.ipynb')
