-- A1 Invoice routing | expected [('AH', 2, 1, 1), ('FSA', 2, 1, 1), ('Life', 2, 1, 1)]
select line,count(distinct class),count(distinct billing),count(distinct admin) from service where account=6 group by line order by line;

-- A2 Separate boxes and staff | expected [(3, 3)]
select count(distinct billing),count(distinct admin) from service where account=6;

-- A3 Shared address and administrator | expected [(3,)]
select count(distinct account) from service where billing=4 and admin=1;

-- A4 Church hierarchy | expected [(3, 4, 'GroupMaster'), (3, 5, 'Flex'), (8, 4, 'GroupMaster')]
select * from hierarchy order by child,parent;

-- A5 Job overlap and switch | expected [('2025-11', 1, 1), ('2026-03', 1, 0), ('2026-06', 0, 1)]
with dates(d) as (values('2025-11'),('2026-03'),('2026-06')) select d,sum(account=9),sum(account=12) from dates join membership on start<=d and (end is null or end>=d) where customer=1 group by d order by d;

-- A6 Retained policy | expected [(5, '2025-01', '2026-06')]
select e.contract,e.start,m.start from employment_policy e join membership m using(account,customer) where m.end is null;

-- A7 Consolidation | expected [(1, 3, 4, 3)]
select count(distinct account),count(distinct source),count(*),count(distinct raw_record) from alias join alias_detail on alias.id=alias_detail.alias;

-- A8 Company identity | expected [('CO',), ('NY',)]
select company from account where name='XYZ Corp' order by company;

-- B1 Account assignments | expected [(4, 4)]
select count(distinct role),count(distinct manager) from assignment where account=1;

-- B2 Multiple accounts | expected [(2,)]
select count(*) from assignment where manager=1;

-- B3 State and sit | expected [('AL', '0'), ('AL', 'A'), ('GA', '0')]
select state,sit from writing w join manager m on m.writing=w.id where agent=6 order by state,sit;

-- B4 Reporting paths | expected [(4, 'Cliff'), (4, 'Rob'), (4, 'David'), (4, 'Gerald'), (6, 'Jim'), (6, 'Ken'), (6, 'Pat'), (6, 'Gerald')]
select manager,name from upline join associate on agent=id where manager in (4,6) order by manager,level;

-- B5 Commission and production | expected [('A', 5, 'AL', 'South')]
select sit,supervisor,territory,district from commissions join production_credit using(premium_id) where premium_id=7 and level='DSC';

-- B6 No production inflation | expected [(7, 60000)]
select count(*),sum(cents) from production_credit;

-- B7 Peer roles | expected [('Broker',), ('Recruiter',)]
select role from link order by role;

-- C1 Annual premium history | expected [('2023', 'John', 1, 10000), ('2024', 'Luis', 2, 15000), ('2025', 'Adi', 3, 23000)]
select period,a.name,count(*),sum(p.cents) from premium p join benefit b on p.benefit=b.id join manager m on m.id=p.manager join writing w on w.id=m.writing join associate a on a.id=w.agent where b.contract=1 group by period,a.name order by period;

-- C2 Dependents | expected [(1, 1), (2, 1), (3, 2)]
select benefit,count(*) from covered where benefit<=3 group by benefit order by benefit;

-- D1 Owner and payer | expected [('Owner', 'Daddy Warbucks'), ('Payer', 'Warbucks Trust')]
select role,name from party join customer on customer.id=party.customer where contract=2 order by role;

-- D2 Family rider life accident | expected [(4, 8), (4, 9), (5, 8), (6, 6), (7, 8), (7, 9)]
select benefit,customer from covered where benefit between 4 and 7 order by benefit,customer;

-- D3 Household | expected [(6, 8, 'Son'), (8, 9, 'Spouse')]
select person,relative,role from kin where person in (6,8) order by person;

-- D4 Concurrent jobs | expected [(13,), (14,)]
select account from membership where customer=2 and end is null order by account;

-- D5 Commission heirs | expected [(12, 10), (12, 11), (13, 11)]
select * from heir order by agent,customer;

-- Integrity | expected []
pragma foreign_key_check;

-- Database | expected [('ok',)]
pragma integrity_check;