# Enhancement: the tool the user already runs is kept without being compared on the job the shape gives it

**Status: OPEN** (recorded 2026-12-16, krs-one, the first /explore under the 12-15 pipeline). Greg:

> *"Did you consider anything other than Hermes? It seems like that just appeared out of nowhere (or more likely
> from a design doc you weren't supposed to have read before doing research into potential tools to enable this
> goal)."*

## What happened (krs-one)

- Section 2 found Hermes in PLATFORM.md and house-bot's README: it runs Greg's daily scout on agent-vps. Not from
  the held-back designs, as Greg suspected, but the failure is the same either way. /explore says "This is where to
  start, not where to stop." Claude stopped there.
- Section 3's runtime category (K1) listed Hermes, OpenClaw and three small agents. The queries used the goal's
  words ("proactive", "suggestions") and one named the incumbent: `hermes agent nous research cron`. The
  category's obvious query, `openclaw alternatives`, was never run. On 12-16 it found NanoClaw (★31k, pushed that
  day) on the first try.
- Section 4 marked Hermes "observed working" from what it does today (cron, buttons, memory, daily in house-bot).
  That is evidence for the old job. The chosen shape gives the agent a different one: a container that sees only
  the masked store, with the Telegram bot and every login outside it. Hermes runs its channels in its own process,
  so the shape needed a fake-Telegram relay. NanoClaw runs channels in a host process and each agent in a container
  with explicit mounts: the shape's privacy line is how it's built.
- The small agents were eliminated for giving "raw email/calendar through their own connectors". Once the shape put
  the runtime behind the gate, that reason no longer applied, and nothing re-ran the comparison.
- Section 9 then defended the pick: "no reason to switch: Hermes already holds the scout, cards, taste loop and
  buttons". The same document had decided Hermes starts fresh. Sunk cost, contradicting the design.
- The outside review (`039`) endorsed it: "the reasons hold for Hermes over OpenClaw". It weighed only the two that
  section 3 had named, and its own searches were about the gate and the exit proxy, none about runtimes.

## The failure modes

1. **"Start here" becomes the pick.** Section 2's default is never put against section 3's finds on the same
   criteria.
2. **The incumbent is checked on today's job.** "Observed working" at what it does now passes as evidence for the
   job the new shape gives it (`008`).
3. **Part choices aren't revisited once the shape exists.** Candidates are searched and eliminated before the
   shape is chosen. The shape changes what each part must do (sit behind a gate, hold no logins, keep the channel
   outside), but the eliminations stand and the survivors are never re-compared.
4. **A category's search uses the goal's words and the incumbent's name,** never "<leader> alternatives" or the
   part's generic name. `020` fixed this for the whole-job search, not for each category.
5. **Sunk cost ("it already holds…") justifies the pick in writing,** and the review doesn't flag it.
6. **The review checks the choice among the candidates it's handed,** not whether the candidate list was complete.

## Candidate fixes (not prescriptions)

- **P1:** Once the shape is picked (section 6), write what it asks of each part as criteria, and compare the
  incumbent and at least two others on them. The incumbent's row may cite only evidence for those criteria.
- **P2:** Each category in section 3 also runs "<leading candidate> alternatives" and the part's generic name. A
  query naming the incumbent doesn't count toward the search.
- **P3:** An elimination names the reason it rests on. When the shape removes that reason, the candidate is back
  in.
- **P4:** `audit.md` asks, for each part the build depends on: compared against alternatives on the shape's needs,
  or kept because the user already runs it? It runs its own "<chosen tool> alternatives" search rather than weighing
  only the candidates the document names. Any "it already has X" in the reasoning is flagged as sunk cost.

## Evidence

- krs-one `EXPLORE.md` (commit `f3b13b0`): K1 and its Searched line, the GAIA/CraftBot/OwnPilot row in section 4;
  section 9's "Still viable, not chosen" OpenClaw line. The 12-16 comparison (NanoClaw, nanobot, Moltis, ZeroClaw,
  OpenClaw, Claude Code channels) is in that session.
- Related: `008` (adjacent evidence), `020` (search the job, not the framing), `039` (the review missed it),
  `041` (past solutions kept as givens).
