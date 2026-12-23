Harbor Health | Part III
Open Harbor.db in DB Browser for SQLite. Run plans.sql for index use. Inspect model_run and insight. Zoom design/ER.svg for keys. Workflow.dot and Workflow.png document the proposed application.

Checks from an extracted copy (Python 3.10+ standard library)
python verify.py
python validate.py
The first replays the Part I fixture. The second checks the packaged snapshot and restores both numeric and character models. It tests issuance in a disposable memory copy. Results are in results/.

Optional full rebuild: use a separate copy without Harbor.db and Python 3.12. Install the versions in requirements.txt with python -m pip install -r requirements.txt then run python train.py, python validate.py and python cloud_export.py. Model JSON files and predictions are regenerated. Graphviz is needed only for python build.py. The existing database is never replaced by train.py.
Data: ../lake/raw includes two source descriptions and source tables. notes.txt is generated from diabetes observations. load.py parses and validates it. No applicant data are in the research files.
Google BigQuery Sandbox returned 89 records per version and numeric MAE 55.45 and 55.31. To repeat, run BigQuery.sql as one script. The private course report contains the job evidence.
