# Repository Guidelines

## Project structure

Each skill lives in `skills/cracked-<topic>/SKILL.md`. The root `README.md` lists the invocation names, links to the prompts, and explains installation. Update its table when adding, renaming, or removing a skill. Keep the introductory count in sync.

The installation script links directly to the checkout. Edit the tracked files here. Changes can affect every project using those links, even before a commit. Avoid running the installer against a personal profile just to test a change.

## Writing a skill

Use lowercase, hyphenated names. Match the YAML `name` to the directory name and write a short `description` that distinguishes the investigation from neighboring skills.

Follow the existing English prompts. Open with a hypothesis, ask for evidence that could support or refute it, and specify what would count as a useful finding. For example, a performance claim needs an end-to-end measurement, while a test gap needs a plausible regression. Keep the closing instruction explicit.

> Read-only investigation. No code changes.

## Verification

This Markdown collection has no build step or automated test suite. From the repository root, run `git diff --check` for unstaged edits and `git diff --cached --check` for staged edits. Check each changed README link and confirm that the invocation matches the skill name.

For installation changes, run the README snippet twice with `CODEX_HOME` set to a temporary directory. Verify that links resolve to this checkout and existing entries remain untouched.

## Commits

Use one Conventional Commit per coherent change. Include the skill, its README entry, and any related corrections in that commit. Use a short, descriptive subject such as `feat: add a read-only dependency review skill`. Squash local fixups before pushing. Rewrite published history only with explicit authorization and use `--force-with-lease`.
