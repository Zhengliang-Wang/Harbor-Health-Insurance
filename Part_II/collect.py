"""Optional source refresh. Run in a new copy with numpy and scikit-learn 1.8.0."""
from pathlib import Path
import csv,numpy as np
from sklearn.datasets import load_diabetes,load_breast_cancer
base=Path(__file__).resolve().parent.parent/'lake/raw'
d=load_diabetes(scaled=False)
b=load_breast_cancer()
for name,obj in [('diabetes',d),('diagnostic',b)]:
 with (base/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(['record',*obj.feature_names,'target'])
  for i,row in enumerate(obj.data):w.writerow([i,*map(float,row),float(obj.target[i])])
 (base/(name+'.txt')).write_text(obj.DESCR,encoding='utf8')
ids=np.random.default_rng(42).permutation(442)
with (base/'notes.txt').open('w',encoding='utf8') as f:
 for i in ids:f.write(f'Record {i}. Baseline BMI was {d.data[i,2]} and mean pressure was {d.data[i,3]}. Annual progression index was {d.target[i]}.\n')
