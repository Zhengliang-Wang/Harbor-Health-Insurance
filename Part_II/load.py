"""Build and validate from the local snapshot using only Python's standard library."""
import csv,hashlib,re,sqlite3,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
lake=root.parent/'lake'
def read_csv(name):
 with (lake/name).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def require(cond,why):
 if not cond:raise ValueError(why)
def parse(lines,source):
 records=[];seen=set()
 for j,line in enumerate(lines):
  m=re.fullmatch(r'Record (\d+)\. Baseline BMI was ([\d.]+) and mean pressure was ([\d.]+)\. Annual progression index was ([\d.]+)\.',line)
  require(m,'Malformed note')
  i=int(m[1]);require(i not in seen and i in source,'Duplicate or unknown record');seen.add(i)
  values=tuple(map(float,m.groups()[1:]))
  require(values==tuple(float(source[i][k]) for k in ('bmi','bp','target')),'Numeric mismatch')
  records.append((i,*values,'holdout' if j<89 else 'initial' if j<389 else 'later'))
 require(len(records)==442,'Wrong input count')
 return records
def build(db):
 src=read_csv('raw/diabetes.csv');aux=read_csv('raw/diagnostic.csv')
 require(len(src)==442 and len(aux)==569 and len({r['record'] for r in aux})==569,'Source size')
 rows=parse((lake/'raw/notes.txt').read_text().splitlines(),{int(r['record']):r for r in src})
 with (lake/'curated/features.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['record','bmi','bp','progression','partition_name']);w.writerows(rows)
 for file in ['schema.sql','cases.sql']:db.executescript((root/file).read_text())
 db.executemany('INSERT INTO dataset VALUES(?,?,?,?)',[(1,'Diabetes','https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_diabetes.html','One-year progression'),(2,'Wisconsin Diagnostic','https://doi.org/10.24432/C5DW2B','Diagnostic class')])
 for i,path in enumerate(['raw/diabetes.csv','raw/diabetes.txt','raw/notes.txt','curated/features.csv','raw/diagnostic.csv','raw/diagnostic.txt'],1):
  raw=(lake/path).read_bytes()
  db.execute('INSERT INTO asset VALUES(?,?,?,?,?,?)',(i,1 if i<5 else 2,path,path.split('.')[-1],hashlib.sha256(raw).hexdigest(),len(raw)))
 db.executescript("""INSERT INTO lineage VALUES(1,3,'Render deterministic sentences'),(3,4,'Parse fields'),(1,4,'Validate values');
 INSERT INTO product_dataset VALUES(1,1,'Plan aggregate outreach capacity'),(1,2,'Review separate diagnostic research');""")
 db.executemany('INSERT INTO observation VALUES(4,?,?,?,?,?)',rows)
 counts=db.execute('SELECT partition_name,count(*) FROM observation GROUP BY partition_name ORDER BY 1').fetchall()
 require(counts==[('holdout',89),('initial',300),('later',53)],'Partitions')
 require(db.execute('SELECT count(*) FROM product_evidence').fetchone()==(6,),'Product lookup')
 require(not db.execute('PRAGMA foreign_key_check').fetchall() and db.execute('PRAGMA integrity_check').fetchone()==('ok',),'Integrity')
 db.commit()
 print('PASS',counts,'| 569 separate diagnostic records | 6 assets | integrity OK')
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir=root) as temp:
  p=Path(temp)/'Harbor.db';db=sqlite3.connect(p)
  try:build(db)
  finally:db.close()
  out=root/'Harbor.db'
  if out.exists():print('Existing database preserved. Move it first to save a fresh copy.')
  else:p.replace(out)
