Read CLAUDE.md, SPEC.md, EXPLORE.md and CHECKPOINT.md (if they exist) and
`~/projects/platform/PLATFORM.md` in full. Inspect the current directory.

Do not create or modify any source files. If you are not already in
plan/read-only mode, treat this instruction as binding: no edits, plan only.

**Proportion.** A personal app. The plan is as long as the build needs and no
longer — a small app is one or two phases. Size each task as the smallest
unit with its own test that's worth checking separately: fold setup, config
and docs into the task whose deliverable needs them, and only split where one
half could be wrong while the other is right.

## 1. Ask me everything first

/build runs without stopping, so the questions it would have stopped for get
asked now, in one go.

List every decision this build will force that **changes what I get or see**
and that neither SPEC.md nor an obvious default settles: a policy, what
happens in a case nobody named, what a message says, what gets kept or thrown
away. Ask them with AskUserQuestion: one question each, your recommended
answer first, marked "(Recommended)", and each question readable on its own.
At most 4 questions a call; ask the rest in later calls. Wait for the answers.
Ask too for anything I have to do that needs nothing built — an account, a
sign-in, hardware — so it's done before /build starts, not a stop halfway.

**New scope is a question, not a task.** Anything BRIEF.md doesn't ask for —
a feature, a kind of output, a job widened — is asked, with "next build"
(ROADMAP.md) recommended. "This build" means BRIEF.md's paragraph and Done
line are rewritten first, then SPEC.md.

Leave off anything technical with a sensible default — library choice, file
layout, config names, lint rules. /build decides those and reports them; you
don't ask about them and don't list them.

**Then weigh the expensive automation, and only that.** Code is automation,
and ordinary code (a function, a script, a check) is never weighed. The test
fires only on a piece that brings a new secret, permission, cross-machine
link, mode or rehearsal rig, or that exists to fix a problem another piece
created. That last one is the clearest warning: a chain of fixes for the
automation's own problems. It also fires on work that runs once per item
(each product, page or post): count it as items × requests or model calls
each, against the daily budgets in SPEC.md's Interfaces. For each piece that fires, one line: the effort
to build and keep it, against what it saves me over its life (the manual
step's length times how often it happens) or the mistakes it prevents. If
the saving doesn't clearly win, it's a survey question for me with that line,
not a task, with "don't build it" as an option and the smallest recommended. Nothing fires, nothing to say.

## 2. Write PLAN.md

First line: `# PLAN — <build name from BRIEF.md>`.

**Order.**
- **An invalidating BET goes first**, proved by the smallest possible slice of
  real code with everything around it faked. Never sequence a build so an
  invalidating answer arrives late.
- **Then the quickest real path to an answer for the decision** DISCOVERY.md
  names, as early as possible: the single simplest case, real at every stage,
  from real input to real output, even if it handles that case badly. It ends
  with a `⏸ STOP`: is this answer accurate enough to act on, and quicker than
  BRIEF.md's By hand? Before it go the cheap, independent things that path
  needs — caches, seed data, sign-ins, cleanup — so they don't slow the first
  run I see. Narrow means fewer cases,
  not pretend data: a pipeline running on stubbed responses proves only the
  wiring. Fake a stage only when the real thing is genuinely unavailable yet,
  and say which task makes it real.
- **Unless the real run happens once** — a migration, a cutover, a run on
  hardware or data that can't be repeated. Say so at the top of the plan.
  Then the early end-to-end run is a cheap probe for unknowns, not the proof,
  and the last task before the real run is the full rehearsal: frozen code,
  the real run's inputs, and a list of what it still does differently from
  the real run. A change after it re-runs the stages it touches. Cutting
  testing never cuts this one.
- **The scaffold is part of that first task**, not a task of its own: Makefile
  with `dev`/`test`/`check`, `.env.example`, `.gitignore`, the platform's
  deploy template, and a first real test. No placeholder test that's meant to
  fail.
- **The first phase ends deployed for real**: running on the platform, back
  by itself after a reboot, and a failed run reaches me through the platform's
  failure route. That's part of the build, not a step after it.
- Then widen, case by case. Never build layer by layer (all models, then all
  services, then all routes).
- **One unknown per task.** A new API, library or pattern each get their own
  task.
- **Re-planning over code that exists** (a redesign, or a checkpoint said
  re-plan): the redesign gets its /checkpoint first. Then start from what
  exists — each module, table, job and timer marked keep or remove. Removing
  is the first task; its check is that those things are gone. Keep every
  /checkpoint line that hasn't run, ahead of any new task.
- **The last task** writes README.md (what it is, how to run it, where data
  lives, what to back up) and brings CLAUDE.md and SPEC.md in line with what
  was actually built.

**Phases.** Group tasks into phases, each ending with its own checkbox line
`- [ ] /checkpoint — <phase name>`: right after the first live run of anything
new, at most about 6 tasks, and always after anything later tasks depend on
for quality.

**My answers** from step 1 go in PLAN.md under `## Answers`, each quoted. A
later answer replaces the one it changes, never sits beside it.

**Each task** is a checkbox line, `- [ ] **T3 — <what it delivers>.**`, then:
- the files it creates or changes
- the FR(s) it satisfies
- **Fails if:** only when its output has a measurable quality (a match rate,
  an accuracy) — the number, measured on real data, below which it isn't good
  enough to build on. Never on a model's accuracy unless EXPLORE.md names the
  decision the result feeds
- **`⏸ STOP`** on the checkbox line itself, only when the task carries a
  decision that step 1 couldn't settle because it needs something the build
  hasn't produced yet (seeing real output first, say), or proves an
  invalidating BET. Say what I'll be asked. Most plans have none.

## 3. Then, after the tasks

- **The map** from SPEC.md's Shape, first in what you show me after the
  audit: one line per part with its per-run counts, so I see what will run
  before the tasks.
- **Human surface check** — a short table. Every FR: which task builds the
  part a person touches, or "server-only" and why that's enough. Every table
  holding a person's data: which task gives a way in that isn't SQL. Any empty
  cell is a missing task — add it.
- **New dependencies**, each with why, and whether the platform already
  covers it.
- **Anything in the spec that's ambiguous or that you'd do differently**,
  stated plainly.

## 4. The audit, before you show me

Run the audit as `~/.claude/commands/audit.md`'s "Launching it" says. Its
report comes first in what you show me. Record it in AUDIT.md when you write
PLAN.md.
