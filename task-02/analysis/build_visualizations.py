"""Workora Task 2. Run from repository: python task-02/build_visualizations.py."""
from pathlib import Path
import math
import textwrap
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.colors import TwoSlopeNorm
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT.parent / "task-01/data/patients_clean.csv"
REPORTS = ROOT / "reports"
TABLES = ROOT / "data"
df = pd.read_csv(DATA)
assert len(df) == 1200 and df.PatientID.is_unique
assert df.Age.notna().all() and df.Diagnosis.nunique() == 8
df["BMI"] = df.WeightKg / (df.HeightCm / 100) ** 2
fields = ["Age", "Systolic", "Diastolic", "HeartRate", "WeightKg", "BMI",
          "ComorbidityCount", "PriorAdmissions12M", "LengthOfStayDays"]
labels = ["Age", "Systolic BP", "Diastolic BP", "Heart rate", "Weight", "BMI",
          "Comorbidities", "Prior admissions", "Stay (days)"]
corr = df[fields].corr(method="pearson")
counts = df[fields].notna().astype(int).T.dot(df[fields].notna().astype(int))
outcomes = ["Improved", "Stable", "Worsened"]
out = pd.crosstab(df.Sex.fillna("Not recorded"), df.TreatmentOutcome).reindex(
    index=["Female", "Male", "Not recorded"], columns=outcomes, fill_value=0)
shares = out.div(out.sum(axis=1), axis=0)
assert out.to_numpy().sum() == len(df)
diag = df.groupby("Diagnosis").agg(n=("Age","size"), mean_age=("Age","mean"),
        median_stay=("LengthOfStayDays","median"), improved=("TreatmentOutcome",lambda x:(x=="Improved").sum()),
        readmitted=("Readmitted30Days",lambda x:(x=="Yes").sum()),
        known_readmission=("Readmitted30Days",lambda x:x.isin(["Yes","No"]).sum()))
diag["readmission_pct"] = diag.readmitted / diag.known_readmission * 100
diag["improved_pct"] = diag.improved / diag.n * 100
delta = (shares.loc["Male","Improved"]-shares.loc["Female","Improved"])*100
age_gap = diag.mean_age.max()-diag.mean_age.min()
NAVY="#15364b"; TEAL="#117f80"; PALE="#edf6f5"; SLATE="#526575"; GOLD="#dbad59"; RED="#c66366"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,
    "axes.spines.right":False,"axes.edgecolor":"#b9c9ce","axes.labelcolor":SLATE,
    "xtick.color":SLATE,"ytick.color":SLATE,"text.color":NAVY,"pdf.fonttype":42})

def text(f,x,y,s,size=13,color=NAVY,weight="normal",width=None,**kw):
    if width: s="\n".join(textwrap.wrap(s,width))
    return f.text(x,y,s,fontsize=size,color=color,fontweight=weight,va="top",**kw)

def page(title,subtitle,num,portfolio=False):
    f=plt.figure(figsize=(13.2,9.3),facecolor="white" if not portfolio else "#f2f7f6")
    f.add_artist(plt.Rectangle((0,.963),1,.037,transform=f.transFigure,color=TEAL if not portfolio else NAVY,clip_on=False))
    text(f,.055,.953,"WORKORA  /  TASK 02" if not portfolio else "WORKORA  /  EXPLORATORY PORTFOLIO",11,TEAL,"bold")
    text(f,.055,.914,title,25,NAVY,"bold")
    text(f,.055,.857,subtitle,11,SLATE,width=125)
    f.add_artist(plt.Line2D([.055,.945],[.058,.058],transform=f.transFigure,color="#cbd9dc",lw=.8))
    text(f,.055,.043,"Meroe Asgharbeigi  |  Fictional practice data  |  1 January 2027",9,SLATE)
    text(f,.945,.043,str(num),9,SLATE,ha="right")
    return f

def notes(f,items,y=.235):
    for i,(head,body) in enumerate(items):
        yy=y-i*.058
        text(f,.055,yy,head,11,TEAL,"bold")
        text(f,.185,yy,body,11,NAVY,width=116)

def cover():
    f=page("Age profiles differ sharply across diagnoses","Clinical visualization report  |  Healthcare & Pharmacy Data Analytics",1)
    text(f,.075,.747,"32.8 years",64,TEAL,"bold")
    text(f,.078,.60,"Difference in mean age: heart failure and asthma",19,SLATE)
    for x,val,lab in [(.08,"1,200","Cleaned hospital stays"),(.39,"8","Diagnosis groups"),(.67,"3","Hospital sites")]:
        text(f,x,.43,val,42,NAVY,"bold");text(f,x,.347,lab,14,SLATE)
    text(f,.08,.23,"Prepared by Meroe Asgharbeigi",16,NAVY,"bold")
    text(f,.08,.186,"Source: task-01/data/patients_clean.csv  |  1,200 rows after cleaning",12,SLATE)
    text(f,.08,.143,"Workora internship • Task 2 • January 2027",12,SLATE)
    return f

def findings():
    f=page("Four findings from the cleaned cohort","A concise briefing based on the three requested clinical charts.",2)
    items=[
      ("01","Age differs by diagnosis",f"Heart failure patients averaged {diag.loc['Heart Failure','mean_age']:.1f} years, compared with {diag.loc['Asthma','mean_age']:.1f} years for asthma — a {age_gap:.1f}-year gap."),
      ("02","Improvement shares are fairly close",f"{shares.loc['Male','Improved']:.1%} of males (429/621) improved versus {shares.loc['Female','Improved']:.1%} of females (375/573), a {delta:.1f} percentage-point difference."),
      ("03","Blood-pressure measures move together",f"Systolic and diastolic blood pressure had Pearson r = {corr.loc['Systolic','Diastolic']:.2f} ({counts.loc['Systolic','Diastolic']:,} complete pairs)."),
      ("04","Age and length of stay are associated",f"Age and length of stay had a moderate positive linear association (r = {corr.loc['Age','LengthOfStayDays']:.2f}, n = {counts.loc['Age','LengthOfStayDays']:,}).")]
    for i,(n,head,body) in enumerate(items):
        y=.77-i*.163
        text(f,.055,y,n,28,TEAL,"bold")
        text(f,.13,y,head,17,NAVY,"bold")
        text(f,.13,y-.045,body,14,SLATE,width=105)
    return f

def age_page():
    f=page("Heart failure patients average 33 years older than asthma","Age histograms • eight diagnoses • shared 10-year bins and identical scales",3)
    bins=np.arange(18,99,10)
    maximum=max(np.histogram(g.Age,bins)[0].max() for _,g in df.groupby("Diagnosis"))
    top=math.ceil(maximum/10)*10
    for i,(name,g) in enumerate(df.groupby("Diagnosis")):
        x=.07+(i%4)*.231; y=.59-(i//4)*.27
        ax=f.add_axes([x,y,.192,.18])
        ax.hist(g.Age,bins=bins,color=TEAL,edgecolor="white",linewidth=.7)
        ax.axvline(g.Age.mean(),color=GOLD,lw=2)
        ax.set(xlim=(18,98),ylim=(0,top),xticks=[18,38,58,78,98],yticks=np.arange(0,top+1,20))
        ax.tick_params(labelsize=9); ax.grid(axis="y",alpha=.18); ax.set_axisbelow(True)
        ax.set_title(f"{name}\nn = {len(g)}  |  mean {g.Age.mean():.1f}",fontsize=10,loc="left",pad=5,fontweight="bold")
        if i%4==0: ax.set_ylabel("Stays",fontsize=9)
    text(f,.945,.283,"Gold line = group mean  |  Horizontal axis: age (years)",10,SLATE,ha="right")
    notes(f,[("What it shows",f"Mean age is {diag.loc['Heart Failure','mean_age']:.1f} for heart failure and {diag.loc['Asthma','mean_age']:.1f} for asthma; all eight groups have different age profiles."),
             ("Why it matters","Descriptive age profiles help frame comparison of service demand and diagnosis-related patterns."),
             ("Be careful","These are admitted fictional patients, not population prevalence. Equal axes do not adjust for case mix.")],.226)
    return f

def outcome_page():
    f=page("Improvement differs by 3.6 points between recorded sexes","Treatment outcome composition • percentages within each recorded sex group",4)
    ax=f.add_axes([.16,.36,.73,.40])
    colors=[TEAL,GOLD,RED]
    left=np.zeros(2); n=out.sum(axis=1)
    for k,color in zip(outcomes,colors):
        v=shares.loc[["Female","Male"],k].to_numpy()
        ax.barh([1,0],v,left=left,color=color,height=.45,label=k)
        for j,(value,base) in enumerate(zip(v,left)):
            ax.text(base+value/2,1-j,f"{value:.1%}\n({out.loc[['Female','Male'][j],k]})",ha="center",va="center",fontsize=13,color="white" if k!="Stable" else NAVY,fontweight="bold")
        left+=v
    ax.set(yticks=[1,0],yticklabels=[f"Female\nn = {n.Female}",f"Male\nn = {n.Male}"],xlim=(0,1))
    ax.xaxis.set_major_formatter(PercentFormatter(1));ax.set_xlabel("Share of stays");ax.legend(loc="upper center",bbox_to_anchor=(.5,1.18),ncol=3,frameon=False)
    ax.spines["left"].set_visible(False);ax.tick_params(axis="y",length=0)
    text(f,.16,.29,"Not recorded: n = 6 (3 improved, 3 stable, 0 worsened); excluded from the female/male comparison.",11,SLATE)
    notes(f,[("What it shows",f"Male: {shares.loc['Male','Improved']:.1%} improved; female: {shares.loc['Female','Improved']:.1%}. The observed gap is {delta:.1f} pp."),
             ("Why it matters","Within-group shares are comparable even when group sizes differ."),
             ("Be careful","The gap is descriptive, not a significance test or treatment-effect estimate; severity and diagnosis may differ.")],.23)
    return f

def heatmap_page():
    f=page("Weight–BMI and blood pressure show the strongest links","Pearson correlations across nine numerical clinical variables; pairwise complete observations.",5)
    ax=f.add_axes([.265,.32,.48,.44])
    im=ax.imshow(corr.to_numpy(),cmap="RdBu_r",norm=TwoSlopeNorm(vmin=-1,vcenter=0,vmax=1),aspect="equal")
    ax.set_xticks(range(len(labels)),labels,rotation=35,ha="right",fontsize=9)
    ax.set_yticks(range(len(labels)),labels,fontsize=10)
    for i in range(len(labels)):
        for j in range(len(labels)):
            val=corr.iloc[i,j]
            ax.text(j,i,f"{val:.2f}",ha="center",va="center",fontsize=10,color="white" if abs(val)>=.60 else NAVY)
    ax.tick_params(length=0); ax.spines[:].set_visible(False)
    cb=f.colorbar(im,cax=f.add_axes([.755,.34,.018,.40]),ticks=[-1,-.5,0,.5,1]);cb.ax.set_title("r",fontsize=11)
    text(f,.80,.74,f"Pairwise n\n{counts.to_numpy().min():,}–{counts.to_numpy().max():,}",14,TEAL,"bold")
    text(f,.80,.625,"BMI derived\nfrom weight\nand height.",11,SLATE)
    notes(f,[("What it shows",f"Weight/BMI r = {corr.loc['WeightKg','BMI']:.2f}; systolic/diastolic BP r = {corr.loc['Systolic','Diastolic']:.2f}; age/stay r = {corr.loc['Age','LengthOfStayDays']:.2f}."),
             ("Why it matters","The matrix highlights related measures and supports further exploratory questions."),
             ("Be careful","BMI includes weight mathematically; correlation is not causation. HbA1c is omitted because it is diabetes-specific.")],.206)
    return f

def limitations():
    f=page("Interpret the charts as descriptive evidence","Scope and limitations of the fictional hospital-stay dataset.",6)
    items=[
      ("Scope","The analysis covers 1,200 cleaned fictional stays at three sites, not a representative hospital population."),
      ("Missing values","Six stays lack recorded sex. Clinical variables retain missing values from Task 1; correlations use available pairs, not guessed values."),
      ("Measurement","BMI is weight (kg) divided by height (m) squared. HbA1c is excluded because recorded values exist only for diabetes stays."),
      ("Inference","Unadjusted distributions, shares and Pearson correlations cannot establish causation, clinical effectiveness or statistical significance."),
      ("Reproducibility","The Python script, outcome denominators and correlation pair counts are included in this repository.")]
    for i,(head,body) in enumerate(items):
        y=.76-i*.132
        text(f,.065,y,head,16,TEAL,"bold")
        text(f,.25,y,body,14,NAVY,width=90)
    return f

def creative_one():
    f=page("Different diagnoses, different hospital-stay profiles","Exploratory extension  |  Median length of stay and improved outcome share by diagnosis",1,True)
    g=diag.sort_values("median_stay")
    y=np.arange(len(g))
    ax=f.add_axes([.23,.19,.28,.59],facecolor="#f2f7f6")
    ax.barh(y,g.median_stay,color=TEAL,height=.6)
    ax.set(yticks=y,yticklabels=[f"{k}  (n={n})" for k,n in zip(g.index,g.n)],xlim=(0,14),xlabel="Median days")
    ax.set_title("Time in hospital",loc="left",fontsize=16,fontweight="bold")
    for j,v in enumerate(g.median_stay):ax.text(v+.2,j,f"{v:.0f}",va="center",fontsize=11,fontweight="bold")
    ax.grid(axis="x",alpha=.2);ax.set_axisbelow(True)
    bx=f.add_axes([.57,.19,.32,.59],facecolor="#f2f7f6")
    bx.barh(y,g.improved_pct,color="#619ca5",height=.6)
    bx.set(yticks=y,yticklabels=[],xlim=(0,100),xlabel="% improved")
    bx.set_title("Reported improvement",loc="left",fontsize=16,fontweight="bold")
    for j,v in enumerate(g.improved_pct):bx.text(v+1,j,f"{v:.1f}%",va="center",fontsize=11,fontweight="bold")
    bx.grid(axis="x",alpha=.2);bx.set_axisbelow(True)
    text(f,.055,.115,"Stroke has the longest median stay (12 days); asthma the shortest (3 days). Outcome shares are not risk adjusted.",12,SLATE,width=136)
    return f

def creative_two():
    f=page("Readmission rates vary across diagnosis groups","Exploratory extension  |  30-day readmission among stays with known readmission status",2,True)
    g=diag.sort_values("readmission_pct")
    ax=f.add_axes([.25,.25,.62,.53],facecolor="#f2f7f6")
    y=np.arange(len(g));ax.hlines(y,0,g.readmission_pct,color="#a4c7c9",lw=3)
    ax.scatter(g.readmission_pct,y,s=110,color=TEAL,zorder=3)
    ax.set(yticks=y,yticklabels=g.index,xlim=(0,30),xlabel="Recorded 30-day readmission (%)")
    for j,(_,r) in enumerate(g.iterrows()):
        ax.text(r.readmission_pct+.7,j,f"{r.readmission_pct:.1f}%  ({int(r.readmitted)}/{int(r.known_readmission)})",va="center",fontsize=11)
    ax.grid(axis="x",alpha=.18);ax.set_axisbelow(True)
    text(f,.055,.163,"Heart failure: 32 of 143 known stays (22.4%); asthma: 5 of 125 (4.0%).",15,TEAL,"bold")
    text(f,.055,.112,"Two unknown readmission statuses are excluded. Differences may reflect diagnosis, age and severity; they are not measures of care quality.",11,SLATE,width=137)
    return f

def main():
    REPORTS.mkdir(exist_ok=True)
    TABLES.mkdir(exist_ok=True)
    for name,pages in [("visual_clinical_report.pdf",[cover,findings,age_page,outcome_page,heatmap_page,limitations]),
                       ("creative_healthcare_report.pdf",[creative_one,creative_two])]:
        with PdfPages(REPORTS/name,metadata={"Title":name,"Author":"Meroe Asgharbeigi"}) as pdf:
            for fn in pages:
                fig=fn();pdf.savefig(fig);plt.close(fig)
    out.to_csv(TABLES/"outcome_counts.csv")
    corr.to_csv(TABLES/"correlation_matrix.csv",float_format="%.6f")
    counts.to_csv(TABLES/"correlation_pair_counts.csv")
    diag.to_csv(TABLES/"diagnosis_summary.csv",float_format="%.6f")
    print("Reports and supporting tables generated.")

if __name__=="__main__":
    main()


