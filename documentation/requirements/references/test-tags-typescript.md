# Test tags: TypeScript (Playwright)

Playwright tags start with `@`. Write one tag for each requirement that the test verifies.

```ts
test('rejects a send without a transaction', { tag: '@req:outbox/F1.2' }, async ({ page }) => {
  …
});
```

Run the tests of one requirement:

```bash
npx playwright test --grep "@req:outbox/F1.2"
```
