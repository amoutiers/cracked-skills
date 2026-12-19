# Cracked Skills

Six read-only skills for coding agents. Five test bold engineering claims against your codebase. The sixth, `cracked-all`, runs all five investigations and helps you decide what to tackle first.

> An expert engineer suspects a 10x runtime improvement is hiding in this codebase. I can't find it. Can you?

That’s the premise behind `cracked-perf`. The “cracked” engineer is fictional. The agent starts by profiling the workload. If the suspected bottleneck accounts for only 5% of runtime, even eliminating it entirely would save just 5% of the total time.

The five individual prompts ask the agent to **prove or disprove the hypothesis** and leave the code unchanged. You decide what to change after reviewing the evidence.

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
| [`cracked-all`](skills/cracked-all/SKILL.md) | Across all five reviews, which changes should we tackle first? |
| [`cracked-arch`](skills/cracked-arch/SKILL.md) | Where does accidental complexity come from? |
| [`cracked-delete`](skills/cracked-delete/SKILL.md) | What can we remove while preserving behavior and contracts? |
| [`cracked-perf`](skills/cracked-perf/SKILL.md) | Could we make the whole workload ten times faster? |
| [`cracked-rethink`](skills/cracked-rethink/SKILL.md) | Are we solving the right problem? |
| [`cracked-tests`](skills/cracked-tests/SKILL.md) | Which realistic regressions could pass the tests? |

## Run all five reviews

Install all six skills and use an agent that supports delegation. Give `cracked-all` a shared scope.

```text
cracked-all Review the checkout flow from the first payment attempt through order confirmation.
```

Each reviewer starts with a fresh context on the same revision. Reviews can run in parallel within available limits, with profiling isolated from competing work.

The coordinating agent checks the evidence, flags disagreements, and ranks recommendations by dependencies, impact, effort, and risk. For example, if one reviewer proposes speeding up a step that another says can be removed, the first question is whether that step is required.

## Try a single review in Codex

Type the skill name followed by a specific workflow, module, or decision. Give the agent a concrete behavior to check.

```text
cracked-tests Review the checkout retry tests. If the first payment succeeds
but the response times out, would the tests catch a second charge?
```

Suppose the test only checks that the order ends up marked as paid. Two charges could still pass that check. The agent should point to the assertion, distinguish a possible failure from a reproduced one, and look for another test that checks the number of charges.
