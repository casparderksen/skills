---
name: java
description: >
  Java idioms, conventions, and static analysis compliance. Use when you design, specify, write,
  or review Java code, in all contexts: also in brainstorming, specs, and examples in design
  documents or documentation.
---

# Java

## Java version

- Write code for Java 25, or for the release that the build sets
  (`maven.compiler.release`).
- Use only final language features and APIs. Never use preview features or
  `--enable-preview`.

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
- Deconstruct records with record patterns: `case Circle(var radius) -> ...`. Use `when` for
  guards.
- Name an unused variable or pattern `_`: `catch (IOException _)`, `case Square _ -> ...`.

## Text blocks

- Always use text blocks for strings with more than one line.
- Align the closing `"""` with the indentation of the content. This controls the leading
  whitespace.
- Do not join text blocks with several `+` operators. Use `String.formatted()`.

## Optional

- Use `Optional` only as a **return type**. Never use `Optional` as a field, a constructor
  parameter, or a method parameter.
- Never call `Optional.get()`, and never pair `isPresent()` with `get()`. Use `orElseThrow()` if
  absence is a bug, `orElse()` or `orElseGet()` for a default, else `map()` or
  `ifPresentOrElse()`.
- Never call `Optional.of()` on a value that can be null. Use `Optional.ofNullable()`.

## Streams

- To transform collections, use streams instead of imperative loops if possible.
- Move complex lambdas to named methods. Do not write inline code blocks with more than one
  statement.
- Use `Stream.toList()` for list results. It returns an unmodifiable list. Never use
  `Collectors.toList()`. For sets and maps, use `Collectors.toUnmodifiableSet()` and
  `Collectors.toUnmodifiableMap()`.
- Use a method reference if it equals the lambda: `Order::id`, not `order -> order.id()`.
- Move a condition with more than one boolean operator to a named method, also in `filter()`:
  `order.isOverdueOn(today)`.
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
- Annotate each package `@NullMarked` (JSpecify) in `package-info.java`. Packages do not
  inherit it: each subpackage needs its own. Mark each value that can be null `@Nullable`
  (`org.jspecify.annotations`). Do not use JSR-305 or other nullness annotations.
- Check the parameters of public methods with `Objects.requireNonNull`. Annotations have no
  effect at runtime.
- Use `Objects.requireNonNullElse()` instead of ternary null checks if possible.
- Never pass `null` as an argument. Make optional values explicit.

## Immutability

- Make fields `final` by default. Remove `final` only when a field must change.
- Use `List.of()`, `Map.of()`, and `Set.of()` for literals. Never use `new ArrayList<>()` for
  constants.
- Use `List.copyOf()` in constructors that receive external collections.

## Collections

- Return an empty collection, never `null`. Never return an `Optional` of a collection.
- Do not put `null` in a collection.
- Use the methods of sequenced collections: `getFirst()`, `getLast()`, and `reversed()`. Do not
  write `list.get(0)` or `list.get(list.size() - 1)`.

## Java SE types

- Use the most specific Java SE type for a value: `Path` for files, `URI` for addresses,
  `Duration` for time spans, and `Instant` or `LocalDate` for points in time. Do not use `String`
  or `long` for these values.
- Use `java.time`. Never use `Date`, `Calendar`, or `SimpleDateFormat`.
- Use `java.nio.file.Files` (`readString`, `writeString`, `lines`). Do not use `File`,
  `FileReader`, or `BufferedReader` boilerplate.
- Use `java.net.http.HttpClient` if the framework of the project gives no HTTP client.
- Name a business constant after its rule, with a type that carries the unit:
  `Period PAYMENT_TERM = Period.ofDays(30)`, not `int PAYMENT_TERM_DAYS = 30`. Use `Period` for
  date amounts and `Duration` for time amounts.
- Use an enum for a closed set of values, not `String` or `int` constants. Convert an external
  value to the enum once, at the boundary.

## Naming

- Classes: a noun or noun phrase in `PascalCase`.
- Methods: a verb or verb phrase in `camelCase`.
- Constants: `UPPER_SNAKE_CASE`.
- Booleans: the prefix `is`, `has`, `can`, or `should`.
- Do not use abbreviations. Exception: abbreviations that all developers know (`id`, `url`,
  `dto`).
- Write acronyms as words: `OrderDto`, `XmlParser`, `userId`. Not `OrderDTO` or `XMLParser`.
- Do not use the suffix `Impl`. Name an implementation after what makes it different:
  `JdbcOrderRepository`, `InMemoryOrderRepository`.
- Use the suffix `Service` only for an application service (entry point of a use case, with the
  transaction) or a domain service (domain logic that no single entity owns). Name it after its
  responsibility: `PricingService`. A `*Service` that only forwards to a repository is wrong.
- Use the suffix `Manager` only for a class that controls the lifecycle of a resource:
  `ConnectionManager`. Otherwise name the responsibility: `OrderCatalog`, not `OrderManager`.
- Test class: `<ProductionClass>Test` — `PlaceOrderUseCaseTest`
- Integration test class: `<ProductionClass>IT` — `PlaceOrderIT`.
- Test method: `<behavior>_when<condition>`, in glossary terms. Name the behavior, not the
  method: `rejectsOrder_whenNoOrderLines`. Omit `_when<condition>` if there is no condition.
  Do not start with `test` or `should`.

## Exception discipline

- Use checked exceptions only at integration boundaries: I/O and external systems.
- Use unchecked exceptions for programming errors and violated invariants.
- Never ignore an exception. Handle it with a clear intent, or throw it again.
- Never catch `Exception` or `Throwable` in business logic.
- Write clear messages. If it is safe, include the value that caused the error.
- Always use try-with-resources for each `AutoCloseable`. This prevents resource leaks.
- When you translate an exception, pass the original exception as the cause. Keep the root
  cause in the chain.
- Never throw `Exception`, `RuntimeException`, or `Throwable`. Throw a specific subclass.
- Never catch an exception only to throw it again unchanged.

## Logging

- Applications log with SLF4J:
  `private static final Logger LOGGER = LoggerFactory.getLogger(Foo.class);`.
- A Quarkus extension project logs with JBoss Logging (`org.jboss.logging.Logger`), in all its
  modules, also in its shared jars.
- Use `{}` placeholders, not `+` or `String.format`. Pass the exception as the last argument:
  `LOGGER.warn("Cannot save order {}", orderId, ex);`.
- Log a failure once, at `warn` or `error`, where it is handled. Code that throws it to the
  caller logs it at `debug` at most.

## General

- Do not write `static` utility classes. If possible, use instance methods or injected
  collaborators.
- Do not write `return;` at the end of void methods. Delete it.
- Do not write `if (cond) return true; else return false;`. Write `return cond;`.
- Remove each method parameter that the body does not use. Remove it also from the callers.
- Make types package-private by default. Make a type `public` only when code outside the
  package uses it.
- Make fields and methods `private` by default. Widen a member only when code outside the class
  uses it (Effective Java, item 15).
- Use generic types. Do not use raw types.
- Write `@Override` on each method that overrides or implements a method, also on record
  accessors written by hand.
- Imports: static imports first, then one blank line, then all other imports in one block. Sort
  each group in ASCII order. Do not group by package. Never use wildcard or module imports.
- Implement `toString`, `equals`, and `hashCode` when they have a meaning for the type.

## Javadoc

- Write Javadoc for each public class, and for each public or protected member of a public
  class. Exceptions: obvious members (a plain accessor) and overriding methods.
- Javadoc states the contract: what a caller can rely on. Inline comments only explain why.
- Start with a summary fragment, for example `Returns the open orders.` Use `{@return …}`
  instead of a summary plus a bare `@return`.

## Concurrency

- Do not share mutable state between threads. If you must, guard it with a lock or a type from
  `java.util.concurrent`.
- Use the same lock for all access to one shared state (Java Concurrency in Practice).
- Make a class that threads share thread-safe, or document that it is not (Effective Java,
  item 82).
- Run tasks that block on I/O on virtual threads: `Executors.newVirtualThreadPerTaskExecutor()`
  in try-with-resources, or `@RunOnVirtualThread` in Quarkus. Do not pool virtual threads. Do not
  use them for CPU-bound work.
- Use `ScopedValue`, not `ThreadLocal`, to pass context down a call.

## Unit testing

- Use only AssertJ assertions.
- Chain the assertions on the same object.
- Assert the exact expected value: `isEqualTo`, `containsExactly`, `hasMessage`. `isNotNull`,
  `isNotEmpty`, or "no exception" alone verifies nothing.
- Test an exception with `assertThatThrownBy` or `assertThatExceptionOfType`. Assert its type
  and message.
- Write one `@ParameterizedTest` for variations of one behavior: inputs, boundaries, and edge
  cases.
- Do not test code that cannot fail: record accessors, enums, getters, or pure delegation.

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

## Static analysis compliance

Code must pass Checkstyle, PMD, SpotBugs, and Spotless the first time, in main and test sources.
Fix the root cause first.

- When the project runs Checkstyle, read `references/checkstyle.md`.
- Suppress a warning only with the consent of the user. Before you suppress a warning, read
  `references/static-analysis.md`.
- When SpotBugs reports a warning, read `references/spotbugs.md`.
- Call `path.toAbsolutePath().getParent()`, never `path.getParent()`. `getParent()` returns
  `null` for root-relative paths. Check the result for null before you use it.
- Never add entries to `custom-suppressions.xml` or to a SpotBugs `excludeFilterFile`. Never use
  `// spotless:off`.
- Never change the configuration files in `.baseline/`.
- Apply Spotless formatting (`mvn spotless:apply`) once, before you stage the changes. Do not
  apply it during the task.
