# Project brief: command line tool

Replace every line in angle brackets. Delete a section rather than leave it half-written.

## What this is

<One paragraph. What the tool does, and the one command a new user types first.>

## Running it

- Install: `<command>`
- Try it: `<command> --help`
- Tests: `<command>`

## The rules of this codebase

- <A rule, such as "every flag has a help line and an example in the README".>
- <A second, such as "the exit code is part of the interface: 0 success, 1 failure, 2 misuse".>
- <A third, such as "no network call without an explicit flag".>

## Output

- Human output goes to stdout; errors and warnings go to stderr.
- `<--json>` is the machine format, and it is stable once shipped.

## What not to touch

- The flags in `<compatibility list>` are load-bearing for scripts; do not rename them.
