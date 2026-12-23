"""Replay the Part III releases on an independent operational database."""
from pathlib import Path
import sqlite3,json,tempfile,hashlib,threading,re
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error,r2_score
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'Part_III'))
from load import build
lake=root/'runtime'
db=lake/'desk.db'
lock=threading.RLock()

def prepare():
    lake.mkdir(exist_ok=True)
    if db.exists():return
    with tempfile.TemporaryDirectory(dir=lake) as tmp:
        p=Path(tmp)/'desk.db'
        c=sqlite3.connect(p)
        try:
            build(c)
            c.executescript("""INSERT INTO product VALUES(4,'Health Plus');
            INSERT INTO product_dataset VALUES(4,1,'Plan aggregate outreach capacity');
            INSERT INTO rate VALUES(1,1,'2026-01-01',14200),(2,4,'2026-01-01',21100);""")
        finally:c.close()
        notes=(root.parent/'lake/raw/notes.txt').read_text().splitlines(True)
        for name,lines in [('holdout',notes[:89]),('source',notes[89:389]),('batch',notes[389:])]:
            (lake/(name+'.txt')).write_bytes(''.join(lines).encode())
        p.replace(db)
def parse(raw):
    rows={}
    for line in raw.decode().splitlines():
        if not line.strip():continue
        match=re.fullmatch(r'Record (\d+)\. Baseline BMI was ([\d.]+) and mean pressure was ([\d.]+)\. Annual progression index was ([\d.]+)\.',line)
        if not match:raise ValueError('Invalid input record')
        k,*values=match.groups()
        k=int(k)
        if k in rows:raise ValueError('Duplicate record')
        rows[k]=list(map(float,values))
    a=np.array(list(rows.values()))
    if len(a)<20 or not np.isfinite(a).all() or (a<=0).any():raise ValueError('Check sample values')
    return set(rows),a

def _refresh():
    src=lake/'source.txt'
    raw=src.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    with sqlite3.connect(db,timeout=15) as c:
        c.execute('PRAGMA foreign_keys=ON')
        c.execute('BEGIN IMMEDIATE')
        last=c.execute('SELECT digest FROM model_run ORDER BY id DESC LIMIT 1').fetchone()
        if last and last[0]==digest:return
        if c.execute('select 1 from model_run where digest=?',(digest,)).fetchone():
            raise ValueError('Archived training snapshot. Restore the active source.')
        ids,a=parse(raw)
        hold=(lake/'holdout.txt').read_bytes()
        fixed=(root.parent/'lake/raw/notes.txt').read_text().splitlines(True)[:89]
        if hold.decode().splitlines()!=[line.strip() for line in fixed]:raise ValueError('Holdout changed')
        test,b=parse(hold)
        if ids & test:raise ValueError('Test overlap')
        scaler=StandardScaler().fit(a[:,:2])
        model=Ridge(alpha=1).fit(scaler.transform(a[:,:2]),a[:,2])
        pred=model.predict(scaler.transform(b[:,:2]))
        score=float(pred.mean())
        m=dict(n=len(a),mae=mean_absolute_error(b[:,2],pred),baseline=mean_absolute_error(b[:,2],np.repeat(a[:,2].mean(),len(b))),r2=r2_score(b[:,2],pred),mean=scaler.mean_.tolist(),scale=scaler.scale_.tolist(),coef=model.coef_.tolist(),intercept=float(model.intercept_),average=score)
        asset=c.execute("INSERT INTO asset(dataset,path,format,digest,bytes) VALUES(1,?,'txt',?,?)",
                        ('runtime/'+digest+'.txt',digest,len(raw))).lastrowid
        version=c.execute('INSERT INTO model_run(asset,digest,n,mae,baseline,r2,parameters) VALUES(?,?,?,?,?,?,?)',
                         (asset,digest,len(a),m['mae'],m['baseline'],m['r2'],json.dumps(m))).lastrowid
        for product,threshold in [(1,152),(4,140)]:
            action='Review outreach capacity' if score>=threshold else 'Standard service review'
            c.execute('INSERT INTO insight(run,product,score,action) VALUES(?,?,?,?)',(version,product,score,action))
        (lake/(digest+'.txt')).write_bytes(raw)
        (lake/(digest+'.json')).write_text(json.dumps(m,indent=2))
        np.savetxt(lake/(digest+'.csv'),a,delimiter=',',header='bmi,bp,target',comments='')
def _append_batch():
    path=lake/'source.txt'
    batch=(lake/'batch.txt').read_bytes()
    data=path.read_bytes()
    if batch not in data:
        tmp=path.with_suffix('.tmp')
        tmp.write_bytes(data+batch)
        tmp.replace(path)
    refresh()

def refresh():
    with lock:_refresh()

def append_batch():
    with lock:_append_batch()
