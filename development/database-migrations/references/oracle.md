# Oracle

These rules apply to Oracle 19c and later.

## Types

- Generated key: `NUMBER(19) GENERATED ALWAYS AS IDENTITY`, or `RAW(16)` for a UUID. Never a
  sequence with a trigger. When the order of the ids must follow the order of the inserts, add
  `(ORDER)`. Without it, each RAC instance caches its own range of ids.
- Point in time: `TIMESTAMP WITH TIME ZONE`. Never `DATE` or `TIMESTAMP` for a point in time:
  they have no time zone. Do not use `TIMESTAMP WITH LOCAL TIME ZONE`: its value depends on the
  session.
- Text: `VARCHAR2(n CHAR)`. `CHAR` makes `n` count characters, not bytes. The column still holds
  at most 4000 bytes, unless `MAX_STRING_SIZE` is `EXTENDED`. In `AL32UTF8`, a character takes
  up to 4 bytes. Use `CLOB` for longer text. Never `VARCHAR` or `LONG`.
- Oracle stores an empty string as `NULL`. A `NOT NULL` column rejects `''`.
- Boolean: `NUMBER(1)` with `CHECK (col IN (0, 1))`. Use `BOOLEAN` only when each database is
  Oracle 23ai or later.

## Syntax

- Write `DEFAULT` before `NOT NULL`: `status VARCHAR2(16 CHAR) DEFAULT 'NEW' NOT NULL`. The
  other order fails.

## Flyway

- Flyway quotes the names in its configuration. Write the history table (`table`) and the schema
  (`default-schema`, `schemas`) in uppercase. A lowercase name becomes a quoted lowercase name, or
  fails with `ORA-01918`.

## Transactions

- Each DDL statement commits. A migration that fails halfway stays partly applied, and Flyway
  cannot roll it back. Keep few DDL statements in each migration. After a failure, tell the user
  which statements the migration applied. Do not change the database yourself.

## Compatible changes

- To make an existing column `NOT NULL`: backfill, add
  `CONSTRAINT ck_<table>_<column>_not_null CHECK (col IS NOT NULL) ENABLE NOVALIDATE`, then
  `MODIFY CONSTRAINT ck_<table>_<column>_not_null ENABLE VALIDATE`. The validation does not
  block writes.
- Create an index on a large table with `CREATE INDEX ... ONLINE` (Enterprise Edition).
