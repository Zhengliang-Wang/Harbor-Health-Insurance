EXPLAIN QUERY PLAN SELECT * FROM insight WHERE product=1 ORDER BY run DESC LIMIT 1;
EXPLAIN QUERY PLAN SELECT id FROM quote WHERE status='Requested' ORDER BY id DESC;
EXPLAIN QUERY PLAN SELECT record FROM observation WHERE partition_name='initial';
