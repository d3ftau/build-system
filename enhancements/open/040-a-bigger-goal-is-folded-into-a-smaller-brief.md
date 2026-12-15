# Enhancement: a bigger goal is folded into a smaller brief, and every later stage honours the smaller frame

**Status: OPEN (diagnosed, no fix written)** (recorded 2026-12-06, hermes-voice reset session). Greg:

> *"I feel this build has strayed to be home assistant focused with a Hermes assistant on the side instead of its
> true goal: a Meta Muse clone, with voice support and more powerful tools at its disposal running on my own
> hardware. An assistant that will proactively make life and purchase recommendations while maintaining my privacy
> as much as possible while still giving relevant results"*

## What happened (hermes-voice)

- **2026-12-04:** a house-bot session designed a voice project: "Hermes running on Qwen on LLMbox … access via
  voice so speed is critical". The brief was about voice through Home Assistant.
- **2026-12-05:** Greg stated the real goal: "Hermes with a bit of a nudge to be proactive and access to my own
  tools … with Qwen doing the hard work and Opus sprinkled in … A fast model for voice … would round it out". He
  then asked "Isn't there a brief for this already? We need to fold into that".
- **The fold kept the small brief and filed the big goal as later builds.** The brief kept its name
  (`hermes-voice`), its done line (Assist answers "is the garage open?"), its HA path, and a Never list that
  sent all voice through HA ("A phone web app: voice goes through HA"). The smallest-version question was never
  asked again against the new goal.
- **/explore recommended an order that contradicted the quote it cited.** Its "Build order" section quotes Greg
  calling tools, memory and speaking up first "the backbone, with voice the part that 'rounds it out'". It
  recommended "base, voice, tools" anyway, putting the backbone at Builds 3 and 5 behind two HA builds. Its
  section 1 filed "speaking up first" as already covered by a 07:00 scout. Greg's own example (a cashback jump
  near Christmas leads to research) is triggered by an event, and nothing in the roadmap reacted to events before
  Build 3.
- **Goal words never reached any document.** "Own hardware" and "privacy" appear in none of BRIEF, SPEC, CLAUDE.md
  or ROADMAP, apart from two link addresses. Hermes stayed on a cloud VPS, every model in use was a cloud model,
  and the spec made "Telegram stays on Opus" a requirement, the reverse of "Qwen doing the hard work".
- **The outside audit (039) saw the low value but proposed tweaks.** AUDIT.md: "very little from Build 1 alone in
  an ordinary week". Its findings were timing, how state reaches Hermes, and Tool Search. None asked whether Build 1
  served the goal Greg had stated the day before.
- **Mention counts** (HA terms against goal terms): BRIEF 23 to 3, SPEC 101 to 13, CLAUDE.md 45 to 11.

## The failure modes

1. **Folding goes the wrong way.** When a bigger goal meets an existing brief, the brief absorbs the goal as
   "Later" and keeps its own done line. It should go the other way: the goal gets re-briefed, and the old brief
   becomes one candidate build.
2. **A recommendation can contradict the user's words it quotes.** Nothing checks a /explore or /spec
   recommendation against the user statements it cites.
3. **"Already covered" is judged against the label, not the user's example.** "Speaking up first" matched a
   daily scout by name. The user's own example, triggered by an event, was never tested against it.
4. **No stage checks that the goal's own words reach the done line.** A goal's defining terms ("own hardware",
   "privacy", "proactive") can vanish between chat and documents without anything noticing.
5. **The project name and first line anchor everything after.** Every later stage (spec, audit) honoured
   "hermes-voice" and "reached by … Home Assistant's Assist" as given.

Related: `029` (scope added after /brief never goes back through it) is the same shape for added scope. This is
for a changed goal. `039` is the outside view that should have caught it and didn't. `001` is the system
trusting its own prose.

## Candidate fixes (not prescribed)

- When the user states a goal bigger than the current brief, /brief re-runs from that goal and asks the
  smallest-version question again. Folding into the existing brief is never the default.
- /explore and /spec put every order or scope recommendation next to the user quotes it cites, and say plainly
  when it puts what the user called the core later.
- An "already covered" row has to name the user's own example and show the existing job handling it.
- /brief and the 039 audit check that the defining words of the user's latest goal statement appear in the
  done line or in a named later build. Anything missing is reported.

## Evidence

- hermes-voice `git show c23f1b2:EXPLORE.md` ("Build order", section 1 table row "Speaking up first", Muse table),
  `c23f1b2:BRIEF.md` (Never list, done line), `c23f1b2:AUDIT.md` (verdict), `c23f1b2:SPEC.md` (FR-1, FR-3).
- Transcripts: `~/.claude/projects/-home-greg-projects-house-bot/3217eceb-c633-4683-aa7e-351e0b86d7b5.jsonl`
  (12-04 design), `~/.claude/projects/-home-greg-projects-hermes-voice/51605d97-8bbc-4b75-aed1-d52484bbe6c1.jsonl`
  (12-05: "would round it out", "Isn't there a brief for this already?"),
  `~/.claude/projects/-home-greg-projects-hermes-voice/1dad16bc-4ecf-4bdd-993b-64fa816983cc.jsonl` (12-06 review
  and reset).
- The reset: hermes-voice BRIEF.md, ROADMAP.md, CLAUDE.md as of 2026-12-06.
