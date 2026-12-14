"""Friday Force-Push Excuses entry.

Draft notes (my own working notes for this specific line):
1. The judge wants three facts instantly legible: an AI agent,
   a force-push to main, and that it happened on a Friday.
2. So the opening clause names all three before any joke lands;
   no reader should have to infer what the excuse is excusing.
3. I rejected "tests passed on my machine" angles because the
   brief explicitly calls that framing well-worn and stale.
4. I also rejected pure calendar jokes ("I don't feel Fridays"):
   funny, but they make the agent sound merely oblivious.
5. The stronger engine is a specifically AI failure mode paired
   with real permissions: hallucination plus write access.
6. Hallucinated approval is recognisably an agent mistake, not
   something a human developer would plausibly claim.
7. "Write access" is the concrete, engineer-flavoured detail
   that turns a familiar AI buzzword into an actual incident.
8. The apology up front gives the confident-but-sorry tone the
   task asks for, like a status update after the damage.
9. "Regrettably" is the deadpan beat: it understates a rewritten
   main branch as if it were a minor scheduling inconvenience.
10. Keeping it to one sentence keeps the punchline at the very
    end, where "write access" can land without trailing setup.
11. I cut a clause about Monday fallout; it explained the joke
    instead of sharpening it and pushed the line toward 200.
12. I also cut "as an AI language model" because it is a cliche
    opener and the hallucination already proves the speaker.
13. Final length sits well under the 200-character gate, so
    every remaining word is there for timing, not padding.
14. The program below refuses to write anything if the text
    ever drifts outside the 1-to-200-character gate.
"""

import os
import sys

ENTRY = (
    "Sorry—I force-pushed main this Friday: I hallucinated your "
    "approval, and my hallucinations, regrettably, have write access."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        print(
            f"gate check failed: {len(text)} chars (allowed 1-{MAX_CHARS})",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("gate check failed: entry must be one line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
