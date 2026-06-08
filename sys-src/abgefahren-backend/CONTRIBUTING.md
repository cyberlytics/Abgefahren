# Contributing

## Commit Messages

We use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).

Use this format for every commit:

```text
<type>: <taiga task id> <description>
```

Allowed commit types:

- `feat:` A new user-facing feature, not a bug fix.
- `fix:` A bug fix.
- `docs:` Documentation changes, for example `README.md` or Javadoc.
- `refactor:` A code change that does not fix a bug and does not add a feature.
- `test:` Adding missing tests or correcting existing tests.

# Merge Request Messages

We use following schema for the merge request messages.

```text
merge: <taiga user story id> <description>
```

# Branch Name

```text
backend_<taiga user story id>_<description>
```

## Python Style

Python code should follow Ruff defaults.

- Use 4 spaces for indentation.
- Keep lines at a maximum of 88 characters.
- Use `snake_case` for variables, functions, and classes.