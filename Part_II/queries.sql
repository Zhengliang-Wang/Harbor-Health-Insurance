-- Research assets for the Health product
SELECT title, purpose, path FROM product_evidence WHERE name='Health' ORDER BY title,path;
-- Evidence for each derived file
SELECT p.path AS input, l.method, c.path AS output
FROM lineage l JOIN asset p ON l.parent=p.id JOIN asset c ON l.child=c.id ORDER BY l.child,l.parent;
-- Partition audit. No disease predictions are computed.
SELECT partition_name, count(*) AS rows, count(DISTINCT record) AS unique_records FROM observation GROUP BY partition_name;
EXPLAIN QUERY PLAN SELECT start,end FROM membership WHERE customer=1 ORDER BY start;
EXPLAIN QUERY PLAN SELECT record FROM observation WHERE partition_name='initial';
PRAGMA foreign_key_check;
PRAGMA integrity_check;
