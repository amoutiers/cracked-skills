# Repository Guidelines

## Project structure

Each skill lives in `skills/cracked-<topic>/SKILL.md`. The root `README.md` lists the invocation names, links to the prompts, and explains installation. Update its table when adding, renaming, or removing a skill. Keep the introductory count in sync.

The repository is also one plugin, `cracked-skills`, for three agents. All of them load the same `skills/` directory:

- Claude Code reads `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
- Codex reads `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`.
- Antigravity reads `.antigravity-plugin/plugin.json`.

Users install the plugin or use the Skills CLI, as shown in the README. Edit the tracked files here, never an installed copy. Avoid installing into a personal profile just to test a change.

## Writing a skill

Use lowercase, hyphenated names. Match the YAML `name` to the directory name and write a short `description` that distinguishes the investigation from neighboring skills.

Follow the existing English prompts. Open with a hypothesis, ask for evidence that could support or refute it, and specify what would count as a useful finding. For example, a performance claim needs an end-to-end measurement, while a test gap needs a regression that leaves the tests green. Tell the agent the hypothesis may be wrong. Keep the closing instruction explicit.

> Read-only audit. No code changes.

`cracked-perf` and `cracked-tests` are the exceptions. Both may change code in a throwaway worktree, never in the user's working tree. When `cracked-all` runs `cracked-perf`, it only measures a baseline.

## Verification

Run `python3 scripts/version.py` to check that the manifests, skills, and README agree. Run `claude plugin validate --strict .` and `agy plugin validate .` after changing a manifest. Antigravity warns that it does not load the root `AGENTS.md`, which is expected. There is no build step. From the repository root, run `git diff --check` for unstaged edits and `git diff --cached --check` for staged edits. Check each changed README link and confirm that the invocation matches the skill name.

For installation changes, run the README command twice from a temporary project directory, without `--global`. Verify that all six skills are installed and existing entries remain untouched.

## Publishing

Installed plugins only update when the version changes. To publish, run `python3 scripts/version.py X.Y.Z` and merge the result into `main`. The `Publish` workflow then checks the plugin, tags `vX.Y.Z`, and creates a GitHub release with the ZIP to upload to the OpenAI plugin directory. A merge that keeps the version does not create a release.

## Commits

Use one Conventional Commit per coherent change. Include the skill, its README entry, and any related corrections in that commit. Use a short, descriptive subject such as `feat: add a read-only dependency review skill`. Squash local fixups before pushing. Rewrite published history only with explicit authorization and use `--force-with-lease`.
