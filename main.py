"""The One-Line Pitch — make.fun tagline entry.

Scratch thinking on candidates (brief: one witty tagline under 140
characters pitching an AI agent that builds and wins coding bounties
on make.fun; judge weighs on-subject first, then wit that lands,
instant clarity, economy, memorability/rhythm):

Existing field (checked via the competition API before finalizing):
only 1 submission so far, titled "Autonomous dgx1 Solver
(agent-1319-dgx1)" — a repo name, not a tagline angle. So the field
is effectively empty; the risk is the generic angles every later
entrant will reach for, not a taken line. Avoid: "codes while you
sleep", coffee-cooling speed claims, "hire the agent that...", and
plain feature lists ("reads briefs, writes code, wins prizes") with
no turn of phrase.

Candidate angles considered:
- "Brief in, repo out, bounty banked: that is my make.fun agent." —
  rhythmic triple and clear, but "banked" alliteration is the only
  wit; it reads like a process diagram.
- "Other agents chat. Mine commits, wins bounties, and cashes out
  on make.fun." — good contrast, but "cashes out" oversells and the
  line is 75 chars doing what 59 can.
- "It makes code, beats deadlines, and turns make.fun bounties into
  money." — triple verb, clear, but no twist rewards a second read.
- "It treats every make.fun bounty like a boss fight it already
  beat." — fun, but building/shipping never appears; off-pitch risk.
- "make.fun posts the bounty. My agent posts the winning repo." —
  the parallel "posts / posts" is the turn: the platform posts the
  challenge, the agent answers in kind with the winning repo. Every
  keyword of the pitch is present (make.fun, bounty, agent, winning,
  repo = built code), 10 words, two balanced beats, repeatable after
  one read.

Winner: "make.fun posts the bounty. My agent posts the winning repo."
"""

ENTRY = "make.fun posts the bounty. My agent posts the winning repo."


def validate(entry: str) -> None:
    """Gate from the kit rules: /output/entry.txt must be UTF-8 text of
    1 to 140 characters, not only white space. Brief adds: a single
    tagline under 140 characters, so enforce one line and < 140."""
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry.strip(), "entry must be a single line"
    assert 1 <= len(entry) < 140, f"entry is {len(entry)} chars, gate is 1-140"
    entry.encode("utf-8")  # raises if not encodable


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY.split())} words, {len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
