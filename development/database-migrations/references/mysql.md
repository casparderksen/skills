# MySQL

These rules apply to MySQL 8.0+ with InnoDB.

## Types

- Generated key: `BIGINT AUTO_INCREMENT`, or `BINARY(16)` for a UUID. A random UUID fragments
  the clustered primary key. Use a time-ordered UUID (version 7).
- Point in time: `DATETIME(6)` with values in UTC. Set `hibernate.jdbc.time_zone` to `UTC`. Never
  `TIMESTAMP`: it ends in 2038.
- Text: `VARCHAR(n)` for a length limit of the domain, or for a column that you index.
  `TEXT` holds only 64 KiB. Use `LONGTEXT` for a payload or a document.
- Character set: declare `DEFAULT CHARSET=utf8mb4` on each table, not the server default. Never
  `utf8` or `utf8mb3`: they cannot store all Unicode characters.
- Exact comparison (keys, ids, tokens): add `COLLATE utf8mb4_0900_bin`. The default collation
  ignores case and accents.

## Transactions

- Each DDL statement commits, so Flyway cannot roll back a migration that fails halfway. Keep
  few DDL statements in each migration. After a failure, tell the user which statements applied.
  Do not change the database yourself.

## Compatible changes

- To make an existing column `NOT NULL`: backfill, then `ALTER TABLE t MODIFY col <type> NOT
  NULL`. Repeat the full column definition: `MODIFY` removes each attribute that you leave out,
  such as the default.
- Create an index on a large table with `ALGORITHM=INPLACE, LOCK=NONE`: MySQL then fails rather
  than lock writes.

## Indexes

- An index key holds at most 3072 bytes. A `utf8mb4` character takes up to 4 bytes.
