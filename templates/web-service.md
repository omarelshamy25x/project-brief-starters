# Project brief: web service

Replace every line in angle brackets. Delete a section rather than leave it half-written.

## What this is

<One paragraph. What the service does, which clients call it, and what it is not responsible for.>

## Running it locally

- Setup: `<command>`
- Start: `<command>` on port `<8000>`
- Tests: `<command>`
- Migrations: `<command>`. Never edit an applied migration.

## The rules of this codebase

- <A rule, such as "handlers do not talk to the database directly; they call a repository function".>
- <A second, such as "every new endpoint has a test for the error path, not only the happy path".>
- <A third, such as "no secret in the repository, ever; use the environment variable names in .env.example".>

## Data

- Schema lives in `<path>`; it is the source of truth.
- A new column needs `<migration + index + backfill plan>`.

## Deploying

<How it ships, what the health check is, and how to roll back.>

## What not to touch

- `<path>` is owned by `<team>`; ask before changing it.
