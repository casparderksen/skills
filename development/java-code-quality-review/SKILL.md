---
name: java-code-quality-review
description: >
  Review the design and code quality of a Java project against the `software-design`, `java`, and
  `maven` skills, the ADRs, and the glossary. Use for code quality reviews of Java applications or
  services. Do not use for hexagonal architecture, layering, or DDD reviews: use
  `hex-architecture-review`. Do not use for debugging, bug fixes, refactoring of single
  methods, performance tuning, setup or configuration guidance, or code that is not Java.
disable-model-invocation: true
---

# Java code quality review

Do a full review of a Java project. Your goal: find where the design or the code deviates from
best practices. Rank the findings by impact.

## Project analysis

Do these steps in this order:

1. **Go to the project root.** If it has no Maven or Gradle project, stop and ask the user.
2. **Read the build files** (`pom.xml`, or `settings.gradle(.kts)` and `build.gradle(.kts)`) to
   find:
   - The project structure: one module or several modules.
   - The frameworks in use, for example Quarkus or Spring.
   - The dependencies that show the design intent.
3. **Read `CLAUDE.md`, and find and read the ADRs**, if they exist.
4. **Read the glossary** (`GLOSSARY.md` or `GLOSSARY-MAP.md`), if it exists.
5. **Examine the codebase**: all files in the current directory and below: Java source files
   (`.java`), configuration (YAML, properties), and tests (unit, integration).

## Baseline

Review the project against these standards only:

- **`CLAUDE.md`**: the code follows each rule. Report a deviation in the section that fits the
  rule.
- **ADRs**: the code follows each ADR. A deviation from an ADR is a finding.
- **Glossary**: the code uses the terms of the glossary. A different term is a finding.
- **`software-design` skill**: all its rules. Report a violation of the Design section as a design
  finding. Report a violation of the Code section as a code quality finding.
- **`java` skill**: all its rules. Report a violation as a code quality finding.
- **`maven` skill**: if the project uses Maven, all its rules. Report a violation as a build
  finding.
- **Frameworks**: if the project uses specific frameworks (for example Quarkus or Spring, as the
  build files show), apply their conventions too.

## Output format

Put the findings in three sections: **Design Findings**, **Code Quality Findings**, then **Build
Findings**.

In each section, sort the findings by **severity** (High, then Medium, then Low), then by
**category**, then by **file or location**.

**For each finding**, include:
- **Title**: a short statement of the problem.
- **Severity**: High, Medium, or Low.
- **Category**: for example "Coupling", "Naming", or "Error Handling".
- **Explanation**: what the problem is, and why it is important.
- **Location**: for code quality and build findings, the file path and the line range. For design
  findings, the module, the package, or the class.
- **Evidence**: a code snippet or a specific reference.

**Example:**
````markdown
## Design Findings

### Coupling — High
- Title: Circular dependency between OrderContext and PaymentContext
  Location: com.example.order ↔ com.example.payment
  Explanation: OrderService imports PaymentService; PaymentService imports OrderService...

## Code Quality Findings

### Naming — Medium
- Title: Variable name unclear: `result`
  Location: com/example/OrderProcessor.java:45-50
  Explanation: Variable `result` in line 47 is reused for different purposes...
  Evidence:
  ```java
  List result = repository.findAll();  // Actually orders, not generic "result"
  ```
````

## Summary table

At the end, include a summary:

```
## Summary

| Severity | Design | Code Quality | Build | Total |
|----------|--------|--------------|-------|-------|
| High     | 3      | 2            | 0     | 5     |
| Medium   | 1      | 4            | 1     | 6     |
| Low      | 0      | 2            | 0     | 2     |
| **Total**| **4**  | **8**        | **1** | **13**|
```

## Report generation

After you show the findings and the summary table, **ask the user**:

> "Would you like me to write this review to a file? If yes, specify the filename (e.g.,
> `review.md`)."

If the user gives a file name, write the full report (findings and summary) to that file in the
current directory.

## Implementation notes

- Review the **whole codebase**. Do not take samples. Do not skip areas.
- **Flag intentional deviations** too, for example pragmatic workarounds. The reviewer finds
  them. The user can decide if they are acceptable.
- **Give priority to issues with high impact** (design, security, maintainability) over style.
