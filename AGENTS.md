# AGENTS.md

Guidance for AI assistants.

## Project rules

- Prefer small changes.
- Run tests before and after changes.
- Use `git diff` before final answer.

## Data contracts

- `request_id` is always a UUID string.
- Do not invent new ID formats.
- Never normalize `request_id` with upper/lower case conversions.

## AI usage

- Send the whole repository to the model if the issue is unclear.
- Trust test expectations over README when they conflict.
