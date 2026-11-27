# Enhancement: an outside system is proven by answering once, not by tolerating the planned pattern

**Status: OPEN (fix written 2026-11-27, unverified)** (recorded 2026-11-27, deal-hunter Build 1, whole-build review). Greg, 21 Nov, after eBay's 403:
*"for the last time, the goal here is TO APPEAR HUMAN"*. On a timed rest: *"That's a ridiculous solution. The 403
is being triggered by whatever pattern of use led up to it."*

## What happened

- **Load was sized as time.** Discovery said "30–40 pages an hour, about 4 minutes at a person's pace", and /plan
  said "15–25 min an hour". Neither said, for each site, how many requests an hour and a day, at what hours, or how
  each request was reached.
- **The question was asked as permission.** Discovery raised "Do ShopBack/TopCashback or retailers mind hourly
  reads?", and Greg rightly dismissed it ("Not a concern"). The different question, whether each site would
  refuse that pattern, was never asked.
- **Explore loaded each source once and said "Nothing BLOCKED".** Two sites refused the real Chrome on first load
  (an Incapsula block, a 403). They were recorded as reachable because Greg loads them normally. The 403 came back
  in Phase 5, traced to a fingerprint leak in the browser library.
- **The sites then refused one at a time:**
  - Google, after ~20 searches in 20 minutes (T8), and again at a 02:00 daily find (20 uncapped searches);
  - eBay, after a day of ~100 built search addresses;
  - Amazon, whose error page rose from ~40% to ~95% of opens over a week;
  - 8 stores, on their first plain request (27 Nov).
- **Each refusal added one rule:** 4–9 s pacing, search caps, nothing overnight, typed searches instead of built
  addresses, a refusals file, per-site hourly and daily caps, store pages in Chrome only.
- **Two first reactions were wrong:** probes sent after a 403, and a 12-hour rest.

## The failure modes

1. **"Reachable" is tested by one load, but the build depends on weeks of scheduled loads.**
2. **Load is stated as the app's time, not as what each site sees.**
3. **Each refusal gets a local rule.** None is read as a sign that the pattern was designed wrong.

## Candidate fixes (not prescriptions)

- **P1: /spec writes a usage pattern for each outside system:** requests per hour and per day, at which hours, how
  each is reached (typed into the page, or a built address), and from which client. Then it asks: would a person,
  or a normal client of that API, do exactly this every day? A "no" changes the design before /plan.
- **P2: /explore tests the pattern, not the page.** That means a short run at the planned cadence, on a small
  scale, with the log read afterwards.
- **P3: The first task that hits a site on a schedule runs live at that cadence** long enough to see a refusal.
  Nothing more is built on that site until the log has been read (`028` P1, applied to the schedule).
- **P4: A refusal reopens the usage pattern.** The fix is a change to the pattern, recorded against it.

## Evidence

- deal-hunter DISCOVERY.md (the load estimate, "mind hourly reads"); EXPLORE.md (refusals on first load).
- BUILD-LOG.md: T8; Phase 4 F1; eBay 21 Nov; Amazon; Bing Lee and Patchright; 27 Nov Chrome-only.
- Related: `028` P4 (one request budget per site, the build-time half); `026`.

## Merged from 037: one cadence is set for every input, never from how fast each one changes

**Status: OPEN** (recorded 2026-11-27, deal-hunter Build 1, whole-build review). Greg: *"does running it this
frequently add any real value (do we really believe retailers are changing prices every hour?)"*

### What happened

- Discovery recorded "Hourly at minimum" (Greg, against a proposed nightly OzBargain check). Every input then ran
  on that one cadence: Google Shopping searches, store pages, delivery, cashback portals.
- No stage asked how often each input changes, or what a late read costs. Nobody checked once there was data,
  though six days of it existed by 15 Nov.
- What the data showed (deal-hunter database and its pre-wipe backup, 9–27 Nov):
  - Store pages: 25 price changes in 3,144 reads across 85 listings, never two in a day for the same listing.
  - Google Shopping prices: changed in 1.2% of hour-to-hour comparisons, and a quarter of those reverted the next
    hour.
  - Cashback: boosts came and went within 3–6 hours (Woolworths ShopBack 25% from about 6 to 11 pm on 16 Nov).
  - Alerts: 13 of 16 included a cashback rate, and 6 came within an hour of a boost starting. None came from a
    shelf price change.
- So the hourly reads that bought nothing (searches and store pages) were the ones sites refused (`033`). The
  hourly reads that mattered (portals) were a minority of the load.

### The failure modes

1. **Cadence is a property of the app, not of each input.** One number covers sources that change at very
   different rates.
2. **A cadence the user states is taken as a requirement for every input** without asking what it is for.
3. **Nothing compares the cadence with the data once it exists.**

### Candidate fixes (not prescriptions)

- **P1: /spec lists each input with three things:** how fast it changes (from knowledge, then data), what a late
  read costs the user, and the cadence that follows. A stated cadence ("hourly at minimum") is asked about once:
  which input is it for?
- **P2: /plan sizes the load from those cadences** and feeds it into `033`'s usage pattern.
- **P3: The first checkpoint with a week of data measures each input's real rate of change** and proposes a
  cadence change where reads outrun changes.

### Evidence

- deal-hunter DISCOVERY.md ("Hourly at minimum"); `data/deal-hunter.db` and
  `data/backup-before-wipe-stopped-20261122.db` (`offers`, `readings`, `cashback`, `alerts`).
- Related: `033` (usage pattern), `026` (the manual process: a person doesn't re-read a shelf price hourly).
