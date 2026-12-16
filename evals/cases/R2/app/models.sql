CREATE TABLE customers(id integer primary key, title text not null, address text not null);
CREATE TABLE invoices(
  id integer primary key, customer_id integer not null, amount_cents integer not null,
  billed_title text not null, billed_address text not null
);
CREATE TABLE tax_outbox(
  id integer primary key, invoice_id integer not null unique, sent_at text
);
