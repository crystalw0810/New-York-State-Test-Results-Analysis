"""Calculate matched grade totals and generate an offline report. Python 3.10+."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read_counts():
    with (ROOT/'data/counts.csv').open() as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ('year','grade','enrolled','tested','proficient'):
            r[k] = int(r[k]) if r[k] else None
    return rows

def summarize(rows):
    keys = {(r['year'],r['subject'],r['grade'],r['unit'],r['group']) for r in rows}
    if len(keys)!=len(rows):
        raise ValueError('Duplicate group')
    for r in rows:
        n,p,e = (r[k] for k in ('tested','proficient','enrolled'))
        if n is None or n<=0 or (p is not None and not 0<=p<=n) or (e is not None and n>e):
            raise ValueError(r)
    out=[]
    for year in (2016,2017,2018,2019,2021):
        for subject in ('ELA','Math'):
            for unit in ('school','district'):
                sample=[r for r in rows if (r['year'],r['subject'],r['unit'],r['group'])==
                        (year,subject,unit,'all')]
                if sorted(r['grade'] for r in sample)!=[3,4,5]:
                    raise ValueError('Incomplete grade set')
                n=sum(r['tested'] for r in sample)
                p=sum(r['proficient'] for r in sample)
                result=dict(year=year,subject=subject,unit=unit,tested=n,proficient=p,
                            proficiency_pct=round(100*p/n,4))
                if year==2021:
                    e=sum(r['enrolled'] for r in sample)
                    result.update(enrolled=e,participation_pct=round(100*n/e,4),
                                  lower_pct=round(100*p/e,4),upper_pct=round(100*(p+e-n)/e,4))
                out.append(result)
    return out

def main():
    rows=read_counts()
    totals=summarize(rows)
    with (ROOT/'results/summary.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=totals[-1].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(totals)
    page=(ROOT/'template.html').read_text(encoding='utf8')
    page=page.replace('/*DATA*/',json.dumps([totals,rows],separators=(',',':')))
    (ROOT/'docs/index.html').write_text(page,encoding='utf8')

if __name__=='__main__':
    main()
