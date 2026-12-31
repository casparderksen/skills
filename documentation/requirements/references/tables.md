# Rule tables and state tables

Format only. **Tables** in `SKILL.md` says when to use a table.

## Both tables

- One EARS lead-in sentence above the table. Lead-in plus row is one complete EARS statement.
- First column `Id`: one id of the group for each row. Each row is a statement: the id rules,
  tags, and check apply. A test can verify each row alone.
- Order rows by condition, not by id.
- When statement lines become a table, a statement with the same meaning keeps its id:
  `(reworded)` in the delta.
- A verification marker goes in the last cell of its row.
- No diagram of the table.

## Rule table

Columns: `Id`, one for each condition, one for each response.

- Each combination of condition values has exactly one row. No overlaps.
- `any`: the condition does not matter for the row.
- A rejected combination has its own row, with the rejection as the response.

```markdown
### F3: Price order

When an **order** is priced, the pricing shall apply the discount of the matching row:

| Id | Customer tier | Order total | Discount |
|---|---|---|---|
| F3.1 | gold | ≥ 100 EUR | 10 % |
| F3.2 | gold | < 100 EUR | 5 % |
| F3.3 | standard | any | 0 % |
```

Delta: `pricing/F3.2 (new): When an order of a gold customer with a total below 100 EUR is
priced, the pricing shall apply a discount of 5 %.`

## State table

Columns: `Id | State | Event | Guard | Response | Next state`.

- Omit `Guard` if no row has one. `—`: no guard or no response.
- Same-state transition: the next state repeats the state.
- A final state has no rows.
- Two more statement lines, each with its own id and test: the initial state, above the lead-in;
  the response to an event with no row in the current state (reject or ignore), below the
  table. The second line blocks transitions that the table does not allow.

```markdown
### F4: Handle order

- F4.1: The ordering shall create each **order** in the state `draft`.

While an **order** is in the state of a row, when the event of the row occurs, the ordering
shall do the response of the row and enter its next state:

| Id | State | Event | Guard | Response | Next state |
|---|---|---|---|---|---|
| F4.2 | draft | submit | — | notify the approver | submitted |
| F4.3 | submitted | approve | total ≤ budget | reserve the budget | approved |
| F4.4 | submitted | approve | total > budget | notify the requester | rejected |
| F4.5 | submitted | withdraw | — | — | draft |

- F4.6: If an event occurs in a state that has no row for it, then the ordering shall reject
  the event and keep the state.
```

Delta: `ordering/F4.3 (new): While an order is submitted, when approve occurs and the total is
at most the budget, the ordering shall reserve the budget and enter approved.`

## Common mistakes

| Mistake | Fix |
|---|---|
| One id for the whole table | One id for each row. |
| Two rows match one combination | Split the condition values. |
| A combination without a row | Add it, also for a rejection. |
| State table without the initial-state or no-row statement | Add both. |
| Table row pasted into a delta | Write the full EARS statement. |
