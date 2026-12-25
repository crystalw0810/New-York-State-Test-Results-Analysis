"""Rebuild the small public aggregate extract from the original class archive."""
from pathlib import Path
import sys, csv, io, zipfile
import openpyxl

def workbook(z, suffix):
    matches = [f for f in z.namelist() if not f.startswith('__MACOSX') and f.endswith('/'+suffix)]
    if len(matches) != 1:
        raise ValueError(matches)
    return openpyxl.load_workbook(io.BytesIO(z.read(matches[0])),read_only=True,data_only=True)

def count(value):
    if value in (None,'s','-','S','*','N/A'):
        return ''
    return int(value)

def extract(z):
    for subject in ('ELA','Math'):
        for level in ('school','district'):
            name = f'{level}-{subject.lower()}-results-2013-2019-(public).xlsx'
            book = workbook(z,name)
            for sheet in (['All','Econ Status'] if level=='school' else ['All']):
                for row in book[sheet].values:
                    if level=='school':
                        if row[1]!='02M183': continue
                        row=row[2:]
                    elif str(row[0]) not in ('02','2'): continue
                    grade,year,category,n=row[1:5]
                    if grade not in (3,4,5) or year not in range(2016,2020): continue
                    group = 'all' if sheet=='All' else {'Econ Disadv':'ED','Not Econ Disadv':'non-ED'}[category]
                    yield year,subject,grade,level,group,'',count(n),count(row[14])
            book.close()
    book=workbook(z,'NYS DATA/3-8_ELA_AND_MATH_RESEARCHER_FILE_2021.xlsx')
    for sheet in ('PS 183 Steveson','NYC DISTRICT#2'):
        for r in book[sheet].iter_rows(min_row=2,values_only=True):
            if r[1]=='310200010183':
                if r[5] not in ('01','15','16'): continue
                level='school'
                group={'01':'all','15':'ED','16':'non-ED'}[r[5]]
                label,enrolled,n,a,b=r[4],r[7],r[9],r[14],r[16]
            elif r[1]=='310200010000':
                level,group='district','all'
                label,enrolled,n,a,b=r[3],r[4],r[6],r[11],r[13]
            else: raise ValueError(r[:3])
            _,grade,subject=label.split()
            if int(grade)>5: continue
            p='' if '' in (count(a),count(b)) else int(a)+int(b)
            yield 2021,subject,int(grade),level,group,enrolled,n,p

if __name__=='__main__':
    with zipfile.ZipFile(sys.argv[1]) as z:
        rows=sorted(extract(z))
    if len(rows)!=120: raise ValueError(len(rows))
    with open('data/counts.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('year subject grade unit group enrolled tested proficient'.split())
        writer.writerows(rows)
