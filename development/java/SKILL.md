---
name: java
description: >
  Java idioms, conventions, and static analysis compliance. Use when you design, specify, write,
  or review Java code, in all contexts: also in brainstorming, specs, and examples in design
  documents or documentation.
---

# Java

## Records

- Use `record` for immutable data carriers: DTOs, value objects, and command or query objects.
- Do not put mutable state or setters in records.
- Use compact constructors only for validation and defensive copies. Do not assign other
  values in them.
- If possible, use records instead of Lombok `@Value` or manual immutable classes.

```java
// Correct
public record CreateOrderCommand(String customerId, List<String> itemIds) {
    public CreateOrderCommand {
        Objects.requireNonNull(customerId, "customerId must not be null"); // defensive null check
        itemIds = List.copyOf(itemIds); // defensive copy of external collection
    }
}
```

## Sealed classes

- Use `sealed` and `permits` for closed type hierarchies, for example result types, domain
  events, and error types.
- To discriminate types only, use `sealed interface` instead of `abstract class` if possible.
- Always handle all permitted subtypes in `switch` expressions. Let the compiler check that the
  `switch` is exhaustive.

## Pattern matching

- Use `instanceof` pattern matching instead of explicit casts.
- Use `switch` expressions, not statements, with pattern matching for sealed hierarchies.
- Never use a `switch` statement if a `switch` expression is sufficient.

## Text blocks

- Always use text blocks for strings with more than one line.
- Align the closing `"""` with the indentation of the content. This controls the leading
  whitespace.
- Do not join text blocks with several `+` operators. Use `String.formatted()`.

## Optional

- Use `Optional` only as a **return type**. Never use `Optional` as a field, a constructor
  parameter, or a method parameter.
- Never call `.get()` without `.isPresent()`. Use `.orElseThrow()`, `.orElse()`, `.map()`, or
  `.ifPresent()`.
- Never call `Optional.of()` on a value that can be null. Use `Optional.ofNullable()`.

## Streams

- To transform collections, use streams instead of imperative loops if possible.
- Move complex lambdas to named methods. Do not write inline code blocks with more than one
  statement.
- Use `Collectors.toUnmodifiableList()` or `toUnmodifiableMap()` for defensive results.
- Do not use lambdas with state, or side effects, in stream operations.
- Nest streams one level at most. Move inner streams to methods.

## `var`

- Use `var` when the right side makes the type obvious, for example constructor calls or
  `List.of()`. This rule also applies to local variables with an interface type:
  `var names = new ArrayList<String>()`.
- Write the type explicitly when the right side is a method call whose return type is not
  obvious.

## Null safety

- Never return `null` from public methods. Return `Optional`, or throw an exception.
- Annotate non-null parameters with `@NonNull` from a standard JSR-305 annotation, or validate
  them with `Objects.requireNonNull`.
- Use `Objects.requireNonNullElse()` instead of ternary null checks if possible.
- Never pass `null` as an argument. Make optional values explicit.

## Immutability

- Make fields `final` by default. Remove `final` only when a field must change.
- Use `List.of()`, `Map.of()`, and `Set.of()` for literals. Never use `new ArrayList<>()` for
  constants.
- Use `List.copyOf()` in constructors that receive external collections.

## Naming

- Classes: a noun or noun phrase in `PascalCase`.
- Methods: a verb or verb phrase in `camelCase`.
- Constants: `UPPER_SNAKE_CASE`.
- Booleans: the prefix `is`, `has`, `can`, or `should`.
- Do not use abbreviations. Exception: abbreviations that all developers know (`id`, `url`,
  `dto`).
- Test class: `<ProductionClass>Test` — `PlaceOrderUseCaseTest`
- Integration test class: `<ProductionClass>IT` — `PlaceOrderIT`.
- Test method: `<method>_<expected>_<scenario>` —
  `processOrder_shouldThrowException_whenNoOrderLines`

## Exception discipline

- Use checked exceptions only at integration boundaries: I/O and external systems.
- Use unchecked exceptions for programming errors and violated invariants.
- Never ignore an exception. Handle it with a clear intent, or throw it again.
- Never catch `Exception` or `Throwable` in business logic.
- Write clear messages. If it is safe, include the value that caused the error.
- Always use try-with-resources for each `AutoCloseable`. This prevents resource leaks.
- When you translate an exception, pass the original exception as the cause. Keep the root
  cause in the chain.

## General

- Do not write `static` utility classes. If possible, use instance methods or injected
  collaborators.
- Do not write `return;` at the end of void methods. Delete it.
- Do not write `if (cond) return true; else return false;`. Write `return cond;`.
- Remove each method parameter that the body does not use. Remove it also from the callers.
- Make classes and members package-private by default. Keep the public API of a package small
  (Effective Java, item 15). Make a type `public` only when code outside the package uses it.
- Use generic types. Do not use raw types.
- Implement `toString`, `equals`, and `hashCode` when they have a meaning for the type.

## Concurrency

- Do not share mutable state between threads. If you must, guard it with a lock or a type from
  `java.util.concurrent`.
- Use the same lock for all access to one shared state (Java Concurrency in Practice).
- Make a class that threads share thread-safe, or document that it is not (Effective Java,
  item 82).

## Unit testing

- Use only AssertJ assertions.
- Chain the assertions on the same object.

## Integration testing

- Integration tests are `*IT` classes. Failsafe runs them.
- Each IT class has `@Tag("integration")`.
- If an IT needs Docker, skip it when Docker is not available:
  `@Testcontainers(disabledWithoutDocker = true)`.
- A verification run reports the IT counts from Failsafe: tests run, failures, errors, and
  skipped. A skipped test is never a pass.
- For Testcontainers image tags, see the `maven` skill.

## Library public API

The public API packages of a library hold only interfaces, records, enums, annotations,
exception classes, and `final` builder classes. Put implementation classes in internal
packages.

## Database migrations (Flyway)

- In a major version, migrations only add to the schema: tables, columns, and indexes. Never
  drop or rename.
- Never renumber or edit a released migration.

## Checkstyle compliance

**Import order**: one block in alphabetical order. Never group by `jakarta`, `java`, `javax`, or
`org`. Sort the whole list.

**Cyclomatic complexity: 10 at most.** Each `if`, `else if`, `for`, `while`, `catch`, `case`,
`&&`, `||`, and `?:` adds 1. If a method has more than 10 branches, move parts into private
helper methods.

**Method length: 20–30 lines as the target, 150 lines as the hard limit.** Checkstyle fails
above 150 lines.

**Do not use `System.out` or `System.err` in production code.** Use a logger. Exception: CLI
entry points that write to stderr on purpose. In this case, put the stream in a local variable
before any anonymous class. Then the reference is not a field access in the class body:
```java
// CLI stderr workaround — 'System.err' not followed by '.' inside anonymous class
java.io.PrintStream err = System.err;
return new System.Logger() {
    public void log(...) { err.println(...); }
};
```

**Variable and parameter names**: `^[a-z][a-zA-Z0-9]+$`, with 2 characters at minimum. Do not
use names with one character (`i`, `e`, `v`) in production code. Use `idx`, `ex`, `val`.

**Braces on each block**: `if`, `else`, `for`, and `while` always use `{}`, also for bodies with
one line.

**No explicit `super()` without arguments.** Checkstyle flags `super();` as unnecessary. Delete
it.

**`@return` Javadoc**: do not end `@return` lines with a period.

## Static analysis compliance

Code must pass Checkstyle, PMD, SpotBugs, and Spotless the first time, in main and test sources.
Fix the root cause first.

- Suppress a warning only with the consent of the user. Exception: SpotBugs remedy 5 in
  `references/spotbugs.md`. Before you suppress a warning, read `references/static-analysis.md`.
- When SpotBugs reports a warning, read `references/spotbugs.md`.
- Call `path.toAbsolutePath().getParent()`, never `path.getParent()`. `getParent()` returns
  `null` for root-relative paths. Check the result for null before you use it.
- Never add entries to `custom-suppressions.xml` or to a SpotBugs `excludeFilterFile`. Never use
  `// spotless:off`.
- Never change the configuration files in `.baseline/`.
- Apply Spotless formatting (`mvn spotless:apply`) once, before you stage the changes. Do not
  apply it during the task.
