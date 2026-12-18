---
name: hex-architecture
description: >
  Rules for hexagonal (ports and adapters) architecture, clean architecture, and DDD. Use when you
  design, plan, write, refactor, or review code in such a project: when you place a class in a
  layer or package, or add a port, adapter, aggregate, or domain event. For general design
  quality, use `software-design`.
---

# Hexagonal architecture

Apply these rules when you write code. Reviews use the same rules.

## Hexagonal and clean architecture
- **Dependency Rule**: source code dependencies point only inward: infrastructure → application
  → domain. Exception: the application layer can use frameworks for cross-cutting concerns, for
  example dependency injection and transactions.
- **Domain layer**: the entities, with the enterprise business rules. No framework imports.
  Exception: JPA and Bean Validation annotations, and see Conformist. Entities enforce their
  invariants in code, not only with annotations.
- **Application layer**: the use cases, with the application business rules, and the ports. The
  use cases implement the inbound ports.
- **Infrastructure layer**: the adapters to the web, the database, messaging, and external
  systems. No business logic. Driving adapters, for example REST controllers, call inbound ports.
  Driven adapters, for example repositories, implement outbound ports.
- **Boundary data**: inbound ports use records, not entities or framework types. Use cases use
  entities inside. Adapters map to framework types. Exception: see Conformist.
- **Testable core**: unit tests of the domain and the application run without external
  infrastructure or a framework container.
- **Dependency injection**: classes do not create or look up their dependencies. A dependency
  injection framework or the outermost layer wires them.
- **Layer packages**: each feature package holds its own layer packages. No top-level layer
  packages (Common Closure Principle).

## DDD principles
- **Bounded contexts**: each context has its own module or package. Contexts communicate through
  integration events or published interfaces, never through a shared database or each other's
  domain classes.
- **Aggregate boundaries**: related entities are in one aggregate. The root is the entry point.
  Refer to another aggregate by the id of its root, not by an object reference.
- **One aggregate per transaction**: a transaction changes one aggregate. Other aggregates react
  to its domain events (eventual consistency).
- **Domain events**: aggregates emit them, not the application layer.
- **Ubiquitous language**: the code uses the same terms everywhere.
- **Conformist**: a bounded context can adopt a published language. Record this decision in an
  ADR. Its types can then appear in the domain and in the ports.
