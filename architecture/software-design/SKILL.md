---
name: software-design
description: >
  Design quality rules for code in all languages: cohesion, coupling, deep modules, SOLID,
  package principles, readability, testability, and security. Use when you design, plan,
  specify, write, refactor, or review code, or decide the structure of modules, packages,
  classes, or interfaces. For hexagonal architecture, layering, and DDD, use `hex-architecture`.
  Language idioms are in the language skill, for example `java`.
---

# Software design

Apply these rules when you write code, so that quality is built in. Reviews use the same rules.
A module is code with an interface and an implementation: a class, a package, or a build module.

## Design

### SOLID principles
Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency
Inversion.

### Coupling and cohesion
- **High cohesion**: the elements of a module belong together.
- **Low coupling**: modules depend on few other modules, and only through their interfaces.
- **Leaky abstractions** (information hiding): abstractions hide implementation details.
  Internals are not visible when they must not be.
- **Law of Demeter**: a method calls only its own object, its parameters, and the objects that it
  creates. Avoid message chains (`a.getB().getC().run()`) and feature envy (a method that uses
  more data of another class than of its own).
- **Package cohesion** (Common Closure Principle): packages group code first by feature, not first
  by layer. Classes that change together are in one package.
- **Circular dependencies** (Acyclic Dependencies Principle): none between packages or bounded
  contexts.
- **Stable dependencies** (Stable Dependencies Principle): a module that is hard to change does
  not depend on a module that changes often.
- **Deep modules** (Ousterhout, A Philosophy of Software Design): a module hides much behavior
  behind a small interface. Avoid shallow modules: modules whose interface is almost as complex as
  their implementation. Avoid pass-through methods and classes: they only forward calls.
- **Locality**: one concept is in one module. To understand it, you do not jump between many small
  modules.

### Other architecture concerns
- **Testability**: you can test units in isolation.
- **No god classes** (God Object anti-pattern): no class has too many responsibilities.
- **Composition over inheritance**: use composition instead of inheritance if possible.
- **Role interfaces**: an interface tells what its clients need. Avoid header interfaces, which
  only copy the public methods of one class, for example `FooService` with only `FooServiceImpl`.
  Depend on an interface only for a port, a role that the client defines, or several
  implementations. Otherwise depend on the class.

## Code

### Readability
- **Variable names**: clear names that show the intent.
- **Self-documenting code**: clear names instead of inline comments. Comments tell **why**, never
  **what**.
- **No magic values** (Magic Number smell): define named constants.
- **Consistent terms**: one name for one concept everywhere: the term of the glossary.
- **Consistent level of abstraction** (Single Level of Abstraction Principle): the statements in a
  method have a similar level of detail.

### Structure
- **One purpose per method**: a method does one thing.
- **No long procedural blocks**: split methods with more than 20–30 lines.
- **Early returns** (guard clauses): exit conditions are at the top, to reduce nesting.
- **No deep nesting**: refactor code with 3 or more levels.
- **Few parameters** (Long Parameter List smell): 4 parameters at most. For more, use a parameter
  object or a value type. A parameter object has 4 fields at most. If it needs more, split it.
- **No boolean parameters** (Flag Argument smell): use an enum or two methods.

### Duplication and abstractions
- **Code duplication** (DRY): extract repeated logic.
- **Missing abstractions** (Rule of Three): a pattern that repeats shows a missing abstraction.
  Extract it.
- **Over-abstraction** (YAGNI): abstractions that are used only once add complexity.
- **Primitive obsession**: too much use of primitive types or strings, not domain types.

### Edge cases and error handling
- **Empty collections**: handled correctly.
- **Boundary conditions**: checked for off-by-one errors.
- **Logging**: structured, with correct levels, and not too verbose.

### Security
- **Input validation** (CWE-20): validate external input where it enters the system.
- **Injection** (OWASP Top 10, CWE-89): queries and commands use parameters, not string
  concatenation: SQL, JPQL, LDAP, and operating system commands.
- **Secrets** (CWE-798): no passwords, keys, or tokens in the code or in the configuration in the
  repository.
- **Deserialization** (CWE-502): no native deserialization, for example Java serialization, of
  data that is not trusted.

### Test quality
- **Behavior**: tests check behavior, not implementation details.
- **Isolation** (FIRST principles): tests do not depend on other tests or on the run order. Tests
  are not flaky.
- **Test access**: tests use the non-private methods of a class, not private methods through
  reflection. Do not widen visibility only for tests.
- **One fact per test**: each fact has one test. No second test asserts the same fact. Split a
  test that asserts several facts.
