import sqlite3,subprocess
from pathlib import Path
c=sqlite3.connect(':memory:')
c.executescript(Path('schema.sql').read_text())
def graph(name,body):
 path=Path('design')/name
 path.with_suffix('.dot').write_text('digraph G {rankdir=LR; node[shape=box style="rounded,filled" fillcolor="#edf6f2" fontname="Arial"];edge[fontname="Arial" fontsize=10 color="#458477"];'+body+'}')
 for ext in ['svg','png']:subprocess.run(['dot','-T'+ext,str(path)+'.dot','-o',str(path)+'.'+ext],check=True)
body=''
dictionary='# Logical schema\n\nEach parent points to its dependent rows. PK marks primary key components. FK targets reference the parent id.\n'
for t, in c.execute("select name from sqlite_master where type='table'"):
 dictionary+='\n## '+t+'\n'
 cols=[]
 for _,col,typ,required,default,pk in c.execute('pragma table_info('+t+')'):
  cols.append(('PK ' if pk else '')+col)
  dictionary+='- '+cols[-1]+' '+typ+(' required' if required else '')+'\n'
 body+=f'"{t}" [label="{t}\\n'+', '.join(cols)+'"];'
 for row in c.execute('pragma foreign_key_list('+t+')'):
  if row[2]=='production' or (t=='employment_policy' and row[2] in ('contract','membership')):continue
  body+=f'"{row[2]}" -> "{t}" [label="1 : many ({row[3]})"];'
  dictionary+=f'- FK {row[3]} to {row[2]}\n'
body=body.replace('1 : many (alias)','1 : 0..1 (alias)')
body+='"membership" -> "employment_policy" [label="1 : many (account, customer, start)"];"contract" -> "employment_policy" [label="1 : 0..1 (contract)"];"production" -> "premium" [label="1 : many (territory)"];'
dictionary+='\nAdditional keys: employment_policy.contract references contract.id. The (account, customer, start) triple references membership. premium.territory references production.territory.\n'
body=body.replace("1 : many (quote)","0..1 : 0..1 (quote)").replace('"contract" -> "task" [label="1 : many','"contract" -> "task" [label="1 : 0..1')
graph('ER',body)
Path('design/dictionary.md').write_text(dictionary)
