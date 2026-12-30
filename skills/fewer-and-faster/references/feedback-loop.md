# What does verification cost?

Answer the question asked. Start with the project's instructions, configuration
and existing results. A clean checkout is enough to explain what would run.
No history means unknown drift, not zero change.

## Trace the work

Follow the commands people and agents use through wrappers to what runs.
Separate what's defined, enabled, required and observed. A hook on disk may
be inactive; a manual check can block a merge. Say when settings aren't
visible. Identify the trigger, selection rules and what waits for the result.
Include scheduled or optional work without charging it to every change.

- **Today:** trace a typical change and any expensive exception. Include
  work outside automation, such as repeated local verification.
- **Impact:** name the base and candidate. Include intended uncommitted
  work; separate unrelated edits. Which revision supplies the rules for this
  change? Distinguish the cost to land it from what it makes others pay.
  Compare the same representative future edits under both sets of rules,
  including an unrelated edit. Follow shared inputs, not just changed tests:
  startup, fixtures, generated cases, dependencies and cache invalidation
  can multiply work. Separate a one-time rebuild from recurring work.
- **Trend:** compare like workloads with a dated reference. Split periods
  when triggers changed. Separate slower runs from more changes, checks
  or attempts. Check machine load, competing agents and cache state before
  blaming the code. Attribute a trend to one change only when comparable
  runs isolate its effect.

Read private session histories only on request. Configuration can show
which commands run, not whether two commands actually run the same tests.
If evidence ends there, report the uncertainty and name the smallest useful
measurement. Leave the user's working tree and index untouched. Compare
revisions from records or isolated copies. Don't stash edits, switch the
user's branch, commit, push, merge or deploy to measure. Check for side
effects before replaying anything. Get approval before costly runs.

## Explain the difference

Report per eligible event first. For totals, use observed counts under the
same rules and show the arithmetic. Label projections and assumptions.
Count repeated work once per execution, not again under its wrapper.
Separate retries after changed inputs or required independent checks from
avoidable reruns, such as repeating a suite to recover discarded output.
Check inputs, environment and required proof before suggesting reuse.

Follow actual starts and finishes through queues and setup. On failures,
distinguish the first actionable result from the final verdict. Don't add
overlapping waits or assume every job starts together. If two jobs finish
at 87 and 88 seconds, cutting 30 seconds from the latter saves only one
second of waiting if other timings hold.

When timings exist, report both numbers: elapsed wait and total runner
time. For the latter, sum job durations, not queue time. Neither measures
CPU time, billed cost or time a human was blocked. Where measured, include
memory pressure and competition between agents or nested workers.

## Report for a decision

Lead with the largest supported effect and who pays it. Distinguish what
you measured from what you inferred. Give the relevant before, after and
difference, including time to first useful failure and completion when
known. Cite the evidence. Separate inherited costs from changes. Report
no material difference when supported. Missing data or noise can't prove it.

For each costly check at issue, name the failure it guards against or say
that's unknown. Distinguish needing the protection from needing it this
often or this early. Recommend the cheapest credible next step, stating
what it could miss or catch later. A proposed alternative isn't proven
equivalent. Leave any change of coverage, frequency or budget to the owner.
