# PostgreSQL

## Types

- Generated key: `BIGINT GENERATED ALWAYS AS IDENTITY`, or `UUID`. Never `serial`.
- Point in time: `TIMESTAMPTZ`. Never `TIMESTAMP` without a time zone. Date only: `DATE`.
- Money and exact decimals: `NUMERIC(p, s)`. Never `money`, `REAL`, or `DOUBLE PRECISION`.
- Text: `TEXT`. Use `VARCHAR(n)` only for a length limit of the domain. Text cannot hold the
  character NUL (`0x00`). Store such data as `BYTEA`, or encode it.
- Do not use a PostgreSQL `ENUM` type: you cannot remove its values.

## Names

- PostgreSQL silently truncates a name longer than 63 bytes. Two long names can then collide.

## Compatible changes

- To make an existing column `NOT NULL`: backfill, add `CHECK (col IS NOT NULL) NOT VALID`,
  then `VALIDATE CONSTRAINT`, then `SET NOT NULL` (PostgreSQL 12+ skips the full scan).
- Create an index on a large table with `CREATE INDEX CONCURRENTLY`, alone in its migration. It
  cannot run in a transaction. After a failure, an `INVALID` index stays. Tell the user. Do not
  change the database yourself.

## Indexes

- A query that reads a small subset of the rows by status gets a partial index:
  `CREATE INDEX ix_orders_open ON orders (id) WHERE status <> 'CLOSED'`. The query must repeat
  the `WHERE` condition of the index.
