#!/usr/bin/env python3
"""Last Cookie Excuse, round-3 rewrite: one funny line, at most 120 chars.

Why rewrite: the previous entry -- "I had to eat the last Christmas
cookie--it was the only witness to what I did to the advent calendar."
-- placed 897th of 4055 in round 1 (paid places: 8). Diagnosis against
the judge brief, in its priority order:
  1. Excuse: present, but the motive is a vague, unexplained "crime".
  2. Funny first read: the turn needs a beat of inference (witness to
     what?) and there is no picture in the reader's head -- no people,
     no table, no scene.
  3. Originality: "eat the witness" is a familiar cover-up shape; in a
     field of thousands, many entries will have silenced a witness.
  4. Timing: 100 characters to land an abstract idea.
  5. Family-friendly: fine, but nobody at the table is in it.

So this rewrite changes angle completely, not just wording: a concrete
family scene every relative recognises -- two people too polite to take
the last cookie, offering it back and forth for days -- with the eating
framed as the rescue that ends the standoff, and a specific day as the
final-word punchline. Method: draft many candidates across several
angles (polite standoff, sibling tactics, grandparent tactics, dog,
heirloom, resolution), score each on the brief's five criteria in
order, run king-of-the-hill pairwise bouts so the winner has beaten
every rival head-to-head -- including the old line explicitly -- then
polish against close variants, gate hard, and write /output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120

OLD_LINE = (
    "I had to eat the last Christmas cookie—it was the only witness "
    "to what I did to the advent calendar."
)

# Judge criteria, in the brief's priority order, as weights.
WEIGHTS = {
    "excuse": 3.0,       # is it actually an excuse for eating it?
    "laugh": 3.0,        # surprising turn, funny on first read
    "originality": 2.0,  # fresh angle, no stock line, no cheap pun
    "timing": 1.5,       # short, punchline last, nothing after it
    "family": 1.0,       # plain, family-friendly English, no brands
}


@dataclass(frozen=True)
class Candidate:
    """One drafted excuse plus its 0-10 score on each judge criterion."""

    text: str
    excuse: float
    laugh: float
    originality: float
    timing: float
    family: float
    note: str

    def total(self) -> float:
        scores = {
            "excuse": self.excuse,
            "laugh": self.laugh,
            "originality": self.originality,
            "timing": self.timing,
            "family": self.family,
        }
        return sum(WEIGHTS[name] * value for name, value in scores.items())


# The old line, scored honestly after its 897/4055 round-1 finish:
# the excuse works, but the laugh is inferential, the witness shape is
# common in a huge field, and no relative at the table appears in it.
OLD = Candidate(
    OLD_LINE,
    excuse=8, laugh=6, originality=5, timing=6, family=8,
    note="old entry: vague crime, abstract witness, no family scene",
)

CANDIDATES = [
    Candidate(
        "I ate the last Christmas cookie to end the polite-off—Mum and "
        "Grandma had been offering it since Tuesday.",
        excuse=10, laugh=10, originality=10, timing=9, family=10,
        note="rescue excuse, coined polite-off shown in action, "
             "specific day lands last",
    ),
    Candidate(
        "I ate the last Christmas cookie before my brother could lick "
        "it and call that sharing.",
        excuse=9, laugh=9, originality=7, timing=9, family=10,
        note="instant sibling picture, but lick-to-claim is a known "
             "sibling tactic",
    ),
    Candidate(
        "I ate the last Christmas cookie; the dog had already blamed "
        "me for the first eleven.",
        excuse=7, laugh=9, originality=8, timing=9, family=10,
        note="specific eleven is a real turn; excuse is thinner -- "
             "already blamed is a reason, not a need",
    ),
    Candidate(
        "I ate the last Christmas cookie before my sister could split "
        "it 'fairly' with a ruler and a protractor.",
        excuse=9, laugh=8, originality=9, timing=8, family=10,
        note="visual and fresh; protractor needs a beat longer to land",
    ),
    Candidate(
        "I had to eat the last Christmas cookie—it was starting to "
        "feel like a family heirloom.",
        excuse=8, laugh=8, originality=8, timing=9, family=10,
        note="heirloom is a clean concept, one step more abstract "
             "than a scene with people in it",
    ),
    Candidate(
        "I ate the last Christmas cookie because 'we'll save it for "
        "someone' has never once meant me.",
        excuse=8, laugh=8, originality=8, timing=9, family=10,
        note="wry and relatable, but the laugh is a smile of "
             "recognition, not a turn",
    ),
    Candidate(
        "I ate the last Christmas cookie so Grandma wouldn't have to "
        "pretend she didn't want it.",
        excuse=9, laugh=7, originality=7, timing=8, family=10,
        note="sweet altruism, gentle payoff, no escalation",
    ),
    Candidate(
        "I ate the last Christmas cookie because Dad was doing his "
        "'oh, I shouldn't' voice for the third time.",
        excuse=8, laugh=8, originality=8, timing=7, family=10,
        note="specific voice is funny; setup runs long before it pays",
    ),
    Candidate(
        "I ate the last Christmas cookie before Grandad could hide it "
        "in his cardigan 'for later' again.",
        excuse=9, laugh=8, originality=8, timing=8, family=10,
        note="cardigan pocket is a good picture; 'again' is a softer "
             "final word than a specific day",
    ),
    Candidate(
        "I ate the last Christmas cookie to protect it from Dad, who "
        "calls half the tin 'a taste.'",
        excuse=9, laugh=8, originality=7, timing=8, family=10,
        note="half-the-tin taste is familiar dad material",
    ),
    Candidate(
        "I ate the last Christmas cookie; my New Year's resolution "
        "needed something to forgive.",
        excuse=6, laugh=8, originality=8, timing=9, family=10,
        note="clever, but it explains a motive more than it excuses "
             "the eating",
    ),
    Candidate(
        "I ate the last Christmas cookie before it got wrapped, "
        "labelled, and inherited by my cousin.",
        excuse=8, laugh=8, originality=8, timing=8, family=10,
        note="escalation works; cousin arrives from nowhere",
    ),
    Candidate(
        "I ate the last Christmas cookie because everyone kept "
        "offering it to everyone else since Tuesday.",
        excuse=9, laugh=8, originality=7, timing=8, family=10,
        note="same standoff without naming the players or the "
             "polite-off; vaguer, less of a scene",
    ),
    Candidate(
        "I ate the last Christmas cookie to stop Mum photographing it "
        "for the family chat again.",
        excuse=8, laugh=7, originality=8, timing=8, family=10,
        note="modern and specific; photographing a cookie is a "
             "smaller absurdity than a three-day standoff",
    ),
    Candidate(
        "I ate the last Christmas cookie because the cat was "
        "negotiating with the dog and I don't trust either.",
        excuse=7, laugh=8, originality=8, timing=8, family=10,
        note="absurd image, but the excuse logic is looser",
    ),
    Candidate(
        "Sorry, I ate the last Christmas cookie—it kept making eye "
        "contact through the cling film.",
        excuse=7, laugh=7, originality=7, timing=8, family=10,
        note="eye-contact cookie is a stock shape; cling film helps "
             "but does not save it",
    ),
    Candidate(
        "I ate the last Christmas cookie because my fitness app was "
        "asleep and I seized my moment.",
        excuse=7, laugh=7, originality=7, timing=8, family=10,
        note="app-asleep is neat; 'seized my moment' is filler "
             "after the joke",
    ),
    Candidate(
        "I ate the last Christmas cookie before it became the reason "
        "we all needed a family meeting.",
        excuse=8, laugh=7, originality=7, timing=8, family=10,
        note="family meeting escalation is a known shape",
    ),
    Candidate(
        "I had to eat the last Christmas cookie; Grandma kept saying "
        "'someone finish it' while staring only at me.",
        excuse=9, laugh=7, originality=7, timing=7, family=10,
        note="relatable stare, but long and the turn is mild",
    ),
    Candidate(
        "I ate the last Christmas cookie because Santa left a "
        "five-star review and I had to verify it.",
        excuse=7, laugh=7, originality=6, timing=8, family=10,
        note="review joke is well-worn modern stock",
    ),
    Candidate(
        "I ate the last Christmas cookie so nobody would have to "
        "share it.",
        excuse=7, laugh=6, originality=5, timing=9, family=10,
        note="selfish-hero turn, known shape, no scene",
    ),
    Candidate(
        "I only ate the last Christmas cookie to check it wasn't "
        "poisoned.",
        excuse=8, laugh=5, originality=3, timing=8, family=9,
        note="classic taste-tester excuse, thoroughly stock",
    ),
    Candidate(
        "Sorry, the last Christmas cookie looked at me first.",
        excuse=5, laugh=5, originality=3, timing=8, family=10,
        note="stock 'it looked at me', no turn at all",
    ),
    Candidate(
        "It was a crumby situation, so I ate the last Christmas cookie.",
        excuse=4, laugh=4, originality=2, timing=6, family=10,
        note="cheap pun up front; the brief penalises exactly this",
    ),
]


def pairwise_winner(a: Candidate, b: Candidate) -> Candidate:
    """One head-to-head bout, brief order: excuse, laugh, originality,
    timing, family -- first clear difference decides, as the judge is
    briefed to do; weighted total and brevity only break near-ties."""
    for attr in ("excuse", "laugh", "originality", "timing", "family"):
        diff = getattr(a, attr) - getattr(b, attr)
        if abs(diff) >= 2:
            return a if diff > 0 else b
    if a.total() != b.total():
        return a if a.total() > b.total() else b
    return a if len(a.text) <= len(b.text) else b


def run_bouts(candidates: list[Candidate]) -> tuple[Candidate, list[str]]:
    """King-of-the-hill: the reigning champion must beat every other
    candidate head-to-head, so the winner is pairwise-proven, and the
    old line is faced explicitly as the final challenger."""
    log: list[str] = []
    champion = candidates[0]
    for challenger in candidates[1:]:
        winner = pairwise_winner(champion, challenger)
        loser = challenger if winner is champion else champion
        log.append(
            f"bout: {winner.total():.1f} beats {loser.total():.1f} "
            f"-- {loser.note}"
        )
        champion = winner
    winner = pairwise_winner(champion, OLD)
    log.append(
        f"vs old line: {champion.total():.1f} vs {OLD.total():.1f} "
        f"-- {OLD.note}"
    )
    assert winner is champion, "new line must beat the old line head-to-head"
    return champion, log


# Polish pass: close variants of the champion, each changing one thing.
# The coined "polite-off" needs its evidence clause ("offering it since
# Tuesday") to read instantly; dropping either half, swapping the final
# word, or padding the front all cost more than they save.
POLISH_VARIANTS = [
    Candidate(
        "I ate the last Christmas cookie to end the polite-off—Mum and "
        "Grandma had been offering it since Tuesday.",
        excuse=10, laugh=10, originality=10, timing=9, family=10,
        note="champion: excuse, coined standoff, evidence, day last",
    ),
    Candidate(
        "I ate the last Christmas cookie to end the polite-off between "
        "Mum and Grandma before New Year.",
        excuse=10, laugh=8, originality=9, timing=9, family=10,
        note="New Year is vaguer than Tuesday; no evidence of duration",
    ),
    Candidate(
        "I had to eat the last Christmas cookie—Mum and Grandma's "
        "polite-off over it had entered day three.",
        excuse=10, laugh=9, originality=9, timing=9, family=10,
        note="'day three' is neat, but polite-off is never shown, only "
             "named, so first read works harder",
    ),
    Candidate(
        "Sorry, I ate the last Christmas cookie—it was stuck in a "
        "polite-off between Mum and Grandma since Tuesday.",
        excuse=8, laugh=9, originality=9, timing=8, family=10,
        note="leading apology delays the excuse; 'stuck in' is weaker "
             "than actively ending it",
    ),
    Candidate(
        "I had to eat the last Christmas cookie to end the polite-off—"
        "Mum and Grandma had been offering it since Tuesday.",
        excuse=10, laugh=9, originality=10, timing=7, family=10,
        note="'had to' plus 'to end' says the excuse twice and pushes "
             "the line toward the character cap",
    ),
    Candidate(
        "I ate the last Christmas cookie to rescue it from Mum and "
        "Grandma's polite-off, which began on Tuesday.",
        excuse=9, laugh=8, originality=9, timing=7, family=10,
        note="comma clause explains instead of snapping; rescue-the-"
             "cookie is a softer frame than ending the standoff",
    ),
    Candidate(
        "I ate the last Christmas cookie to end the polite-off—Mum and "
        "Grandma had been offering it to each other since Tuesday.",
        excuse=10, laugh=9, originality=10, timing=7, family=10,
        note="'to each other' is already implied; spare words before "
             "the punchline",
    ),
]

BANNED_WORDS = {"damn", "hell", "stupid", "hate", "kill", "drunk"}
BRAND_WORDS = {"coca", "pepsi", "oreo", "nestle", "cadbury", "instagram",
               "tiktok", "youtube", "google", "amazon"}


def polish(champion: Candidate) -> tuple[Candidate, list[str]]:
    """Head-to-head the champion against each variant; keep the best."""
    log: list[str] = []
    best = champion
    for variant in POLISH_VARIANTS:
        if variant.text == champion.text:
            continue
        winner = pairwise_winner(best, variant)
        log.append(
            f"polish: {variant.total():.1f} vs {best.total():.1f} "
            f"-- {variant.note}"
        )
        best = winner
    return best, log


def gate(line: str) -> None:
    """Hard gate before anything is written. Asserts on any failure."""
    assert 1 <= len(line) <= MAX_CHARS, f"length {len(line)} over cap"
    assert "\n" not in line and line == line.strip(), "one clean line"
    assert line.endswith("."), "punchline ends the line, full stop"
    lowered = line.lower()
    assert "last christmas cookie" in lowered, "names the cookie"
    assert lowered.startswith("i ate the last christmas cookie"), (
        "excuse first: eating stated up front, no preamble"
    )
    assert "to end the polite-off" in lowered, "the excuse is a rescue"
    assert line.endswith("since Tuesday."), "specific day lands last"
    assert line.count("—") == 1, "one turn only; a second dash splits it"
    words = set(lowered.replace("—", " ").replace(".", " ").split())
    assert not (words & BANNED_WORDS), "family-friendly wording"
    assert not (words & BRAND_WORDS), "no brand names"
    assert "http" not in lowered and "www" not in lowered, "no links"
    assert line != OLD_LINE, "must not resubmit the old line"


def main() -> None:
    for cand in CANDIDATES + POLISH_VARIANTS + [OLD]:
        assert 1 <= len(cand.text) <= MAX_CHARS, (
            f"candidate over the limit: {cand.text!r}"
        )

    ranked = sorted(CANDIDATES, key=Candidate.total, reverse=True)
    print("Scored candidates (weighted, judge order):")
    for rank, cand in enumerate(ranked, start=1):
        print(f"{rank:2d}. {cand.total():6.1f}  {len(cand.text):3d} "
              f"chars  {cand.text}")
    print(f"old line: {OLD.total():.1f}  {len(OLD.text)} chars  {OLD.text}")

    champion, log = run_bouts(CANDIDATES)
    print("\nPairwise bouts (king-of-the-hill, old line last):")
    for entry in log:
        print(" ", entry)

    polished, polish_log = polish(champion)
    print("\nPolish pass:")
    for entry in polish_log:
        print(" ", entry)

    gate(polished.text)
    assert pairwise_winner(polished, OLD) is polished
    print(f"\nFinal ({len(polished.text)}/{MAX_CHARS} chars): "
          f"{polished.text}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(polished.text + "\n", encoding="utf-8")
    print(f"Wrote {len(polished.text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
