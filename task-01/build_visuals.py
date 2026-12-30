"""Build the standalone visual portfolio from the already-cleaned Workora data.

Run after clean_data.py. Uses only Python's standard library.
No patient identifiers or dates of birth are embedded in the dashboard.
"""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median
from html import escape

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / 'reports'
VIS = ROOT / 'visuals'
DOCS = ROOT.parent / 'docs'

def load(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def num(value):
    try: return float(value)
    except (TypeError, ValueError): return None

def avg(values):
    values = [v for v in values if v is not None]
    return round(mean(values), 2) if values else None

def main():
    VIS.mkdir(exist_ok=True); DOCS.mkdir(exist_ok=True)
    raw = load(ROOT / 'data/patients_admissions_raw.csv')
    clean = load(ROOT / 'data/patients_clean.csv')
    audit = json.loads((REPORTS/'audit.json').read_text(encoding='utf-8'))
    first = {}
    for r in raw: first.setdefault(r['PatientID'], r)
    assert len(raw) == 1220 and len(clean) == len(first) == 1200
    assert set(first) == {r['PatientID'] for r in clean}
    ranges = {'Age':(18,100), 'HeartRate':(35,180), 'WeightKg':(30,200), 'HeightCm':(130,210), 'HbA1c':(4,18), 'LengthOfStayDays':(0,60)}
    impact = []
    for field,(lo,hi) in ranges.items():
        matched = [r for r in clean if field!='HbA1c' or r['ICD10']=='E11']
        a = [num(first[r['PatientID']][field]) for r in matched]
        b = [num(r[field]) for r in matched]
        impact.append({'field':field,'cohort':'Diabetes only' if field=='HbA1c' else 'All retained stays','n':len(matched),'raw_mean':avg(a),'clean_mean':avg(b),'raw_outside':sum(v is not None and not lo<=v<=hi for v in a),'clean_outside':sum(v is not None and not lo<=v<=hi for v in b),'raw_blank':sum(v is None for v in a),'clean_blank':sum(v is None for v in b)})
    data = []
    for r in clean:
        data.append([r['HospitalSite'],r['Diagnosis'],r['Sex'] or 'Unknown',int(r['Age']) if r['Age'] else None,int(r['LengthOfStayDays']) if r['LengthOfStayDays'] else None,r['TreatmentOutcome'],r['Readmitted30Days'],r['AdmissionDate'][:7],r['FollowUpBooked']])
    assert len(data)==1200 and all(len(r)==9 for r in data)
    diagnoses=Counter(r['Diagnosis'] for r in clean)
    sites=Counter(r['HospitalSite'] for r in clean)
    outcomes=Counter(r['TreatmentOutcome'] for r in clean)
    ages=[int(r['Age']) for r in clean if r['Age']]
    stays=[int(r['LengthOfStayDays']) for r in clean if r['LengthOfStayDays']]
    readmit=Counter(r['Readmitted30Days'] for r in clean)
    payload={'records':data,'quality':{'raw':audit['raw_rows'],'clean':audit['clean_rows'],'exact':audit['exact_copies_removed'],'conflicts':audit['conflicts_removed'],'impact':impact,'expectedHbA1cRaw':audit['expected_HbA1c_blanks_raw'],'expectedHbA1cClean':sum(r['ICD10']!='E11' for r in clean),'missingHbA1cClean':sum(r['ICD10']=='E11' and not r['HbA1c'] for r in clean),'missingDosageClean':sum(not r['DoseValue'] for r in clean)}}
    template = (ROOT/'dashboard_template.html').read_text(encoding='utf-8')
    # The source fields are controlled fictional categories, but escape closing HTML tags defensively.
    html=template.replace('/*__PAYLOAD__*/',json.dumps(payload,separators=(',',':'),ensure_ascii=True).replace('</','<\\/'))
    (DOCS/'index.html').write_text(html,encoding='utf-8')
    (VIS/'impact.json').write_text(json.dumps(impact,indent=2),encoding='utf-8')
    summary={'records':len(clean),'avg_age':avg(ages),'mean_los':avg(stays),'median_los':median(stays),'los_range':[min(stays),max(stays)],'diagnoses':dict(diagnoses.most_common()),'sites':dict(sites.most_common()),'outcomes':dict(outcomes),'readmission_rate_known':round(100*readmit['Yes']/(readmit['Yes']+readmit['No']),2),'unknown_readmission':readmit[''],'raw_range_events':sum(r['raw_outside'] for r in impact),'clean_range_events':sum(r['clean_outside'] for r in impact)}
    (VIS/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    # Create an original vector report from data, readable in GitHub's README and offline.
    S=[]
    def rect(x,y,w,h,fill,rx=0): S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
    def text(x,y,t,size=20,color='#182d3c',weight=400,anchor='start'):
        S.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(t))}</text>')
    rect(0,0,1440,1010,'#eef4f3');rect(0,0,1440,155,'#123c48')
    text(55,47,'WORKORA / HEALTHCARE & PHARMACY DATA ANALYTICS',15,'#99d6cb',700)
    text(55,94,'Hospital data quality & patient outcomes',38,'#ffffff',700)
    text(55,128,'Task 1 · Meroe Asgharbeigi · Fictional hospital-stay data',19,'#d3e6e5')
    for i,(label,value,detail) in enumerate([('RAW STAYS','1,220','23 source columns'),('RETAINED STAYS','1,200','100% unique IDs'),('DUPLICATES REMOVED','20','14 exact + 6 conflicting'),('MEAN STAY',f'{summary["mean_los"]:.2f} days','Range 1–28 days')]):
        x=55+i*335;rect(x,181,315,120,'#ffffff',15);text(x+20,211,label,14,'#547079',700);text(x+20,255,value,34,'#0d615c',700);text(x+20,282,detail,15,'#547079')
    rect(55,325,650,320,'#ffffff',15);text(80,361,'Diagnosis distribution',25,'#173b47',700);text(80,386,'Clean stays | top to bottom by frequency',15,'#547079')
    for i,(label,n) in enumerate(diagnoses.most_common()):
        y=411+i*27;text(80,y+16,label,15);rect(300,y,340*n/max(diagnoses.values()),17,'#16877e',5);text(677,y+15,n,15,'#173b47',700,'end')
    rect(725,325,660,320,'#ffffff',15);text(750,361,'Range-rule violations',25,'#173b47',700);text(750,386,'Same 1,200 retained records; HbA1c: diabetes only',15,'#547079')
    for i,r in enumerate(impact):
        y=411+i*34;text(750,y+16,r['field'],16);rect(965,y,270*r['raw_outside']/max(x['raw_outside'] for x in impact),17,'#db8762',5);text(1260,y+15,r['raw_outside'],16,'#a24d2e',700,'end');text(1359,y+15,f'→ {r["clean_outside"]}',17,'#0d615c',700,'end')
    text(750,625,'Before → after; convertible units counted in before values.',14,'#547079')
    rect(55,665,650,285,'#ffffff',15);text(80,702,'Length of hospital stay',25,'#173b47',700);text(80,728,'Distribution | 1,200 stays',15,'#547079')
    bins=[('1–3',1,3),('4–6',4,6),('7–9',7,9),('10–12',10,12),('13–15',13,15),('16+',16,60)]
    freqs=[sum(lo<=v<=hi for v in stays) for _,lo,hi in bins]; mx=max(freqs)
    for i,((label,_,_),freq) in enumerate(zip(bins,freqs)):
        x=100+i*97; h=125*freq/mx;rect(x,895-h,63,h,'#4ba9a1',5);text(x+31,885-h,freq,16,'#173b47',700,'middle');text(x+31,922,label,15,'#547079',400,'middle')
    rect(725,665,660,285,'#ffffff',15);text(750,702,'Treatment outcome mix',25,'#173b47',700);text(750,728,'Descriptive records, not evidence of treatment effect',15,'#547079')
    colors={'Improved':'#16877e','Stable':'#87b6c4','Worsened':'#db8762'};x=750
    for label in ('Improved','Stable','Worsened'):
        w=610*outcomes[label]/len(clean);rect(x,760,w,49,colors[label]);x+=w
    for i,label in enumerate(('Improved','Stable','Worsened')):
        y=842+i*30;rect(750,y-14,15,15,colors[label],3);text(775,y,label,17);text(1359,y,f'{outcomes[label]:,}  /  {100*outcomes[label]/len(clean):.2f}%',17,'#173b47',700,'end')
    text(55,982,'Source: Workora Task 1 supplied data · No clinical decisions should be made from practice data.',15,'#547079')
    (VIS/'portfolio_overview.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1010" viewBox="0 0 1440 1010" role="img" aria-label="Hospital data quality and outcomes overview">'+''.join(S)+'</svg>',encoding='utf-8')
    print(json.dumps(summary,indent=2))

if __name__ == '__main__': main()
