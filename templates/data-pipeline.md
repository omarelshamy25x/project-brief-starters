# Project brief: data pipeline

Replace every line in angle brackets. Delete a section rather than leave it half-written.

## What this is

<One paragraph. What data comes in, what comes out, and who reads the output.>

## Running it

- Setup: `<command>`
- Run on a sample: `<command>`
- Tests: `<command>`

## The rules of this codebase

- <A rule, such as "every step is idempotent; running it twice changes nothing".>
- <A second, such as "a schema change needs a migration and a note in the runbook".>
- <A third, such as "log counts, not rows: no personal data in a log line".>

## Data contracts

- Input: `<path or table>`, owned by `<owner>`.
- Output: `<path or table>`, read by `<consumer>`. Do not change a column without telling them.

## What not to touch

- `<path>` holds production credentials references; never copy a value out of it.
