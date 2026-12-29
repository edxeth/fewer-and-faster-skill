# fewer-and-faster

My agent skill for performance work in any repository, after John Nunemaker's [Fewer and Faster](https://www.johnnunemaker.com/fewer-and-faster/): measure how often work runs and how long it takes, do the costly work fewer times, make the rest faster, keep measuring.

- **Use it:** agents load it by themselves when something is slow, when you ask to profile, add counts or timings, check whether a change made something slower, or set a time budget. Type `/skill:fewer-and-faster` to load it by hand.
- **Where it lives:** the repository is `~/projects/agent-skills/fewer-and-faster`. The installed path `~/.agents/skills/fewer-and-faster` links to [skills/fewer-and-faster](skills/fewer-and-faster), not the repository root.

The installed folder contains [SKILL.md](skills/fewer-and-faster/SKILL.md), [causes and checks by area](skills/fewer-and-faster/references/areas.md), [safety traps](skills/fewer-and-faster/references/traps.md) and the [MIT license](LICENSE). See [CHANGELOG.md](CHANGELOG.md) for changes and test results.

## Changing it

- Every sentence of SKILL.md and its references is loaded by agents in other projects: keep it neutral about language, stack and operating system, state a rule once, and give the description's characters and the body's words before and after a change.
- The description stays at most 1,024 characters (Agent Skills specification). Before changing it, rerun the trigger scenarios `ff-*` of `~/.pi/agent/rsi/orchestration-bench/scenarios/training/` on a candidate made with `candidate --skills-overlay <dir>`, and record the load rates in CHANGELOG.md. Paid runs need the owner's go-ahead with a cost estimate.
- Measure a change to the body with rsi's subagent-bench and `--skills-after` on `perf-profiler-orders-n1`, `worker-tests-fixture-reuse` and `worker-incremental-build`; their rewards saturate, so compare time, tokens and cost.
- The installed folder runs live. Develop in a copy or a Git worktree outside the skills search path. Pass that copy's `skills/` directory to the overlay options above. Bring the change here once its checks pass. Commit when a change passes its check; never push without the owner's approval.
- No AGENTS.md here: an agent that reads this skill would get it injected into its session.
