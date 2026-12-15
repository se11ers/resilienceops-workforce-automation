"""Reproducible, fully synthetic workforce fixtures; no real personal data."""
import csv
import random
from pathlib import Path

LOCATIONS = [('AZ','Phoenix'),('AZ','Tucson'),('CA','San Diego'),('CA','Sacramento'),
             ('CO','Denver'),('CO','Boulder'),('FL','Orlando'),('FL','Tampa'),
             ('GA','Atlanta'),('GA','Savannah'),('IL','Chicago'),('IL','Springfield'),
             ('NC','Charlotte'),('NC','Raleigh'),('NY','Albany'),('NY','Buffalo'),
             ('TX','Austin'),('TX','Dallas'),('WA','Seattle'),('WA','Spokane')]
DEPARTMENTS = ['Operations','Finance','Technology','Customer Support','Human Resources','Facilities']
ORIGINAL = ['employee_id','first_name','last_name','email','manager_id','department','city','state']
ALTERNATE = ['Employee ID','First Name','Last Name','Work Email','Manager ID','Business Department','Office City','Office State']

def generate(count=1000, seed=42):
    rng = random.Random(seed)
    rows=[]
    for i in range(1,count+1):
        state,city = LOCATIONS[(i-1)%len(LOCATIONS)]
        rows.append(dict(employee_id=f'EMP{i:04}',first_name=f'Alex{i:04}',last_name=f'Sample{i:04}',
            email=f'employee{i:04}@example.org',manager_id=f'MGR{rng.randint(1,50):03}',
            department=DEPARTMENTS[rng.randrange(len(DEPARTMENTS))],city=city,state=state))
    # Controlled data quality defects; never alter IDs.
    if count > 10: rows[10]['manager_id']=''
    if count > 99: rows[99]['city']=''
    if count > 299: rows[299]['department']=''
    return rows

def write_samples(folder):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    rows=generate()
    for filename,headers in [('workforce_original.csv',ORIGINAL),('workforce_alternate.csv',ALTERNATE)]:
        with (folder/filename).open('w',newline='',encoding='utf-8') as f:
            writer=csv.writer(f);writer.writerow(headers)
            for row in rows:writer.writerow([row[key] for key in ORIGINAL])
    return rows

if __name__ == '__main__':
    write_samples(Path(__file__).resolve().parents[1]/'sample_data')
    print('Generated two synthetic 1,000-row CSV files.')
