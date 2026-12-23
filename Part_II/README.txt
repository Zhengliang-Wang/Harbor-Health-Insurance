Harbor Health | Part II
Open design/ER.svg in a browser and zoom. The diagram covers all 30 tables. The five-table extension is illustrated separately in the report. See design/dictionary.md and schema.sql for the keys and constraints.

Open Harbor.db in DB Browser for SQLite. Execute queries.sql one query at a time. This database is ready to inspect. No server or installation of Python packages is required for the checks.

Optional local reproduction (Python 3.10+, run from this directory in a disposable copy)
  python verify.py
  python test_lake.py
The first script exercises Part I on an empty database using the expanded schema. The second regenerates the curated file from the supplied snapshot, tests invalid inputs and compares every table with Harbor.db. See checks.txt for expected output. To save a fresh database, move Harbor.db out of the copy and run python load.py.

The shared ../lake/raw folder holds both source tables, their scikit-learn descriptions and synthetic sentences derived from diabetes.csv. The curated file is an extraction with disjoint partitions. Do not combine the two datasets by record number.
collect.py is optional for source collection only, using scikit-learn 1.8.0 and NumPy in a separate compatible environment. It rewrites the raw snapshot. build.py is optional for regenerating the diagram with Graphviz.
The implementation runs locally. No cloud account is required.
