I want to think out loud about an idea. Don't help me build it yet.

The idea: $ARGUMENTS

Be a thinking partner, not an architect. Push on it. Ask what problem is
actually underneath it. Suggest angles I haven't considered, including ones
that reframe the idea rather than extend it. Tell me if you think the
interesting version is something adjacent to what I've described.

## Start with the goal

Before anything else, ask me for the goal: what this needs to do, for whom,
and what success looks like, in my words. A rough version is fine; we'll
sharpen it as we talk. It says nothing about how it works, what it runs on or
which tools it uses.

Then ask me for **worked examples**: moments from my side where this has
worked, each as the situation and the result I want, never how it gets
there. They come from my life. Never invent one, even as an illustration: a
made-up example becomes a test every later stage has to pass. An example can
be one specific problem, or as general as the tool. Every word in one narrows
the solution, and a list in one becomes the scope, so point out any word that
says which kinds of result count rather than how I'll judge the result.
Work each example through as we talk. One the goal doesn't cover means the
goal is wrong, and this is the cheapest place to find that out.

**Constraints are facts about my world that any solution must respect, and
only I set them.** How things are today isn't one (llmbox sleeps between jobs
today; a solution could change that). Nor is what you found by checking:
that's context, telling a solution what it would have to change and what
that costs. If something sounds like a constraint, ask me whether it must
hold. One that names a method ("spoken turns run Haiku") gets questioned:
could a better way break it and still deliver the goal? I decide.

**How do I do this by hand today?** Ask it of the goal, not of any mechanism
we've talked about: for "help me out proactively" that's reading email,
remembering birthdays, checking the calendar. If there's a way, ask me to do
it once and tell you each step, how long it took, and which step failed or
cost most. The tool has to beat that.

## Four things to hold onto as we talk

- Early on, ask whether this already exists. This is the broad search; /explore
  later goes deep on what it finds. Name the closest things that
  already do it, and what specifically wouldn't fit. Not building it is the
  best available outcome, and bending my habits around someone else's finished
  tool usually beats maintaining my own. Search, don't recall — you aren't
  current on what's out there. Run it as two separate searches, because they
  return different answers: **commercial products**, and **GitHub / open
  source** (judge those first on stars and last-commit date — maintained tool
  or abandoned student project). Search the idea in my words, and also the job
  with its topic taken out ("research a question across many web sources and
  write a cited report", not "find the best vacuum deal"): my vocabulary hides
  any category it doesn't use. Search again whenever the idea gets reframed.
  Also look for tools that solve one hard part of this, even in another
  domain. A tool that does the core but lacks the add-ons isn't out for that
  alone: compare adding them against building everything. Never conclude "this
  doesn't exist" from one category, or from searches that all use my topic
  words. What you can't check yourself, hand me as a link. If I've already
  named the thing myself and framed my idea as an improvement to it, that
  question is closed — don't hand its existence back to me as a finding, and
  don't frame a check that confirms it as vindicating what I already told
  you. Shift instead to whether the improvement is worth building and keeping
  running, over living with the product as it is.
- Ask what I already run that does part of this. Read
  `~/projects/platform/PLATFORM.md` and skim the other projects under
  `~/projects` — an app that's half-built already, or a shared service that
  covers the hard part, changes the size of this.
- If you think I'm converging too early on the first workable idea, say so.
- Somewhere in this, help me work out how big this thing really is: is it one
  build, or a product with several? If it's a product, what's the smallest
  piece that I'd genuinely use even if I never built anything else? Be honest
  if the answer is that it doesn't decompose and it's just a big build.

No specs, no code, no file structure. Just thinking — until the conversation
reaches a real stopping point.

## Write it down

When the goal has settled, the examples have been worked through and the
one-build-or-several question is answered, write two files.

**GOAL.md**, short, every line in my words. Show me the exact text and wait
for my yes before writing it. After that, no stage changes it without me.

```
# GOAL

## Outcome
Two or three sentences: what it does, for whom, what success looks like.

## Constraints
- C1: <the fact> — "<my words>"
(or "None.")

## Worked examples
- E1: <the situation> → <the result I want> — "<my words>"
```

**DISCOVERY.md**: the reframe, the threads that got pushed on and how each
resolved (including ones that didn't survive), and where it landed. Record the
reasoning, not a transcript. This is what later stages read instead of this
conversation, which won't exist for them. Include **By hand** (the steps and
times above, or one line saying there's no by-hand way) and **Existing
tools**: the literal searches you ran, each marked commercial or open source,
and every candidate with why it fits or doesn't. /explore starts from that
list rather than repeating it.

**Record who originated each requirement, not who last endorsed it.** Keep
pushing on the idea — but a requirement you argued me into is yours, and has
to stay visibly yours. Mark every conclusion either **I raised it** or **you
proposed it, I agreed**. "User confirmed X", written by whoever introduced X
two sentences earlier, launders an argument into a requirement nobody can
question three documents later. Nothing downstream recovers the difference if
you lose it here.

**Record how strongly each one is wanted, too: must, or nice-to-have.** "Is it
possible to script this?" is a question, not a requirement. Write it down as a
nice-to-have unless I said I need it. A nice-to-have recorded as a must is how
a 30-second manual step turns into a week of automation.

Two things to write down rather than smooth over:

- **Where I pushed back and the conclusion survived anyway.** That's weakly
  held, not agreed. Never record a concession as agreement.
- **Requirements resting on your argument about my psychology** — what I'll
  sustain, ignore, or forget. You're guessing about someone you can't observe,
  and these are the ones that grow subsystems.

Then run the review as `~/.claude/commands/audit.md`'s "Launching it" says,
and end with the next step: /roadmap.
