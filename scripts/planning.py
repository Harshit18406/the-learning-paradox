from math import ceil
from scipy.stats import norm
import pandas as pd
import xlsxwriter as xl
w=xl.Workbook('excel/pilot_planner.xlsx')
def style(bg,fg='#15344A',**kw):
    return w.add_format(dict(bg_color=bg,font_color=fg,font_name='Calibri',valign='vcenter',**kw))
title=style('#133449','white',bold=True,font_size=16)
bar=style('#006D69','white',bold=True)
note=style('#F1F5F7',text_wrap=True)
def fmt(code='0.00',edit=False):
    return style('#E6F1FE' if edit else '#E5F5F1','#13599C' if edit else '#03645C',bold=True,num_format=code)
def sheet(name,heading):
    s=w.add_worksheet(name)
    s.hide_gridlines(2);s.set_landscape();s.fit_to_pages(1,1);s.freeze_panes(4,1)
    s.set_column('A:A',32);s.set_column('B:D',17);s.set_column('E:E',52)
    s.set_default_row(30);s.merge_range('A1:E1',heading,title);s.set_row(0,40)
    s.merge_range('A2:E2','Blue cells are editable assumptions. Green cells contain formulas. All financial inputs are hypothetical USD amounts.',note)
    return s
s=sheet('Cost','01    /    What would guided tutoring need to be worth?')
s.write_row('A4',['Per scenario','Low cost','Central','High cost','Interpretation'],bar)
o=pd.read_csv('reports/outcomes.csv').set_index('arm')
rate=o.loc['augmented','prompts']/o.loc['augmented','observed']
for row,(label,desc) in enumerate([
 ('Student sessions','Planned pilot volume, independent of the power sheet.'),
 ('Prompts per session','Observed Tutor prompts divided by scored Tutor sessions.'),
 ('USD per prompt','Illustrative blended marginal rate. No vendor bill is available.'),
 ('Fixed implementation USD','Training, review and integration assumption.'),
 ('Variable cost USD','Volume × observed intensity × assumed rate.'),
 ('Pilot budget USD','Fixed plus variable cost. No revenue assumed.'),
 ('Break-even USD per session','Minimum value required per planned session versus no AI.')],5):
    s.write('A'+str(row),label,note);s.write('E'+str(row),desc,note)
for c,k,f in zip('BCD',[.001,.005,.02],[500,2000,5000]):
    v=10000*rate*k
    for row,x in [(5,10000),(7,k),(8,f)]:s.write(c+str(row),x,fmt('0.000' if row==7 else '#,##0',True))
    for row,formula,val in [(6,'=20141/985',rate),(9,f'={c}5*{c}6*{c}7',v),(10,f'={c}8+{c}9',v+f),(11,f'={c}10/{c}5',(v+f)/10000)]:
        s.write_formula(c+str(row),formula,fmt('#,##0.000'),val)
s.data_validation('B5:D5',{'validate':'integer','criteria':'>','value':0})
s.merge_range('A13:E13','Scenario costs cannot establish profitability. No student benefit is monetised. Recalculate intensity if the source changes.',note)
s=sheet('Power','02    /    Plan a two-arm classroom trial')
s.write_row('A4',['Parameter','Value','','',''],bar);s.merge_range('C4:E4','One delayed test per student • equal allocation',bar)
rows=[('Two-sided alpha',.05,'Per primary comparison.'),('Power',.8,'Probability of detecting the target under assumptions.'),
('Score SD in points',25,'Planning assumption for an assessment scored from 0 to 100.'),
('Target difference in points',4,'Minimum effect of interest. Agree with teachers before launch.'),
('Students per class',20,'Equal-sized classrooms assumed.'),('Within-class correlation',.05,'Validate with pilot estimates.'),('Missing student outcomes',.1,'Student loss only. No classroom attrition assumed.'),
('Independent n per arm',None,'Normal approximation for two independent means.'),('Design effect',None,'Inflation from correlated students in one classroom.'),
('Classes per arm',None,'Conservative inflation before rounding up.'),('Total students recruited',None,'Two arms. Validate with cluster simulation before recruitment.')]
for i,(label,x,info) in enumerate(rows,5):
    s.write('A'+str(i),label,note);s.merge_range(f'C{i}:E{i}',info,note)
    if x is not None:
        pct=i in [5,6,10,11]
        s.write('B'+str(i),x,fmt('0%' if pct else '0.00',True))
        s.data_validation('B'+str(i),dict(validate='integer' if i==9 else 'decimal',criteria='between',minimum=.00001 if i<10 else 0,maximum=.99999 if pct else 1000))
n=ceil(2*((norm.ppf(.975)+norm.ppf(.8))*25/4)**2)
cl=ceil(n*1.95/18)
for i,(formula,x) in enumerate([('=ROUNDUP(2*((NORMSINV(1-B5/2)+NORMSINV(B6))*B7/B8)^2,0)',n),('=1+(B9-1)*B10',1.95),('=ROUNDUP(B12*B13/(B9*(1-B11)),0)',cl),('=2*B14*B9',40*cl)],12):
    s.write_formula(f'B{i}',formula,fmt('0.00' if i==13 else '#,##0'),x)
w.close()
print(n,cl,40*cl)
