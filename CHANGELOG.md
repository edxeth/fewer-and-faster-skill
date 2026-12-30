# Changelog

## [Unreleased]

## [0.2.0] - 2026-12-30

### New Features

- [Development check assessments](https://github.com/edxeth/fewer-and-faster-skill/blob/v0.2.0/README.md#assess-the-cost-of-development-checks) show what a change adds to future commits, pushes, merges and CI runs, separate from the cost of landing it. You can also audit a repository's existing checks or compare them with an earlier period.

### Added

- Use [Impact](https://github.com/edxeth/fewer-and-faster-skill/blob/v0.2.0/README.md#assess-the-cost-of-development-checks) to estimate what a change adds to future checks. The report separates recurring costs from the cost of landing the change.
- Ask for a diagnosis of a repository's existing checks or compare them with a previous period. The agent reports what the records establish and which measurements are missing.

### Changed

- Keep profiling a single slow check separate from auditing the cost of checks across stages.
- Compare individual files with the full suite when investigating contention instead of timing every test file by default.
- Limit measurement time and load. Leave time to clean up and report any gaps.
- During unrelated work, agents may briefly point out an obvious recurring check cost without starting an audit.

### Discovery checks

With `anthropic/claude-opus-5-6:medium`, the revision loaded in all seven performance cases and none of five unrelated cases. All twelve task checks passed. The pre-push case took about 20 minutes, including a stress test. The scorer now checks the full instructions in tool output, including shell reads.

In six paired assessments, the revision loaded six times and the original loaded three times. Both met 22 of 24 answer criteria. Each version ran once per prompt. The revised skill kept the single slow-job diagnosis on the profiling path.

All nine worker and profiler runs with the revised skill earned full credit. Both versions earned full credit in all eight complete pairs. The grader returned an invalid item for one original run, so that pair has no comparison. Average agent time, token use, and cost varied too much to establish a reliable change.

The description grew from 557 to 594 characters. The main instructions grew from 666 to 769 words. The optional assessment guide adds 604 words when read.

## [0.1.0] - 2026-12-29

First public release. Install with `npx skills add edxeth/fewer-and-faster-skill`.

### New Features

- [Performance checks](https://github.com/edxeth/fewer-and-faster-skill/blob/v0.1.0/README.md#use-it) help you find repeated work, measure what makes you wait, and verify that a fix helps. The method comes from John Nunemaker's [Fewer and Faster](https://www.johnnunemaker.com/fewer-and-faster/).

### Added

- Ask for a diagnosis without code changes, add counts or timings, set a time budget, or request a fix.
- Compare repeated runs of the old and new versions. The agent reports an inconclusive result when the difference falls within normal variation.
- Install the skill with its [performance guide](https://github.com/edxeth/fewer-and-faster-skill/blob/v0.1.0/skills/fewer-and-faster/references/areas.md) and [checks for changes in behavior](https://github.com/edxeth/fewer-and-faster-skill/blob/v0.1.0/skills/fewer-and-faster/references/traps.md).
