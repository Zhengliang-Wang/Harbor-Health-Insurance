from load import *
lines=(lake/'raw/notes.txt').read_text().splitlines()
src={int(r['record']):r for r in read_csv('raw/diabetes.csv')}
for name,invalid in [('malformed',['broken']),('duplicate',[lines[0]]*2),('missing',lines[:-1]),('mismatch',[re.sub('BMI was [0-9.]+','BMI was 999',lines[0])])]:
 try:parse(invalid,src)
 except ValueError as e:print('PASS rejected',name,str(e))
 else:raise ValueError(name)
db=sqlite3.connect(':memory:')
build(db)
actual=sqlite3.connect((root/'Harbor.db').as_uri()+'?mode=ro',uri=True)
for name, in db.execute("select name from sqlite_master where type='table'"):
 q='select * from '+name
 if actual.execute(q).fetchall()!=db.execute(q).fetchall():raise ValueError(name)
print('PASS all 30 tables match a clean rebuild')
