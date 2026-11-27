Build the current phase of PLAN.md. $ARGUMENTS

Read PLAN.md, SPEC.md, CLAUDE.md and `~/projects/platform/PLATFORM.md`. Start
at the first unticked item.

`$ARGUMENTS` can change this, in plain words:
- **A path** — "builds/build-2/PLAN.md" — when the plan isn't in the current
  directory (a repo holding several builds keeps one folder per build; BUILD-LOG.md
  goes next to that plan).
- **"one task"** or **"stop after each task"** — build one task, run its checks,
  report, and stop, the way the old per-task approval worked. For a risky build
  or one I want to follow closely.

**Older plans** (written before 2026-10-11) differ: tasks may be `### Task N —`
headings marked done with ✅ instead of checkboxes — mark them done the way the
plan already does, and don't convert it. They have no `⏸ STOP` marks and were
written when every task stopped for approval, so a "Leaves open" line there is a
decision the plan didn't settle: make it a logged ruling if it's cheap to undo,
and stop and ask if it's expensive to undo or changes what I'd see in a way I
haven't been shown. If the plan carries no such lines, nothing was left open.

If it's a `/checkpoint` line, build nothing. Do the write-down below if this
session built or decided anything, then tell me the phase is complete and the
next step, the same way as the end of the phase report, and stop.

## Run the phase without stopping

Work task after task until the next `/checkpoint` line. An older plan may have
none: then stop at the next phase heading, and if it has no phases either,
after about ten tasks — report and stop, so a long plan never runs to its end
in one go. Don't check in between
tasks — the questions were asked at /plan, and every round trip that carries
no decision just costs me waiting time.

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
- **A ruling that adds expensive automation the plan didn't weigh**: a new
  secret, permission, cross-machine link, mode or rehearsal rig, or a fix for
  a problem another piece created, or per-item work past SPEC.md's budgets.
  Weigh it as /plan does (effort against time saved or mistakes prevented). If
  the saving doesn't clearly win, stop and ask instead of ruling. Ordinary code
  never triggers this.
- **New scope** — anything BRIEF.md doesn't ask for, chat requests included.
  Before any code, ask: a PLAN.md task (checked as /plan checks them, against
  SPEC.md and CLAUDE.md), a ROADMAP.md line (recommended), or don't build it.
  "This build" rewrites BRIEF.md's paragraph and Done line first. A one-line
  fix inside the current task stays in it.
- **A refusal from an outside system** (403, 429, CAPTCHA, a challenge page):
  stop every request to it and reopen its lines in SPEC.md's Interfaces.

## Rulings, not stalls

Everything else that neither PLAN.md nor SPEC.md settles, you decide. Log
each decision in `BUILD-LOG.md` in the project root as it's made:

`T4: Ruling: <what you decided> — <why> — <what it costs if wrong>`

Deviating from the plan without a logged ruling is a decision made in secret.

A ruling may change a rule tagged `[ASSUMED, kept]`; a rule quoting me changes only when I
say so. A number I gave keeps my units and my meaning: reading it another way
is a question, not a ruling. No retry count, threshold or delay goes in that
SPEC.md doesn't hold.

If a ruling **changes what I get or see** — a question /plan should have asked
and didn't — take the smallest choice (between equals, the one easier to undo)
and log it as `T4: Decision that changes experience: …`. If the choice would
be expensive to undo, it's a stop instead.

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
  names, and read the output. Tick the task in PLAN.md and the FRs in SPEC.md
  it satisfies. Commit, message starting with the task id. Append
  `T4: done — <commit> — make check: <result>` to BUILD-LOG.md in the same
  step, plus `not covered: …` for anything the test set up differently from
  real use. If the task changes what runs, update the map in SPEC.md's Shape
  in the same commit.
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
- a decision of mine that changes what I get: SPEC.md, rewriting the line it
  changes, with my words quoted. What it replaced, and when, goes in
  BUILD-LOG.md, never SPEC.md;
- a new service, port or data folder: CLAUDE.md;
- anything a later task needs: that task in PLAN.md;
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
- **What works now** (`W`): what I can do, from my side, and how to see it (a
  URL, a command, the email that'll arrive), and which of BRIEF.md's Done
  items now work for real.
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

**End with the next step as the last line**, exactly what to type, e.g.
"Everything is written down, so it's safe to clear this window. Then type
/checkpoint."
