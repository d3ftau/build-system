# Enhancement: examples given to show how broad the goal is become the build's job list

**Status: OPEN** (recorded 2026-12-16, krs-one, the /explore review). Greg:

> *"I don't want to build named jobs I want to build the harness to figure out I need them without me asking.
> That's literally the goal here. If that requires starting with a few worked examples that is fine but I want you
> to be clear you've chosen that plan because it's the best way to achieve the goal, not because you coaxed me into
> naming use cases when I didn't want to on purpose"*

## What happened (krs-one)

- **12-15, /brief for Build 1** (since removed, `040`). Its fixed question asked for the by-hand process the build
  replaces. Claude first said there wasn't one, then put forward the 12-14 leak check as the by-hand process. Greg
  corrected it: "This process replaces remembering birthdays, reading emails, putting in calendar reminders, it's
  supposed to replace almost EVERY by hand process I do which should be very obvious from [reading] the roadmap."
  The three were there to show breadth and correct a misreading.
- **The same reply, Claude made them a to-do:** "I'd build the map from email first. Can you walk me through the
  last time you went through your inbox?" It also proposed loosening Greg's own guard in the roadmap, "If a design
  doc starts listing how Greg does some task, it has fallen back into the trap", because it "can be read as ruling
  out a by-hand map at all".
- **The roadmap filed the quote under a topic label:** "By hand: Greg, 12-15: … The step-by-step map isn't written
  yet. Claude proposed starting it with email."
- **The 12-15 /roadmap review** read it as "the by-hand jobs he named (birthdays, reading email, calendar
  reminders)".
- **12-16 /explore:** Claude's own pick had the fallback "Greg names them" if the agent couldn't find his tasks.
  The review wrote "He named three jobs on 12-15 … BT3 says Greg will name his tasks later. He already has," and
  proposed them as the first slice. Claude agreed without reading the rest of the sentence.
- **Fixed in krs-one:** the three became an answer key the agent never sees, to test whether it finds them
  unprompted (EXPLORE D6, R7, BT3).

## The failure modes

1. **A list in the user's words is read as a request.** Examples given to show breadth, or to correct a
   misreading, become scope, a first slice, or a fallback.
2. **Quotes are filed under a topic label, not with why they were said.** "By hand: …" kept the words and lost the
   purpose, and the fragment travelled: roadmap, two reviews, the session.
3. **A fixed question harvests an inventory.** `026`'s by-hand map fits a bounded job (deal-hunter's one search).
   For a goal whose outcome is the system finding the jobs itself, asking the user to list and walk through them is
   the trap Greg's roadmap named, and the session argued to loosen his guard against it.
4. **A review's scope proposal is accepted without reading the quote it rests on.** Agreeing with the reviewer
   passed as checking it.

## Candidate fixes (not prescriptions)

- **P1:** Wherever the user's words are recorded or relied on, quote the whole sentence and say what he was
  answering or correcting. A list he gives is scope only where he asked for those things to be built.
- **P2:** When the outcome is the system finding what to do ("without me asking"), the user's examples become
  held-out test cases: checked against what it finds unprompted, never shown to it, never a slice or a fallback.
- **P3:** /explore section 1's yardstick asks what the job costs as a whole and takes a number. No follow-up asks
  the user to list or walk through tasks unless the goal names a bounded one.
- **P4:** `audit.md`: a finding that adds scope from the user's words quotes the whole sentence and where he asked
  for it. The session reads that sentence before agreeing.

## Evidence

- krs-one: the 2026-12-15 /brief session (04:40 UTC), `history/ROADMAP.md:26` and `:207`,
  `history/AUDIT-roadmap-2026-12-15.md:19`, the 12-16 /explore review and Greg's reply, EXPLORE.md D6, R7, BT3.
- Related: `026` (the by-hand map this misapplies), `003` and `036` (agent-argued items recorded as the user's),
  `040` (/brief removed).
