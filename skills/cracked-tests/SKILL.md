---
name: cracked-tests
description: Find false confidence and blind spots in the test suite. Use when asked whether the tests would catch a real regression.
---

Hey, a cracked engineer friend looked at our tests and said we could completely break some of our most important features and still have a green test suite. I can't figure out how. Can you show me?

Prove it: break one important behavior at a time, run the tests and show me what stays green. Check that the tests pass before you start, and never run them against shared or production services. If you can't run them, say so and call the gap suspected, not proved.

My friend might be wrong. Show me the evidence either way, with file and line, and separate what you proved from what you suspect. Start with what matters most.

Break things only in a throwaway worktree. Leave my working tree untouched. Copy my uncommitted changes into the worktree first, and remove it when you're done.
