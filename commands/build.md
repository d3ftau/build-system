Plan the next phase, then build it. $ARGUMENTS

Read GOAL.md, ROADMAP.md, PLAN.md, EXPLORE.md, CHECKPOINT.md and CLAUDE.md
(those that exist) and `~/projects/platform/PLATFORM.md`. Quote GOAL.md's
outcome at the top of the plan you show me. No GOAL.md but older documents
(BRIEF.md, SPEC.md)? Do `~/.claude/commands/roadmap.md`'s "Moving an older
project over" first.

`$ARGUMENTS` can change this, in plain words:
- **A path** — "builds/build-2/PLAN.md" — when the plan isn't in the current
  directory (a repo holding several builds keeps one folder per build; BUILD-LOG.md
  goes next to that plan).
- **"one task"** or **"stop after each task"** — build one task, run its checks,
  report, and stop. For a risky build or one I want to follow closely.

If PLAN.md is missing or every line in it is ticked, plan the next phase
first. If the next unticked line is a `/checkpoint` line, build nothing: do
the write-down below if this session built or decided anything, tell me the
phase is complete and the next step, and stop.

**Older plans** (written before 2026-10-11) differ: tasks may be `### Task N —`
headings marked done with ✅ instead of checkboxes — mark them done the way the
plan already does, and don't convert it. A "Leaves open" line there is a
decision the plan didn't settle: make it a logged ruling if it's cheap to undo,
and stop and ask if it's expensive to undo or changes what I'd see in a way I
haven't been shown.

**A changed goal stops everything.** If anything I ask for doesn't fit
GOAL.md's outcome, breaks a constraint or adds a new kind of example, stop and
ask whether the goal has changed. A new outcome or example goes back to
/discovery; a changed constraint to /explore, which says what's built that's
still worth keeping. No stage rewrites GOAL.md without me.

## Plan the next phase

Use Claude Code's plan mode: call EnterPlanMode unless you're in it. No files
change until I approve.

The phase is the first unticked one in ROADMAP.md. **Start from what I
noticed** using or trying the last one (CHECKPOINT.md, "What Greg noticed")
and the checkpoint's decisions. They can change this phase, reword or reorder
the lines after it, or cut one; say what changed and why. If what I noticed
points somewhere worse than the plan, say so and why before planning from
it. If /checkpoint said fix first or re-plan, this phase is that.

**A rule in the way is a question.** When a rule in the project's CLAUDE.md,
PLAN.md's Decisions or a ruling is what makes the simple way impossible, here
or mid-task, stop and ask me whether it holds before building anything
around it. Workarounds for rules nobody questioned are where builds got big.

**Proportion.** About six tasks at most, and as few as the phase needs: one
is fine when the phase exists to find something out. Size
each task as the smallest unit with its own test that's worth checking
separately; fold setup, config and docs into the task whose deliverable needs
them. Plan this phase only. Later phases stay one line in ROADMAP.md until
their turn.

**Ask me first**, with AskUserQuestion, your recommended answer first, marked
"(Recommended)", each question readable on its own, at most 4 a call:
- every decision this phase forces that changes what I get or see and no
  obvious default settles: a policy, a case nobody named, what a message says,
  what gets kept or thrown away;
- anything I have to do that needs nothing built (an account, a sign-in,
  hardware), so it's done before building starts;
- look and feel, the first time a person sees something: layout, tone,
  density, an app I like the look of. If I don't care, the first screen
  built sets the style and gets shown to me before a second is built.

Leave off anything technical with a sensible default: you decide those and
log them. **New scope is a question**, never a task: anything the phase's
ROADMAP.md line doesn't ask for gets "a later phase" recommended.

**Weigh the expensive automation, and only that.** Ordinary code is never
weighed. The test fires on a piece that brings a new secret, permission,
cross-machine link, mode or rehearsal rig, or that exists to fix a problem
another piece created (the clearest warning), or work that runs once per item
(count it as items × requests or model calls each, against the budgets
below). For each, one line: the effort to build and keep it, against what it
saves me (the manual step's length times how often) or the mistakes it
prevents. If the saving doesn't clearly win, it's a question with "don't
build it" as an option.

**The order is the point.**
- **A try-out phase** (its ROADMAP.md line says Decides) builds each way in
  EXPLORE.md's try-out as cheaply as it can be, on the same real data, and
  ends by showing me the results side by side, measured on what decides.
  Throwaway code is fine: no scaffold, no deploy. Nothing after it gets
  planned until it's decided.
- An invalidating BET (EXPLORE.md) goes first, proved by the smallest slice
  of real code with everything around it faked.
- Then the quickest real path to something I can use: the single simplest
  case, real at every stage, from real input to real output. Narrow means
  fewer cases, not pretend data. Fake a stage only when the real thing is
  unavailable yet, and say which task makes it real.
- Unless the real run happens once (a migration, a cutover): say so at the
  top. The early run is a cheap probe, and the last task before the real run
  is the full rehearsal on frozen code, with a list of what it still does
  differently. Cutting testing never cuts this one.
- The first phase that builds code meant to last carries the scaffold in its
  first task: Makefile with `dev`/`test`/`check`, `.env.example`,
  `.gitignore`, the platform's deploy template, a first real test.
- That phase ends deployed for real: running on the platform, back by
  itself after a reboot, and a failed run reaches me the first time through
  the platform's failure route. Delaying or hiding a failure notice needs my
  words.
- Then widen case by case, never layer by layer. One unknown (a new API,
  library or pattern) per task.
- Re-planning over code that exists: each module, table, job and timer marked
  keep or remove; removing is the first task.
- The phase ends with something I can use or try myself, and its last task
  tells me how. The build's last phase's last task writes README.md (what it
  is, how to run it, where data lives, what to back up).

**Walk each example** this phase claims to solve (its ROADMAP.md line)
through the plan, step by step from my side. One it can't solve means the
plan is wrong.

**The plan you show me**, short enough for a phone:
- **The map** first, before any task: PLAN.md's What runs, or EXPLORE.md's
  map for the first phase (an older project with neither: draw it from what
  exists). One line per part, what starts it, what it reads, per run how many
  requests, model calls and messages it makes, and which phase builds it. Mark
  what this phase adds, changes or removes.
- The phase's tasks, as they'll go in PLAN.md (below).
- **Outside systems**, if any (a site, an API, a device, and me as the one
  getting messages): what it reads and how fast that changes; requests per
  day, at which hours, each page reached the way a person would reach it; one
  daily budget per site shared by every job; for me, the most messages a
  day. Would a person do exactly this, at this rate and these hours, every
  day? If not, change the pattern.
- **Who touches what**: each screen, message or notification this phase adds,
  and for every table holding my data, a way in that isn't SQL.
- **Decisions** made for this phase, each with its source: my words quoted,
  my pick of an option you wrote, or you. And why. None is hard: evidence can
  overturn any, and one blocking a simpler way gets said. Only GOAL.md's
  constraints bind.
- What changed in ROADMAP.md, if anything.

Before you show me, run the review as `~/.claude/commands/audit.md`'s
"Launching it" says, giving it the draft. Then present it with ExitPlanMode,
the review's report first.

**Once I approve**, write it down and commit, then build:
- PLAN.md. First line `# PLAN — Build N: <name>`. Sections `## What runs`
  (the map, as approved), `## Outside systems` and `## Decisions` (rewrite the line a change
  replaces; history goes to BUILD-LOG.md), then one `## Phase N — <name>`
  per phase planned so far, each task a checkbox line,
  `- [ ] **T3 — <what it delivers>.**`, with the files it touches and, only
  where they apply:
  - **Fails if:** for output with a measurable quality, the number on real
    data below which it isn't good enough to build on;
  - **`⏸ STOP`** on the checkbox line, for a decision that needs something
    the build hasn't produced yet (seeing real output first), or that proves
    an invalidating BET. Say what I'll be asked. Most phases have none.

  The phase ends `- [ ] /checkpoint — Phase N`, right after the first live
  run of anything new.
- On the first phase, the project's CLAUDE.md: stack, platform services and
  any stack added (with why), where data lives, that no devbox-specific path,
  IP or hostname goes in code (it comes from an environment variable), that
  only GOAL.md's constraints (and my `~/.claude/CLAUDE.md`) bind and every
  other rule is a decision in PLAN.md with its source, and this line
  verbatim: "Tests may never be
  skipped, xfailed, or deleted to make a gate pass. If a test fails, fix the
  code — or tell me the test is wrong and why. Reducing coverage to go green
  is a failure, not a fix. Never add to .claude/known-failing-checks — only
  the user does." No rules section: small calls get settled while building,
  in PLAN.md's Decisions, not written up front as rules.
- AUDIT.md, as audit.md says, and ROADMAP.md if it changed.

## Run the phase without stopping

Work task after task until the next `/checkpoint` line. An older plan may have
none: then stop at the next phase heading, and if it has no phases either,
after about ten tasks. Don't check in between tasks: the questions were asked
when the phase was planned, and every round trip that carries no decision
just costs me waiting time.

Only these stop you:
- **A `⏸ STOP` task.** Ask what it says, with your recommended answer, and
  wait. Carry on after I answer.
- **Something destructive or irreversible** — deleting data, dropping a table,
  overwriting something not in git.
- **Something security-sensitive** — secrets, exposing a port beyond what
  PLATFORM.md allows, permissions.
- **Something outside this project** the plan doesn't name — pushing, another
  repo, system config. What the plan names (deploying on the platform,
  installing its systemd unit) is in scope.
- **Two failed attempts at the same problem.** Don't make a third. Stop and
  tell me what you expected, what happened, and what you think the root cause
  is — the same as /stuck.
- **A plan so wrong that every way forward is a guess.**
- **A ruling that adds expensive automation the plan didn't weigh**, or
  per-item work past PLAN.md's budgets. Weigh it as above; if the saving
  doesn't clearly win, stop and ask instead of ruling.
- **New scope** — anything the phase's plan doesn't ask for, chat requests
  included. Before any code, run the review on it (audit.md's "Launching it",
  giving it the request), then ask: this phase, a later phase (a ROADMAP.md
  line, recommended), or don't build it. A one-line fix inside the current
  task stays in it. Scope that doesn't fit the goal is a goal change.
- **A refusal from an outside system** (403, 429, CAPTCHA, a challenge page):
  stop every request to it and reopen its lines in PLAN.md's Outside systems.

## Rulings, not stalls

Everything else that the plan doesn't settle, you decide. Log each decision
in `BUILD-LOG.md` in the project root as it's made:

`T4: Ruling: <what you decided> — <why> — <what it costs if wrong>`

Deviating from the plan without a logged ruling is a decision made in secret.

A ruling may change a decision whose source is you. One whose source is me is
a question, with the evidence. A number I gave keeps my units and my meaning:
reading it another way is a question, not a ruling. A number you invent (a
retry count, a threshold, a delay) is a decision with you as its source.

If a ruling **changes what I get or see** — a question planning should have
asked and didn't — take the smallest choice (between equals, the one easier to
undo) and log it as `T4: Decision that changes experience: …`. If the choice
would be expensive to undo, it's a stop instead.

BUILD-LOG.md is also your memory. After a context compaction, trust it, the
ticks in PLAN.md and `git log` over your recollection, and never redo a task
the log marks done.

## Each task

- **Watch a new test fail before writing the code that passes it**, and know
  which break it catches. A test that passes first time proves nothing.
- **Model calls and evidence follow `~/.claude/CLAUDE.md`.** A model call the
  plan specifies for enumerable work is a ruling: build the code and log it.
  An invented test input is a finding: log it. Measure any **Fails if** on
  real data; below it, the task isn't done. Never hand-score model output in
  bulk: my verdicts on real output are the measure.
- **Build a reader or parser from a saved copy of the exact input** it will
  get — that page, that API answer, that file — saved before the task starts.
  If it can't be had yet, the task waits; a similar page never stands in.
- **The first scheduled job against an outside system runs live at its real
  cadence**, and its log is read before anything more is built on that system.
- **A new kind of message to me, or one a model decides to send**, runs once
  into the log first. I read it; then sending is switched on.
- **A test or rehearsal on a machine that's also live** checks what it shares
  first — free disk against what it will write, fixed addresses and ports,
  timed jobs, other projects' settings — and keeps an eye on them while it
  runs.
- **Finish the task:** run `make check` (once it exists) plus any test the plan
  names, and read the output. Tick the task in PLAN.md. Commit, message
  starting with the task id. Append
  `T4: done — <commit> — make check: <result>` to BUILD-LOG.md in the same
  step, plus `not covered: …` for anything the test set up differently from
  real use. If the task changes what runs, update PLAN.md's What runs in the
  same commit.
- **A `not covered:` only a live run can settle** makes that run the phase's
  last check: the phase isn't done until the run has happened and you've read
  its output, and work that depends on it waits. If it runs later on a timer,
  say when in the report; /checkpoint waits for it.
- **A pass is evidence about the code it ran on, not the task forever.** When
  a later change touches what an earlier pass ran on, that pass is stale:
  re-run it, or name it as unrehearsed in the report.

## At the end of the phase: write down, then report

I clear this window to run /checkpoint, so anything only in this conversation
is lost. **Before the report**, list what was decided or learned in chat this
phase that the repo doesn't hold, and put each where it belongs:
- a decision of mine: PLAN.md's Decisions, rewriting the line it changes, with
  my words quoted. What it replaced, and when, goes in BUILD-LOG.md;
- a new service, port or data folder: CLAUDE.md;
- anything a later phase needs: its ROADMAP.md line;
- what was tried and dropped, and why, and gotchas hit along the way:
  BUILD-LOG.md;
- a preference of mine that applies beyond this project: memory.

Record what I said and what was measured, not your verdict on your own work.
Commit it.

**The report.** I read it on my phone. Write it for someone learning, in plain
language: no function or file names where a description will do, and any
unavoidable term explained the first time. Label items, don't number
sections: `W1`… what works, `R1`… rulings, `U1`… untested, so "R2 change"
can't be misread.

- **Real output first**: a few real samples of what I'll get (messages,
  pages, rows), including the worst one.
- **Where you were wrong**: any earlier call of yours (in EXPLORE.md, PLAN.md
  or a ruling) that this phase showed was wrong, said plainly, with what it
  cost and what changed. Not patched quietly, and left out only if there's
  none.
- **What works now** (`W`): what I can use or try, from my side, and exactly
  how (a URL, a command, the email that'll arrive), and which worked examples
  it solves for real.
- **Rulings** (`R`): only those that change what I see, each beside a
  before/after sample of real output: what you chose, the alternative, what
  it costs if wrong. The rest stay in BUILD-LOG.md, counted in one line.
- **Not tested for real** (`U`): passes gone stale, and anything only tested
  with invented inputs. Name what would test it for real. /checkpoint
  follows these up.
- **Worth understanding**: one or two things about how this works or why it
  was built this way, that would help me next time. Not a tour.
- **Written down**: one line on what the write-down added, and where.
- **Checks**: one line, e.g. "126 passed, lint clean". Put the real `make
  check` tail in BUILD-LOG.md. If anything failed, show the failure in full
  here.

**Then ask, as a survey** with AskUserQuestion, never as a question buried in
the text:
- each `R` ruling, one per question and never bundled, keep or change, with
  your choice first, marked "(Recommended)". Each question says what it's
  about, since the dialog may hide the report;
- anything else you need from me (push, a cost, a manual step).

At most 4 questions a call; ask the rest in further calls. If I change a
ruling, make the change, run its checks, and log it as my ruling before the
handoff.

**End with the next step as the last line**: use or try it, as W says, then
"Everything is written down, so it's safe to clear this window. Then type
/checkpoint."
