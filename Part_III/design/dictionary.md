# Logical schema

Each parent points to its dependent rows. PK marks primary key components. FK targets reference the parent id.

## account
- PK id INTEGER
- company TEXT required
- name TEXT required
- address TEXT required

## alias
- PK id INTEGER
- account INTEGER required
- source TEXT
- original TEXT required
- FK account to account

## hierarchy
- PK child INTEGER required
- PK parent INTEGER required
- PK kind TEXT required
- FK parent to account
- FK child to account

## billing
- PK id INTEGER
- address TEXT required

## administrator
- PK id INTEGER
- name TEXT required

## service
- PK account INTEGER required
- PK billing INTEGER required
- PK admin INTEGER required
- PK line TEXT required
- PK class TEXT required
- FK admin to administrator
- FK billing to billing
- FK account to account

## customer
- PK id INTEGER
- name TEXT required
- kind TEXT required

## membership
- PK account INTEGER required
- PK customer INTEGER required
- PK start TEXT required
- end TEXT
- FK customer to customer
- FK account to account

## kin
- PK person INTEGER required
- PK relative INTEGER required
- PK role TEXT required
- FK relative to customer
- FK person to customer

## associate
- PK id INTEGER
- name TEXT required

## link
- PK agent INTEGER required
- PK other INTEGER required
- PK role TEXT required
- FK other to associate
- FK agent to associate

## heir
- PK agent INTEGER required
- PK customer INTEGER required
- FK customer to customer
- FK agent to associate

## writing
- PK id INTEGER
- agent INTEGER required
- state TEXT
- license TEXT
- FK agent to associate

## manager
- PK id INTEGER
- writing INTEGER required
- sit TEXT required
- FK writing to writing

## upline
- PK manager INTEGER required
- PK level TEXT required
- agent INTEGER
- FK agent to associate
- FK manager to manager

## assignment
- PK account INTEGER required
- PK manager INTEGER required
- PK role TEXT required
- FK manager to manager
- FK account to account

## product
- PK id INTEGER
- name TEXT required

## contract
- PK id INTEGER
- product INTEGER required
- issued TEXT
- quote INTEGER
- FK quote to quote
- FK product to product

## party
- PK contract INTEGER required
- PK customer INTEGER required
- PK role TEXT required
- FK customer to customer
- FK contract to contract

## benefit
- PK id INTEGER
- contract INTEGER required
- name TEXT required
- FK contract to contract

## covered
- PK benefit INTEGER required
- PK customer INTEGER required
- FK customer to customer
- FK benefit to benefit

## premium
- PK id INTEGER
- benefit INTEGER required
- manager INTEGER required
- period TEXT required
- cents INTEGER required
- territory TEXT required
- FK manager to manager
- FK benefit to benefit

## production
- PK territory TEXT required
- district TEXT required
- region TEXT required
- state_operation TEXT required

## employment_policy
- PK contract INTEGER
- account INTEGER required
- customer INTEGER required
- start TEXT required
- FK customer to customer
- FK account to account

## alias_detail
- PK alias INTEGER
- line TEXT required
- raw_record TEXT required
- FK alias to alias

## dataset
- PK id INTEGER
- title TEXT required
- origin TEXT required
- endpoint TEXT required

## asset
- PK id INTEGER
- dataset INTEGER required
- path TEXT required
- format TEXT required
- digest TEXT required
- bytes INTEGER required
- FK dataset to dataset

## lineage
- PK parent INTEGER required
- PK child INTEGER required
- method TEXT required
- FK child to asset
- FK parent to asset

## observation
- PK asset INTEGER required
- PK record INTEGER required
- bmi REAL required
- bp REAL required
- progression REAL required
- partition_name TEXT required
- FK asset to asset

## product_dataset
- PK product INTEGER required
- PK dataset INTEGER required
- purpose TEXT required
- FK dataset to dataset
- FK product to product

## model_run
- PK id INTEGER
- asset INTEGER required
- digest TEXT required
- n INTEGER required
- mae REAL required
- baseline REAL required
- r2 REAL required
- parameters TEXT required
- FK asset to asset

## insight
- PK id INTEGER
- run INTEGER required
- product INTEGER required
- score REAL required
- action TEXT required
- FK product to product
- FK run to model_run

## rate
- PK id INTEGER
- product INTEGER required
- effective TEXT required
- cents INTEGER required
- FK product to product

## quote
- PK id INTEGER
- customer INTEGER required
- rate INTEGER required
- insight INTEGER required
- status TEXT required
- created TEXT required
- FK insight to insight
- FK rate to rate
- FK customer to customer

## task
- PK id INTEGER
- contract INTEGER required
- action TEXT required
- FK contract to contract

Additional keys: employment_policy.contract references contract.id. The (account, customer, start) triple references membership. premium.territory references production.territory.
