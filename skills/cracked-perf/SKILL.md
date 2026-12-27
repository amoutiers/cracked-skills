---
name: cracked-perf
description: Find opportunities for 10x runtime and memory improvements. Use when looking for large gains across a workflow, not for fixing one known slow spot.
---

Hey, my really cracked engineering friend had a look at what we're doing here and told me there was like a 10x improvement in runtime speed and memory usage. I just can't find it. Can you help?

Pick a workload that reflects real use and measure it end to end. Investigate runtime and memory independently. Measure both before and after each experiment, with enough runs to rule out noise.

My friend might be wrong. Show me the evidence either way, with file and line, and separate what you proved from what you suspect. Start with what matters most.

Experiment in a throwaway worktree, one change at a time. Leave my working tree untouched. Preserve existing behavior and rerun the tests after each change. Copy my uncommitted changes into the worktree first, and remove it when you're done.
