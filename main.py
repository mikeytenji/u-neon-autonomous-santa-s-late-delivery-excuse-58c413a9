#!/usr/bin/env python3
"""Santa's Late Delivery Excuse - make.fun bounty entry, final revision.

Design notes (revised after blind round 2 board evidence, judged on
the brief in order: plainly on-topic Santa excuse, big laugh from a
fresh sharp twist, single-line fit with a short setup and fast turn,
Santa's own warm/frazzled/sly voice, clean wording):
- The first live line, an elf gift-wrapping Santa while nobody could
  find the end of the tape, was measured by the real board and found
  mediocre: rank 1216 of 3897 in blind round 1, then rank 2620 of
  4463 with score 549461 in blind round 2, far outside the paid
  number one zone. A cute visual gag was not enough, so the revision
  started from fresh material instead of polishing a proven middling
  line.
- Thirty-six fresh candidates were written in three parallel
  families (visual slapstick, sly confession, absurd detail and
  scale). The top six then fought a blind pairwise round-robin in
  front of three independent judges with shuffled order. This line
  won 14 pairwise decisions in total and was ranked 2, 1, and 1 by
  the three judges, ahead of every rival.
- Against the old live line it wins criterion by criterion. One,
  on-topic: it stages the exact scene in the brief, Santa at this
  door with this parcel, knocking and getting no answer, rather
  than a workshop mishap that could explain any delay anywhere.
  Two, laugh and fresh twist: the turn is that Santa is not stuck,
  lost, or sabotaged, he is personally offended, and he stayed
  offended for three days, a petty human grudge inside the most
  generous figure alive. Three, single-line fit: 86 characters
  against 94, three short beats, knock, silence, grudge, with the
  punch landing on the final words. Four, voice: Santa confesses
  slyly in his own words instead of reporting himself as a passive
  victim of an elf. Five, clean wording: plain spoken English, no
  explanation of the gag, nothing to untangle on a first read.
- The closest runner-up, asking for five more minutes and waking up
  on Tuesday, took 12 wins and beat this line with one judge, but
  lost the head-to-head two to one: a nap overshoot is a familiar
  joke shape, while taking silence personally is a character twist
  only Santa can deliver at your door. The Christmas tree star line
  took 8 wins on a pretty image but a slower, softer turn. The
  robot vacuum beard line took 6 wins and read more gadget than
  Santa. The stocking government line took 5 wins and spent its
  characters on bureaucracy instead of a laugh. The cracker crown
  line took no wins at all, a visual with no excuse inside it.
- The wording was left exactly as judged. Shortening the grudge to
  a vaguer span, or softening the confession into a misunderstanding,
  would trade away the precise absurdity the judges rewarded: three
  full days of sulking over one unanswered knock.
"""

import os

ENTRY = "Sorry I'm late — I knocked, you didn't answer, so I took it personally for three days."


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def validate_entry(text):
    # Competition gate, checked on the raw entry with nothing stripped
    # or normalised away first: one line, UTF-8, 1-140 characters,
    # not whitespace only.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 140, len(text)
    assert any(not ch.isspace() for ch in text), "not whitespace only"
    assert not text[0].isspace(), "no leading whitespace"
    assert not text[-1].isspace(), "no trailing whitespace"
    assert text == text.strip(), "no leading or trailing whitespace"
    for ch in text:
        code = ord(ch)
        # Reject every control character by code point, with no escape
        # sequences in this file: C0 controls (which include the line
        # feed and carriage return that would break the one-line
        # rule), DEL, and the C1 control range.
        assert code >= 32, code
        assert code != 127, code
        assert not 128 <= code <= 159, code
        # Unicode line and paragraph separators also end a line even
        # though they are not ASCII controls.
        assert code not in (8232, 8233), code
        # Lone surrogates are not valid UTF-8 text.
        assert not 55296 <= code <= 57343, code
    assert text == " ".join(text.split()), "single spaces, no padding"
    # Brief gate: the line must read as Santa himself apologising at
    # the door before it can be funny. Pin the opening apology so a
    # future polish cannot trade away the excuse shape for a
    # punchline that floats free of the brief.
    assert text.startswith("Sorry I'm late"), "must open as an apology"
    # Pin the two beats that won the blind tournament, not just the
    # sentence shape: beat one is the unanswered knock at this door,
    # beat two is Santa taking that silence personally for three
    # days, and the line must close on that grudge. A future polish
    # that kept the apology but traded either beat away would be
    # submitting a different, untested gag, so the gate refuses it.
    assert "I knocked" in text, "keep the knock beat"
    assert "took it personally for three days" in text, "keep the grudge beat"
    # Beat order and closing punch are part of the tested gag: the
    # knock must come before the grudge, and the line must end on
    # the grudge as a finished sentence, so the last thing a judge
    # reads is the three days of sulking.
    assert text.index("I knocked") < text.index("took it personally"), "beat order"
    assert text.endswith("took it personally for three days."), "close on the grudge"
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    # Byte-level sanity on the exact payload the grader will read:
    # UTF-8 never encodes a character in fewer bytes than one, so the
    # byte length cannot fall below the character length, and a zero
    # byte would mean a NUL slipped past the code-point checks above.
    assert len(encoded) >= len(text), (len(encoded), len(text))
    assert 0 not in encoded, "no NUL byte in the UTF-8 payload"
    return text


def main():
    text = validate_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # Write atomically: fill a temporary file in the same output
    # directory, flush it to disk, then rename over entry.txt with
    # os.replace. The rename is atomic on the same filesystem, so a
    # grader reading entry.txt can only ever see either the previous
    # complete line or the new complete line, never a half-written
    # file if this process is interrupted mid-write.
    tmp_path = os.path.join(out, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
