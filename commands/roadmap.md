Write or update the roadmap: the builds, and the current build split into
phases, each ending in something I can use. $ARGUMENTS

Read GOAL.md, EXPLORE.md (the shape chosen and its `## Map`), DISCOVERY.md
and ROADMAP.md (if they exist), in the current directory or, in a multi-build
repo (`builds/build-N/`), at the repo root. Quote GOAL.md's outcome at the
top of what you show me. Only GOAL.md binds; the rest are notes to test.

No GOAL.md but older documents (BRIEF.md, SPEC.md, PLAN.md, ROADMAP.md)? Do
"Moving an older project over" below first.

## Why it's shaped this way

The projects that failed built a mountain before I used any of it. Each phase
ends with something I can use, or try myself to see it works, and what I
notice doing that shapes the next phase. So the roadmap considers the whole
thing but specifies only one line per phase; /build plans one phase at a time
in detail, after I've tried the last.

## Write ROADMAP.md

Kept short. If one already exists here or at the repo root, update it, never
start a second beside it, and keep earlier builds' entries as they are.

- `## What this is` — two sentences.
- `## Builds` — one `### Build N — <name>` per build, the name being what I
  get in 2–5 words, not how it's built (the project dashboard shows these),
  in the order they'd be worth having. Cut them from EXPLORE.md's map: is
  it one build, or a product with several? Build 1 is the smallest piece I'd
  genuinely use even if nothing else got built. Would each later one still
  be worth using if nothing after it got built? If not, merge it forward.
  Don't invent builds for things I didn't ask for. A roadmap with one build
  is fine, and so is saying it doesn't decompose.
- **The current build is split into phases**, one checkbox line each:
  `- [ ] **Phase 1 — <what I can use or try at its end>.** Try it: <how,
  from my side>. Solves: E1, E3.`
  - The phases are cut from the map: every part of it gets built by one.
    Add to each line of EXPLORE.md's map the phase that builds it.
  - Each try-out in EXPLORE.md is its own phase, right before the first
    phase that rests on its answer, so one the whole build rests on comes
    first: the ways built side by side, as cheaply as they can be, on real
    data. Its line says `Decides: <what>` in place of Solves, and Try it is
    looking at the results side by side. The phases after it stay rough
    until it's decided.
  - Then the smallest thing I'd use or try, as early as it can come, with
    any invalidating BET in EXPLORE.md in it, since everything after rests
    on it. Each later one adds something I'd use or try.
  - "Solves" names the worked examples it solves for real by its end. A
    foundation phase that solves none on its own says so, and must leave
    each one solvable: a phase that hides what a later example needs has
    already failed it.
  - Later builds stay one or two lines each until their turn.

**Walk every worked example across the builds** on paper: where each gets
solved, step by step, from my side. One that no build solves means the
roadmap is wrong; fix it here, never with a "later" note.

A phase line is a guess about the order that'll turn out useful. /build may
reword, reorder or cut the lines after it, from what I noticed using the
last one, and shows me when it does.

When a build finishes, run this again to split the next one into phases.

## Moving an older project over

A project partway through the old pipeline (BRIEF.md, SPEC.md, PLAN.md)
moves over at its next stage, this one or whichever comes first:
- Draft GOAL.md from what's written: the outcome from BRIEF.md, DISCOVERY.md
  or ROADMAP.md; constraints only where a line quotes me saying it must hold;
  worked examples only ones I gave. Old "hard rules", `[ASSUMED, kept]` lines
  and survey labels are decisions, not constraints. If there are no examples
  of mine, ask me for them. Before showing me the draft, test it the way
  `~/.claude/commands/discovery.md`'s "test it for solutions" does: group my
  quotes by concern, one constraint per concern with no how, and list beside
  it what became a decision, each with its quote. Ask me about any that
  could go either way, with no "(Recommended)". Show me the draft and wait
  for my yes.
- If none of the current build is built yet, its old design and phases are
  my ideas, not a plan: move the old docs into `history/` and go to /explore,
  which reads them only after its own pick.
- Otherwise the current build's phases become ROADMAP.md phase lines: done
  ones ticked, the rest one line each. Only the next phase gets planned in detail, by
  /build. PLAN.md keeps the tasks already done; unbuilt later phases in it
  shrink to their ROADMAP.md line.
- SPEC.md and BRIEF.md stay as history. Nothing reads them from now on.
- The project's CLAUDE.md keeps only what `~/.claude/commands/build.md` puts
  there (stack, where data lives, conventions). Old hard rules and design
  move out: a decision of mine goes to PLAN.md's Decisions (or, with nothing
  built, to `history/`) with its source, and CLAUDE.md says only GOAL.md's
  constraints bind. A rule covered by `~/.claude/CLAUDE.md` (no API billing)
  just goes. Show me what moved.

## Before you show me

Run the review as `~/.claude/commands/audit.md`'s "Launching it" says. Then
show me the roadmap. Ask the real choices (an order, a merge, a build to drop)
with AskUserQuestion, your pick first, marked "(Recommended)". Commit it with
AUDIT.md (and EXPLORE.md's map), and end with the next step: /build.

**A changed goal stops everything.** If anything I ask for doesn't fit
GOAL.md's outcome, breaks a constraint or adds a new kind of example, stop and
ask whether the goal has changed. A new outcome or example goes back to
/discovery; a changed constraint to /explore. No stage rewrites GOAL.md
without me.
