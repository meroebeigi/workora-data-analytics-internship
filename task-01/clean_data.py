"""Reproducible Workora Task 1 cleaning; Python 3.10+, standard library only."""
import csv
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path
from statistics import mean, median, stdev

ROOT = Path(__file__).resolve().parent
DATA, REPORTS = ROOT / 'data', ROOT / 'reports'
RAW, CLEAN = DATA / 'patients_admissions_raw.csv', DATA / 'patients_clean.csv'
CODES = dict(zip(['E11','I10','I50','J44','J45','J18','N18','I63'], ['Type 2 Diabetes','Hypertension','Heart Failure','COPD','Asthma','Pneumonia','Chronic Kidney Disease','Stroke']))
DOSES = {'Metformin':(500,1000,'mg'),'Glimepiride':(1,8,'mg'),'Insulin glargine':(2,80,'units'),'Amlodipine':(2.5,10,'mg'),'Telmisartan':(20,80,'mg'),'Furosemide':(20,80,'mg'),'Bisoprolol':(1.25,10,'mg'),'Tiotropium':(2.5,18,'mcg'),'Budesonide':(100,800,'mcg'),'Salbutamol':(100,200,'mcg'),'Amoxicillin-clavulanate':(375,1000,'mg'),'Ceftriaxone':(1000,2000,'mg'),'Sevelamer':(800,1600,'mg'),'Aspirin':(75,325,'mg'),'Atorvastatin':(10,80,'mg'),'Clopidogrel':(75,600,'mg')}
RANGES = {'Age':(18,100),'HeartRate':(35,180),'WeightKg':(30,200),'HeightCm':(130,210),'HbA1c':(4,18),'ComorbidityCount':(0,10),'PriorAdmissions12M':(0,12),'LengthOfStayDays':(0,60)}
WHOLE = {'Age','HeartRate','HeightCm','ComorbidityCount','PriorAdmissions12M','LengthOfStayDays'}
CATEGORIES = ['Sex','HospitalSite','Diagnosis','ICD10','PrimaryMedication','DoseUnit','TreatmentOutcome','DischargeDisposition','FollowUpBooked','Readmitted30Days']
ORDER = ['PatientID','DateOfBirth','Age','Sex','HospitalSite','AdmissionDate','DischargeDate','Diagnosis','ICD10','PrimaryMedication','DoseValue','DoseUnit','Systolic','Diastolic','HeartRate','WeightKg','HeightCm','HbA1c','ComorbidityCount','PriorAdmissions12M','LengthOfStayDays','TreatmentOutcome','DischargeDisposition','FollowUpBooked','Readmitted30Days','CleaningNote']

def parse_date(s):
    for fmt in ('%Y-%m-%d','%d/%m/%Y','%d %b %Y'):
        try: return datetime.strptime(s.strip(),fmt).date()
        except ValueError: pass
    return None

def number(s):
    try: return float(s)
    except (ValueError,TypeError): return None

def clean_row(src):
    r = {k:v.strip() for k,v in src.items()}; notes = []
    def note(s): notes.append(s)
    for k in src:
        if src[k] != r[k]: note(k+' whitespace trimmed')
        if not r[k] and not (k=='HbA1c' and r['ICD10']!='E11'): note(k+' missing, left blank unless derivable')
    sex = {'m':'Male','male':'Male','f':'Female','female':'Female'}.get(r['Sex'].lower(),'')
    if sex != r['Sex']: note('Sex unknown, blanked' if not sex else 'Sex label standardized')
    r['Sex']=sex
    diagnosis=CODES.get(r['ICD10'],'')
    if diagnosis!=r['Diagnosis']: note('Diagnosis standardized from ICD10')
    r['Diagnosis']=diagnosis
    for k in ('FollowUpBooked','Readmitted30Days'):
        value={'y':'Yes','yes':'Yes','n':'No','no':'No'}.get(r[k].lower(),'')
        if value!=r[k]: note(k+' label standardized or unknown blanked')
        r[k]=value
    a,d,b=map(parse_date,[r['AdmissionDate'],r['DischargeDate'],r['DateOfBirth']])
    if a and d and d<a: a,d=d,a; note('Admission and discharge dates swapped back')
    if b and a and b>a: b=None; note('DateOfBirth after admission, blanked')
    elif not b and r['DateOfBirth']: note('Invalid DateOfBirth, blanked')
    elif b and b.isoformat()!=r['DateOfBirth']: note('DateOfBirth converted to ISO')
    for k,v in [('AdmissionDate',a),('DischargeDate',d),('DateOfBirth',b)]: r[k]=v.isoformat() if v else ''
    for k,(lo,hi) in RANGES.items():
        old=r[k]; n=number(old)
        if k=='Age' and a and b:
            n=a.year-b.year-((a.month,a.day)<(b.month,b.day))
            if n!=number(old): note('Age recalculated from dates')
        if k=='LengthOfStayDays' and a and d:
            n=(d-a).days
            if n!=number(old): note('LengthOfStayDays recalculated from dates')
        if k=='HeightCm' and n is not None and 1.3<=n<=2.1: n=round(n*100); note('Height metres converted to cm')
        if k=='HbA1c' and n is not None and 20<n<=130: n=round(n/10.929+2.15,1); note('HbA1c mmol/mol converted to percent')
        if k=='HbA1c' and r['ICD10']!='E11' and n is not None: n=None; note('HbA1c outside diabetes, blanked')
        if n is not None and (not lo<=n<=hi or (k in WHOLE and n!=int(n))): n=None; note(k+' outside exercise range, blanked')
        elif n is None and old and k!='HbA1c': note(k+' invalid numeric value, blanked')
        r[k]=int(n) if n is not None and k in WHOLE else n
    bp=re.fullmatch(r'(\d+)\s*/\s*(\d+)\s*(?:mmhg)?',r['BloodPressure'],re.I)
    s,t=map(int,bp.groups()) if bp else (None,None)
    if bp:
        note('BloodPressure split into numeric columns')
        if s<t and 70<=t<=250 and 40<=s<=150: s,t=t,s; note('Blood pressure numbers swapped back')
        if not 70<=s<=250: s=None; note('Systolic outside exercise range, blanked')
        if not 40<=t<=150: t=None; note('Diastolic outside exercise range, blanked')
        if s is not None and t is not None and s<=t: s=t=None; note('BloodPressure order invalid, blanked')
    elif r['BloodPressure']: note('BloodPressure unparseable, blanked')
    r['Systolic'],r['Diastolic']=s,t
    dose=re.fullmatch(r'(\d+(?:\.\d+)?)\s*(mg|g|mcg|units?)',r['Dosage'],re.I)
    val,unit=None,''
    if dose:
        val,unit=float(dose[1]),dose[2].lower(); unit='units' if unit=='unit' else unit
        note('Dosage split into value and unit')
        if unit=='g': val*=1000;unit='mg';note('Dose grams converted to mg')
        if r['PrimaryMedication'] in DOSES:
            low,high,expected=DOSES[r['PrimaryMedication']]
            if unit=='mg' and expected=='mcg': val*=1000;unit='mcg';note('Dose mg converted to mcg')
            elif unit=='mcg' and expected=='mg': val/=1000;unit='mg';note('Dose mcg converted to mg')
            if unit!=expected or not low<=val<=high: val,unit=None,'';note('Dose outside exercise range or unit mismatch, blanked')
    elif r['Dosage']: note('Dosage unparseable, blanked')
    r['DoseValue'],r['DoseUnit']=val,unit
    if r['DischargeDisposition']=='Died' and r['Readmitted30Days']=='Yes': r['Readmitted30Days']='';note('Died with readmission Yes, blanked')
    r['CleaningNote']='; '.join(dict.fromkeys(notes))
    return {k:r[k] for k in ORDER}

def write_csv(path, rows, fields):
    with path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)

def main():
    REPORTS.mkdir(exist_ok=True)
    with RAW.open(encoding='utf-8-sig',newline='') as f: raw=list(csv.DictReader(f))
    assert len(raw)==1220 and len(raw[0])==23
    missing={k:sum(not r[k].strip() for r in raw) for k in raw[0]}
    raw_ranges={k:sum(number(r[k]) is not None and not lo<=number(r[k])<=hi for r in raw) for k,(lo,hi) in RANGES.items()}
    expected=sum(r['ICD10']!='E11' and not r['HbA1c'].strip() for r in raw)
    raw_flags=Counter(n for r in raw for n in clean_row(r)['CleaningNote'].split('; ') if n)
    counts=Counter(r['PatientID'] for r in raw); seen_rows=set();seen_ids={};removed=[];clean=[]
    # Exact duplicates first, irrespective of interleaving with conflicting IDs.
    unique=[]
    for i,r in enumerate(raw,2):
        key=tuple(r.values())
        if key in seen_rows: removed.append({'source_csv_line':i,'PatientID':r['PatientID'],'reason':'Exact copy','differences':''})
        else: seen_rows.add(key);unique.append((i,r))
    for i,r in unique:
        pid=r['PatientID']
        if pid in seen_ids:
            prior_i,prior=seen_ids[pid]; diff={k:{'kept':prior[k],'discarded':r[k]} for k in r if r[k]!=prior[k]}
            removed.append({'source_csv_line':i,'PatientID':pid,'reason':'Conflicting ID, first kept','differences':json.dumps(diff,ensure_ascii=False)})
        else: seen_ids[pid]=(i,r)
    conflicts={r['PatientID'] for r in removed if r['reason'].startswith('Conflicting')}
    for pid,(i,r) in seen_ids.items():
        c=clean_row(r)
        if pid in conflicts: c['CleaningNote']='; '.join(filter(None,[c['CleaningNote'],'Conflicting PatientID, first record kept']))
        clean.append(c)
    assert len(clean)==1200 and len({r['PatientID'] for r in clean})==1200
    for r in clean:
        for k,(lo,hi) in RANGES.items(): assert r[k] is None or lo<=r[k]<=hi,(k,r)
        if r['Systolic'] is not None and r['Diastolic'] is not None: assert r['Systolic']>r['Diastolic']
        if r['ICD10']!='E11': assert r['HbA1c'] is None
        assert not(r['DischargeDisposition']=='Died' and r['Readmitted30Days']=='Yes')
        if r['AdmissionDate'] and r['DischargeDate']: assert r['LengthOfStayDays']==(parse_date(r['DischargeDate'])-parse_date(r['AdmissionDate'])).days
    write_csv(CLEAN,clean,ORDER)
    write_csv(REPORTS/'removed_rows.csv',removed,['source_csv_line','PatientID','reason','differences'])
    flags=Counter(n for r in clean for n in r['CleaningNote'].split('; ') if n)
    log=[{'problem_or_action':k,'raw_rows_affected':raw_flags[k],'retained_rows_affected':flags[k]} for k in sorted(raw_flags|flags)]
    write_csv(REPORTS/'cleaning_actions.csv',log,list(log[0]))
    numeric=[];categories=[]
    for k in [*RANGES,'Systolic','Diastolic']:
        subset=[r for r in clean if k!='HbA1c' or r['ICD10']=='E11']; vals=[r[k] for r in subset if r[k] is not None]
        numeric.append(dict(metric=k,scope='Diabetes only' if k=='HbA1c' else 'All stays',n=len(vals),missing=len(subset)-len(vals),mean=round(mean(vals),2),median=median(vals),sd=round(stdev(vals),2),min=min(vals),max=max(vals)))
    for med in sorted(DOSES):
        subset=[r for r in clean if r['PrimaryMedication']==med];vals=[r['DoseValue'] for r in subset if r['DoseValue'] is not None]
        if vals:numeric.append(dict(metric='DoseValue',scope=med+' ('+DOSES[med][2]+')',n=len(vals),missing=len(subset)-len(vals),mean=round(mean(vals),2),median=median(vals),sd=round(stdev(vals),2) if len(vals)>1 else '',min=min(vals),max=max(vals)))
    for k in CATEGORIES:
        for val,n in Counter(r[k] or '(Missing)' for r in clean).most_common(): categories.append(dict(metric=k,value=val,n=n,percentage=round(n/len(clean)*100,2)))
    write_csv(REPORTS/'numerical_summary.csv',numeric,list(numeric[0]));write_csv(REPORTS/'categorical_summary.csv',categories,list(categories[0]))
    audit={'raw_rows':len(raw),'raw_columns':len(raw[0]),'unique_ids':len(counts),'repeated_ids':sum(n>1 for n in counts.values()),'rows_with_repeated_id':sum(n for n in counts.values() if n>1),'exact_copies_removed':sum(r['reason']=='Exact copy' for r in removed),'conflicts_removed':len(conflicts),'clean_rows':len(clean),'blank_counts_raw':missing,'raw_numeric_range_violations_including_convertible_units':raw_ranges,'expected_HbA1c_blanks_raw':expected,'missing_HbA1c_diabetes_raw':sum(r['ICD10']=='E11' and not r['HbA1c'].strip() for r in raw),'non_diabetes_HbA1c_filled_raw':sum(r['ICD10']!='E11' and bool(r['HbA1c'].strip()) for r in raw),'unknown_sex_raw':sum(r['Sex'].strip().lower()=='unknown' for r in raw),'clean_blank_counts':{k:sum(r[k] is None or r[k]=='' for r in clean) for k in ORDER if k!='CleaningNote'}}
    (REPORTS/'audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit,indent=2));print('Validation passed.')

if __name__=='__main__': main()
