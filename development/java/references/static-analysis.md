# Suppressing static analysis warnings

You can suppress a warning at one site (`@SuppressWarnings("PMD.<Rule>")`,
`@SuppressWarnings("checkstyle:<check>")`, `// NOPMD`, `@SuppressFBWarnings`) only if you cannot
fix the root cause:

1. Ask the user for consent first. Name the rule, the site, and why you cannot fix the root
   cause.
2. Put the reason at the site: `// NOPMD - <reason>`, or a comment or `justification` on the
   annotation.
3. Suppress one rule on the smallest element (statement, method, or constructor). Never
   suppress on the class.

Remedy 5 in `spotbugs.md` needs no consent.
