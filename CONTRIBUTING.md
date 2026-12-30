# Contributing to fewer-and-faster

## Test a change outside your installed skills

Use a separate checkout outside your agent's skills directory. Keep the wording independent of the language, tools, and operating system. State each rule once.

For changes to `SKILL.md`, report the description length in characters and the body length in words before and after. Keep the description within the [Agent Skills limit](https://agentskills.io/specification#description-field) of 1,024 characters. Keep `AGENTS.md` out of this repository so agents that read the skill do not also load repository instructions.

## Check the assessment reports

Use the [evaluation cases](evals/evals.json) to compare the original and revised skill. Give each version the same prompt and input folder in a fresh session. Treat the files as static evidence, not runnable projects. Compare the answers with the expectations after both runs. These cases test the answers, not automatic discovery.

## Maintainer checks

The maintainer uses a separate Pi benchmark suite. These checks are not part of the install. Before a paid run, give the owner a cost estimate and get approval.

- For a description change, use `candidate --skills-overlay <dir>` in `orchestration-bench`. Run the `ff-*` cases in `scenarios/training/`. Record the load rates in the [changelog](CHANGELOG.md).
- For a body change, use `--skills-after <dir>` in `subagent-bench`. Compare `perf-profiler-orders-n1`, `worker-tests-fixture-reuse`, and `worker-incremental-build`. Check that the agents read the assigned skill. Compare time, tokens, and cost even when both versions pass.

For both commands, set `<dir>` to the candidate checkout's `skills` directory. Bring the change into the live checkout and commit it after the checks pass. Get the owner's approval before pushing.
