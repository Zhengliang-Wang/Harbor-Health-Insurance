PRAGMA foreign_keys=ON;
CREATE TABLE account(id INTEGER PRIMARY KEY,company TEXT NOT NULL,name TEXT NOT NULL,address TEXT NOT NULL,UNIQUE(company,name,address));
CREATE TABLE alias(id INTEGER PRIMARY KEY,account INTEGER NOT NULL REFERENCES account,source TEXT,original TEXT NOT NULL);
CREATE TABLE hierarchy(child INTEGER NOT NULL REFERENCES account,parent INTEGER NOT NULL REFERENCES account,kind TEXT NOT NULL,PRIMARY KEY(child,parent,kind),CHECK(child<>parent));
CREATE TABLE billing(id INTEGER PRIMARY KEY,address TEXT NOT NULL);
CREATE TABLE administrator(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE service(account INTEGER REFERENCES account,billing INTEGER REFERENCES billing,admin INTEGER REFERENCES administrator,line TEXT,class TEXT NOT NULL,PRIMARY KEY(account,billing,admin,line,class)) WITHOUT ROWID;
CREATE TABLE customer(id INTEGER PRIMARY KEY,name TEXT NOT NULL,kind TEXT NOT NULL DEFAULT 'Person');
CREATE TABLE membership(account INTEGER NOT NULL REFERENCES account,customer INTEGER NOT NULL REFERENCES customer,start TEXT NOT NULL,end TEXT,PRIMARY KEY(account,customer,start),CHECK(end IS NULL OR end>=start));
CREATE TABLE kin(person INTEGER REFERENCES customer,relative INTEGER REFERENCES customer,role TEXT NOT NULL,PRIMARY KEY(person,relative,role)) WITHOUT ROWID;
CREATE TABLE associate(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE link(agent INTEGER REFERENCES associate,other INTEGER REFERENCES associate,role TEXT NOT NULL,PRIMARY KEY(agent,other,role)) WITHOUT ROWID;
CREATE TABLE heir(agent INTEGER REFERENCES associate,customer INTEGER REFERENCES customer,PRIMARY KEY(agent,customer)) WITHOUT ROWID;
CREATE TABLE writing(id INTEGER PRIMARY KEY,agent INTEGER NOT NULL REFERENCES associate,state TEXT,license TEXT);
CREATE TABLE manager(id INTEGER PRIMARY KEY,writing INTEGER NOT NULL REFERENCES writing,sit TEXT NOT NULL,UNIQUE(writing,sit));
CREATE TABLE upline(manager INTEGER REFERENCES manager,level TEXT,agent INTEGER REFERENCES associate,PRIMARY KEY(manager,level)) WITHOUT ROWID;
CREATE TABLE assignment(account INTEGER REFERENCES account,manager INTEGER REFERENCES manager,role TEXT NOT NULL,PRIMARY KEY(account,manager,role)) WITHOUT ROWID;
CREATE TABLE product(id INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL);
CREATE TABLE contract(id INTEGER PRIMARY KEY,product INTEGER NOT NULL REFERENCES product,issued TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE party(contract INTEGER REFERENCES contract,customer INTEGER REFERENCES customer,role TEXT NOT NULL,PRIMARY KEY(contract,customer,role)) WITHOUT ROWID;
CREATE TABLE benefit(id INTEGER PRIMARY KEY,contract INTEGER NOT NULL REFERENCES contract,name TEXT NOT NULL);
CREATE TABLE covered(benefit INTEGER REFERENCES benefit,customer INTEGER REFERENCES customer,PRIMARY KEY(benefit,customer)) WITHOUT ROWID;
CREATE TABLE premium(id INTEGER PRIMARY KEY,benefit INTEGER NOT NULL REFERENCES benefit,manager INTEGER NOT NULL REFERENCES manager,period TEXT NOT NULL,cents INTEGER NOT NULL CHECK(cents>0),territory TEXT NOT NULL REFERENCES production(territory),UNIQUE(benefit,period));
CREATE TABLE production(territory TEXT PRIMARY KEY NOT NULL, district TEXT NOT NULL, region TEXT NOT NULL, state_operation TEXT NOT NULL);
CREATE TABLE employment_policy(contract INTEGER PRIMARY KEY REFERENCES contract, account INTEGER NOT NULL REFERENCES account, customer INTEGER NOT NULL REFERENCES customer,start TEXT NOT NULL, FOREIGN KEY(account,customer,start) REFERENCES membership(account,customer,start));
CREATE TABLE alias_detail(alias INTEGER PRIMARY KEY REFERENCES alias, line TEXT NOT NULL, raw_record TEXT NOT NULL);
CREATE VIEW commissions AS SELECT p.id AS premium_id, p.cents, w.agent AS writer,m.sit,u.level,u.agent AS supervisor FROM premium p JOIN manager m ON p.manager=m.id JOIN writing w ON w.id=m.writing JOIN upline u ON u.manager=m.id;
CREATE VIEW production_credit AS SELECT p.id AS premium_id,p.cents,g.* FROM premium p JOIN production g ON p.territory=g.territory;

-- Part II. Research observations have no insurance customer key.
CREATE TABLE dataset(id INTEGER PRIMARY KEY, title TEXT UNIQUE NOT NULL, origin TEXT NOT NULL, endpoint TEXT NOT NULL);
CREATE TABLE asset(id INTEGER PRIMARY KEY,dataset INTEGER NOT NULL REFERENCES dataset(id),path TEXT UNIQUE NOT NULL,format TEXT NOT NULL CHECK(format IN ('csv','txt')),digest TEXT NOT NULL CHECK(length(digest)=64),bytes INTEGER NOT NULL CHECK(bytes>0));
CREATE TABLE lineage(parent INTEGER REFERENCES asset(id),child INTEGER REFERENCES asset(id),method TEXT NOT NULL,PRIMARY KEY(parent,child),CHECK(parent<>child)) WITHOUT ROWID;
CREATE TABLE observation(asset INTEGER REFERENCES asset(id),record INTEGER CHECK(record>=0),bmi REAL NOT NULL CHECK(bmi>0),bp REAL NOT NULL CHECK(bp>0),progression REAL NOT NULL CHECK(progression>0),partition_name TEXT NOT NULL CHECK(partition_name IN ('initial','later','holdout')),PRIMARY KEY(asset,record)) WITHOUT ROWID;
CREATE TABLE product_dataset(product INTEGER REFERENCES product(id),dataset INTEGER REFERENCES dataset(id),purpose TEXT NOT NULL,PRIMARY KEY(product,dataset)) WITHOUT ROWID;
CREATE INDEX asset_dataset ON asset(dataset);
CREATE INDEX observation_partition ON observation(partition_name,asset);
CREATE INDEX reverse_lineage ON lineage(child);
CREATE INDEX member_history ON membership(customer,start);
CREATE INDEX contract_benefits ON benefit(contract);
CREATE VIEW product_evidence AS SELECT p.name,d.title,pd.purpose,a.path,a.digest FROM product p JOIN product_dataset pd ON pd.product=p.id JOIN dataset d ON d.id=pd.dataset JOIN asset a ON a.dataset=d.id;
-- Part III. Retain a frozen training run and the service decision it produced.
CREATE TABLE model_run(id INTEGER PRIMARY KEY,asset INTEGER NOT NULL REFERENCES asset(id),digest TEXT NOT NULL,n INTEGER NOT NULL CHECK(n>0),mae REAL NOT NULL,baseline REAL NOT NULL,r2 REAL NOT NULL,parameters TEXT NOT NULL,UNIQUE(asset,digest,n));
CREATE TABLE insight(id INTEGER PRIMARY KEY,run INTEGER NOT NULL REFERENCES model_run(id),product INTEGER NOT NULL REFERENCES product(id),score REAL NOT NULL,action TEXT NOT NULL,UNIQUE(run,product));
CREATE INDEX latest_insight ON insight(product,run DESC);
CREATE TABLE rate(id INTEGER PRIMARY KEY,product INTEGER NOT NULL REFERENCES product(id),effective TEXT NOT NULL,cents INTEGER NOT NULL CHECK(cents>0),UNIQUE(product,effective));
CREATE TABLE quote(id INTEGER PRIMARY KEY,customer INTEGER NOT NULL REFERENCES customer(id),rate INTEGER NOT NULL REFERENCES rate(id),insight INTEGER NOT NULL REFERENCES insight(id),status TEXT NOT NULL CHECK(status IN ('Requested','Offered','Issued')),created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE INDEX open_work ON quote(status,id DESC);
CREATE INDEX customer_quotes ON quote(customer,id DESC);
ALTER TABLE contract ADD COLUMN quote INTEGER REFERENCES quote(id);
CREATE UNIQUE INDEX issued_once ON contract(quote) WHERE quote IS NOT NULL;
CREATE TABLE task(id INTEGER PRIMARY KEY,contract INTEGER UNIQUE NOT NULL REFERENCES contract(id),action TEXT NOT NULL);
CREATE TRIGGER product_match BEFORE INSERT ON quote
WHEN (SELECT product FROM rate WHERE id=NEW.rate)<>(SELECT product FROM insight WHERE id=NEW.insight)
BEGIN SELECT RAISE(ABORT,'Different products'); END;
CREATE TRIGGER issue_guard BEFORE INSERT ON contract WHEN NEW.quote IS NOT NULL AND NOT EXISTS
(SELECT 1 FROM quote q JOIN rate r ON r.id=q.rate WHERE q.id=NEW.quote AND q.status='Offered' AND r.product=NEW.product)
BEGIN SELECT RAISE(ABORT,'Offer required'); END;
