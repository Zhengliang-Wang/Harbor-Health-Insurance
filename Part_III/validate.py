import sqlite3,csv,json,math,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
c=sqlite3.connect(':memory:')
src=sqlite3.connect((root/'Harbor.db').as_uri()+'?mode=ro',uri=True);src.backup(c);src.close()
c.execute('pragma foreign_keys=on')
assert not c.execute('pragma foreign_key_check').fetchall()
assert c.execute('pragma integrity_check').fetchone()==('ok',)
for path,h in c.execute('select path,digest from asset'):assert hashlib.sha256((root.parent/'lake'/path).read_bytes()).hexdigest()==h
print('PASS database and file integrity')
rows=list(csv.DictReader((root/'results/predictions.csv').open()))
notes={int(line.split()[1][:-1]):line.split('. ',1)[1].split('. Annual progression')[0].lower() for line in (root.parent/'lake/raw/notes.txt').read_text().splitlines()}
for v in [1,2]:
 m=json.loads((root/f'models/ridge_v{v}.json').read_text())
 t=json.loads((root/f'models/text_v{v}.json').read_text())
 subset=[r for r in rows if int(r['version'])==v]
 assert len(subset)==len({r['record_id'] for r in subset})==89
 for r in subset:
  i=int(r['record_id'])
  bmi,bp,y=c.execute("select bmi,bp,progression from observation where record=? and partition_name='holdout'",(i,)).fetchone()
  assert y==float(r['observed'])
  p=m['intercept']+sum((x-a)/b*w for x,a,b,w in zip([bmi,bp],m['mean'],m['scale'],m['coef']))
  assert abs(p-float(r['ridge']))<1e-7
  s=notes[i];vals={}
  for n in range(3,6):
   for j in range(len(s)-n+1):
    k=t['vocabulary'].get(s[j:j+n])
    if k is not None:vals[k]=vals.get(k,0)+t['idf'][k]
  p=t['intercept']+sum(a*t['coef'][k] for k,a in vals.items())/math.sqrt(sum(a*a for a in vals.values()))
  assert abs(p-float(r['text_model']))<1e-7
 print('PASS exported numeric and text predictions, version',v)
for q in (root/'plans.sql').read_text().split(';'):
 if q.strip():print(c.execute(q).fetchall())
def reject(q):
 try:c.execute(q)
 except sqlite3.IntegrityError:return
 raise ValueError(q)
c.execute("insert into quote values(1,1,1,2,'Requested',CURRENT_TIMESTAMP)")
issue="insert into contract(product,quote) values(1,1)"
reject(issue)
c.execute("update quote set status='Offered' where id=1")
c.execute(issue);reject(issue)
c.execute("insert into task(contract,action) select id,'Review outreach capacity' from contract where quote=1")
c.execute("update quote set status='Issued' where id=1")
assert c.execute('select count(*) from task').fetchone()==(1,)
print('PASS premature issuance rejected, offered policy issued once, one task')
