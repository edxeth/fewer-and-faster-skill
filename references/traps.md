# Traps

Speed changes that keep every existing test green and still break behavior.
Check the ones that apply before you hand off.

## Reusing a value read earlier

- **Pairing reads from different moments.** A list read earlier shown next to a
  version number read later lets a save pass its staleness check and overwrite a
  newer edit. Read related data in one consistent snapshot.
- **A call in between can write.** If anything between the two reads can change
  the data, the second read is load-bearing.
- **A check moved relative to a write or a clock reading.** Moving an access
  check before an update, or reading the clock once instead of twice, can miss
  a revocation or an expiry in between.
- **A merged read adds a dependency.** Combining two lookups can make the simple
  one require what only the other needed.

## Keeping data across units of work

- Keep only immutable data that does not depend on the unit (no user, locale,
  connection or arguments).
- Never keep a failed or partial load: validate at startup and fail there, or
  never publish a half-built object.
- Key it completely, and rebuild when anything that feeds it differs.
- Name how it is invalidated: deploy, version, or modification time.
- Counters for one operation belong to that operation's context, not to a
  process-wide variable; check that overlapping, consecutive and failed
  operations cannot mix their numbers.

## Batching claims, publishes and writes

- A batch holds its items for longer: every item must still meet its own
  deadline, including after a crash or retry, and the lease must cover the whole
  batch without delaying recovery past those deadlines.
- After a crash, a whole batch can be resent; duplicates can block other work
  even when consumers discard them.
- Batched updates change lock order; check against other writers.

## Timers and test waits

- A time limit raised as a catchable error can be swallowed by code that catches
  everything; prefer limits enforced outside the code under test.
- A blocking call often cannot be interrupted until it returns.
- Real timers in the code under test race the test's own waits; use controlled
  clocks and test the real limit separately.
- A fixed sleep as a barrier ends on its own on a slow machine; block on
  something the test controls and observe that the subject is waiting before you
  act.
- A short timeout that is the behavior under test starts only after its setup is
  ready.
- A check that something is pending after a fixed number of steps passes a
  version that finishes a little later; observe a real signal.

## Shared configuration

- Before removing an allowance, a lint exception or a runner flag, find
  everything that relies on it.
- A wrapper around a client changes where errors appear to come from; keep
  error reports pointing at the caller.
