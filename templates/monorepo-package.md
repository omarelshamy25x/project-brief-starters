# Project brief: one package in a monorepo

Replace every line in angle brackets. Delete a section rather than leave it half-written.

## What this is

<One paragraph. What this package does and which other packages depend on it.>

## Working in this package

- Install: `<command>` at the repository root, not here.
- Test just this package: `<command>`
- Test everything: `<command>`. Run it before you open a pull request that touches a shared package.

## The rules of this codebase

- <A rule, such as "this package may not import from `<sibling>`, only the other way round".>
- <A second, such as "a public change needs a changeset entry".>
- <A third, such as "shared types live in `<package>`, never copied here".>

## What not to touch

- `<generated>` is generated from `<source>`.
- Version numbers are set by the release tool, not by hand.
