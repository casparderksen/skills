# Checkstyle compliance

**Cyclomatic complexity: 10 at most.** Each `if`, `else if`, `for`, `while`, `catch`, `case`,
`&&`, `||`, and `?:` adds 1. If a method has more than 10 branches, move parts into private
helper methods.

**Method length: 20–30 lines as the target, 150 lines as the hard limit.** Checkstyle fails
above 150 lines.

**Do not use `System.out` or `System.err` in production code.** Use a logger. A CLI entry point
that must write to a stream is an exception: follow the consent rule in `static-analysis.md`.

**Test setup methods**: name them `before()`, `beforeClass()`, `after()`, and `afterClass()`.
Never `setUp()` or `tearDown()`.

**Variable and parameter names**: `^[a-z][a-zA-Z0-9]+$`, with 2 characters at minimum. Do not
use names with one character (`i`, `e`, `v`) in production code. Use `idx`, `ex`, `val`.

**Braces on each block**: `if`, `else`, `for`, and `while` always use `{}`, also for bodies with
one line.

**No explicit `super()` without arguments.** Checkstyle flags `super();` as unnecessary. Delete
it.

**`@return` Javadoc**: do not end `@return` lines with a period.
