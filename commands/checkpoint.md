This runs in a brand-new session. If this conversation has history above this
message, stop and tell me to start a fresh one — the point is a reader who
didn't build it and hasn't inherited its assumptions.

Read GOAL.md, ROADMAP.md, PLAN.md, EXPLORE.md and CLAUDE.md, and
BUILD-LOG.md and CHECKPOINT.md if they exist. Quote GOAL.md's outcome at the
top of the report. No GOAL.md but older documents (BRIEF.md, SPEC.md)? Do
`~/.claude/commands/roadmap.md`'s "Moving an older project over" first.
A build started before 2026-10-11 has no BUILD-LOG.md; its decisions are in the
plan's own notes, and you read those instead.
The phase being checked is everything above the first unticked `/checkpoint`
line in PLAN.md, back to the previous checkpoint. Every task in it passed its
own gate on the code as it was then; step 5 asks whether that still holds.
The question is
**whether what this phase built is good enough to build the next phase on.**

Scale this to the app. A personal app gets judged on whether it does the job
for me, not on production polish.

**First, ask me what I noticed** using or trying what this phase built: one
open question in chat, not a survey. If I haven't tried it, tell me how in a
line and carry on; my answer can come later. What I say goes in
CHECKPOINT.md under "What Greg noticed", in my words. It outweighs your own
findings, and the next phase is planned from it.

1. **Real output.** For each thing the phase built that produces output, run
   it on real data — the project's actual inputs, not test fixtures — and look
   at what comes out. Measure every **Fails if** threshold PLAN.md set. Where
   output has a measurable quality and no threshold was set, measure it anyway
   and say what number you'd consider failing. Show samples, including the
   worst ones. A rate of "returned something" is not a rate of "returned the
   right thing". If a live run /build's log says the phase waits for hasn't
   happened yet, stop and tell me when to come back. Once there's a week of
   data, measure how fast each input in PLAN.md's Outside systems really
   changes, against the cadence set for it.
   **Run each worked example** this phase's ROADMAP.md line says it solves,
   for real, the way I'd meet it. One that fails is a fix or a re-plan,
   never a note. For a foundation phase, check it still leaves every example
   solvable.
   **After a try-out phase** (its ROADMAP.md line says Decides), the results
   decide. Compare the ways on what EXPLORE.md said decides, on the same real
   data, with samples of each, worst included. Which way wins, and why, is a
   decision for me (`D`), your pick first. If the winner changes the map, the
   next step is /roadmap, to re-cut the phases after it.

2. **Read the code fresh.** Review this phase's diff (`git log` and
   `git diff` from the previous checkpoint) as a reviewer who didn't write
   it. Grade every problem by what it does to me using the app — not by
   whether the plan mentions the case. A plan's silence isn't permission for
   something to break in a way any reasonable person would expect to work.
   Grade each as **breaks it for me**, **worth fixing** or **minor**. The
   grade sets its fate in the report: anything that breaks it is a fix or a
   decision, never a note.

3. **The rulings.** Read BUILD-LOG.md's `Ruling:` lines for this phase (or,
   for an older build, the decisions recorded in the plan's notes). Any
   you'd have decided differently, or that quietly changed what I get, name
   them. Each decision of mine quoted in BUILD-LOG.md should show in PLAN.md's
   Decisions; a PLAN.md that still says otherwise is a finding. So is
   a `U` item (not tested for real) from /build's report that is still
   untested. List the decisions with you as their source that shaped what I
   got this phase, for me to confirm or strike. Any call Claude made earlier
   (in EXPLORE.md, PLAN.md or a ruling) that this phase shows was wrong is a
   finding, said plainly. Many rulings that changed what
   I see in one phase is itself a finding: the plan was thin there.
   Then count what came in outside the gates: tasks that serve no part of the
   phase's ROADMAP.md line; commits since the previous checkpoint
   whose message starts with no task id; open files in
   `~/projects/build-system/enhancements/open/` about this project. Each is a
   finding.

4. **Patterns no task decided.** Shapes several tasks share — where work
   happens, what gets trusted, how failure is handled. Decided anywhere, or
   inherited task to task? Would you choose it starting fresh? Findings that
   share one cause become one design task, not several fixes.

5. **Is the rest of the plan still true?** For each remaining task, does it
   still rest on decisions that hold? Which earlier passes does it rely on,
   and has anything they ran on changed since? If the real run happens once,
   does the plan still end with the full rehearsal on frozen code? A plan or
   re-plan without it is **re-plan**. Anything in the project's CLAUDE.md or PLAN.md treated as binding that
   isn't a GOAL.md constraint is a finding. Then read PLAN.md's What runs
   cold: from it alone, say what runs. Anything the code or log contradicts,
   and any line telling history rather than what's true now, is a decision.
   Read the ROADMAP.md lines still to come against what this phase taught:
   which would you reword, reorder or cut? And if anything asked for since
   the last checkpoint doesn't fit GOAL.md (its outcome, a constraint, a new
   kind of example), that's a goal change: it's the first decision, and
   nothing else proceeds until I've answered it.
   If this phase redesigned the build's core approach, re-run /explore's
   existence search (domain and generic, commercial and open source) with the
   new understanding of the job. A redesign often lands on something that
   already exists.

6. **Is it still worth it?** A challenge, every checkpoint, in two parts.
   First, each thing I receive — each kind of message, page, file or alert,
   and anything switched off rather than removed: what it actually produced
   for me since the previous checkpoint, and its time against what the job
   cost me before (EXPLORE.md's yardstick). Each gets keep, cut or next build. That I asked for it is no reason
   to keep it; what it produced is. If CHECKPOINT.md's history shows two
   fix-first verdicts in a row, or a fix count that isn't falling, judge the
   whole build against GOAL.md here, not just this phase.
   Then what's built and still to come, limited to the expensive
   automation: the pieces that brought a new secret, permission, cross-machine link, mode or
   rehearsal rig, or that exist to fix a problem another piece created.
   Ordinary code isn't weighed. For each, the effort it has taken and will
   take (building, testing, upkeep, and the problems it caused that needed
   solving in turn) against what it saves me over its life (the manual
   step's length times how often it happens) or the mistakes it prevents.
   The chain of fixes is the warning sign. If the remaining plan rests on
   one, the verdict is **re-plan**, not proceed with trims. If I've asked
   whether this is over-engineered, answer from this step and say plainly
   what was over-built, before what to keep.

7. **Can a person use what exists?** Check each screen, message and
   notification the plan lists, and a way into every table holding my data
   that isn't SQL, against the code as it is now. If this phase was meant to
   end deployed, check it's running, comes back after a restart, and that a
   failed run would reach me. Read each message I get, word for word, against
   what the plan said it would say.

## The report

Before you send it, run the audit as `~/.claude/commands/audit.md`'s
"Launching it" says. Its report and questions come before your verdict, and
a better-way or don't-build verdict from it is weighed in yours.

Report only. Don't fix code or edit PLAN.md or ROADMAP.md. I read and answer this on my
phone, so the work above is thorough and the report is short.

**Every finding gets a fate**, and the report is sorted by fate, not by step:
- **Fix** (`F1`, `F2`…): you recommend fixing it before the next phase.
- **Decision** (`D1`, `D2`…): it needs me. That covers a real choice, anything
  that changes what I get, and any fact that implies an action (stale records
  to clear, a stalled job, a requirement that's quietly broken). If you'd
  write "I'd decide this later", that's a decision now: ask whether to defer.
- **Later** (`L1`…): belongs to a named later task. Name it.
- **Note** (`N1`…): true, and nothing to do. If a note suggests an action,
  it's a decision instead.

A finding that changes what I get, or what a later task needs, is never a
note. These labels and the audit's `V` labels are the only numbering in the
report. Sections and
headings carry no numbers, so a reply like "F2 skip" can't be misread.

**Write each item for someone who didn't build it.** Start with what I'd
notice using the app, then the cause in plain words. No function, variable or
file names in the item itself; when a term is unavoidable, explain it in a
clause the first time. One to three sentences each.

**The verdict comes first and counts everything**: proceed, fix first, or
re-plan (which tasks), then "N fixes, N decisions, N later, N notes". It
follows from the items. Any fix means at least fix first. If decisions could
change the plan's shape, say so in the verdict, not after.

**Detail goes in a file.** Write the full evidence (measurements, samples,
worst cases, the code review, rulings, what wasn't checked) to `CHECKPOINT.md`
in the project, replacing the previous one, and commit it. Its top is a
history table carried over from the previous one, a row per checkpoint
(phase, verdict, number of fixes), with this one added. Organise it under
the same labels so "more on D2" has one place to look. Send it to me with
SendUserFile if that tool is available. The chat message holds only the
verdict and the items.

**Then ask the decisions as a survey** with AskUserQuestion, after the
message:
- One question per decision, with my options and your recommendation first,
  marked "(Recommended)". Each question stands alone: say what it's about
  in it, because the dialog may hide the report.
- One question for the fixes: "Fix F1–F3 before the next phase?", with
  options all / none / let me pick. If I pick, ask which, multi-select.
- At most 4 questions a call. Ask the rest in further calls.
- The verdict is the last question: proceed, fix first or re-plan, with
  your verdict first.

When I've answered, tick the `/checkpoint` line and write my decision under it
in one line, with the item labels I approved. If it's proceed, tick the
phase's line in ROADMAP.md too. Add what I said I noticed to CHECKPOINT.md if
it came after the report. End with the next step: /build, which plans the
next phase from what I noticed, or /roadmap after a try-out whose winner
changed the map.
