---
name: cracked-all
description: Run all five Cracked Skills independently and prioritize findings. Use when asked for a full project review, not a single topic.
---

Run cracked-rethink, cracked-delete, cracked-arch, cracked-tests and cracked-perf on the same revision, including uncommitted changes, each with a fresh independent agent. Give every agent its skill's full instructions, the scope I asked for and the limits below. If you can't delegate, run them one after another and tell me the reviews weren't independent.

Check the findings that matter against the code yourself. Challenge their conclusions, reconcile contradictions and tell me what actually matters, in priority order. Pass on any question an agent needs me to answer.

Read-only audit for every agent. No code changes, except that cracked-tests may break code in its own throwaway worktree. Run cracked-perf last, once every other agent has finished. It measures the baseline only and labels expected gains as estimates.
