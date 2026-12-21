# SQL Server

## Types

- Generated key: `BIGINT IDENTITY(1, 1)`, or `UNIQUEIDENTIFIER` for a UUID. A random
  `UNIQUEIDENTIFIER` fragments a clustered index. Declare it `PRIMARY KEY NONCLUSTERED`.
- Point in time: `DATETIMEOFFSET`. Never `DATETIME` or `SMALLDATETIME`.
- Text: `NVARCHAR(n)` for a length limit of the domain, or for a column that you index.
  `NVARCHAR(MAX)` otherwise. Never `TEXT` or `NTEXT`: they are deprecated.
- Use `NVARCHAR`, not `VARCHAR`. The JDBC driver sends strings as `NVARCHAR` by default. On a
  `VARCHAR` column, the comparison needs `CONVERT_IMPLICIT`, and the index seek is lost.
- Exact comparison (keys, ids, tokens): add `COLLATE Latin1_General_100_BIN2`. The default
  collation ignores case. Each collation ignores trailing spaces, so reject them in the
  application.
- Columns that a join or a comparison relates must have the same collation. Otherwise the
  comparison needs `CONVERT_IMPLICIT`, and the index seek is lost.

## Names

- SQL Server names a default constraint for you, with a random suffix. Name it:
  `CONSTRAINT df_<table>_<column> DEFAULT ...`. Otherwise a later migration cannot drop it by
  name.

## Compatible changes

- To make an existing column `NOT NULL`: backfill, then
  `ALTER TABLE t ALTER COLUMN col <type> NOT NULL`. Repeat the full type. `ALTER COLUMN` scans
  the table under a schema modification lock.
- Create an index on a large table with `WITH (ONLINE = ON)` (Enterprise Edition and Azure SQL).

## Indexes

- An index key holds at most 900 bytes in a clustered index, and 1700 bytes in a nonclustered
  index. An `NVARCHAR` character takes 2 bytes. An index key cannot be `NVARCHAR(MAX)`.
