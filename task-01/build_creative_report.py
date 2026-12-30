"""Create the optional visual portfolio report (requires reportlab).

Run build_visuals.py first. The original task submission is never modified.
"""
import csv, json, xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from statistics import mean
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

ROOT=Path(__file__).resolve().parent
VIS=ROOT/'visuals'
W,H=1440,1010
P=VIS/'creative_portfolio_report.pdf'
c=canvas.Canvas(str(P),pagesize=(W,H))
c.setTitle('Workora Task 1 | Creative Portfolio Report')
c.setAuthor('Meroe Asgharbeigi')
ink='#193743'; muted='#607782'; teal='#127d72'; orange='#ca7858'; base='#eff4f4'; white='#ffffff'; navy='#123c48'

def rect(x,y,w,h,fill,rx=0):
    c.setFillColor(HexColor(fill)); c.roundRect(x,H-y-h,w,h,rx,fill=1,stroke=0) if rx else c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def txt(x,y,t,size=20,color=ink,bold=False,anchor='start'):
    c.setFillColor(HexColor(color));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    {'start':c.drawString,'middle':c.drawCentredString,'end':c.drawRightString}[anchor](x,H-y,str(t).replace('→','to').replace('–','-'))
def wrap(x,y,t,width,size=20,color=ink,bold=False,leading=None):
    leading=leading or size*1.35; font='Helvetica-Bold' if bold else 'Helvetica';line=''
    for word in t.split():
        candidate=(line+' '+word).strip()
        if c.stringWidth(candidate,font,size)>width and line:txt(x,y,line,size,color,bold);y+=leading;line=word
        else:line=candidate
    if line:txt(x,y,line,size,color,bold);y+=leading
    return y
def header(title,subtitle,page):
    rect(0,0,W,H,base);rect(0,0,W,145,navy)
    txt(55,43,'WORKORA / CREATIVE PORTFOLIO REPORT',15,'#99d6cb',True)
    txt(55,91,title,37,white,True);txt(55,123,subtitle,19,'#d3e6e5')
    txt(55,981,'Meroe Asgharbeigi | Workora Task 1 | Fictional practice data',15,muted)
    txt(W-55,981,f'{page} / 3',15,muted,False,'end')

# Page 1: render the exact data-driven overview as vector primitives.
root=ET.parse(VIS/'portfolio_overview.svg').getroot()
for el in root:
    a=el.attrib; kind=el.tag.split('}')[-1]
    if kind=='rect':rect(float(a['x']),float(a['y']),float(a['width']),float(a['height']),a['fill'],float(a.get('rx',0)))
    elif kind=='text':txt(float(a['x']),float(a['y']),el.text,float(a['font-size']),a['fill'],int(a['font-weight'])>=600,a.get('text-anchor','start'))
txt(W-55,982,'1 / 3',15,muted,False,'end');c.showPage()

# Page 2: quality impact and evidence-based decision making.
impact=json.loads((VIS/'impact.json').read_text(encoding='utf-8'))
header('From inconsistent records to usable analytics','Matched-cohort comparison | the same retained records, before and after cleaning',2)
rect(55,175,820,510,white,15);txt(80,216,'Numeric validity, completeness and mean shifts',27,ink,True)
txt(80,250,'Blank counts may increase when invalid values cannot be recovered.',19,muted)
cols=[80,368,483,603,725,850]
headers=['Metric','Outside raw','Outside clean','Blank raw','Blank clean','Mean raw → clean']
# The mean comparison is a separate line to keep peer columns readable.
for x,h in zip(cols[:5],headers[:5]):txt(x,292,h,16,muted,True,'start' if x==80 else 'end')
for i,r in enumerate(impact):
    y=342+i*49
    if i%2==0:rect(75,y-29,775,42,'#edf5f3',6)
    txt(80,y,r['field']+(' (diabetes)' if r['field']=='HbA1c' else ''),19,ink,True)
    for x,k,color in [(368,'raw_outside',orange),(483,'clean_outside',teal),(603,'raw_blank',muted),(725,'clean_blank',ink)]:txt(x,y,r[k],20,color,k=='clean_outside','end')
txt(80,663,'Range violations count field events, not distinct patients.',17,muted)
rect(895,175,490,510,white,15);txt(920,216,'Mean changes',27,ink,True);txt(920,250,'Raw numeric → cleaned numeric',19,muted)
for i,r in enumerate(impact):
    y=309+i*55;txt(920,y,r['field'],18,ink);txt(1360,y,f'{r["raw_mean"]:.2f}  →  {r["clean_mean"]:.2f}',21,teal,True,'end')
wrap(920,652,'Raw means can mix inconsistent units; HbA1c is diabetes-only.',425,16,muted)
rect(55,710,1330,225,navy,15);txt(80,755,'Three decisions that preserve trust',28,white,True)
for i,(title,body) in enumerate([
    ('Correct only what is known','10 heights imported in metres were converted to centimetres. The age and stay duration were derived from dates.'),
    ('Do not invent a dose','15 originally missing dose values remain blank; another four retained records failed dose rules. No clinical values were guessed.'),
    ('Keep expected missingness','HbA1c is not expected outside the diabetes subset. In the clean diabetes group, 17 of 203 stays still have no recorded HbA1c.')]):
    x=80+i*442;txt(x,807,title,20,'#9fe0d3',True);wrap(x,843,body,395,19,'#e1efed')
c.showPage()

# Page 3: cohort-level exploratory analysis, with denominators and caveats.
with (ROOT/'data/patients_clean.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
header('Explore hospital activity and readmissions','Observed patterns | 1,200 cleaned stays from three hospital sites',3)
rect(55,175,690,430,white,15);txt(80,219,'Monthly admissions',27,ink,True);txt(80,251,'Jan 2025 - Jun 2026 | counts by admission month',19,muted)
months=[f'{2025+i//12}-{i%12+1:02}' for i in range(18)];freq=Counter(r['AdmissionDate'][:7] for r in rows);mx=max(freq.values())
for i,m in enumerate(months):
    x=86+i*35;h=230*freq[m]/mx;rect(x,512-h,25,h,'#76aeb9',3);txt(x+12.5,502-h,freq[m],12,ink,True,'middle');txt(x+12.5,537,m[5:],12,muted,False,'middle')
txt(86,574,'2025',17,muted,True);txt(505,574,'2026',17,muted,True)
rect(765,175,620,430,white,15);txt(790,219,'Readmission by hospital',27,ink,True);txt(790,251,'Known outcomes only | Yes / (Yes + No)',19,muted)
sites=Counter(r['HospitalSite'] for r in rows)
for i,(site,n) in enumerate(sites.most_common()):
    group=[r for r in rows if r['HospitalSite']==site];known=[r for r in group if r['Readmitted30Days'] in ('Yes','No')];yes=sum(r['Readmitted30Days']=='Yes' for r in known);rate=100*yes/len(known)
    y=300+i*89;txt(790,y,site,20,ink,True);txt(1360,y,f'{rate:.1f}% ({yes}/{len(known)})',21,teal,True,'end');rect(790,y+15,570,21,'#e7efee',6);rect(790,y+15,570*rate/100,21,teal,6)
txt(790,580,'Two records overall have unknown readmission status.',16,muted)
rect(55,630,1330,305,white,15);txt(80,675,'Site comparison: descriptive metrics',27,ink,True)
for x,label in [(80,'Hospital'),(490,'Stays'),(770,'Average stay'),(1050,'Improved'),(1360,'Known readmission rate')]:txt(x,718,label,18,muted,True,'start' if x==80 else 'end')
for i,(site,n) in enumerate(sites.most_common()):
    group=[r for r in rows if r['HospitalSite']==site];known=[r for r in group if r['Readmitted30Days'] in ('Yes','No')];yes=sum(r['Readmitted30Days']=='Yes' for r in known);imp=sum(r['TreatmentOutcome']=='Improved' for r in group);los=mean(int(r['LengthOfStayDays']) for r in group);y=767+i*46
    if i%2==0:rect(75,y-28,1290,40,'#edf5f3',5)
    txt(80,y,site,21,ink,True);txt(490,y,n,21,ink,False,'end');txt(770,y,f'{los:.2f} days',21,ink,False,'end');txt(1050,y,f'{imp}/{n} ({100*imp/n:.1f}%)',21,ink,False,'end');txt(1360,y,f'{yes}/{len(known)} ({100*yes/len(known):.1f}%)',21,teal,True,'end')
wrap(80,916,'Interpretation: these are unadjusted descriptive differences. They do not measure clinical effectiveness, quality of care, or causal relationships.',1250,18,muted)
c.showPage();c.save();print(P)
