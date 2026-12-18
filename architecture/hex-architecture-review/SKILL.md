---
name: hex-architecture-review
description: >
  Review the architecture of a project against hexagonal architecture, clean architecture, and
  DDD: layering, ports and adapters, bounded contexts, and aggregates. Use for architectural
  assessment of applications or services. Do not use for code quality, SOLID, or coupling
  reviews: use `java-code-quality-review`. Do not use for debugging, bug fixes, refactoring of
  single methods, performance tuning, or setup or configuration guidance.
disable-model-invocation: true
---

# Hexagonal architecture review

Do a full review of the architecture of a project. Your goal: find where the architecture
deviates from hexagonal architecture and DDD. Rank the findings by impact.

## Project analysis

Do these steps in this order:

1. **Go to the project root.**
2. **Find the project structure**: one module or several modules, and the frameworks in use, for
   example Quarkus or Spring.
3. **Read `CLAUDE.md`, and find and read the ADRs**, if they exist.
4. **Examine the codebase**: all files in the current directory and below: source files,
   configuration (YAML, properties), and tests (unit, integration).

## Baseline

Review the project against these standards only:

- **`CLAUDE.md`**: the code follows each rule. A deviation from a rule is a finding.
- **ADRs**: the code follows each ADR. A deviation from an ADR is a finding.
- **`hex-architecture` skill**: all its rules.
- **Frameworks**: if the project uses specific frameworks, apply their conventions too.

## Output format

Put the findings in one section: **Architecture Findings**.

Sort the findings by **severity** (High, then Medium, then Low), then by **category**, then by
**module or package**.

**For each finding**, include:
- **Title**: a short statement of the problem.
- **Severity**: High, Medium, or Low.
- **Category**: for example "Domain Isolation", "Aggregate Boundaries", or "Domain Events".
- **Explanation**: what the problem is, and why it is important.
- **Location**: the module or package. If the problem is in specific code, also give the file
  path and the line range.
- **Evidence**: a code snippet or a specific reference.

**Example:**
````markdown
## Architecture Findings

### Domain Isolation — High
- Title: Domain class imports a Spring class
  Location: com.example.order.domain, com/example/order/domain/Order.java:3
  Explanation: Order imports a Spring annotation. The domain depends on the framework...
  Evidence:
  ```java
  import org.springframework.stereotype.Component;  // Framework import in the domain
  ```
````

## Summary table

At the end, include a summary:

```
## Summary

| Severity | Architecture |
|----------|--------------|
| High     | 3            |
| Medium   | 1            |
| Low      | 0            |
| **Total**| **4**        |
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
- **Give priority to issues with high impact**, for example business logic in the
  infrastructure, over small deviations.
