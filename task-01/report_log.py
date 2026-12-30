"""Generate human-readable Markdown and PDF logs from cleaning outputs."""
import csv, json
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

P=Path(__file__).parent/'reports'
audit=json.loads((P/'audit.json').read_text())
def read(name):
    with (P/name).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
actions=read('cleaning_actions.csv'); nums=read('numerical_summary.csv');cats=read('categorical_summary.csv');duplicates=read('removed_rows.csv')
sections=[]
def section(title, text='', headers=None, rows=None): sections.append((title,text,headers,rows))
section('A. Row reconciliation and integrity','Raw source: 1,220 stays and 23 columns. 20 distinct IDs occurred twice (40 rows). Exact copies were removed first. For conflicting IDs the original first record was retained, because no independent evidence identifies the correct value. Both original values are preserved in removed_rows.csv. No row was removed solely for incomplete or unusual clinical values.', ['Stage','Rows'], [['Raw records',1220],['Exact copies removed',14],['Conflicting duplicates removed',6],['Remaining unique IDs',1200]])
section('B. Pre-clean missing-value audit','Counts refer to all original rows, before deduplication. Expected HbA1c blanks outside diabetes: 1,013. Missing HbA1c among diabetes stays: 18. Unknown sex: 6. These are not filled with estimates.', ['Field','Raw blanks'], [[k,v] for k,v in audit['blank_counts_raw'].items() if v])
section('C. Initial numeric screening','Raw numeric values outside the supplied exercise ranges include convertible height and HbA1c units. These are not necessarily errors after conversion.', ['Field','Raw range violations'], [[k,v] for k,v in audit['raw_numeric_range_violations_including_convertible_units'].items()])
def reason(label):
    s=label.lower()
    if 'missing' in s or 'unknown' in s: return 'Do not invent unavailable clinical information.'
    if 'conflicting' in s: return 'No independent evidence; preserve the first record and log differences.'
    if 'outside' in s or 'invalid' in s or 'after admission' in s or 'died' in s: return 'Value fails a supplied range or logic rule; do not guess a correction.'
    if 'swap' in s: return 'Restore the logical order using the exercise rule.'
    if 'recalculated' in s: return 'Derive the value from valid dates rather than trusting inconsistent text.'
    if 'converted' in s: return 'Use consistent dates or units; deterministic conversion.'
    if 'split' in s: return 'Make numeric values and units independently analyzable.'
    return 'Normalize equivalent labels / whitespace; ICD10 provides the canonical diagnosis.'
section('D. Complete action log','Raw counts are a non-mutating rule audit. Retained counts reflect actual cleaned rows. Counts can overlap because one stay may need multiple changes. Duplicate removals are listed in section A; the retained conflict note is counted here.', ['Problem / action','Raw','Retained','Reason'], [[r['problem_or_action'],r['raw_rows_affected'],r['retained_rows_affected'],reason(r['problem_or_action'])] for r in actions])
section('E. Numerical descriptive statistics','SD is sample standard deviation. HbA1c uses only diabetes stays. Medication summaries are separated by medicine and unit; combining doses across medications would be misleading.', ['Metric / scope','n','Missing','Mean','Median','SD','Min','Max'], [[r['metric']+' / '+r['scope'],r['n'],r['missing'],r['mean'],r['median'],r['sd'],r['min'],r['max']] for r in nums])
section('F. Categorical descriptive statistics','Percentages use all 1,200 cleaned stays, including missing categories.', ['Attribute','Category','n','%'], [[r['metric'],r['value'],r['n'],r['percentage']] for r in cats])
section('G. Findings and validation','1. Mean age was 56.35 years (median 58; range 18–94). 2. Type 2 Diabetes was the most frequent diagnosis (203 stays; 16.92%), followed by Hypertension (174; 14.50%) and Stroke (159; 13.25%). 3. Length of stay ranged from 1 to 28 days, with mean 7.85 and median 7 days. All 1,200 IDs are unique. Range, date-derived length of stay, blood pressure ordering and readmission logic assertions passed. The 1,014 HbA1c blanks in the clean data comprise 997 expected non-diabetes blanks and 17 missing diabetes results. This is fictional training data; no clinical decisions should be made from these findings.')
md=['# Workora Healthcare & Pharmacy Data Analytics — Task 1','**Healthcare Data Cleaning & Understanding**','**Meroe Asgharbeigi**']
for title,txt,headers,rows in sections:
    md.extend(['', '## '+title,txt])
    if headers: md.extend(['','| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,row))+' |' for row in rows])
(P/'cleaning_log.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
styles=getSampleStyleSheet();styles.add(ParagraphStyle(name='Cell',fontName='Helvetica',fontSize=8,leading=10));styles.add(ParagraphStyle(name='HeadCell',parent=styles['Cell'],textColor=colors.white,fontName='Helvetica-Bold'))
doc=SimpleDocTemplate(str(P/'cleaning_log.pdf'),pagesize=(210*mm,297*mm),rightMargin=16*mm,leftMargin=16*mm,topMargin=15*mm,bottomMargin=15*mm)
story=[Paragraph('Workora | Task 1',styles['Title']),Paragraph('Healthcare Data Cleaning & Understanding',styles['Heading2']),Paragraph('Meroe Asgharbeigi · Healthcare & Pharmacy Data Analytics',styles['BodyText']),Spacer(1,8)]
from xml.sax.saxutils import escape
for title,txt,headers,rows in sections:
    story.extend([Paragraph(escape(title),styles['Heading2']),Paragraph(escape(txt),styles['BodyText']),Spacer(1,5)])
    if headers:
        width=178*mm;weights={2:[.68,.32],3:[.55,.225,.225],4:[.35,.10,.10,.45] if title.startswith('D.') else [.32,.40,.14,.14],8:[.34,.08,.10,.095,.095,.095,.095,.10]}[len(headers)]
        table=Table([[Paragraph(escape(str(x)),styles['HeadCell']) for x in headers]]+[[Paragraph(escape(str(x)),styles['Cell']) for x in row] for row in rows],colWidths=[width*w/sum(weights) for w in weights],repeatRows=1,hAlign='LEFT')
        table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#17465A')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#EAF3F5')]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]));story.extend([table,Spacer(1,9)])
def footer(canvas,doc):
    canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#47616C'));canvas.drawString(16*mm,8*mm,'Workora Task 1 | Fictional practice data');canvas.drawRightString(194*mm,8*mm,str(doc.page))
doc.build(story,onFirstPage=footer,onLaterPages=footer)
