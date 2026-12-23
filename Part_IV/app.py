from flask import Flask,render_template,redirect,request,abort
from sqlalchemy import create_engine,event,text,select
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import Session
from pipeline import *
import webbrowser,threading
prepare()
if not (lake/"source.txt").exists():raise RuntimeError("Missing training input")
try:refresh()
except ValueError:
    if not list(lake.glob("*.json")):raise
engine=create_engine('sqlite:///'+db.as_posix())
@event.listens_for(engine,'connect')
def fk(conn,_):conn.execute('PRAGMA foreign_keys=ON')
base=automap_base()
base.prepare(autoload_with=engine,generate_relationship=lambda *args,**kw: None)
Q,C,B,T=[getattr(base.classes,x) for x in ['quote','contract','benefit','task']]
app=Flask(__name__)
@app.before_request
def guard():
    if request.host.split(':')[0] not in ['localhost','127.0.0.1']:abort(403)
    if request.method=='POST' and request.headers.get('Sec-Fetch-Site')=='cross-site':abort(403)
@app.errorhandler(ValueError)
def invalid(e):return 'Training data rejected. Correct the source and retry.',422
@app.get('/')
def home():
    error=None
    try:refresh()
    except ValueError as e:error=str(e)
    with Session(engine) as s:
        rows=s.execute(text("""SELECT q.id,c.name,p.name plan,r.cents,q.status,i.run,i.action,k.id policy
        FROM quote q JOIN customer c ON c.id=q.customer JOIN rate r ON r.id=q.rate
        JOIN product p ON p.id=r.product JOIN insight i ON i.id=q.insight
        LEFT JOIN contract k ON k.quote=q.id ORDER BY q.id DESC LIMIT 30""")).all()
        runs=[(i,json.loads(m)) for i,m in s.execute(text('SELECT id,parameters FROM model_run ORDER BY id DESC LIMIT 1'))]
        return render_template('home.html',rows=rows,runs=runs,error=error)
@app.post('/batch')
def batch():
    append_batch()
    return redirect('/')
@app.post('/request')
def new():
    refresh()
    product=request.form["product"]
    name=request.form['name'].strip()
    if product not in ('1','4') or not 1<=len(name)<=50:abort(400)
    with Session(engine) as s,s.begin():
        cid=s.execute(text('INSERT INTO customer(name) VALUES(:name)'),dict(name=name)).lastrowid
        rate=s.scalar(text("SELECT id FROM rate WHERE product=:p AND effective<=date('now') ORDER BY effective DESC LIMIT 1"),dict(p=product))
        insight=s.scalar(text('SELECT id FROM insight WHERE product=:p ORDER BY run DESC LIMIT 1'),dict(p=product))
        s.add(Q(customer=cid,rate=rate,insight=insight,status='Requested'))
    return redirect('/')
@app.post('/step/<int:key>/<stage>')
def step(key,stage):
    target={'Requested':'Offered','Offered':'Issued'}.get(stage)
    if not target:abort(400)
    with Session(engine) as s,s.begin():
        s.execute(text("BEGIN IMMEDIATE"))
        current=s.get(Q,key)
        if not current or current.status!=stage:abort(409)
        if target=='Issued':
            q=s.get(Q,key)
            plan=s.scalar(text('SELECT product FROM rate WHERE id=:id'),dict(id=q.rate))
            policy=C(quote=key,product=plan)
            s.add(policy);s.flush()
            for role in ['Owner','Payer']:
                s.execute(text('INSERT INTO party VALUES(:k,:c,:r)'),dict(k=policy.id,c=q.customer,r=role))
            b=B(contract=policy.id,name='Base')
            s.add(b);s.flush()
            s.execute(text('INSERT INTO covered VALUES(:b,:c)'),dict(b=b.id,c=q.customer))
            s.execute(text("INSERT INTO premium(benefit,manager,period,cents,territory) SELECT :b,1,date('now'),cents,'GA' FROM rate WHERE id=:r"),dict(b=b.id,r=q.rate))
            action=s.scalar(text('SELECT action FROM insight WHERE id=:i'),dict(i=q.insight))
            s.add(T(contract=policy.id,action=action))
            s.flush()
        current.status=target
    return redirect('/')
if __name__=='__main__':
    threading.Timer(1,lambda:webbrowser.open('http://127.0.0.1:5050')).start()
    app.run(port=5050)
