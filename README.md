# Cracked Skills

Five read-only skills for coding agents. Each starts with a bold engineering claim and asks the agent to test it against your codebase.

> An expert engineer suspects a 10x runtime improvement is hiding in this codebase. I can't find it. Can you?

That’s the premise behind `cracked-perf`. The “cracked” engineer is fictional. The agent starts by profiling the workload. If the suspected bottleneck accounts for only 5% of runtime, even eliminating it entirely would save just 5% of the total time.

All five prompts ask the agent to **prove or disprove the hypothesis** and leave the code unchanged. You decide what to change after reviewing the evidence.

## Installation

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
| [`cracked-arch`](skills/cracked-arch/SKILL.md) | Where does accidental complexity come from? |
| [`cracked-delete`](skills/cracked-delete/SKILL.md) | What can we remove while preserving behavior and contracts? |
| [`cracked-perf`](skills/cracked-perf/SKILL.md) | Could we make the whole workload ten times faster? |
| [`cracked-rethink`](skills/cracked-rethink/SKILL.md) | Are we solving the right problem? |
| [`cracked-tests`](skills/cracked-tests/SKILL.md) | Which realistic regressions could pass the tests? |

## Try it in Codex

Type the skill name followed by a specific workflow, module, or decision. Give the agent a concrete behavior to check.

```text
cracked-tests Review the checkout retry tests. If the first payment succeeds
but the response times out, would the tests catch a second charge?
```

Suppose the test only checks that the order ends up marked as paid. Two charges could still pass that check. The agent should point to the assertion, distinguish a possible failure from a reproduced one, and look for another test that checks the number of charges.
