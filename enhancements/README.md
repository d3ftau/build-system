# Enhancements

Process failures found in this build system, recorded when they're diagnosed
and fixed in dedicated sessions later. Each file records **where it came from,
the general failure mode, concrete evidence, and candidate fixes** — deliberately
not a prescribed patch, because scoping the fix to the exact symptom is how you
get a system full of narrow special cases.

## Layout

```
enhancements/
  README.md    this index — the status table below is the source of truth
  open/        diagnosed, not fixed (or only partly fixed)
  done/        fully implemented; the fix is in a command file or a hook
```

A file moves to `done/` only when every item in its own "Still open" or
"Candidate fixes" section has landed **somewhere binding**. Partially-fixed
work stays in `open/`.

**Binding means a command file, a hook, or a generated project `CLAUDE.md`.**
An edit to `PLAYBOOK.md` alone does not close an enhancement. The commands are
the source of truth; the playbook explains them (`002`). The exception is
guidance aimed at the user rather than the agent, which the playbook owns.

## Status

| # | Title | Status | Fix binds in | Verified |
|---|---|---|---|---|
| [001](done/001-pipeline-over-trusts-prior-output.md) | The pipeline over-trusts its own earlier output | **DONE** | `contract.md`, `audit.md` (`9b0d2dd`, `d381b32`) | 2026-07-27 |
| [002](done/002-principles-dont-reach-commands.md) | Principles in PLAYBOOK.md prose don't reach the commands | **DONE** | `plan.md`, `slice.md`, `contract.md`, PLAYBOOK.md redefined as explanation (`165da12`, 2026-10-01) | 2026-10-01 |
| [003](done/003-scope-only-ratchets-up.md) | Scope can grow but never shrink; agent-argued requirements recorded as the user's | **DONE** | `roadmap.md`, `brief.md`, `discovery.md` (`9b0d2dd`, `d381b32`) | 2026-07-27 |
| [004](done/004-no-post-build-doc-audit.md) | Nothing performs a post-build doc-reality audit; `CLAUDE.md`/`DESIGN.md` drift silently, no `README.md` ever gets written | **DONE** | `complete.md` (new), `bin/build-state` | 2026-10-01 |
| [005](done/005-deploy-assumes-one-project-shape.md) | `/deploy` assumes every project is a reachable web service | **DONE** | `deploy.md` | 2026-10-01 |
| [006](done/006-pipeline-has-no-concept-of-a-human-surface.md) | The pipeline has no concept of a human surface; FRs go green with no UI and nothing ever asks what it should look like | **DONE** | `brief.md`, `design.md`, `contract.md`, `plan.md`, `checkpoint.md` | 2026-10-01 |
| [007](done/007-slice-settles-open-decisions-silently.md) | `/slice` settles the plan's open decisions silently, mid-build, and surfaces them only after the code exists | **DONE** | `slice.md`, `plan.md`, `hooks/verify-before-stop.sh` | 2026-10-01 |
| [008](done/008-claims-accepted-without-checking-they-can-be-true.md) | Claims are accepted on evidence that tests something adjacent to what the claim says | **DONE** | `slice.md`, `design.md`, `contract.md` (+ `~/.claude/CLAUDE.md`, outside this repo) | 2026-10-01 |
| [009](done/009-slice-is-too-small-a-unit-for-a-large-build.md) | `/slice`'s per-task lens can't see output quality, cross-task patterns, or a stale plan — and a 61-task build has no checkpoint that can | **DONE** | `checkpoint.md` (new), `plan.md`, `slice.md`, `bin/build-state` | 2026-10-01 |
| [010](done/010-existence-checks-skip-oss.md) | "Does this exist" checks default to commercial alternatives and skip GitHub/OSS as its own search category | **DONE** | `discovery.md`, `explore.md` | 2026-10-01 |
| [011](done/011-spec-and-plan-complexity-not-proportionate.md) | Spec and plan complexity doesn't scale to the solution; every stage rewards completeness, none proportion | **DONE** | `spec.md`, `plan.md`, `audit.md` removed (via `015`) | 2026-10-11 |
| [012](done/012-roadmap-has-no-trigger.md) | `/roadmap` has no real trigger; scope cut by `/brief` survives only as prose | **DONE** | `brief.md` writes ROADMAP.md (via `015`) | 2026-10-11 |
| [013](done/013-slice-stops-even-with-nothing-open.md) | `/slice` stops for approval even when its checkpoint says "nothing open" | **DONE** | `build.md`, `hooks/verify-before-stop.sh` (via `015`) | 2026-10-11 |
| [014](done/014-failing-placeholder-blocks-its-own-slice.md) | The required failing placeholder test blocks the slice that creates it; the allowlist that fixes it is only in PLAYBOOK prose | **DONE** | `plan.md` (via `015`) | 2026-10-11 |
| [015](done/015-pipeline-built-for-the-wrong-stakes.md) | The pipeline is built for shipping to strangers and doesn't know shared infrastructure exists | **DONE** | every command, `bin/build-state`, `hooks/verify-before-stop.sh`, `~/projects/platform`, cclauncher | 2026-10-11 |
| [016](open/026-build-never-maps-the-manual-process-it-replaces.md) | The first end-to-end run is ordered ahead of prep the spec already says it needs; user actions known at /plan become mid-build stops | merged into [026](open/026-build-never-maps-the-manual-process-it-replaces.md) | see `026` | — |
| [017](open/017-nice-to-have-becomes-the-spine.md) | A nice-to-have becomes the build's spine; every snag adds machinery instead of questioning the goal (Greg: "one of your biggest failures yet") | OPEN (fix written, unverified; deal-hunter: worth-it check excused ~1,000 lines as asked-for) | `discovery.md`, `plan.md`, `build.md`, `checkpoint.md` step 6 (2026-11-27), `~/.claude/CLAUDE.md` (outside this repo) | — |
| [018](open/018-rehearsed-is-claimed-for-a-different-thing.md) | "Rehearsed" is claimed for something other than what runs; the done check measures parity, not the box's purpose (Claude itself wasn't ported) | OPEN (fix written 2026-11-27, unverified) | `spec.md` purpose gate; `build.md` saved exact input and live-machine check (2026-11-27); paste blocks via `~/.claude/CLAUDE.md` | — |
| [019](open/019-a-pass-is-treated-as-progress-not-evidence.md) | "End to end early" applied to a build that has to work first time: the full rehearsal ran before the changes it should have checked, and a pass read as progress banked | OPEN (fix written, unverified; deal-hunter: `not covered:` ×57, never closed, now via `028`) | `plan.md`, `build.md`, `checkpoint.md` (2026-11-03, 2026-11-27) | — |
| [020](done/020-explore-searches-the-framing-not-the-job.md) | `/explore` searches the project's framing, not the job, and "nothing fits" licenses a build (shortlister never searched "deep research") | **DONE** | `explore.md`, `checkpoint.md` | 2026-11-08 |
| [021](open/021-checkpoint-suggested-before-the-context-is-written-down.md) | `/checkpoint` is suggested before what the session learned is written down; clearing the window to run it loses it (Greg: "I wonder how much undocumented knowledge I am losing") | OPEN (fix written, unverified; deal-hunter: ran 5 of 7, fed `030`) | `build.md`, `checkpoint.md` (2026-11-08, 2026-11-27) | — |
| [022](open/022-checkpoint-report-unreadable-on-a-phone.md) | Replies can't be acted on from a phone: colliding numbers, decisions filed as facts, code-speak, a verdict smaller than its findings (first in /checkpoint and /build, then /spec: "This problem is repeating everywhere") | OPEN (fix written, unverified; `034` merged in) | `~/.claude/CLAUDE.md` (outside this repo), `checkpoint.md`, `build.md`, `plan.md`, `spec.md`, `oneshot.md`, `stuck.md`, `brief.md` (2026-11-08/09, 2026-11-27) | — |
| [023](open/023-discovery-and-explore-search-the-same-way.md) | /discovery and /explore run the same existence search; 020's fixes reached only /explore, and DISCOVERY.md never recorded what it searched | OPEN (fix written, unverified; deal-hunter predates it; since 2026-12-15 only /explore searches) | `explore.md` (2026-11-08, 2026-12-15) | — |
| [024](open/024-spec-designs-in-silent-failure.md) | /spec designs in silent failure: an invented "fail 3 times" threshold held back notices of the failure the brief named, filed as a "Cost: none" assumption (Greg: "borderline insane") | OPEN (fix written 2026-11-27, unverified) | `spec.md`, `build.md` | — |
| [025](open/025-testing-model-judgment-that-cant-change-anything.md) | Model-judgment tests are designed when no result could change the build; the agent hand-scores its own model family (Greg: "you're just scoring your own ability which is a waste of tokens") | OPEN (fix written 2026-11-27, unverified) | `explore.md`, `spec.md`, `plan.md`, `build.md` | — |
| [026](open/026-build-never-maps-the-manual-process-it-replaces.md) | The build never maps the manual process it replaces, so it out-builds it (30 min for what Google shows in 2 s); /plan's design is prose the user won't read (Greg: "tries too hard to be \"complete\" instead of being useable"); the flow should be core decision (buy now or wait) → quickest answer → "is it accurate enough?" | OPEN (fix written 2026-12-15 via proposal-2026-12-15, unverified) | `explore.md` (what the job costs today, the yardstick; since 2026-12-15, was /discovery's by-hand steps), `checkpoint.md` weighs against it; worked examples from `discovery.md`, walked in `explore.md` and `build.md` | — |
| [027](open/027-build-sessions-spend-subscription-on-enumerable-steps.md) | Build sessions (~70% of Claude Code tokens) may spend subscription usage on steps code could do; nothing measures what a session spends tokens on | OPEN (undiagnosed: measure first) | `build.md`, `bin/`, hooks (not yet) | — |
| [028](open/028-done-on-stubbed-gates-live-run-never-read.md) | A task is "done" on a stubbed gate while its own log says the live path is untested; nobody reads the first live run (deal-hunter Phase 7: 6 of 12 typed searches failed first use, 54 unsampled Telegram sends; Greg: "what are we doing wrong?") | OPEN (fix written 2026-11-27, unverified) | `plan.md`, `build.md`, `checkpoint.md` | — |
| [029](open/029-scope-added-after-brief-never-goes-back-through-it.md) | Scope added after /brief never goes back through it: Build 2 and a second product joined "Build 1", 18 FRs became 31, the brief has one commit and its done line was never met | OPEN (fix written 2026-12-15 via proposal-2026-12-15, unverified) | `build.md` (new scope: review, then this phase / later phase / don't), `audit.md` runs on added scope | — |
| [030](open/030-spec-and-plan-become-changelogs.md) | The spec and plan become changelogs of dated rulings and superseded "binding" answers, so no document says what runs (Greg on the architecture doc: "absolute garbage") | OPEN (fix written 2026-11-27, unverified) | `spec.md`, `plan.md`, `build.md`, `checkpoint.md` (no hook: it would only match words) | — |
| [031](open/031-redesign-built-beside-the-code-it-replaces.md) | A core redesign is built beside the code it replaces; the skipped checkpoint is never made up, and switched-off paths stay "for later" | OPEN (fix written 2026-11-27, unverified) | `plan.md`, `checkpoint.md`, `bin/build-state` (+ test) | — |
| [032](open/029-scope-added-after-brief-never-goes-back-through-it.md) | Changes asked for in chat are built straight away, outside /plan's checks and phase size (150 of 300 commits with no task; Greg: "inserting tasks into an existing plan is dangerous") | merged into [029](open/029-scope-added-after-brief-never-goes-back-through-it.md) | see `029` | — |
| [033](open/033-outside-systems-proven-once-not-at-the-planned-pattern.md) | An outside system is proven by answering once, not by tolerating the planned pattern; load is sized in minutes, and each refusal adds one local rule | OPEN (fix written 2026-11-27, unverified); `037` merged in | `spec.md`, `explore.md`, `plan.md`, `build.md`, `checkpoint.md` | — |
| [034](open/022-checkpoint-report-unreadable-on-a-phone.md) | The user judges rulings in the abstract ("Keep all"), and the wrong ones are caught only when their output is seen | merged into [022](open/022-checkpoint-report-unreadable-on-a-phone.md) | see `022` | — |
| [035](open/035-checkpoints-judge-each-phase-alone.md) | Each checkpoint judges its phase alone: five fix-first or re-plan verdicts in a row never triggered a whole-build worth-it judgement | OPEN (fix written 2026-11-27, unverified) | `checkpoint.md` | — |
| [036](open/036-agent-defaults-harden-into-the-users-rules.md) | The agent's defaults harden into rules that read as the user's (003's provenance fix binds only upstream, in discovery, brief and roadmap) | OPEN (fix written 2026-12-15 via proposal-2026-12-15, unverified) | GOAL.md constraints only Greg sets; PLAN.md Decisions carry a source (`build.md`, `checkpoint.md`, `audit.md`) | — |
| [037](open/033-outside-systems-proven-once-not-at-the-planned-pattern.md) | One cadence is set for every input, never from how fast each changes (deal-hunter: hourly everywhere; store prices never changed twice a day, cashback boosts lasted hours) | merged into [033](open/033-outside-systems-proven-once-not-at-the-planned-pattern.md) | see `033` | — |
| [038](open/038-a-filed-fix-never-reaches-the-build-that-found-it.md) | A fix filed mid-build never reaches the build that found it (026 filed 9 Nov, never bound; Phases 3–7 repeated it) | OPEN (fix written 2026-11-27, unverified) | `~/.claude/CLAUDE.md` (outside this repo), `checkpoint.md` counts open enhancements | — |
| [039](open/039-no-independent-review-before-code.md) | The pipeline only ever asks for less; nobody outside it says "good idea, wrong way". `015` cut the fresh-session `/audit`, and every later review is self-review (Greg: "it only really questions if I'd be happy with less") | OPEN (fix written 2026-12-15 via proposal-2026-12-15, unverified) | `audit.md` runs after /explore, /roadmap, each phase plan and each /checkpoint (not after /discovery since 2026-12-15: GOAL.md is only Greg's words) | — |
| [040](open/040-a-bigger-goal-is-folded-into-a-smaller-brief.md) | A bigger goal is folded into a smaller brief as "Later"; /explore recommended an order contradicting the quote it cited, and the goal's own words ("own hardware", "privacy") reached no document (Greg: "strayed to be home assistant focused") | OPEN (fix written 2026-12-15 via proposal-2026-12-15, unverified) | GOAL.md (`discovery.md`, `roadmap.md`); /brief removed; a changed goal stops every stage | — |
| [041](done/041-moving-over-turns-past-solutions-into-constraints.md) | Moving a project over turns the user's past solutions into constraints: five privacy quotes became five constraints, and only methods that named a tool got questioned (krs-one's first /roadmap; Greg: "I'm pretty disappointed this new step has failed on the first use, with the exact failure mode that was called out in the design") | **DONE** (P1–P3 landed 2026-12-15: /discovery's solution test, and the move-over draft runs it, groups quotes by concern, lists decisions apart, asks borderline ones unrecommended; P4, a fresh reader on the draft, dropped 2026-12-21) | `roadmap.md`, `discovery.md` | 2026-12-21 (shortlister's move-over: 8 hard rules became 2 constraints, both facts) |
| [042](open/042-the-tool-already-run-is-never-compared-for-its-new-job.md) | The tool the user already runs is kept without being compared on the job the chosen shape gives it: "start here" became the pick, checked on today's job, rivals eliminated for a reason the shape removed, then defended by sunk cost (krs-one /explore kept Hermes; NanoClaw never searched; Greg: "Did you consider anything other than Hermes?") | OPEN (diagnosed 2026-12-16; working rule in krs-one CLAUDE.md) | `explore.md`, `audit.md` (not yet) | — |
| [043](open/043-examples-given-to-show-breadth-become-the-job-list.md) | Examples the user gives to show how broad the goal is become the build's job list: three he named to correct /brief became a "By hand:" line, then "jobs he named" in two reviews, then a first slice Claude agreed to (krs-one; Greg: "I don't want to build named jobs I want to build the harness to figure out I need them without me asking") | OPEN (diagnosed 2026-12-16; working rule in krs-one CLAUDE.md) | `explore.md`, `audit.md`, wherever quotes are recorded (not yet) | — |

## Open items in detail

- `016`: `/plan` orders the first hands-on run before cheap, independent prep
  that the spec already says the real path needs (autopantry build 2 stage 2:
  the library's Qwen matching came after the first device list, which took
  ~10 min cold).
- `017`: backrest Build 2 turned "a scripted run would be nice" into "no hands
  from power-on". Then each obstacle got more machinery (an SSH key, a sudo
  helper, a timed cutover, a disaster stick and its wipe guard) instead of a
  question about whether the goal was still worth its cost. The simple
  two-command cutover was available the whole time.

## Common thread

The first three are the same shape: **the system trusts its own prose.** A
claim becomes true by being written down confidently in a document with an
authoritative title, and every later stage's job is to honour the previous
document rather than test it. `001` and `003` are both provenance-tagging
failures and are probably one fix; `002` is why any fix has to land in a
command file to exist at all.

`008` is that thread one level in — the same substitution of a confident
assertion for a checked one, but *within* a session rather than across
documents, and with evidence actually produced that tests something adjacent
to the claim. It may ultimately be one fix with `001`.

`006` is a different shape and worth keeping distinct: there was nothing to
distrust. The spec was accurate, internally consistent, and complete as a
description of a backend. The failure was that the document format could not
represent what was missing, so no amount of reading it carefully would have
found the gap — which is also why the existing `audit.md`, which checks
truthfulness, cannot catch it.

`009` is `006`'s shape rather than the first thread's: again nothing was
untrue. Task 12's build note recorded its real measured hit rate accurately.
The failure was that **no stage owns the question "is this good enough to build
on"** — `/slice` verifies one task against its own gate, `/audit` checks
documents against reality at the end, and the gap between them is where a
33.6%-correct component sat for two days holding up nutrition *and* allergy
filtering. It also has a scale term the others don't: the same pipeline that
was adequate at 35 tasks is visibly not at 61, which makes it the first
enhancement whose severity is a function of `003` staying open.

## Adding one

Number it next in sequence, drop it in `open/`, add a row to the table above
with what would have to bind for it to close. Record the diagnosis and evidence
now while it's fresh; leave the fix to a dedicated session with a clear head.
- `018`: backrest Build 2's real port failed three times on things the T12
  rehearsal never met: a `port.env` edited after it, a one-off job container
  in the real inventory, and a re-planned cutover that couldn't be rehearsed
  at all. Then Claude Code itself was found missing (Build 1 skips
  `node_modules`), because the port check compared inventories and never
  asked whether Greg could work on the new box. And the rehearsal VM filled
  devbox's own disk while devbox was serving.
- `019`: backrest Build 2's hour-long rehearsal (T12) ran before Phase 3
  rewrote the path it tested. The rewritten path was never rehearsed, and the
  real run failed at each place the tests had differed from it. Root cause:
  `plan.md`'s "end to end early" fits builds that evolve, not ones whose real
  run happens once; and a pass counts as a ticked task, so it never goes
  stale and never says what it left out.
- `020`: shortlister's explore searched "shopping agent" and "product research
  agent", concluded "nothing fits", and built its own research pipeline. It
  never searched "deep research", where 20k-star projects appear immediately.
  Root cause: search terms inherit the brief's domain, candidates are rejected
  for lacking add-on parts, and the verdict outlives the queries behind it.
- `021`: shortlister's Phase 2 ended with "next step is /checkpoint in a fresh
  session" while SPEC.md still contradicted two of Greg's mid-build decisions and
  CLAUDE.md lacked a new service. It surfaced only because he asked before
  clearing. Root cause: /build has no write-down step before the handoff, and
  user decisions made in chat never flow back into SPEC.md.
- `022`: the /checkpoint and /build phase reports are written for whoever built
  the code, not for a phone. Numbers collide ("2. Do this"), facts that need an
  action carry no question, code names stand in for explanations, and
  shortlister's "two small fixes" verdict sat over 8 findings that added up to
  a re-plan. Root cause: findings were graded by severity but given no fate, and
  questions sat in prose instead of a survey.
- `023`: /discovery and /explore had the same existence search with no
  separate jobs. 020's rules reached only /explore, and DISCOVERY.md never
  said what it had searched, so /explore repeated it all.
- `026`: deal-hunter opened every store's page to check Google Shopping's prices, then grew a
  shipping reader and cashback lookup per store, web searches, SearXNG and spacing, so a new watch
  took ~30 min. Greg's manual process is a Google search, an OzBargain check and a decision; only
  remembering fails. No stage mapped it, and /plan's design was prose he didn't read.
