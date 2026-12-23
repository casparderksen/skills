---
name: database-migrations
description: >
  Rules for database schema migrations with Flyway and hand-written SQL DDL: versions, compatible
  changes, names, column types, constraints, indexes, and the ORM schema setting. Use when you
  write, change, or review a migration (`db/migration/V*.sql`), a `CREATE TABLE`, `ALTER TABLE`,
  or `CREATE INDEX`, or the Flyway or ORM schema configuration. Use when a change to an entity or
  a record needs a new table, column, or constraint. Has dialect rules for PostgreSQL, Oracle,
  SQL Server, and MySQL.
---

# Database migrations

## Dialect

Find the production DBMS: the JDBC URL, the driver dependency, or the Testcontainers image.
Then read its reference:

- PostgreSQL: `references/postgresql.md`
- Oracle: `references/oracle.md`
- SQL Server: `references/sql-server.md`
- MySQL: `references/mysql.md`

For another DBMS, apply only the rules in this file.

## Source of the schema

- The migrations are the only source of the schema. A schema change starts in a migration. Then
  the entity or record follows.
- The ORM never creates or updates the schema, in any profile. Set the strategy explicitly to
  `validate`: Quarkus `quarkus.hibernate-orm.schema-management.strategy`, Spring
  `spring.jpa.hibernate.ddl-auto`. If it is not set, Quarkus Dev Services use `drop-and-create`.
- Do not put schema details in JPA annotations: `length`, `nullable`, `unique`,
  `columnDefinition`, `@Index`, `@UniqueConstraint`. Only schema generation reads them, so they
  are an unchecked second copy. With Bean Validation, mark a required value `@NotNull`.
  Exception: keep `nullable = false` on the `@JoinColumn` of a unidirectional `@OneToMany`.
  Without it, Hibernate inserts the child with a null foreign key.
- Write DDL for the production DBMS. Tests run against the same DBMS and version
  (Testcontainers or Dev Services).
- Only the dev profile may use H2, with its own migration set. Change it in the same commit as
  the production set. No other profile uses H2.

## Versions

- Use the version scheme of the project: sequential (`V12__order_add_tracking_number.sql`) or
  timestamp (`V202612211430__order_add_tracking_number.sql`). If the project has no migrations
  yet, ask the user.
- Before the first release, keep one initial migration script. Merge each schema change into it.
- After the first release: one change per migration.
- Never edit, renumber, or delete a released migration. Flyway compares checksums and fails. Fix
  a released migration with a new migration.
- Give an unreleased migration a new version when another branch merges the same version first.
- Never enable Flyway `clean` outside tests.

## Compatible changes

The old and the new application version run on the same schema during a deployment.

- In a major version, migrations only add: tables, columns, and indexes. Never drop or rename.
- Add a column to an existing table as nullable, or with a constant default.
- To rename or remove: add the new structure, write to both, backfill, read from the new one.
  Drop the old structure in the next major version.
- To make an existing column `NOT NULL`: backfill first. Then follow the reference of the DBMS.
- Create an index on a large table without a lock on writes. The reference of the DBMS shows
  how.

## Names

- Tables and columns: lowercase `snake_case`, never quoted. Tables: plural nouns (`orders`,
  `order_items`). Primary key column: `id`. Foreign key column: `<singular_table>_id`.
- Name each constraint and index: `pk_<table>`, `uq_<table>_<columns>`, `fk_<table>_<column>`,
  `ck_<table>_<rule>`, `ix_<table>_<columns>`. Error messages show the name. Keep names under 64
  characters.

## Types

- Use the types in the reference of the DBMS.
- Point in time: a type with a time zone, or values in UTC. Never local time.
- Money and exact decimals: a fixed-point decimal type. Never a floating-point type.
- Closed set of values: a text column with `CHECK (col IN (...))` of the Java enum `name()`
  values. Never the ordinal. Never a native `ENUM` type.
- Keys, ids, and tokens compare exactly. Where the default collation ignores case, give these
  columns a binary collation. The reference of the DBMS names it.

## Constraints and indexes

- Each domain invariant that SQL can express is a constraint: `NOT NULL`, `CHECK`, `UNIQUE`, or
  `FOREIGN KEY`.
- Index each foreign key column. Most DBMSs do not index it for you.
- Index each column that a query filters or sorts on, in the migration of that query.
