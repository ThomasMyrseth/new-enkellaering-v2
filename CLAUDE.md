# Project rules

## Database: new tables need explicit Supabase grants

Since 2026-10-30, Supabase no longer grants Data API (PostgREST / supabase-py / supabase-js) access to new tables in `public` automatically. Existing tables are unaffected.

- Most server code uses SQLAlchemy over `POSTGRES_URL` (`server/db/session.py`), which connects directly to Postgres and does not need these grants.
- Some routes use the supabase-py client (`server/supabase_client.py`, e.g. `supabase.table(...)`) with the service role key. Those calls fail with "permission denied" on a new table that has no grant.

When an Alembic migration in `server/alembic/versions/` creates a new table, add the grant in the same migration's `upgrade()`:

```python
op.execute("grant select, insert, update, delete on public.<table> to service_role")
```

Grant to `service_role` only. Do not grant to `anon` or `authenticated`: the frontend does not use supabase-js, and those roles would expose the table through the public API.

## TODO list

`TODO.md` at the repo root lists known follow-ups (security, tooling, feature gaps).

- Read it before you start work, so you don't redo or break something already listed there.
- When you find something that should be done but is out of scope, add it to `TODO.md` instead of leaving it in chat.
- When you finish an item, remove it from `TODO.md` in the same change.

## Agent pipeline

Four project agents live in `.claude/agents/`:
- `critic-engineer` reviews plans and diffs.
- `testing-engineer` writes and runs tests.
- `frontend-designer` checks the UI in Chrome DevTools and fixes it.
- `ux-flow-tester` walks a page's user flow in Chrome as a student and reports where it stops making sense. It doesn't edit code.

For feature work, use them in this order:

1. Write the plan.
2. Dispatch **critic-engineer** on the plan. Revise the plan for its BLOCKER and MAJOR findings, and bring its open questions to the user.
3. Implement step by step. After each backend or frontend step, dispatch **testing-engineer**.
4. After each UI step, dispatch **frontend-designer**. When the step changes a flow a student or parent walks through (a lesson, signup, exam mode, Min side), also dispatch **ux-flow-tester**.
5. Fix until testing-engineer, frontend-designer and (when dispatched) ux-flow-tester all report PASS.

The agents learn from each other:
- At the end of every run, each agent appends dated one-line lessons to the `## Learnings` section of its own file. Lessons for another agent go in that agent's file, tagged `(from <agent>)`.
- Agents may edit **only** `## Learnings` sections. Changing an agent's instructions or frontmatter needs the user's OK.
- Before you call a task done, check that the agents you dispatched recorded their learnings.
