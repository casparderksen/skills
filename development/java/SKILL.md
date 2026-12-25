---
name: java
description: >
  Java idioms, conventions, and static analysis compliance. Use when you design, specify, write,
  or review Java code, in all contexts: also in brainstorming, specs, and examples in design
  documents or documentation.
---

# Java

## Java version

- Write code for Java 25, or for the release that the build sets (`maven.compiler.release`).
- Use only final language features and APIs. Never use preview features or `--enable-preview`.

## Records

- Use records for immutable data carriers: DTOs, value objects, commands, and queries. Prefer
  them to Lombok `@Value` and hand-written immutable classes.
- Use a record only if its compact constructor enforces every invariant. Anyone can call the
  canonical constructor.
- Do not put mutable state, setters, or arrays in records. Use a `List`.
- Use compact constructors only for validation, defensive copies, and an empty default for a
  collection that a framework (Jackson) passes as null.
- Use a sealed interface or a nested record, not `@Nullable` components, if components are
  absent together, or if another component (a kind, an action, a flag) decides if one is
  present. An independent optional value is a `@Nullable` component.

## Sealed types and pattern matching

- Use `sealed` for closed type hierarchies: result types, domain events, and error types. Use a
  `sealed interface`, not an `abstract class`, if the type only discriminates.
- Handle all permitted subtypes in a `switch` expression. Let the compiler check that it is
  exhaustive.
- Use a `switch` expression, not a statement, if an expression is sufficient.
- Use `instanceof` patterns, not casts.
- Deconstruct records with record patterns: `case Circle(var radius) -> ...`. Use `when` for
  guards.
- Name an unused variable or pattern `_`: `catch (IOException _)`, `case Square _ -> ...`.

## Text blocks

- Use text blocks for strings with more than one line.
- Align the closing `"""` with the content. It sets the leading whitespace.
- Fill in values with `String.formatted()`, not with `+`.

## Optional

- Use `Optional` only as a return type or a local variable. Never use it as a field, a record
  component, a parameter, or a collection element.
- Never call `Optional.get()`, also not after `isPresent()` or `isEmpty()`. Use `orElseThrow()`
  if absence is a bug, `orElse()` or `orElseGet()` for a default, else `map()` or
  `ifPresentOrElse()`.
- Use `Optional.ofNullable()`, not `Optional.of()`, for a value that can be null.

## Streams

- Use streams, not loops, to transform collections if possible.
- Move a lambda with more than one statement to a named method.
- Move a condition with more than one boolean operator to a named method, also in `filter()`:
  `order.isOverdueOn(today)`.
- Collect lists with `Stream.toList()`, never with `Collectors.toList()`. For sets and maps, use
  `Collectors.toUnmodifiableSet()` and `Collectors.toUnmodifiableMap()`.
- Use a method reference if it equals the lambda: `Order::id`, not `order -> order.id()`.
- Do not use lambdas with state or side effects in stream operations.
- Nest streams one level at most. Move inner streams to methods.

## `var`

- Use `var` when the right side shows the type: a constructor call or `List.of()`. This also
  applies to interface types: `var names = new ArrayList<String>()`.
- Write the type when the right side is a method call with a return type that is not obvious.

## Null safety

- Annotate each package `@NullMarked` (JSpecify) in its own `package-info.java`. Subpackages do
  not inherit it.
- Mark exactly the values that can be null `@Nullable` (`org.jspecify.annotations`), also a
  lazily initialised field. Do not use JSR-305 or other nullness annotations.
- Put `@Nullable` before the type that can be null: `String @Nullable []` (the array),
  `@Nullable String[]` (the elements), `Map.@Nullable Entry`.
- Never return `null` from a public method, except from a `@Nullable` record accessor. Return
  `Optional`, or throw an exception.
- An override or a signature that a framework or the JDK sets follows its contract, also
  against these rules: return `null`, or take a `@Nullable` or `Optional` parameter.
- Repeat `@Nullable` on an override, a hand-written accessor, and a canonical constructor.
  Annotations are not inherited.
- Declare a `@Nullable` parameter only if the method handles absence by contract: `equals`, a
  converter, an optional query parameter, a setter of a `@Nullable` component or field. Do not
  let `null` select the behavior of a non-private method. Write an overload.
- Pass `null` only to a `@Nullable` parameter, or to a library parameter that documents `null`.
  A test can pass `null` to check a `requireNonNull`.
- Check the non-`@Nullable` parameters of your own public API with `Objects.requireNonNull`.
  Overrides that a framework calls need no check.
- Do not assign `null` to a field after construction (PMD `NullAssignment`).
- Handle `null` before you dereference a `@Nullable` value. Use `Objects.requireNonNullElse()`,
  not a ternary, if possible.

## Immutability and collections

- Make fields `final`, unless a field must change.
- Use `List.of()`, `Set.of()`, and `Map.of()` for literals and constants, not `new ArrayList<>()`.
- Copy external collections in constructors with `List.copyOf()`. It also checks for null.
- Never make a collection `@Nullable`. Return an empty one, never `null` or an `Optional`.
- Do not put `null` in a collection.
- Use `getFirst()`, `getLast()`, and `reversed()`, not `list.get(0)` or
  `list.get(list.size() - 1)`.

## Java SE types

- Use the most specific Java SE type: `Path` for files, `URI` for addresses, `Duration` for time
  spans, and `Instant` or `LocalDate` for points in time. Do not use `String` or `long` for them.
- Use `java.time`. Never use `Date`, `Calendar`, or `SimpleDateFormat`.
- Use `java.nio.file.Files` (`readString`, `writeString`, `lines`), not `File`, `FileReader`, or
  `BufferedReader`.
- Use `java.net.http.HttpClient` if the framework of the project gives no HTTP client.
- Name a business constant after its rule, with a type that carries the unit:
  `Period PAYMENT_TERM = Period.ofDays(30)`, not `int PAYMENT_TERM_DAYS = 30`. Use `Period` for
  date amounts and `Duration` for time amounts.
- Use an enum for a closed set of values, not `String` or `int` constants. Convert an external
  value to the enum once, at the boundary.

## Naming

- Classes: noun phrases in `PascalCase`. Methods: verb phrases in `camelCase`. Constants:
  `UPPER_SNAKE_CASE`. Booleans: the prefix `is`, `has`, `can`, or `should`.
- Do not use abbreviations, except those that all developers know (`id`, `url`, `dto`).
- Write acronyms as words: `OrderDto`, `XmlParser`, `userId`. Not `OrderDTO` or `XMLParser`.
- Do not use the suffix `Impl`. Name an implementation after what makes it different:
  `JdbcOrderRepository`, `InMemoryOrderRepository`.
- Use the suffix `Service` only for an application service (entry point of a use case, with the
  transaction) or a domain service (domain logic that no single entity owns). Name it after its
  responsibility: `PricingService`. A `*Service` that only forwards to a repository is wrong.
- Use the suffix `Manager` only for a class that controls the lifecycle of a resource:
  `ConnectionManager`. Otherwise name the responsibility: `OrderCatalog`, not `OrderManager`.
- Test classes: `<ProductionClass>Test` (`PlaceOrderUseCaseTest`). Integration test classes:
  `<ProductionClass>IT` (`PlaceOrderIT`).
- Test methods: `<behavior>_when<condition>`, in glossary terms: `rejectsOrder_whenNoOrderLines`.
  Name the behavior, not the method. Omit `_when<condition>` if there is no condition. Do not
  start with `test` or `should`.

## Exceptions

- Use checked exceptions only at integration boundaries: I/O and external systems. Use
  unchecked exceptions for programming errors and violated invariants.
- Never throw `Exception`, `RuntimeException`, or `Throwable`. Throw a specific subclass.
- Never catch `Exception` or `Throwable` in business logic.
- Never ignore an exception. Handle it with a clear intent, or throw it again.
- Never catch an exception only to throw it again unchanged.
- When you translate an exception, pass the original exception as the cause.
- Write clear messages. If it is safe, include the value that caused the error.
- Use try-with-resources for each `AutoCloseable`.

## Logging

- Applications log with SLF4J:
  `private static final Logger LOGGER = LoggerFactory.getLogger(Foo.class);`.
- A Quarkus extension project logs with JBoss Logging (`org.jboss.logging.Logger`) in all its
  modules, also in its shared jars.
- Use `{}` placeholders, not `+` or `String.format`. Pass the exception as the last argument:
  `LOGGER.warn("Cannot save order {}", orderId, ex);`.
- Log a failure once, at `warn` or `error`, where it is handled. Code that throws it to the
  caller logs it at `debug` at most.

## General

- Do not write `static` utility classes. Use instance methods or injected collaborators if
  possible.
- Do not write `return;` at the end of a void method.
- Write `return cond;`, not `if (cond) return true; else return false;`.
- Remove each unused method parameter, also from the callers.
- Make types package-private and members `private` by default. Widen them only when code outside
  the package or class uses them (Effective Java, item 15).
- Use generic types, not raw types.
- Write `@Override` on each method that overrides or implements a method, also on hand-written
  record accessors.
- Imports: static imports, one blank line, then all other imports in one block. Sort each group
  in ASCII order. Do not group by package. Never use wildcard or module imports.
- Implement `toString`, `equals`, and `hashCode` when they have a meaning for the type.

## Javadoc

- Write Javadoc for each public class, and for each public or protected member of a public
  class. Exceptions: obvious members (a plain accessor) and overriding methods.
- Javadoc states the contract that a caller can rely on. Inline comments only explain why.
- Start with a summary fragment: `Returns the open orders.` Use `{@return …}`, not a summary
  plus a bare `@return`.

## Concurrency

- Do not share mutable state between threads. If you must, guard it with a lock or a type from
  `java.util.concurrent`. Use the same lock for all access to one state (Java Concurrency in
  Practice).
- Make a class that threads share thread-safe, or document that it is not (Effective Java,
  item 82).
- Run tasks that block on I/O on virtual threads: `Executors.newVirtualThreadPerTaskExecutor()`
  in try-with-resources, or `@RunOnVirtualThread` in Quarkus. In tests, stop an executor with
  `shutdownNow()` and an asserted `awaitTermination(timeout)`: `close()` waits for all tasks.
  Do not pool virtual threads. Do not
  use them for CPU-bound work.
- Use `ScopedValue`, not `ThreadLocal`, to pass context down a call.

## Unit testing

- Use only AssertJ assertions. Chain the assertions on the same object.
- Assert the exact expected value: `isEqualTo`, `containsExactly`, `hasMessage`. `isNotNull`,
  `isNotEmpty`, or "no exception" alone verifies nothing.
- Test an exception with `assertThatThrownBy` or `assertThatExceptionOfType`. Assert its type
  and message.
- Write one `@ParameterizedTest` for variations of one behavior: inputs, boundaries, and edge
  cases.
- Do not test code that cannot fail: record accessors, enums, getters, or pure delegation.

## Integration testing

- Integration tests are `*IT` classes with `@Tag("integration")`. Failsafe runs them.
- If an IT needs Docker, skip it when Docker is not available:
  `@Testcontainers(disabledWithoutDocker = true)`.
- A verification run reports the Failsafe IT counts: tests run, failures, errors, and skipped.
  A skipped test is never a pass.
- For Testcontainers image tags, see the `maven` skill.

## Library public API

The public API packages of a library hold only interfaces, records, enums, annotations,
exception classes, and `final` builder classes. Put implementation classes in internal
packages.

If a public type returns `Optional`, make it an interface. Implement it with a `final class`
that stores a `@Nullable` field, not with a record.

## Static analysis compliance

Code must pass Checkstyle, PMD, SpotBugs, and Spotless the first time, in main and test sources.
Fix the root cause first.

- When the project runs Checkstyle, read `references/checkstyle.md`.
- When SpotBugs reports a warning, read `references/spotbugs.md`.
- Suppress a warning only with the consent of the user. Before you suppress a warning, read
  `references/static-analysis.md`.
- Never add entries to `custom-suppressions.xml` or to a SpotBugs `excludeFilterFile`. Never use
  `// spotless:off`.
- Never change the configuration files in `.baseline/`.
- Call `path.toAbsolutePath().getParent()`, never `path.getParent()`. `getParent()` returns
  `null` for root-relative paths. Check the result for null before you use it.
- Apply Spotless formatting (`mvn spotless:apply`) once, before you stage the changes. Do not
  apply it during the task.
