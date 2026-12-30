---
name: fewer-and-faster
description: 'Measure performance before optimizing. Use when anything is slow or should be faster or cheaper, including pages, endpoints, queries, N+1 calls, jobs, test suites, CI, pre-push checks, builds and startup. Use for profiling, benchmarking, adding counts or timings, investigating regressions or timeouts under load, and setting latency or CI time budgets. Also use to audit the development feedback loop or assess how a local change or PR affects future commit, push, merge or CI costs. On unrelated work, briefly flag obvious recurring check costs without loading the skill or starting an audit.'
---

# Fewer and Faster

Measure how often each piece of work runs and how long it takes, do the costly
work fewer times, make what remains faster, and keep measuring
([John Nunemaker, 2016](https://www.johnnunemaker.com/fewer-and-faster/)).

## Pick the mode

- **Diagnose** (why is it slow, profile, find hot spots): measure, rank, report.
  When diagnosis is all that was asked, change nothing; when the request also
  asks for a fix, diagnose first, then optimize if its condition holds.
- **Measure** (add counts or timings): add them, and check they count the right
  unit and that overlapping or failed units cannot mix their numbers.
- **Budget** (set or enforce a goal): measure the current value and its noise,
  then propose the threshold. A check that fails builds or requests is project
  policy: add it only with the owner's agreement.
- **Optimize** (make it faster or cheaper): the loop below.
- **Impact** (what a change adds or saves on future checks): report only.

To find why one check, suite or build is slow, use the loop below.
For Impact or an audit of check costs across stages or over time, follow
`references/feedback-loop.md` instead of the loop and report below.
The measuring and safety rules still apply. Keep required tests.

## The loop

1. **Baseline.** Measure the outcome the user cares about. For each unit of work
   (request, job, test file, build step), count runs and time them, and do the
   same for the calls inside it: database, cache, network, file, subprocess. Use
   existing telemetry first. Record the version, machine, load and cache state.
   Keep the measurement repeatable.
2. **Goal.** Use the given target, or propose one from the baseline and say it is
   yours. Stop here if the baseline already meets it.
3. **Rank.** For total work, rank by frequency × mean cost; for latency, follow
   the critical path and its waits; measure CPU separately. Split the time before
   optimizing one part of it.
4. **Fewer, then faster.** Remove repeated work first; speed up what remains
   only if re-measuring shows the goal still missed.
   `references/areas.md` lists common causes and checks per area.
5. **Prove and re-measure.** Show behavior is unchanged (Safety), then measure
   again with the same method and conditions.
6. **Stop at the goal, keep measuring.** Name what keeps collecting the numbers
   (an existing metric or log, or the rerun command). Propose new permanent
   collection; do not add it unasked.
7. **Report.**

## Measuring

- Bound the investigation. Before a costly replay or stress test, check
  the time left, limit load and repetitions, and reserve time for cleanup.
  Stop once the evidence answers the question. If the next run won't fit,
  report the gap rather than starting it.
- For "fewer", prefer exact counts on fixed inputs (statements per request,
  compiler calls per build) to timings.
- To compare timings, alternate old and new in the same session over several
  rounds, and first run old against old to see the noise. Report sample size and
  spread. If the difference is within the noise, say inconclusive.
- Measure safely: replay only trusted, repeatable workloads on isolated data. A
  plan that executes statements (such as `EXPLAIN ANALYZE`) runs only on
  disposable data. Never reset shared statistics or someone else's environment,
  and keep private values out of logs.

## Safety

- Keep behavior identical unless the user agreed otherwise. Run the tests that
  cover the change; where none cover an output, save it for a few real inputs
  before editing and compare after. A new or changed check must fail on the
  broken behavior before you trust it.
- Read `references/traps.md` before you reuse a value read earlier, keep data
  across units of work, batch claims or writes, move a check, or change timers or
  test waits.
- Work that a decision record, design note or comment says is deliberate needs
  the owner's decision: report it with its measured cost.
- Get an independent review when a mistake would cost money, access or data, or
  the change touches concurrency or shared caches. If no reviewer is available,
  say so and hold back the risky change.
- In tests, keep intentional deadlines, assertions and test-by-environment
  coverage. Replace fixed sleeps with waits for readiness and completion. Changing
  runner time limits or CI budgets is project policy: propose it.
- Drop a change whose gain does not pay for its risk.

## Report

Unless the task sets a format: the answer first; the numbers with their
conditions and noise; how behavior was proven unchanged; candidates you dropped
and why; what was not verified; how measurement continues, with the rerun
command; findings outside the goal, one line each, not fixed.
