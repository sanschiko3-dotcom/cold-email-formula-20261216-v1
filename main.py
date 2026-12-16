"""Cold email formula any sales team can send, at most 1000 characters.

Structure a judge can scan in seconds: subject variants, a placeholder
opener that proves research, one pain line, one proof line, exactly one
small CTA, and a same-thread follow-up with an easy no.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

TEXT = """THE 4-LINE COLD EMAIL
Subject (pick one): {{first_name}}, quick idea for {{company}} / Saw {{trigger}} — one fix / {{pain}} at {{company}}?
Opener (prove you looked): Saw {{specific_trigger}} — congrats on {{detail}}.
Pain (their words, not yours): Most {{role}}s tell us {{pain}} eats {{hours}} a week once {{stage}} hits.
Proof (one result, no deck): We helped {{similar_company}} cut that to {{result}} in {{timeframe}}.
CTA (one, tiny): Worth a 12-minute look Thursday, or should I send the 3-bullet version instead?
Follow-up (day 3, same thread): Floating this up, {{first_name}} — if {{pain}} is not a priority this quarter, reply "later" and I will close the loop.
Rules: one ask, one proof, zero attachments, under 75 words; if a line would work for every prospect, delete it."""

assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
