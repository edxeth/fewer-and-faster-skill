# fewer-and-faster

`fewer-and-faster` is a performance skill for coding agents. It helps you find repeated work, measure what makes you wait, and check whether a fix helped.

Suppose a page fetches 100 orders in one query, then looks up the customer separately for each order. Faster queries still leave you with 101 calls. The agent checks whether it can fetch the customers together, then compares the results and times the page again.

## Install

Run the [Skills CLI](https://skills.sh/docs/cli) in your project:

```sh
npx skills add edxeth/fewer-and-faster-skill
```

For a manual install, copy the [whole skill folder](skills/fewer-and-faster) into your agent's skills directory. Keep the `references` folder with `SKILL.md`.

## Use it

Tell the agent what you wait for and what you want it to do. Here are examples for each mode:

| Task | Example request |
| --- | --- |
| Diagnose | "Why does the pre-push check take six minutes? Report the cause without changing anything." |
| Measure | "Add a query count and database time to each request log. Check that concurrent requests get separate counts." |
| Budget | "How long does our test job normally take? Propose a time limit that accounts for variation between runs." |
| Optimize | "Speed up the orders page. Keep the same results and show me the query counts and timings before and after." |
| Impact | "What will this change add to the cost of future pushes and merges? Include changes that won't touch these files." |

In Pi, you can invoke the skill directly:

```text
/skill:fewer-and-faster Why does saving one file rebuild the whole project?
```

## Assess the cost of development checks

Ask why one check is slow to get a diagnosis of that check. To see where you wait across the whole process, ask for an audit on a clean checkout. Use Impact to compare a local change, branch, or pull request with its base.

```text
/skill:fewer-and-faster Why do we wait longer for checks than we did last month?
/skill:fewer-and-faster What will my uncommitted changes cost on future merges?
```

The [assessment](skills/fewer-and-faster/references/feedback-loop.md) separates the checks you run to land a change from the checks that future changes inherit. It explains what each costly check protects and what a cheaper alternative could miss.

Impact reports findings without editing files. The agent starts with existing results and asks before expensive runs. Without timings, it can explain which checks apply but cannot say how long they take.

## Read the results

The agent separates total work from elapsed time. If two jobs start together and take 60 and 58 seconds, you wait 60 seconds. Cutting 20 seconds from the first job saves only two seconds of waiting if the second job stays unchanged.

For a speed comparison, the agent alternates runs of both versions under comparable conditions. It reports the sample size, the spread, and how to repeat the measurement. If the difference falls within normal variation, the result is inconclusive.

If you ask only for a diagnosis, the agent leaves your code alone. For a fix, it checks that the behavior you rely on still holds. The agent needs your approval before it adds a check that blocks builds or requests.

## Method and license

The [skill instructions](skills/fewer-and-faster/SKILL.md) follow John Nunemaker's [Fewer and Faster](https://www.johnnunemaker.com/fewer-and-faster/). The references cover [common causes of slowdowns](skills/fewer-and-faster/references/areas.md) and [changes that can break behavior even when tests pass](skills/fewer-and-faster/references/traps.md).

[MIT license](LICENSE) · [Changelog](CHANGELOG.md)
