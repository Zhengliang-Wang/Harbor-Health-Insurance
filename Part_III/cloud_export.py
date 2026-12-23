from pathlib import Path
import csv,sqlite3
base=Path(__file__).resolve().parent
rows=list(csv.DictReader((base/'results/predictions.csv').open()))
select=' UNION ALL\n'.join('SELECT '+', '.join(str(float(v))+' AS '+k for k,v in r.items()) for r in rows)
q="""SELECT version,COUNT(DISTINCT record_id) AS records,
ROUND(AVG(ABS(observed-baseline)),2) AS baseline_mae,
ROUND(AVG(ABS(observed-text_model)),2) AS text_mae,
ROUND(AVG(ABS(observed-ridge)),2) AS ridge_mae,
ROUND(AVG(ridge),2) AS mean_score
FROM evaluated WHERE observed IS NOT NULL AND ridge IS NOT NULL
GROUP BY version ORDER BY version"""
script='-- GoogleSQL. Temporary table only. No insurance customer records.\nCREATE TEMP TABLE evaluated AS\n'+select+';\n'+q+';\n'
(base/'BigQuery.sql').write_text(script)
c=sqlite3.connect(':memory:')
c.executescript(script)
result=c.execute(q).fetchall()
assert result==[(1,89,65.29,60.67,55.45,150.74),(2,89,65.07,60.41,55.31,152.8)]
print('Local SQL check only:',result)
