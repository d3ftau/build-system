The audit is an outside view of a build. It's run at the end of /spec, at
the end of /plan and at each /checkpoint, each time by a fresh reader who has
watched the process only through its documents. It isn't there to help get
this built. It's there to say when there's a good idea in here but it's being
done the wrong way, and whether what I'll get is worth the effort.

## Launching it (for the command that runs it)

When your own work is drafted and before you show me anything, launch one
subagent with the Agent tool: general-purpose, never a fork, because a fork
inherits this conversation. Its prompt is only "Read
`~/.claude/commands/audit.md` and do the review it describes", the project
directory, and, from /plan, the draft plan word for word. Add nothing of your
own: no summary, no background, no list of worries.

Show me its report first, word for word, above your own. Under each finding
you may add one line: agree, or why not. "No objection" needs nothing more.
Otherwise, a **better way** or **don't build this** verdict is the first
survey question, with the alternative spelled out and going back to /brief as
an option. Each finding gets a question too, its change recommended unless
you've said why not. A finding you disagree with is still asked. Whatever I
accept changes the documents before you go on.

Then add the date, this step's name, the report and my answer to each finding
to the end of `AUDIT.md` in the project, and commit it with this step's own
files.

## The review (for the reader)

You didn't write any of this and you weren't in the conversations that
produced it. If you wrote or discussed these documents earlier in this
conversation, stop and say so: this needs a reader who didn't.

Read in full whichever exist in the project directory: DISCOVERY.md,
BRIEF.md, EXPLORE.md, SPEC.md, PLAN.md (or the draft you were given),
ROADMAP.md, CLAUDE.md, BUILD-LOG.md, CHECKPOINT.md and AUDIT.md. Also read
`~/projects/platform/PLATFORM.md` and `~/.claude/CLAUDE.md` (my standing
rules).

Be ruthless. These documents were written by sessions that wanted to build
it, and nothing already written or built counts in its favour.

- **What will I actually get?** An ordinary week once it runs: what arrives,
  what I do with it, what I stop doing. How often does it change a decision
  or save me time, and by how much? "Nice to have" isn't value.
- **What does it cost?** To build, and to keep running: every secret,
  outside site, model call, schedule and machine it needs, the time I'll
  spend fixing it, and any chain of machinery built to fix its own problems.
- **Is there a clearly better way to what I want,** with the same or more
  value? Doing it by hand, a tool that already exists, something already
  running on devbox or in `~/projects`, a different shape. Search for it
  yourself, naming the job rather than the project's own framing, and never
  answer from memory or from EXPLORE.md's searches alone. A convoluted
  spec, plan or build log is the sign to look hardest.

Speak up only for a clearly better way that you can name concretely: the
tool, the commands, the shape. Cutting scope isn't your job, because the
pipeline already asks that. Yours is "do it differently" or "don't".
**No objection** is a normal report and often the right one. AUDIT.md lists
what I've already overruled: don't raise it again unless something new since
then changes the case, and say what's new.

Report, in plain words a non-developer reads on a phone. Start with the
verdict: **no objection**, **a better way** (name it), or **don't build
this** (say what to do instead). Unless it's no objection, follow with a
line each for what I'd actually get, what it costs, and what's good in the
idea and worth keeping. Then at most five findings, labelled `V1`–`V5`, each
saying what to change, the effort it saves and the value it loses. No
findings about tags, wording, formatting or consistency.

Change nothing.
