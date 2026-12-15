# Build Playbook — idea to working app

A workflow for taking an idea from a half-formed thought to a solid personal
app running on `devbox` — quickly, on shared infrastructure, and built so it
doesn't quietly break a week later. Seven slash commands in `./commands/` are
the executable steps.

**The commands are the source of truth. This document explains them.** Agents
never read it — they read the command they were invoked as. Anything here
describing what *the agent* does is only true if a command file or hook makes
it so; if this file and a command disagree, the command wins and this file is
stale. What this file owns on its own is guidance for *me*: when to use the
phone, which model, when to kill a project.

**Scope:** personal apps for me and occasionally my immediate family. Nothing
is sold, nothing is external-facing, and a missed or wrong day costs little.
Every command scales its rigour to that. (The system was first written for
apps that might ship to other people; enhancement `015` is where that
changed.)

---

## Opening principle: Tailscale is the auth layer

I never write authentication. Anything another device needs to reach binds to
the tailnet (plus localhost for same-machine callers), never the LAN and never
the internet. Anyone on the tailnet is already authenticated by Tailscale.
Adding my partner is adding a device to the tailnet, not building a login
system. If something genuinely needs public access or real user accounts, it
shouldn't be self-hosted here.

## Opening principle: build on the platform

`~/projects/platform/PLATFORM.md` lists what every app shares: one way to
notify me, one way failures reach me, one way to schedule, one browser image,
one Ollama, deploy templates, a default stack. `/explore` checks it first,
`/build` builds on it, and anything outside it needs a stated reason. That's
what stops five apps growing five schedulers.

It's a default, not a wall — a clearly better tool that needs new stack is
weighed, with the cost of keeping one more thing alive stated. And it shares
**services, not databases**: each app keeps its own data, so one bad migration
can't take every app down.

---

## Advisory vs deterministic

`CLAUDE.md` and commands are advisory: the agent usually follows them, and
"usually" does real work in that sentence once context fills up. Hooks are
deterministic: scripts that fire on a lifecycle event and can't be talked out
of running. Conventions go in `CLAUDE.md`; anything that must actually hold
goes in a hook.

Five hooks and a status line live in `hooks/`, symlinked to `~/.claude/hooks` and wired into
`~/.claude/settings.json` for every project:

- `git-guard.sh` (`PreToolUse`, `Bash`) — blocks commits that bypass hooks or
  signing, commits of anything that looks like a secret, and any command that
  names `.claude/known-failing-checks` (the Bash route to editing it).
- `no-skipped-tests.sh` (`PostToolUse`, `Edit|Write`) — blocks an edit that
  adds a skip/xfail/disable marker to a test, and blocks the agent editing
  `.claude/known-failing-checks`.
- `llm-call-guard.sh` (`PostToolUse`, `Edit|Write`) — blocks a new model API
  call in source unless a comment names the fuzzy judgment it requires.
- `verify-before-stop.sh` (`Stop`) — if the project has a `make check` target,
  `/build` or `/oneshot` is the most recent pipeline command, and the turn changed files, it
  runs `make check` before the turn may end and blocks with the real failure
  output if it fails. Failures matching a line in the project's
  `.claude/known-failing-checks` are let through; that file is mine, never the
  agent's.
- `context-warn.sh` (`Stop`) — warns, never blocks, when context passes 200k tokens
  (override with `CTX_WARN_TOKENS`) and again at each further +100k, so compacting
  is chosen at a natural break rather than mid-task. Re-arms after `/compact`.
  `statusline.sh` shows the same number in the status line, red past the threshold.
  Why 200k: `bin/token-audit.py` found a few sessions with very large contexts account for most usage.

**Never accept "it works" as evidence.** Demand the actual command output. The
failure mode isn't the agent lying — it's the agent believing itself.

**Guard against gate-gaming.** Tests may never be skipped, xfailed or deleted
to make a gate pass. Reducing coverage to go green is a failure, not a fix.

---

## Setup — once per machine

- `~/.claude/commands` → `build-system/commands`, `~/.claude/hooks` →
  `build-system/hooks` (symlinks), hooks wired in `~/.claude/settings.json`.
- The platform set up per `~/projects/platform/README.md`.
- `~/.claude/CLAUDE.md` carries machine facts and standing preferences into
  every session; a project's `CLAUDE.md` adds only its own rules.
- No plugin is required. (Superpowers was installed until 2026-10-11; its
  useful ideas now live in `/build`, `/checkpoint` and `/stuck`.)

Standing rules: everything in git from the first commit; config from
environment variables, never hardcoded paths or hostnames; secrets in `.env`,
never committed.

---

## The steps

| Step | Command | Writes |
|---|---|---|
| Set the goal, nothing else | `/discovery` | `GOAL.md`, `DISCOVERY.md` (notes) |
| Design it alone, then with my ideas | `/explore` | `EXPLORE.md` (ends with the map) |
| Cut the map into usable chunks | `/roadmap` | `ROADMAP.md` |
| Plan the next phase, then build it | `/build` (plans in plan mode) | `PLAN.md`, project `CLAUDE.md`, code, `BUILD-LOG.md`, ticks |
| Use it, then judge the phase | `/checkpoint` (fresh session) | a verdict, `CHECKPOINT.md` |
| When something won't give | `/stuck` | — |
| **Or, for something small: all of it in one go** | `/oneshot` | `README.md` (To do + Design), `BUILD-LOG.md` |

Then `/build` and `/checkpoint` repeat, a phase at a time, and `/roadmap` again
to split the next build.

**Why it's shaped this way** (proposal 2026-12-15). The builds that failed
built a mountain of infrastructure before I used any of it, from a plan that
specified every phase at once and assumed it would all work: deal-hunter
ended five of eight checkpoints with fix first, usecasebot's rescope voided
eight planned tasks on day two, backrest's Build 3 finished one of sixteen.
The ones that worked were small and fast. So the whole build is still
considered up front, as one line per phase, but only the next phase is
specified. Each phase ends in something I can use, or try myself to see it
works, and what I notice doing that shapes the next phase's plan. /brief,
/spec and /plan are gone: the goal replaced the brief, and the phase plan
replaced both the spec and the up-front plan.

**The goal is outcome plus constraints, and only constraints bind.**
`GOAL.md` has three parts: the **outcome** in my words, with no how in it;
**constraints**, which only I set, each quoting me (how things run today
isn't one, and neither is a survey label or a default someone kept); and
**worked examples** from my own life, each a situation and the result I want.
Every word of an example narrows the solution, so they come from me, never
invented. Everything else is a decision, recorded with its source (me quoted,
my pick of an option, or Claude) and open to change.

**A changed goal stops everything.** Anything I ask for that doesn't fit the
outcome, breaks a constraint or adds a new kind of example is a question
first: a new outcome or example goes back to `/discovery`, a changed
constraint to `/explore`, which says what's built that's still worth keeping.
No stage rewrites GOAL.md without me.

**A clear goal, then Claude designs alone, then we design together** (12-15).
A model's design collapses toward anything I've said, so the order is the
guard. `/discovery` writes only the goal and holds my solution ideas back.
`/explore` designs from the goal alone and writes its pick down before it
reads them; then my ideas come in, weighed on their reasons and shut down if
its pick is better. Only GOAL.md binds; DISCOVERY.md is notes. And Claude is a
co-designer with a say (`~/.claude/CLAUDE.md`): it challenges me, itself and
the plan, and says when an earlier call of its own turns out wrong.

**Try the other ways before assuming ours is best** (12-15). Plans assumed the
way they'd reasoned out was best, often on nothing, and built every phase on
it; a bet only ever asked whether that one way worked at all. Now a pick that
rests on reasoning alone, with another way still in the running, becomes a
**try-out**: the ways built side by side on real data as the first phase, even
a one-task one, before anything is planned on top.

Commit each document once it's settled. Every stage after `/discovery` runs
the review (below), which keeps `AUDIT.md`.

### `/oneshot` — the whole thing, one session, one approval

For something small enough that the steps above would be ceremony —
cclauncher's launcher was built this way, from one well-specified request.
The same rules apply (platform first, proportion, no model for enumerable
rules, evidence that tests the claim, deployed with a failure route, rulings
logged); only the separate documents and hand-offs go.

It asks at most three questions, then checks the request really is small and
recommends the full pipeline if it isn't: several builds, a bet on model
judgment, an outside product nobody has checked, or a to-do list past about
ten items. Then a design in chat, short enough for a phone — constraints
marked stated or inferred, the shape, the decisions I'd notice with defaults,
and the to-do list. One approval, then it writes README.md (`## To do` +
`## Design`) and builds straight through, ticking the list.

It writes no GOAL, ROADMAP or PLAN, so the dashboard tracks it as a quick
project: progress from the README's To do list, shipped when the list is
done, something runs it, and git is clean and pushed. Running `/oneshot` in an
existing quick project adds to its list.

### `/discovery`

A chat that ends in a goal and nothing more. It asks for the goal, then
pushes on it: reframes, the problem underneath, and the worked examples it
must solve, taken from my life. An example the goal doesn't cover means the
goal is wrong. It's pushy about how: when I describe a solution it says so,
folds the need underneath into the goal, and holds the idea back for
`/explore`. It offers no solutions of its own, runs no tool searches and
doesn't size the build; those come after the goal exists. Before showing me
GOAL.md it checks that two quite different designs could both satisfy it. A
goal that's one small job goes to `/oneshot`.

It shows me GOAL.md's exact text and waits for my yes. DISCOVERY.md keeps
notes (the reframes, threads and my situation) and **Held back**, my solution
ideas in my words; nothing in it binds. Earlier versions recorded requirements
here, with who raised each and must or nice-to-have, and later steps turned
that thinking into binding decisions made before anything was known. No
review runs after it: GOAL.md is only my words.

### `/roadmap`

Cuts `/explore`'s map into builds in order, each worth using on its own (one
that isn't merges forward; Build 1 is the smallest piece I'd use if nothing
else got built), and the current build into phases as checkbox lines in
ROADMAP.md: `- [ ] **Phase 1 — <what I can use or try>.** Try it: <how>.
Solves: E1.` Every part of the map gets a phase, written onto the map's line.
Each try-out is its own phase (its line says `Decides:` instead of
`Solves:`), right before the first phase that rests on its answer. Then the smallest thing I'd use or
try, holding any invalidating bet, since everything after rests on it. Each line
names the worked examples it solves; a foundation phase must leave every
example solvable. Later builds get a line or two. `/build` may reword,
reorder or cut later lines from what I noticed; `/roadmap` runs again to
split the next build. The dashboard gates on ROADMAP.md and names the
command, because a separate roadmap step once never ran (`012`).

It also moves an older project over at its next stage: GOAL.md drafted from
BRIEF.md and DISCOVERY.md for my approval (constraints only where I'm quoted,
examples only ones I gave), unbuilt phases shrunk to a ROADMAP line each,
done tasks kept. SPEC.md and BRIEF.md stay as history.

### `/explore`

The first step that touches the real world, and the one that designs, best in
a fresh session so the `/discovery` chat doesn't steer it. It lists the
problem's hard parts (as problems, not methods) and what the job costs me
today, the yardstick every shape must beat (`026`: a build spent 30 minutes
on an answer Google shows in two seconds). It starts with the platform: what's
already covered, and which existing project already does something like this.
Then it searches for the whole job, with the topic taken out, and for help
with each hard part (a library, an API, a dataset, a technique), commercial
and open source separately, and checks what each candidate actually does now,
never from recall. A candidate that needs new stack stays in the running with
its keep-alive cost stated.

It builds candidate shapes from what it found and walks every worked example
through each; one that can't solve an example is out. It picks one and writes
it down as **Claude's pick (before Greg's ideas)**, saying what each part rests
on: tried, documented, or only reasoned. Only reasoned, with another way still
in the running, makes a **try-out**: the ways, the real data, what decides.
Only then does it read my held-back ideas, and any earlier design of the project, and ask what else I had in mind;
each is researched like any candidate, and where its pick is better it says
so. An idea of mine that survives without clearly winning joins the try-out,
so a trial settles it rather than an argument. The chosen shape says
which parts came from whom and why. I'm asked only about choices that change
what I get or what it costs to run. It ends with **the map** of that shape:
one line per part, what starts it, what it reads, and per run how many
requests, model calls and messages it makes.

Findings are **CONFIRMED**, **WRONG**, **BLOCKED** (checkable, unchecked) or
**BET** (unknowable without building). The line between the last two is the
one that matters: needing an account or waiting a week for an export is
BLOCKED, not a bet, and nothing is planned while something is BLOCKED. A
choice a cheap trial would settle is a try-out, not a bet.

The failure this exists to prevent: asserting that a whole product category
can't do something standard, and inventing a subsystem to route around a
limitation that never existed (see the worked example below).

A claim about how well a model judges something is a try-out only if some result
would change the design (a cheaper model, a fallback, plain code, no feature);
otherwise it's labelled untested and left to my verdicts on real output
(`025`). And loading a site once proves it can be reached, not that it will
put up with the schedule (`033`).

### `/build`

Plans the next phase, then builds it without stopping.

**Planning** happens in plan mode, one phase at a time: the first unticked
ROADMAP.md line, at most about six tasks (`028`). It starts from what I
noticed using or trying the last phase (CHECKPOINT.md), and a fix-first or
re-plan verdict makes this phase the fix. It asks first: every decision the
phase will force that changes what I get or see, anything I have to do that
needs nothing built, and new scope, with "a later phase" recommended.
Technical choices with sensible defaults aren't asked; it makes them and logs
them.

**The order is the point.** A try-out phase builds each way as cheaply as it
can, side by side on the same real data, and shows me the results; throwaway
code, no deploy, and one task is fine. An invalidating bet is proved first with
the smallest real slice of code. Then the quickest real path, real at every
stage, narrow not fake. The scaffold is part of the first task of the first
phase that builds code meant to last (`014`), and that phase ends **deployed
for real**: running on the platform, back by itself
after a reboot, and a failed run reaches me. When the real run happens once
(a migration, a cutover), the full rehearsal is the last task, on frozen code
(`019`). Every phase ends in something I can use or try. A re-plan starts from
what exists, each piece marked keep or remove (`031`). The last phase writes
the README.

Each phase's plan opens with the map, so I see what will run before how it
gets built, with what this phase adds or changes marked. PLAN.md holds it as
**What runs** (carried from EXPLORE.md's map, kept true as things change), **Outside systems** (each one's pattern: how fast what
we read changes, requests per day and at what hours, one budget per site, and
whether a person would do exactly that every day; `033`), **Decisions** (each
with its source; none of them binds the way a constraint does), and the phases
planned so far. Tasks carry **Fails if** only when output has a measurable
quality, and **`⏸ STOP`** only for a decision that can't be settled until the
build produces something. Each phase ends `- [ ] /checkpoint — Phase N`. The
review reads the draft before I approve it.

**Building** stops only at a `⏸ STOP` task, for something destructive,
security-sensitive or outside the project, after two failed attempts at the
same problem, when the plan is too wrong to guess past, for new scope
(including what I ask for in chat; `029`), or when an outside system refuses
us. Everything else it decides and logs in `BUILD-LOG.md` as
`Ruling: what — why — what it costs if wrong` (`013`: "the best builds were
the ones I got out of the way of"). A ruling can change a decision sourced to
Claude, never one quoting me. Each pass is logged with what it didn't cover,
and goes stale when later work touches what it ran on (`028`).

Per task: watch a new test fail first; never a model call for enumerable
rules; evidence has to test the claim itself (a bug is real only if reality
can produce it, an invented test input is a finding, test the reverse of
every state change); tick, commit, log.

The phase ends by writing down what was decided in chat (`021`), then a
**report built for a phone** (`022`): real output first, worst example
included, then what I can use or try now and exactly how, which worked
examples it solves for real, the rulings that change what I see (`034`), and
what isn't tested for real, and any earlier call of Claude's the phase showed
was wrong, said plainly. Its last line tells me to use or try it, then
clear the window and run `/checkpoint`.

### `/checkpoint` — fresh session

It starts by asking what I noticed using or trying the phase — in chat, with
no forced wait; if I haven't tried it yet it tells me how. What I say goes in
CHECKPOINT.md in my words, outweighs its own findings, and is what the next
phase is planned from. After a try-out phase, the results decide the way (its
pick, my call), and `/roadmap` re-cuts the later phases if the winner changes
the map.

Then it asks **is what this phase built good enough to build the next one
on?** — a component passing its gate at 33% correct can hold up everything
above it for weeks (`009`). It runs the phase's output and each worked example
the phase claims on real data, reads the code fresh and grades each problem
by what it does to me, reviews the rulings, looks for patterns no task
decided, checks the rest of the roadmap still holds, and flags anything
treated as binding that isn't a GOAL.md constraint. Fresh session, because the
one that built it inherited the assumptions it's meant to question. It
recommends proceed, fix first, or re-plan; I decide, and proceed ticks the
phase in ROADMAP.md. Every finding is labelled as a fix, a decision, a later
task or a note, and the decisions come as a tap-to-answer survey.

It also judges the whole build (`035`). Each thing I receive is weighed on
what it actually produced against what the job cost me before (EXPLORE.md's
yardstick), then kept, cut
or moved to the next build. Two fix-first verdicts in a row, or a fix count
that isn't falling, means the whole build is weighed against GOAL.md.

### The review — after every stage but the goal

A subagent with none of the conversations (`commands/audit.md`) reads GOAL.md
first, then every document, the build log and its own earlier reports. It
asks four questions: does this still deliver the outcome; does it respect
every constraint, and is anything treated as one I never set; does it solve
every worked example (walked through, or run once there's code); and is there
a simpler way that gets the same or more, searched for itself. It says **no
objection**, **a better way** (named concretely) or **don't build this**, with
at most three findings. Cutting scope isn't its job. Where the chosen shape
moved off Claude's pick, it checks the reason holds rather than a fold to
what I said.

It runs after `/explore` and `/roadmap`, on each phase's plan in
`/build`, at each `/checkpoint`, and on added scope before the new work starts,
because a convoluted idea often only shows once something spells it out
(`039`). The session that ran it shows its report word for word, first, and
asks about every finding. Its reports and my answers go in `AUDIT.md`, so it
doesn't raise what I've already overruled unless something has changed.

### `/stuck`

Root cause before any fix: read the whole error, find something similar that
works and list every difference, and find which hand-off breaks instead of
guessing. Then what was expected, what happened, two approaches, one
recommended. A third failed fix means the design is wrong, not the fix — go
back to the plan rather than forcing the code to comply.

---

## Where it lives

devbox is the default. Route elsewhere when it has to be up while devbox is
off (cheap VPS), needs a public URL or real accounts (not self-hosted), or
*is* auth, payments or compliance (don't build it). Every project stays
liftable: config from `.env`, nothing devbox-specific in code or compose, state
in `./data`.

**Kill criteria:** three months unused means decommission it. An unused
container is attack surface and upkeep for nothing.

---

## Skipped steps and quick projects

`bin/build-state` (read by the cclauncher dashboard) doesn't insist on every
step:

- **A skipped step doesn't gate.** A missing doc only counts as the next step
  when no later doc exists. Gaps are listed under `skipped` in `--json`.
  `BRIEF.md`, `SPEC.md` and `DESIGN.md` from older pipelines are listed in
  `docs` but aren't steps; BRIEF.md stands in for GOAL.md and ROADMAP.md, and
  a missing GOAL.md is a warning that the next command drafts one.
- **No PLAN.md, or every task in it ticked, while a phase is left** shows as
  plan: `/build` plans the next phase.
- **A finished phase with no `/checkpoint` line** shows as checkpoint due
  before the next phase starts, in plans that use checkpoint lines (`031`).
- **Built means every phase in ROADMAP.md is ticked** and PLAN.md has nothing
  left. Older projects with no phases: every FR in SPEC.md ticked, else every
  PLAN.md task. Built is done; a missing README is a warning, and a later
  build in ROADMAP.md is pointed to.
- **Deployed** is any of: a compose file, a systemd unit or crontab line that
  runs something from the project's folder, or a workflow publishing GitHub
  Pages.
- **Quick projects** have no pipeline docs, just code and maybe a README —
  whatever `/oneshot` built, or anything started by hand. Their to-do list is a
  checklist under `## To do` in README.md. One is **done** when
  every item is ticked (or there's no list), it's deployed, and git is clean
  and pushed.

## Project layout

```
~/projects/<app>/
  README.md        what it is, how to run it, where data lives, what to back up
  CLAUDE.md        stack, where data lives, project conventions (constraints live in GOAL.md)
  GOAL.md  ROADMAP.md  EXPLORE.md  PLAN.md  BUILD-LOG.md   (DISCOVERY.md, AUDIT.md, CHECKPOINT.md)
  compose.yml      from the platform's templates
  Dockerfile
  ops/systemd/     timer + service, for a scheduled job
  .env.example     every config key, no secrets
  Makefile         make dev / make test / make check
  src/  tests/  data/
```

`make check` is the one command that proves the app is healthy — what the
agent runs on itself and what the stop hook enforces.

Python projects run their tests in parallel: `pytest -q -n auto` in `make test`
and `make check`, with `pytest-xdist` as a dev dependency. So every test keeps
its state to itself — `tmp_path` for files and databases, `monkeypatch` for env
vars, no fixed ports — and never depends on another test running first.
Targeted runs (`uv run pytest tests/test_x.py`) stay serial.

---

## Phone vs desk

**Phone** for decisions: ideation, goal and roadmap review, answering a phase
plan's questions, trying what a phase built, reading phase reports, kicking off `/build` on a stack the agent
knows well. **Desk** for anything that needs eyes: large diffs, a stack being
used for the first time, anything visual, confusing debugging. Don't eyeball a
real diff on a five-inch screen — it produces false confidence, not review.

## Model selection

- **Opus** for discovery, roadmap, phase planning, `/checkpoint`, and hard debugging —
  where judgment matters more than speed.
- **Sonnet** for building a phase once its plan is approved — the plan carries the design.
- **Opus for `/build`** when a phase has stalled twice and `/stuck` hasn't
  resolved it.
- **Local Ollama** for bulk text in apps — classification, extraction,
  summarising — never for writing code.

## Emergency commands

| Situation | Command |
|---|---|
| Agent going down a bad path | `/clear` |
| Agent mid-action, interrupt now | `Ctrl+C` |
| Last commit was wrong | `git reset --hard HEAD~1` |
| What did the last commit change | `git diff HEAD~1` |
| Container misbehaving | `docker compose logs --tail 50` |
| Container needs a kick | `docker compose restart` |
| Rebuild after a Dockerfile change | `docker compose up -d --build` |
| Did a scheduled job fail | `systemctl --user list-timers`, then `journalctl --user -u <unit> -n 50` |
| What's listening on a port | `ss -tlnp` |
| Is Ollama using the GPU | `docker exec ollama ollama ps` |
| Switch models mid-session | `/model` |

---

## What helps and what breaks one-shotting

**Helps:** questions asked before code, one unknown per task, an end-to-end
path early, building on what already runs, verification gates that are
commands, stopping at two failed attempts, and checking what external services
actually do before designing around what they supposedly can't.

**Breaks it:** a spec at the wrong weight, horizontal layers with nothing
runnable until the end, stacking several unknowns in one task, treating a plan
as sacred, accepting "should work now" instead of output, and recording a
finding that invalidates the plan as a note instead of reordering the plan.

---

## Worked example: the phantom household

Bin collection reminder: a Telegram message the night before bin day. A
review of the spec found "must handle multiple households" — not in the
goal. It had grown out of one passing line, "my partner should get it too",
into a household data model, a settings screen and per-household scheduling,
for a feature that needed one more chat ID in an environment variable. Struck
in two minutes while it was still a sentence. It was caught by the old `/audit`
reading the spec cold, not by the session that wrote it (`039`). Only my
constraints bind, and every other line carries its source, which makes such a
line visible; a reader who isn't attached to it is what questions it.

## Worked example: the nag that didn't need building

`DESIGN.md` for the task-extractor stated as fact: "no task app on any tier
does repeat-until-done nagging." It justified rejecting an architecture and
committed the build to its own scheduler, notification channel and state. It
was false — recurring reminders are standard; ClickUp does them free. The
claim came from model recall, survived three steps, and was overturned by a
passing remark. Caught, it removed a subsystem. That's why `/explore` comes
before any design and checks instead of recalling.

---

This playbook is a guide, not authority. If implementation friction says a
step is wrong, the step is wrong. Fix the command, then update this file to
explain it.
