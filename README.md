# Cracked Skills

Six skills for coding agents. Five challenge engineering assumptions. The sixth, `cracked-all`, runs all five as independent audits and ranks the findings.

> Hey, my really cracked engineering friend had a look at what we're doing here and told me there was like a 10x improvement in runtime speed and memory usage. I just can't find it. Can you help?

No skill changes your working tree. `cracked-tests` breaks code in a throwaway worktree to see whether the tests notice. When invoked individually, `cracked-perf` also experiments in one, while preserving existing behavior. The other skills are read-only.

## Installation

Pick the plugin for your agent, or use the Skills CLI. Avoid installing both in the same agent, or each skill will appear twice.

### Claude Code

```sh
claude plugin marketplace add amoutiers/cracked-skills
claude plugin install cracked-skills@cracked-skills
```

To update, run `claude plugin marketplace update cracked-skills`, then `claude plugin update cracked-skills@cracked-skills`. You can also enable auto-update for the marketplace in `/plugin`.

### Codex

```sh
codex plugin marketplace add amoutiers/cracked-skills
codex plugin add cracked-skills@cracked-skills
```

To update, run `codex plugin marketplace upgrade cracked-skills`.

### Antigravity

```sh
agy plugin install https://github.com/amoutiers/cracked-skills
```

To update, run the same command again.

### Skills CLI

With Node.js and npm installed, run this from the project where you want to use the skills.

```sh
npx skills add amoutiers/cracked-skills
```

To make the skills available across projects, use the [Skills CLI](https://github.com/vercel-labs/skills) with `--global` instead.

```sh
npx skills add amoutiers/cracked-skills --global
```

## Choose a skill

| Skill | Question |
| --- | --- |
| [`cracked-all`](skills/cracked-all/SKILL.md) | Across all five reviews, which changes should we tackle first? |
| [`cracked-arch`](skills/cracked-arch/SKILL.md) | Where does accidental complexity come from? |
| [`cracked-delete`](skills/cracked-delete/SKILL.md) | What can we remove while preserving behavior and contracts? |
| [`cracked-perf`](skills/cracked-perf/SKILL.md) | Could we run ten times faster and use one tenth of the memory? |
| [`cracked-rethink`](skills/cracked-rethink/SKILL.md) | Are we solving the right problem? |
| [`cracked-tests`](skills/cracked-tests/SKILL.md) | Which realistic regressions could pass the tests? |

The examples below use Codex syntax with the Skills CLI. In Claude Code, replace `$` with `/`. When installed as a plugin, the skills are prefixed with the plugin name, as in `/cracked-skills:cracked-tests` in Claude Code or `$cracked-skills:cracked-tests` in Codex.

## Run all five reviews

Install all six skills and use an agent that supports delegation. Give `cracked-all` a shared scope.

```text
$cracked-all Review the checkout flow from the first payment attempt through order confirmation.
```

Each reviewer starts with a fresh context on the same revision. `cracked-perf` runs last and only measures a baseline here, so its expected gains are estimates. The coordinator checks the main findings against the code, challenges them, reconciles contradictions and ranks recommendations.

## Try a single review

Type the skill name followed by a specific workflow, module, or decision. Give the agent a concrete behavior to check.

```text
$cracked-tests Review the checkout retry tests. If the first payment succeeds
but the response times out, would the tests catch a second charge?
```

Suppose the test only checks that the order ends up marked as paid. Two charges could still pass that check. The agent should point to the assertion, look for another test that checks the number of charges, then introduce the second charge in a throwaway worktree and show whether the tests stay green.

## License

[MIT](LICENSE)
