from pathlib import Path
import sqlite3,csv,json,hashlib,os,tempfile
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import mean_absolute_error,r2_score
from load import build,root,lake
def run(c):
 build(c)
 c.execute("insert into rate values(1,1,'2026-01-01',14200)")
 digest=c.execute('select digest from asset where id=4').fetchone()[0]
 rows=list(csv.DictReader((lake/'curated/features.csv').open()))
 notes=(lake/'raw/notes.txt').read_text().splitlines()
 # Remove the record number and entire outcome sentence before text fitting.
 text=np.array([line.split('. ',1)[1].split('. Annual progression')[0] for line in notes])
 assert all(t.startswith('Baseline BMI') and 'progression' not in t for t in text)
 x=np.array([[float(r['bmi']),float(r['bp'])] for r in rows])
 y=np.array([float(r['progression']) for r in rows])
 part=np.array([r['partition_name'] for r in rows])
 test=part=='holdout'
 outputs=[]
 for v in [1,2]:
  train=(part=='initial') if v==1 else ~test
  sc=StandardScaler().fit(x[train])
  fit=Ridge(alpha=1).fit(sc.transform(x[train]),y[train])
  pred=fit.predict(sc.transform(x[test]))
  avg=float(y[train].mean())
  vec=TfidfVectorizer(analyzer='char',ngram_range=(3,5))
  tf=vec.fit_transform(text[train])
  alt=Ridge(alpha=1,solver='lsqr').fit(tf,y[train])
  tp=alt.predict(vec.transform(text[test]))
  loss=lambda p:float(mean_absolute_error(y[test],p))
  m=dict(n=int(train.sum()),baseline=loss(np.full(test.sum(),avg)),mae=loss(pred),r2=float(r2_score(y[test],pred)),average=float(pred.mean()),text_mae=loss(tp),mean=sc.mean_.tolist(),scale=sc.scale_.tolist(),coef=fit.coef_.tolist(),intercept=float(fit.intercept_),features=['bmi','bp'],alpha=1,source=digest)
  print(v,{k:round(m[k],4) for k in ('baseline','mae','r2','average','text_mae')})
  for name,data in [('ridge',m),('text',dict(vocabulary={k:int(z) for k,z in vec.vocabulary_.items()},idf=vec.idf_.tolist(),coef=alt.coef_.tolist(),intercept=float(alt.intercept_),analyzer='char',ngram_range=[3,5]))]:
   (root/f'models/{name}_v{v}.json').write_text(json.dumps(data,indent=2))
  c.execute('insert into model_run values(?,4,?,?,?,?,?,?)',(v,digest,m['n'],m['mae'],m['baseline'],m['r2'],json.dumps(m)))
  c.execute('insert into insight values(?,?,1,?,?)',(v,v,m['average'],'Review outreach capacity' if m['average']>=152 else 'Standard service review'))
  for i,p,t in zip(np.where(test)[0],pred,tp):outputs.append([v,rows[i]['record'],y[i],p,t,avg])
 with (root/'results/predictions.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['version','record_id','observed','ridge','text_model','baseline']);w.writerows(outputs)
 c.commit()
 c.execute('ANALYZE')
 c.commit()
 assert not c.execute('pragma foreign_key_check').fetchall()
 assert c.execute('pragma integrity_check').fetchone()==('ok',)
if __name__=='__main__':
 with tempfile.TemporaryDirectory(dir=root) as tmp:
  path=Path(tmp)/'Harbor.db';c=sqlite3.connect(path)
  try:run(c)
  finally:c.close()
  if not (root/'Harbor.db').exists():os.replace(path,root/'Harbor.db')
  else:print('Existing database preserved. Use a fresh folder to replace the snapshot.')
