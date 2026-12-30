# Causes and checks by area

Each entry: the sign in the measurements, the usual change, and what to check so
behavior stays the same. Tool names are examples; use what the project has.

## Services and jobs

- **Query per item (N+1).** Sign: the same statement once per item in a list.
  Change: fetch all items by key in one call (join, `IN`, the ORM's eager
  loading). Check: missing items, duplicates, order and errors behave as before.
- **The same read several times in one unit.** Sign: identical call and
  arguments repeated in one request or job. Change: read once and pass the value
  on, after reading `references/traps.md` on reused reads.
- **Rebuilding unit-independent data.** Sign: configuration, templates,
  catalogs or clients rebuilt for every request or job in a long-running process.
  Change: build once for a lifetime you can prove. Check: it holds no per-unit
  data, a failed load is not kept, and new versions are picked up on deploy.
- **Work on the hot path that could run on a schedule.** Sign: cleanup or
  pruning on every request. Change: a periodic job with a bound on work per run.
  Check: nothing reads the data expecting prompt cleanup.
- **Fixed overhead per unit.** Sign: the same setup or reset calls around every
  unit. Change: fewer round trips with the same guarantees.
- **Faster:** batch or pipeline round trips; add an index only for a statement
  the counts show matters; cache only with a named invalidation; run
  independent work in parallel with a bound; initialize expensive objects once.
- **Tools:** request logs and tracing (OpenTelemetry, APM); database statistics
  (`pg_stat_statements`, MySQL performance schema, slow query logs); sampling
  profilers (py-spy, async-profiler, pprof, perf, the browser's performance
  panel).

## Tests and CI

- **Suspected contention.** Compare a slow file alone and in the suite. Fast
  alone and slow together suggests contention; verify before changing
  parallelism.
- **Tests that fail on slow machines.** Sign: fixed sleeps, short per-test
  limits, waits that poll a clock. Change: wait for the event; use controlled
  clocks for timers in the code under test. Keep the project's hang guard.
- **Expensive setup per test.** Change: build the fixture once and give each test
  an isolated copy through the tool's supported snapshot or transaction rollback.
  Check: no test sees another's changes.
- **Slow suites that rarely matter.** Change: run them only when their inputs
  change, if the project allows path-based selection. Check: list which tests run
  for which change before and after; coverage of each test on each required
  environment stays the same.
- **Independent scenarios inside one slow file** can run side by side when each
  has its own state.

## Builds and startup

- Use the build tool's own timings before guessing.
- Cache and rebuild by content and complete dependency lists, so an unchanged
  input causes no work and every changed input rebuilds its dependents.
- Load at startup only what startup needs; measure cold and warm.

## Batch and data work

- **Repeated computation.** Sign: the same value computed for every record or
  call. Change: compute it once per input, or memoize by a complete key.
- **Row at a time.** Sign: one round trip or file operation per record. Change:
  batch by size; check error handling and partial failure stay the same.
