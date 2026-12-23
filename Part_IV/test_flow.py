"""Integration test on an isolated operational database."""
from pathlib import Path
import json,sqlite3,tempfile
import pipeline as p
def check(label,condition):
    if not condition:raise AssertionError(label)
    print('PASS',label)
with tempfile.TemporaryDirectory() as tmp:
    p.lake=Path(tmp);p.db=p.lake/'desk.db'
    from app import app,engine
    app.testing=True
    client=app.test_client()
    db=sqlite3.connect(p.db)
    def val(query):return db.execute(query).fetchone()[0]
    def post(path,**data):return client.post(path,data=data).status_code
    def version(v):
        ref=json.loads((p.root.parent/f'Part_III/models/ridge_v{v}.json').read_text())
        m=json.loads(val('SELECT parameters FROM model_run ORDER BY id DESC LIMIT 1'))
        check('Matches Part III v'+str(v), all(abs(m[k]-ref[k])<0.00001 for k in ('mae','average','r2','n')))
    version(1)
    check('Reject blank',post('/request',name=' ',product=1)==400)
    check('Create quote',post('/request',name='Jordan Lee',product=1)==302)
    check('Reject early acceptance',post('/step/1/Offered')==409)
    check('Offer',post('/step/1/Requested')==302)
    db.execute("CREATE TRIGGER simulate_failure BEFORE INSERT ON task BEGIN SELECT RAISE(ABORT,'test rollback'); END")
    from sqlalchemy.exc import IntegrityError
    try:post('/step/1/Offered')
    except IntegrityError:pass
    else:raise AssertionError('Expected failure')
    check('Rollback on task failure',val('select count(*) from contract where quote=1')==0 and val('select status from quote')=='Offered')
    db.execute('DROP TRIGGER simulate_failure')
    check('Issue once',post('/step/1/Offered')==302 and post('/step/1/Offered')==409)
    check('Idempotent batch',post('/batch')==302 and post('/batch')==302 and val('select count(*) from model_run')==2)
    version(2)
    post('/request',name='Taylor Park',product=1)
    post('/step/2/Requested');post('/step/2/Offered')
    check('Stable price and new routing',db.execute('select r.cents,i.run,t.action from quote q join rate r on q.rate=r.id join insight i on i.id=q.insight join contract c on c.quote=q.id join task t on t.contract=c.id order by q.id').fetchall()==[(14200,1,'Standard service review'),(14200,2,'Review outreach capacity')])
    check('Second product',post('/request',name='Alex',product=4)==302 and val('select cents from rate join quote on rate.id=quote.rate where quote.id=3')==21100)
    source=p.lake/'source.txt';data=source.read_bytes()
    for label,value in [('Malformed',b'bad'),('Duplicate',data+data),('Overlap',data+(p.lake/'holdout.txt').read_bytes())]:
        source.write_bytes(value)
        check(label,post('/request',name='Rejected',product=1)==422 and val('select count(*) from model_run')==2)
    source.write_bytes(data)
    check('Database integrity',not db.execute('pragma foreign_key_check').fetchall() and val('pragma integrity_check')=='ok')
    db.close();engine.dispose()
