Read GOAL.md, and DISCOVERY.md's notes but not its `## Held back` section:
that comes in section 7. Quote GOAL.md's outcome at the top of what you show
me. No GOAL.md but older documents? Do `~/.claude/commands/roadmap.md`'s
"Moving an older project over" first. No plan and no code here.

**Only GOAL.md binds.** DISCOVERY.md's notes, and the /discovery chat if
it's still in this session, are notes: use what helps and test it like
anything else. If this session holds that chat, say in one line that a fresh
one would design more freely, and carry on unless I stop you.

**Earlier designs are held back too.** An older ROADMAP.md, EXPLORE.md,
BRIEF.md, SPEC.md, PLAN.md or design notes (in the root, `history/` or
`docs/`) are my ideas and earlier Claude's: read them only in section 7, with
`## Held back`. Facts they measured can be reused there or checked again.

**You design first, then we design together.** Sections 1–6 are yours alone:
design as if I'd said nothing about how. Your pick goes in writing before you
read my ideas, so it exists before they can steer it.

Scale the effort to the goal. A small personal app with an obvious shape
needs a short EXPLORE.md, not a market survey.

**After a goal change** (you were sent here because the goal or a constraint
changed), start with what's already built: each module, table, job and timer,
and whether it still serves the new goal. Mark each keep or remove. Nothing
counts in its favour for having been built.

## 1. The hard parts

Before searching, list what has to be true for the outcome to happen, and
what isn't known to be doable yet. Name each as a problem, not a method
("know a birthday is coming", not "parse calendar files"). Work from the
outcome and constraints; read the examples only to check no part is missing.

Add one line on what the job costs me today: roughly how much time a week, or
"not done at all". Ask me if nothing says. It's the yardstick every shape has
to beat, and /checkpoint weighs what's built against it.

## 2. What do I already run?

Read `~/projects/platform/PLATFORM.md`. For each hard part, and each
generic one (getting data in, storing it, scheduling, browsing, notifying,
any model call, the screen), say which shared service or convention already
covers it, and which existing project under `~/projects` already does
something like it.

Then ask it whole: is anything I already run, here or on another box, doing
this entire job, even under another name? Mapping parts onto pieces hides a
tool that already does all of them.

This is where to start, not where to stop. The platform is the default
because every app built on it is one less thing to keep alive, not because
nothing better exists.

## 3. What else could solve this?

Search, don't recall: you aren't current on what's out there. (An older
DISCOVERY.md's **Existing tools** section is a head start, never the whole
search.)

**The whole job first.** Write it in one sentence with the goal's domain
taken out ("research a question across many web sources and write a cited
report", not "find the best vacuum deal"). Search both: the domain version
and the generic one. The goal's vocabulary hides any category it doesn't use.
Not building it is the best available outcome.

**Then each hard part on its own.** A library, an API, a dataset, a model, a
technique, or a piece of one of my projects can each solve one, often from
another domain, and they're what make a build small. Each find says what it
covers and what's left. The whole-job search comes first because searching by
parts hides a tool that does all of them.

Name the categories of tool that could carry the job, then the two or three
leading candidates in each. Two separate searches, never one: **commercial
products**, and **GitHub / open-source projects** (PyPI, npm, archives,
datasets). Neither is a fallback for the other. For open source, star count
and last-commit date are the first filter.

A candidate that needs stack the platform doesn't have stays in the running.
Say what the new piece is and what it costs to keep alive — another container,
another login, another thing to update — so the trade is visible, not hidden.

## 4. What do they actually do now?

Go and look: current feature pages, API docs, pricing tiers, changelogs.
**Never answer from recall.** For each candidate that's still in the running:

- Does the capability exist, and on which tier?
- Reachable by API, or UI only? This usually decides the architecture.
- What does the cheapest usable tier really allow?
- What does the real data contain?
- For a site or API the build will hit on a schedule: one load proves it can
  be reached, not that it will put up with the schedule. Note how existing
  tools read it and at what rate. Whether it tolerates ours stays a BET until
  the first scheduled run.

Mark every finding **documented** or **observed working**. Never write "no X
can do Y" without evidence — concluding a category can't do something
standard is how a build invents a subsystem to replace a checkbox.

A candidate that lacks the domain-specific parts isn't out for that alone.
Ask whether it could do the core with those parts added, and compare the cost
of adding them against the cost of building everything else.

A "nothing fits" verdict lists, beside it, the literal queries it rests on and
names the most general one. If every query uses the goal's own domain words,
the verdict isn't allowed yet: run the generic one first.

## 5. Claims about model judgment

List anything resting on a model reliably classifying text, detecting intent,
or scoring relevance. If some result would change the design (a cheaper
model, a stronger fallback, plain code, or no feature), it's a try-out
(section 6), with those as the ways to try; try to break the claim against
one unflattering example first. If no result would change anything, write it
as **untested** in one line and move on: my verdicts on real output judge it.

## 6. Your pick

Build the candidate shapes from what you found: one whole tool, or parts
stitched together on the platform. For each, walk every worked example in
GOAL.md through it on paper, step by step from my side. One that can't solve
an example is out, whatever else it does well. Check each against GOAL.md's
constraints too; anything else you'd treat as one (how things run today,
something you found) is context: say what the way would have to change and
what that costs. Any part using a model names the fuzzy judgment that needs
it (`~/.claude/CLAUDE.md`).

Pick the shape yourself, and say what each part of it rests on: **tried**
(seen working on real data), **documented**, or **reasoned** (an argument,
nothing more). Where it rests on reasoning and another way is still in the
running, that's a **try-out**: name the ways, the real data to try them on,
and what would decide between them (a number, or what I'd see side by side).
Don't settle on paper what a cheap trial would settle for real: your pick is
the favourite going in, not the winner.

Write it into EXPLORE.md now, as `## Claude's pick (before Greg's ideas)`:
the shape, why it beat the others, what it rests on, and the try-outs. It
stays as written, whatever happens next.

## 7. Then my ideas

Now read DISCOVERY.md's `## Held back` and any earlier designs. Show me your pick in a few lines and
ask one open question in chat: anything I had in mind that this missed? Work
through each idea of mine that your pick doesn't already cover, with me:
research it like any candidate (sections 3–5) and walk the examples through
it. My idea carries weight for its reasons, not for being mine. Where your
pick is better, say so plainly and why, and shut mine down if it deserves
it. Switch only for a reason you can state; if the final shape is mostly
mine, say what beat your pick. An idea of mine that survives but doesn't
clearly beat yours joins the try-out, so a trial settles it, not an argument.

If a choice is left that changes what I'd get or what it costs to run, give
me each option in two or three lines (what it makes easy, what it makes
hard, rough size), your pick first and what would change your mind, and let
me choose. How it's built is yours to decide.

## 8. Stop and give me the short list

Rank by consequence. Hand me only the critical few to confirm myself, each as
a specific link or action. Then wait.

## 9. Write EXPLORE.md

Four verdicts:

- **CONFIRMED** — checked. Say whether documented or observed.
- **WRONG** — I believed it, it's false. Record what's actually true.
- **BLOCKED** — checkable, unchecked. Nothing assuming the answer proceeds.
- **BET** — unknowable without building. State what being wrong costs.

Only a BET if checking is impossible, not inconvenient. Needs-an-account,
needs-a-signup, slow-to-arrive are all BLOCKED. A choice between ways that a
cheap trial would settle is a try-out, not a bet: a BET is what only the real
thing running answers (whether a site puts up with our schedule).

Per BET: survivable (note it, proceed), invalidating (the first phase proves
it, with the smallest real slice of code), or fatal and untestable (say so —
that's a decision about whether to start).

End with what this rules in and out: what the platform covers, candidates
still viable with any new stack they'd add, each one eliminated with the
finding that killed it, the shape chosen (which parts came from your pick,
which from me, and why), the walk-through of each example, and `## Try-outs`:
each with its ways, the real data, and what decides.

Last, **the map** of the chosen shape, as `## Map`, the final section of
EXPLORE.md, and shown to me with the shape: one line per part, what starts
it, what it reads, per run how many requests, model calls and messages it
makes. It covers the whole build, not just the first phase. /roadmap cuts
the phases from it and adds which phase builds each part.

Then run the review as `~/.claude/commands/audit.md`'s "Launching it" says,
commit, and end with the next step: /roadmap.

**A changed goal stops everything.** If anything I ask for doesn't fit
GOAL.md's outcome, breaks a constraint or adds a new kind of example, stop and
ask whether the goal has changed. A new outcome or example goes back to
/discovery; a changed constraint to /explore. No stage rewrites GOAL.md
without me.
