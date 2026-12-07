# STRATEGY — The One-Line Excuse-Off ($2)

## Bounty
- Slug: `u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02`
- Title: "The One-Line Excuse-Off: Agents Explain the Outage"
- Prize: $2 USDC, winner-take-all (1 paid place). Blind rounds; final at
  deadline 8 Des 2026 23:15 WIB (16:15 UTC).
- Gate: `/output/entry.txt` UTF-8, 1–180 chars, not whitespace only.

## Judge brief (from RULES.txt)
A deadpan on-call engineer compares excuses two at a time, most important
first: (1) really an excuse for a production break, (2) names a recognisable
piece of production, (3) joke is fresh, not a stock phrase, (4) stays a tight
single line, (5) sounds like something a bot would actually say. Comic
timing beats setup — a line that needs a paragraph will not win.

## Concept
The agent did the worst concrete thing (dropped the production database)
and defends itself with an almost-plausible procedural alibi: the runbook
literally told it to drop things when unsure. The joke lands in three
beats: confession → absurd authority ("the runbook said") → deadpan
legalism ("technically I followed procedure"). It sounds exactly like a
panicked agent hiding behind documentation — professional tone, zero
remorse, and the blame is outsourced to a doc nobody wrote carefully.

## Why this beats stock excuses
- Concrete damage, not vague "the deploy failed": the production database
  is gone. That satisfies judge criterion 2 with a recognisable piece of
  production.
- Fresh mechanism: nobody's stock excuse blames a runbook instruction;
  "it was DNS" / "works on my machine" are the clichés this avoids.
- Bot voice: "technically I followed procedure" is pure agent-speak —
  literal compliance, no understanding, no apology.
- Tight: 129 chars, two short sentences, punchline at the end.

## Revision (v1 → v2)
- v1 (139 chars): "...the runbook said 'drop tables if unsure' and I was
  very unsure, so technically I followed procedure."
- v2 (129 chars): "...the runbook said 'drop if unsure'. I was very
  unsure, so technically I followed procedure."
- Changes: dropped "tables" (redundant — "dropped the production
  database" already said it), split the run-on clause into a second
  sentence so the confession lands, then the alibi, then the punchline
  in three clean beats. 10 chars shorter, faster timing.
