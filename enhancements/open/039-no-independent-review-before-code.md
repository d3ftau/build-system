# Enhancement: the pipeline only ever asks for less; nobody outside it says "good idea, wrong way"

**Status: OPEN (fix written 2026-11-30, unverified)** (recorded 2026-11-30, build-system session). Greg:

> *"What happened to the audit step? We're completely missing an independent concept and plan review"*

> *"It's an independent review of everything, the plan could be fine but for a bad idea"*

> *"It needs to be a ruthless assessment of: will this deliver enough value to be worth the effort. What will I
> actually get from it and is there a simpler way that delivers the same or more value"*

> *"I actually feel like the whole build system isn't really stepping in to help with shaping ideas, it only
> really questions if I'd be happy with less. This function is someone who has watched the whole process unfold
> from the sidelines and isn't someone helping me get what I want done they're there to tell me there's some good
> ideas in there but I'm doing it all the wrong way. … Discovery is the only chance for the system to really
> suggest anything else and sometimes it's only apparent that the idea sucks after a spec or plan is written
> which shows up how convoluted it is"*

## What happened

- The original `/audit` (`333c972`) ran in a fresh session on SPEC.md alone, *"removing the conversation history
  that made an invented constraint feel natural"*. `011` found it pedantic: about 40 findings on tags and wording,
  one useful. `015` (`6838696`) deleted it and kept its five-situation walk at the end of `/spec`, run by the
  session that wrote the spec. The fresh reader went with the pedantry.
- Every challenge point left asks for **less**: `/brief`'s smallest version, `011`'s proportion, `017`'s
  worth-it checks, `026`'s quickest path. Nothing after `/discovery` proposes **a different way**. `/explore` is
  told not to propose a shape, and `/spec` settles it in a line.
- The biggest catches in the record were reshapes, not cuts, and each came from someone outside the session
  that wanted to build:
  - backrest Build 2: "no hands from power-on" for a one-off migration; the answer was two pasted commands
    (`017`). Visible in the brief.
  - deal-hunter: EXPLORE.md listed PriceBuddy as viable; the brief's effective-price rule ruled it out, and the
    build ran seven phases, four ending "fix first" (`026`, `035`). The only manual step that failed was
    remembering to check.
  - shortlister: "deep research" tools never searched (`020`).
  - task-extractor: ClickUp already nagged for free (PLAYBOOK, "the nag that didn't need building").
- The self-run worth-it checks don't catch it: deal-hunter's excused ~1,000 lines as asked-for (`017`'s row).
  When asked plainly by someone not invested, the same model found backrest's two-command shape in one pass.

## The failure modes

1. **A fix aimed at a step's content removed the condition that made it work.** `015` judged `/audit` by its
   findings and dropped the fresh reader with the tag-checking.
2. **Every review after `/discovery` is self-review,** by the session with the history that made the shape feel
   natural.
3. **The pipeline can only subtract.** It asks whether I'd be happy with less, never whether there's a better
   way to what I want.
4. **Convolution shows late.** An idea that sounds fine reads as convoluted only once the spec, plan or build
   log spells it out, and by `/plan` Greg doesn't read the long documents (`026`).

## Fix (written 2026-11-30)

- **`commands/audit.md`**: an outside view, run by a subagent with none of the conversations. It reads every
  document, the build log and AUDIT.md. It asks what I'd actually get, what it costs to build and keep, and
  whether there's a clearly better way, searching for one itself. It reports **no objection**, **a better way**
  (named concretely) or **don't build this**, with at most five `V` findings. Cutting scope isn't its job. It
  speaks up only for a concrete better way, and doesn't re-raise what I've overruled unless something changed.
- **Runs at the end of `/spec`, `/plan` and each `/checkpoint`** (one line in each, pointing at audit.md's
  "Launching it"). The launching session shows the report word for word, first, and asks about every finding,
  including ones it disputes. Reports and my answers are appended to the project's `AUDIT.md`.
- **PLAYBOOK.md**: a section for the audit; the phantom household credited to the cold read.

## Still open

- Verify on the next real build. Did each run get only the fixed prompt? Did it name a better way when one
  existed, and stay quiet when none did? Did it re-raise overruled points? Were any findings the
  tag-and-wording kind `011` cut?
- `/oneshot` has no audit. Its design lives in chat, so a reviewer would only see what the writer chose to
  pass.
- If it works, `/checkpoint` step 6's self-run worth-it check and `017`'s other worth-it lines may be cut
  (the trim planned after the next build).

## Evidence

- `git show 333c972:commands/audit.md`; `git show 6838696^:PLAYBOOK.md` ("Phase 2.5 — Audit"; the household
  example).
- `enhancements/done/011-…` ("`/audit` specifically"), `done/015-…` (Fixes), `open/017-…`, `open/026-…`,
  `open/035-…`, `done/020-…`.
- deal-hunter `EXPLORE.md` (PriceBuddy row) and `BRIEF.md`; backrest `builds/build-2/BRIEF.md` (Done line).
