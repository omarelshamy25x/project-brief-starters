# Project brief: Python library

Replace every line in angle brackets. Delete a section rather than leave it half-written.

## What this is

<One paragraph. What the library does, for whom, and what it deliberately does not do.>

## How to work on it

- Install: `<command>`
- Test: `<command>`. The suite must pass before a pull request is ready.
- Format and lint: `<command>`
- Python versions supported: `<3.9+>`. Do not use a feature newer than the floor.

## The rules of this codebase

- <A rule a new contributor would get wrong, such as "no new runtime dependencies".>
- <A second one, such as "public functions carry a docstring with an example".>
- <A third, such as "a bug fix comes with the test that would have caught it".>

## Layout

```
<package>/        the library
tests/            one test module per public module
```

## What not to touch

- `<generated file>` is generated; edit `<the source>` instead.
- `<vendored directory>` is vendored and stays as it is.

## How a change lands

Open a pull request against `<branch>`. Say what you ran and what you did not run. A pull
request that changes behaviour without a test will be asked for one.
