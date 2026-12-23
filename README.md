# Harbor Health Insurance

A local insurance policy demonstration. Two quotes keep their own rate and planning version, even when a new delivery of research notes changes staff routing. The data are public research observations and fictional business cases. Use fictional names only. This demonstration shares customer and agent controls on one screen and has no login. Keep the server on localhost.

## Launch
Keep all four part folders and the shared lake together. Extract the archive before running. On Windows with 64-bit Python 3.10–3.12 on PATH, double-click **Part_IV/start.bat**. The first launch installs packages in a private virtual environment. Leave the terminal open. Visit http://127.0.0.1:5050 and stop with Ctrl+C.

On other systems create a virtual environment, activate it, change into Part_IV and run:
```
python -m pip install -r requirements.txt
python app.py
```

## Reproduce the two releases
1. Enter Jordan Lee, select Health and request a quote. Click Agent: offer and Customer: accept. The five case-study contracts precede policy 6.
2. Import 53 records. The desk refits the Part III numeric Ridge model on 353 observations. The 89 evaluation records stay separate.
3. Repeat with Taylor Park and Health. Policy 7 uses the new service task. Both prices remain $142. Health Plus is a separate $211 example.
4. Inspect Part_IV/runtime/desk.db with SQLite. See quote, contract, party, benefit, covered, premium, task, model_run and insight. The latest actions appear in the browser.
5. Run python test_flow.py from Part_IV in the activated environment to test in an isolated database. On Windows use .venv\Scripts\python.exe test_flow.py. The application also checks runtime/source.txt at page load and before new requests. Keep the integer IDs distinct and the supplied sentence syntax. Restart with a clean demonstration by stopping the app and moving the entire runtime folder to a backup location.

## Source map
- Part_I includes the editable Graphviz enterprise design, subject diagrams and isolated case checks.
- Part_II documents the logical schema, hybrid catalog and validation. Run test_lake.py inside that directory.
- Part_III includes the physical snapshot, two model families, exported parameters, holdout predictions, workflow and BigQuery.sql. Run validate.py there. Its optional training environment is separate from Part_IV.
- Part_IV runs the workflow against a new database built from the Part III schema and case fixtures. It replays the two numeric fits rather than modifying the completed research snapshot. Its evidence directory records a local browser run.
- lake contains shared input data and curated features. See raw/diabetes.txt and raw/diagnostic.txt for sources and limitations. The diabetes notes are generated from the scikit-learn diabetes dataset. Wisconsin Diagnostic Breast Cancer (DOI 10.24432/C5DW2B) remains separate. Research rows never identify applicants. The example threshold is for service planning only.

Run each phase from its own folder. The reports and student identifiers are excluded from the public software distribution.
