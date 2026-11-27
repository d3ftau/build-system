# Enhancement: the build never maps the manual process it replaces, and /plan's design is never seen

**Status: OPEN (fix written 2026-11-27, unverified)** (recorded 2026-11-09, deal-hunter Build 1, after the Phase 2 report). Greg: *"What
you've built is incredibly over engineered. And this is really a recurring theme. It looks good on
paper but the way it gets implemented is a mess that misses the core point of the build and tries too
hard to be "complete" instead of being useable. I was about to wait half an hour to find out what
typing something in google tells me in 2 seconds"*. On what to record: *"The recorded feedback should
be for me to challenge myself to think about the manual process this is replacing and what that looks
like. Do it for real and map it out. The plan step also needs a proper high level design map drawn for
me as I'm usually so over the design work by that stage I don't bother reading it properly if at all."*

## What happened

deal-hunter's spec said Google Shopping prices are "indicative, never alerted on" (Greg's words, which
he says he was responsible for). From that, every offer's store page was opened in the shared Chrome,
4–9 s apart. That needed a shipping reader per store, a cashback page lookup per store (web searches),
SearXNG when Google refused the searches, then 30–90 s spacing between searches, then a pause switch.
Each piece fixed the cost of the one before it. A new watch's first answer would have taken ~30 min.

Greg's actual manual process, as he described it afterwards (not yet done for real and timed):

1. Search the product on Google Shopping and take the best price he can find (seconds).
2. Check whether it's actually a good price against OzBargain: recent all-time lows, regular sale
   prices.
3. (Usually forgotten) Look at Woolworths: Everyday Market less ~30% when ShopBack/TopCashback have
   it upsized. Not permanent, so it's a "wait for the next cashback event" price.
4. Decide: buy now, or wait.
5. If waiting: usually forgets. **This is the only step the tool really has to take over.**

Mapped this way, the tool needs about three page reads per watch, plus one confirmation read of the
winning store before an alert. Greg: "the only check required was the best price and you went and
checked literally every merchant". Steps 1 and 2 were never slow, and only step 5 failed when he did
it by hand. The build automated a thoroughness the manual process never had and didn't need.

The design existed on paper (SPEC.md, PLAN.md), but as long prose. By /plan Greg is "so over the design
work" that he doesn't read it properly, so nobody looking at it would have seen the chain.

## The failure modes

1. **No stage maps the manual process.** /discovery and /brief ask what the tool is for, never "do it
   by hand now, once, and write down every step, its time and what you look at". So the build can't be
   held to "faster and no worse than by hand", and nobody sees which manual step actually fails (here:
   remembering, not finding prices).
2. **Completeness is rewarded over the time to an answer.** No gate asks how long the first useful
   answer takes against the manual process. Each /build task passes its own check while the whole
   gets slower.
3. **A rule about trusting a source turns into per-item work.** "Prices are indicative" should have
   meant "confirm the one that matters". It was applied to every item instead, and no one asked
   which items could change the answer.
4. **/plan's design is prose the user won't read.** At the point the shape is fixed, the user gets a
   wall of tasks, not a picture. An over-built shape is easy to see in a diagram (a box per store per
   portal) and invisible in a task list.

## The order Greg wants (2026-11-09)

*"The build flow should challenge me to get to the core problem we've identified after a whole day:
bu[y] now or wait, then design the quickest way to get to an answer then ask if that answer is
accurate enough"*. Three steps, in this order:

1. **The core problem, as the decision the user makes.** /discovery keeps pushing until it's one
   sentence (here: "buy now or wait?"). It took a whole build day to get there; it should take the
   first session.
2. **The quickest way to an answer.** Design for the fastest path to that decision from what's
   already on screen (here: one Google Shopping search, OzBargain's lows, Woolworths' upsized price).
3. **Then ask: is that answer accurate enough?** Accuracy is a question put to the user about the
   fast answer, with its real errors shown. It is not a premise built in up front. Extra checking is
   added only where the user says the fast answer isn't good enough, and only for the item that
   decides the answer.

deal-hunter ran it backwards: accuracy first ("prices are indicative", so check every page), then the
work that made possible, and the decision ("buy now or wait") last, found by Greg after the phase.

## Candidate fixes

- `discovery.md`: don't finish until the core problem is written as the user's decision in one
  sentence, and challenge the user on it ("what do you decide with this?"). `brief.md` opens with it.
- `plan.md`: Phase 1 is the quickest path to that decision, on real data. Accuracy comes in as a
  `⏸ STOP` after it runs: "here's the fast answer for <real item>, and here's where it was wrong. Is it
  accurate enough?". Anything beyond the fast path is planned only after that answer.

- `discovery.md` / `brief.md`: before the brief is written, ask the user to **do the job by hand for
  real, once**, and map it in the brief: each step, what they look at, how long it takes, and which
  step fails or gets forgotten. The brief states which manual step(s) the tool replaces; everything
  else is an extra that must justify itself.
- `spec.md` / `plan.md`: a **"against by hand"** line: the time to the first useful answer by hand
  vs by the tool, and the tool may not be slower. /checkpoint measures it on real data.
- `plan.md`: a **high-level design map drawn for the user**: one diagram (inline SVG/mermaid or an
  artifact the user can open on a phone) of the flow from input to answer, every page read or external
  call as a box with how many per run, alongside the manual process map. It comes first in the plan
  report, before the task list, and the plan's survey asks about it.
- `build.md`: a ruling that adds per-item work (a read, lookup or search per store, offer or item)
  is the "expensive automation" stop: it says what the manual process does at that step.
- `checkpoint.md` step 6 ("Is it still worth it?"): compare against the manual process map, not just
  effort against time saved.

Related: `017` (a nice-to-have becomes the spine; every snag adds machinery), `011` (completeness over
proportion).

## Merged from 016: The first end-to-end run is ordered ahead of prep the spec already says it needs

**Status: OPEN** (recorded 2026-10-19)

### Where this came from

autopantry, build 2 stage 2 (meal planner), Phase 1, T5's device run,
2026-10-19. Greg planned five recipes on his phone and tapped **Make list**.
ingredient-match then ran Qwen live for 28 ingredients it had never seen,
about 20 s each, for roughly 10 minutes. The two tasks that would have
avoided this, T15 (ingredient-match registers library recipes itself,
nightly) and T16 (slim the library, then register and price all of it), sit
in a later phase. Greg:

> *"moving the DB slimming prior to this step would've made a lot of sense.
> The plan rules say to get an end to end test in early (which we have) but
> it's been designed in a way to make it as clunky as possible"*

### The failure mode

`plan.md`'s rule "one real path, end to end, as early as possible" is applied
as "reach the path as soon as possible". It does not ask what that first run
will be like for the person using it. So prep that is cheap, depends on
nothing, and that the spec **already says the real path needs** is ordered
after the run it would have fixed.

It wasn't an unknown. The stage's own SPEC.md, FR-4, said so before planning:

> Registering from the Planner is too slow (observed 2026-10-16: a recipe with
> ingredients new to ingredient-match took up to 12 minutes …). The whole
> library, once slimmed, is registered once in advance.

The plan still put "once in advance" at T15–T16, after the first device run
(T5). Two more things follow from this:

- **A user action known at /plan time became a mid-build stop.** T16 is a
  `⏸ STOP` whose ask is "slim the recipe library first". Nothing about it
  needed the build to exist. It could have been asked at /plan, or put as the
  first task, so its result was ready before anyone touched the app.
- **"Real data" was met only in the letter.** The rule forbids stubbed stages,
  and the run was real at every stage. But the first hands-on test ran
  with a cold cache, which no later real use would ever hit, so it looked worse
  than the product will. The rule says nothing about ordering to avoid that.

### Concrete evidence

- `autopantry/builds/build-2-stage-2/PLAN.md`: Phase 1 is T1–T5. The end-to-end
  device run is in T5. T15 and T16 are in a later phase.
- `autopantry/builds/build-2-stage-2/SPEC.md`, FR-4: the 12-minute observation
  and "registered once in advance".
- `autopantry/BUILD-LOG.md`, T3 and T5: the drumsticks list needed 6 new
  product sets. Greg's 5-recipe list needed 28 (`asking Qwen for product sets
  (8 of 28)` at 09:27 on 2026-10-19).

### Candidate fixes

Not prescriptive.

- **`plan.md`, Order:** before placing the first real path, list what the spec
  says the real path depends on: caches, bulk registration, data cleanup,
  seeding. Put any of it that is independent and cheap ahead of the first
  hands-on run.
- **`plan.md`, step 1 (ask me everything first):** ask at /plan for user
  actions that need nothing built, such as "slim the library". Don't leave
  them as a `⏸ STOP` partway through the build.
- **A plan-time check:** "What will Greg's first hands-on run feel like, and
  is anything making it worse than steady state that a task already in this
  plan would fix?" If yes, move that task earlier.
- Watch the overlap with `011` (proportion). The fix is ordering, not more
  tasks.

### Still open

- `commands/plan.md` is unchanged.
