ALTER TABLE shipments ADD COLUMN customer_name text;
UPDATE shipments s SET customer_name = c.name FROM customers c WHERE c.id = s.customer_id;
