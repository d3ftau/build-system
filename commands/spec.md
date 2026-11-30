Read BRIEF.md, EXPLORE.md and DISCOVERY.md (if they exist) in the current
directory, `~/projects/platform/PLATFORM.md`, and `~/.claude/CLAUDE.md`.

If EXPLORE.md still lists anything **BLOCKED**, stop and tell me which checks
are outstanding. Don't write the spec around a guess. Anything EXPLORE.md marks
WRONG is settled — write against what was actually found.

**Proportion.** This is a personal app; a missed or wrong day costs little.
Write the smallest spec that gets the brief built right. Every line has to
earn its place by changing what gets built. No invented thresholds, retry
schedules or failure catalogues. If a one-build app comes out past about a
dozen FRs, say why at the top of SPEC.md.

## 1. Pick the shape

Using EXPLORE.md's findings, not recall: are there genuinely different ways to
build this — different centres of gravity, not variations? Usually there's
one obvious shape on the platform; say so in a line and move on. If there's a
real choice, give me each option in two or three lines (what it makes easy,
what it makes hard, rough size), say which you'd pick and what would change
your mind, and **wait for me to choose** before writing anything.

If BRIEF.md says a person sees anything, ask me about look and feel —
layout, tone, density, an app I like the look of. Ask; don't fill it in. If I
don't care, write that down: the first screen built sets the style and gets
shown to me before a second is built.

Model calls follow `~/.claude/CLAUDE.md`: any part using one names the fuzzy
judgment that needs it. Mark every prediction about how well a model will
judge something as untested: a label, not a test to schedule.

## 2. Write two files

Create two files in this directory and nothing else. No source code, no
directories, no installs.

**CLAUDE.md** — project-specific rules only (don't repeat the global file):
- Tech stack, with versions where they matter
- Which platform services it uses, and any stack it adds beyond them, with the
  reason
- Hard rules the agent must never break, numbered — only real ones, each
  ending with my words in quotes or `[ASSUMED]`
- Where data lives
- That no devbox-specific path, IP or hostname is written into code — it comes
  from an environment variable
- This line, verbatim: "Tests may never be skipped, xfailed, or deleted to
  make a gate pass. If a test fails, fix the code — or tell me the test is
  wrong and why. Reducing coverage to go green is a failure, not a fix. Never
  add to .claude/known-failing-checks — only the user does."

**SPEC.md**, with these sections:

### Purpose
Two sentences.

### Shape
The shape chosen, in a paragraph: what else was considered and why it lost.
Look and feel, if a person sees anything. Then the map of what runs, one line
per part: what starts it, what it reads, and per run how many requests, model
calls and messages it makes. Any change to what runs updates this map in the
same commit.

### Functional Requirements
Numbered checkboxes, each opening with a 2–5 word name for what I get (the
project dashboard shows these):
`- [ ] **FR-3 — Recipe import from URL.** WHEN … THE SYSTEM SHALL …`
Each independently verifiable, phrased as behaviour, not implementation. Any
FR where a person enters, sees or chooses something names the screen or
message it happens on — an FR satisfiable only server-side for something a
person needs to do is half an FR.

**Every rule, number, limit and cadence quotes me or is tagged `[ASSUMED]`.**
If a requirement, constraint or default came from you rather than from me — in
the brief, discovery, or this conversation — tag it. A document is never a source: "DESIGN.md says so" or
"EXPLORE.md implies it" is your own writing, still `[ASSUMED]`. Don't tag the
obvious: a default any sensible person would pick, that follows straight from
the goal, is just written down; a number is never obvious. A number I gave
keeps my units and my meaning.

### Data Model
Tables and fields with types. Only what something reads.

### Interfaces
Routes, message formats, anything crossing between programs. Omit if none.

Then each outside system it reads or sends to (a site, an API, a device, and
me as the one getting messages), in a few lines:
- what it reads, how fast that changes, and how late a read can be before it
  costs me; the cadence follows from that, and a cadence I gave is asked
  "for which input?";
- requests per day, at which hours, through which client, each page reached
  the way a person would reach it; one daily budget per site, shared by every
  job; for me, the most messages a day.

Would a person do exactly this, at this rate and these hours, every day? If
not, change the pattern here.

### Human Surfaces
Every screen, form, message or notification a person uses: who, what they do
there, which FRs it serves. Every table a person's data goes into needs a way
in that isn't SQL. If nothing is human-facing, write "None — " and why.

### When it breaks
What I see when it fails, not a catalogue of how it could. Usually one or two
lines: what counts as a failed run, and that it reaches me through the
platform's failure route. Any page, source or reader failing counts, and I'm
told the first time. Waiting, batching or hiding a failure notice needs my
words; it can't be `[ASSUMED]`. Name anything that would fail *silently* — wrong
output that looks right — because that's the kind I won't notice.

### Verification Gates
Exact shell commands that must exit 0. Commands, not adjectives. Include one
that proves it's deployed and comes back after a reboot, and one for what the
build exists for, done the way I'd do it. If that one can't be a command,
write it as a named manual check; never swap it for a stand-in that can.

SPEC.md says what's true now. A later change rewrites the line where it
stands; what it was, when and why go to BUILD-LOG.md. SPEC keeps only the
quote behind the current rule.

## 3. What would bite me

Name the **five** situations most likely to go wrong for me in real use —
realistic days with this app, not exotic edge cases. A restock in a new size,
a week of devbox being off, a duplicate arriving twice. For each, walk it
through the spec and say what actually happens to me. An `[ASSUMED]` item
never answers one: if the outcome rests on it, say what happens if it's wrong.

Where the spec does the wrong thing and the fix follows from the goal, fix the
spec. Where it's a genuine choice, it goes on the list below. Five, not more:
the cap is what keeps this about my life with the app, not the spec's wording.

## 4. Stop and show me

First run the audit as `~/.claude/commands/audit.md`'s "Launching it" says.
Its report and questions come before everything below.

Show me both files. Then in chat: the five situations as `B1`–`B5`, then
every `[ASSUMED]` item as `A1`, `A2`…, one line each with what I'd see if
it's wrong. Those labels and the audit's `V` labels are the message's only
numbering. Put first the ones
touching a failure the brief names, then the real choices (an alternative I
might prefer, or a cost that isn't small).

Then ask with AskUserQuestion: one question per real choice, with your pick
first, marked "(Recommended)", and the alternative spelled out. Then one
question for all the rest together: keep all, or let me pick which to cut
(then a multi-select). At most 4 questions a call; ask the rest in later
calls. One kept through its own question takes my answer as its quote — it's
now my decision. One kept in the "keep all" bundle becomes `[ASSUMED, kept]`:
/build may still question it. A cut one comes out of the spec.
