# Changelog

## Unreleased

- Moved the installable skill and its references under `skills/fewer-and-faster/` with a copy of the license. The skill instructions and discovery description are unchanged.

## 0.1.0 (2026-12-16)

First release.

- SKILL.md: modes (diagnose, measure, budget, optimize), the loop (baseline, goal, rank, fewer then faster, prove and re-measure, keep measuring, report), measuring and safety rules. Description 557 characters, body about 665 words. References: `areas.md` (causes and checks by area) and `traps.md` (changes that break behavior while tests stay green).
- Trigger tests (rsi orchestration-bench, anthropic/claude-opus-5-5:high): slow endpoint with N+1, profile a report, build that redoes work and slow pre-push check load the skill in every run; adding timings loads it in 1 of 2; "did my change make it slower" and setting a CI time budget do not load it on Opus (they did with an earlier, longer description on openai/gpt-6.2-astra). Near-misses (cache bug, crash, styling, error logging, an unrelated feature in code with an N+1) never load it.
- subagent-bench: perf-profiler with the skill listed read it in 17 of 19 runs, with the same reward and about $0.003 more per run; worker opened no skill in 40 runs, so it does not list it.
