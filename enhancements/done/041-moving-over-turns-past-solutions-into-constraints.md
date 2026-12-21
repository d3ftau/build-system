# Enhancement: moving a project over turns the user's past solutions into constraints

**Status: DONE (P1–P3 landed 2026-12-15 in `roadmap.md`'s moving-over step and `discovery.md`'s solution test; P4 dropped 2026-12-21, see below)** (recorded 2026-12-15, krs-one, the first /roadmap run under the
12-15 pipeline). Greg, on the GOAL.md draft:

> *"The constraints are far too specific. Other than own hardware everything is just offering solutions about
> privacy. The constraint is not sharing sensitive data directly to the agent or the cloud. I'm pretty disappointed
> this new step has failed on the first use, with the exact failure mode that was called out in the design"*

## What happened (krs-one)

- /roadmap's "Moving an older project over" drafted GOAL.md from ROADMAP.md's K1–K8 and Greg's quotes in the
  session write-up. Its rule: "constraints only where a line quotes me saying it must hold".
- The draft had five constraints, each with a real quote of Greg's:
  - own hardware;
  - personal data judged and masked at home before any cloud model reads it, with "arrive by" giving a date away
    folded in;
  - only a model at home sees a name and that person's interests together;
  - Greg can watch for leaks for weeks;
  - everything from the phone.
- Three of them were privacy mechanisms Greg had chosen on 12-08, 12-12 and 12-15. Only "own hardware" was a fact
  about his world. The one fact underneath the privacy quotes was Greg's new sentence: "not sharing sensitive data
  directly to the agent or the cloud".
- The draft did question methods, but only ones that named a tool: Qwen, and "a reasoning model". Masking, a local
  model and watching for leaks are methods too, and they passed because no product was named.
- The other direction went wrong too. Old K3 ("cloud models do the thinking") rested on local models being too
  slow, so the draft recommended it as a decision, under 12-15's "today's state isn't a constraint". Greg: "My
  hardware is already top tier. Unless there's some massive breakthrough it's definitely a constraint." Where the
  line falls is his call, and the draft can't settle it from the "today's state" rule alone.
- The final GOAL.md: own hardware, cloud models think, no sensitive data directly to the agent or the cloud, and
  mobile first ("this needs to be mobile first", added back after the sweep struck it).

## The failure modes

1. **A quote of the user wanting something passes as "saying it must hold".** A solution the user chose is quoted
   as firmly as a fact about his world, so the rule lets both through.
2. **"Names a method" is read as "names a tool".** Only product names (Qwen, Haiku) got questioned. A method
   described in plain words (mask it, keep it at home, watch for leaks) went straight in.
3. **Several quotes about one concern became several constraints,** instead of the one fact underneath them,
   stated as what must hold or must never happen.
4. **The draft has no fresh reader.** The review runs after the roadmap, so the GOAL.md draft reaches the user
   checked only by the session that wrote it, a session holding the whole history of how each mechanism was chosen.

## Candidate fixes (not prescriptions)

- **P1: Group the quotes by concern first, then write one constraint per concern,** stated as what must hold or
  must never happen, with no how. For each one ask: could a different solution meet the same concern? If yes, the
  quote is a decision and its source, and the concern is the constraint candidate.
- **P2: Show the draft as the fewest constraints that cover the quotes,** with a separate list of what became a
  decision, each with its quote. The user then adds back a constraint, rather than pruning the mechanisms out.
- **P3: Ask about the borderline ones, never recommend from a rule.** "Today's state isn't a constraint" and "a
  quote means it must hold" both misfired here, in opposite directions. Where a line could go either way, the
  question goes to the user with no "(Recommended)".
- **P4 (dropped 2026-12-21, Greg: "Drop it"):** the second move-over under P1–P3 (shortlister, at its first
  /checkpoint) turned 8 hard rules into 2 constraints, both facts about Greg's world (phone, buying in
  Australia), with no solutions let through. Reopen with P4 if a draft again needs solutions stripped out.
  Was: **Consider a fresh-reader pass on the GOAL.md draft** (`audit.md`'s "is anything treated as a constraint
  that I never set?"), before the user sees it, in both `discovery.md` and `roadmap.md`'s moving-over step.

## Evidence

- krs-one: `GOAL.md` (first commit), ROADMAP.md's K1–K8 before and after the move, and the 2026-12-15 /roadmap
  session.
- Related: `036` (defaults harden into rules), `040` (goal words lost), proposal-2026-12-15 ("Only Greg sets a
  constraint"; "a constraint that names a method gets questioned").
