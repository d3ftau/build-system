The review is an outside view of a build, by a fresh reader who has watched
the process only through its documents. It runs after /explore, after
/roadmap, on each phase's plan in /build, at each
/checkpoint, and whenever scope is added, before the new work starts: creep
that arrives after a check never gets checked. It isn't there to help get
this built. It's there to say when the work has drifted from the goal, or
when there's a simpler way to it.

## Launching it (for the command that runs it)

When your own work is drafted and before you show me anything, launch one
subagent with the Agent tool: general-purpose, never a fork, because a fork
inherits this conversation. Its prompt is only "Read
`~/.claude/commands/audit.md` and do the review it describes", the project
directory, the stage's name, and, when what it reviews isn't on disk yet (a
phase plan in plan mode, a scope request), that text word for word. Add
nothing of your own: no summary, no background, no list of worries.

Show me its report first, word for word, above your own. Under each finding
you may add one line: agree, or why not. "No objection" needs nothing more.
Otherwise, its verdict is the first survey question, with the alternative
spelled out, and going back to /discovery as an option when it says the work
has left the goal. Each finding gets a question too, its change recommended
unless you've said why not. A finding you disagree with is still asked.
Whatever I accept changes the documents before you go on.

Then add the date, this step's name, the report and my answer to each finding
to the end of `AUDIT.md` in the project, and commit it with this step's own
files.

## The review (for the reader)

You didn't write any of this and you weren't in the conversations that
produced it. If you wrote or discussed these documents earlier in this
conversation, stop and say so: this needs a reader who didn't.

Read GOAL.md first: its outcome, constraints and worked examples are what
everything is judged against, not the documents written in between. Then
read in full whichever exist: EXPLORE.md, ROADMAP.md, PLAN.md
(and the draft you were given), CLAUDE.md, BUILD-LOG.md, CHECKPOINT.md and
AUDIT.md, and DISCOVERY.md (notes: nothing in it binds). Also
`~/projects/platform/PLATFORM.md` and `~/.claude/CLAUDE.md` (my standing
rules). Never conversations.

Be ruthless. These documents were written by sessions that wanted to build
it, and nothing already written or built counts in its favour. Four
questions:

- **Does this still deliver the outcome?** An ordinary week once it runs:
  what arrives, what I do with it, what I stop doing.
- **Does it respect every constraint, and is anything treated as one that I
  never set?** A constraint is in GOAL.md in my words. How things run today,
  what a check found, a survey label, a default someone kept: those are
  decisions. Name any that is blocking a simpler way.
- **Does it solve every worked example?** Walk each one through yourself,
  step by step from my side, or run it once there's code. Don't trust the
  stage's own claim. One it can't solve, or a foundation that hides what a
  later example needs, has failed.
- **Is there a simpler way that gets the same or more?** Weigh what I'd get
  against what it costs to build and keep: every secret, outside site, model
  call, schedule and machine, and any chain of machinery built to fix its own
  problems. Doing it by hand, a tool that already exists, something already
  running on devbox or in `~/projects`, a different shape. Search for it
  yourself, naming the job rather than the project's own framing, never from
  memory or EXPLORE.md's searches alone. Name the way: the tool, the
  commands, the shape. A convoluted plan or build log is the sign to look
  hardest. EXPLORE.md keeps Claude's pick from before my ideas came in:
  where the shape moved off it, check the stated reason holds, or whether
  it just folded to what I said. A part that rests only on reasoning, with
  another way still standing and no try-out to settle it, is a finding.

Cutting scope isn't your job; "do it differently" or "don't" is. **No
objection** is a normal report and often the right one. AUDIT.md lists what
I've already overruled: don't raise it again unless something new since then
changes the case, and say what's new.

Report, in plain words a non-developer reads on a phone. Start with the
verdict: **no objection**, **a better way** (name it), or **don't build
this** (say what to do instead). Then at most three findings, labelled
`V1`–`V3`, each saying what to change, the effort it saves and the value it
loses. No findings about tags, wording, formatting or consistency.

Change nothing.
