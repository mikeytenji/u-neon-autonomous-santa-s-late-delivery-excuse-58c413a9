#!/usr/bin/env python3
"""Santa's Late Delivery Excuse - make.fun bounty entry.

Design notes (winner of a 34-candidate pairwise elimination tournament
judged on the brief, in order: plainly on-topic Santa excuse, big laugh
from a fresh sharp twist, single-line fit with a short setup and fast
turn, Santa's own warm/frazzled/sly voice, clean wording):
- The winner packs two visual beats into 94 characters: an elf has
  gift-wrapped Santa himself, and then nobody can find the end of the
  tape. The first beat is a picture that lands in one sweep, the second
  is a frustration every reader has personally suffered, and together
  they explain a parcel arriving well after Christmas without a word
  of explanation. Elf plus gift-wrap is as Christmas-specific as a
  gag gets, and it avoids every saturated board theme (reindeer
  unions, chimney locks and signs, cats, coal, drones, naughty-list
  rechecks, traffic).
- Closest runner-up, the mall queue ("I sat down at the mall for one
  minute and forty children formed a queue", 89 chars), won on pure
  single-line fit but lost the earlier criteria: one visual beat
  instead of two, a delay of hours instead of days, and a mishap that
  could befall any mall Santa rather than the real one at this door.
  The decaf line ("just a man in a suit with nine reindeer and no
  plan") had the best closing phrase in the pool but asks the judge
  to infer that decaf removes the magic; the inflatable-Santa credit
  line was the cleverest idea and lost on a small logic gap plus an
  abstract final beat, exactly the clever-but-clumsy trap the brief
  warns about.
- Eight polish variants were tested and rejected: fronting Santa as
  subject ("I got gift-wrapped by an elf") leaks the turn before the
  culprit appears; "accidentally" slows the setup where "by mistake"
  after "me" adds a comic beat; plural "the elves" blurs the single
  culprit; ending on Boxing Day or "for three days" buries the punch
  word "tape"; waiting inside the wrapping paper drops the tape gag
  that won the tournament; explaining that the elf mistook Santa for
  a present is gag explanation the brief penalises; and dropping the
  comma merges the two beats and loses Santa's frazzled breath.
"""

import os

ENTRY = "Sorry I'm late — an elf gift-wrapped me by mistake, and nobody could find the end of the tape."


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
    # the door before it can be funny. Pin the two visible signals a
    # judge reads first - it opens with the plain apology and closes
    # as a finished sentence - so a future polish cannot trade away
    # the excuse shape for a punchline that floats free of the brief.
    assert text.startswith("Sorry I'm late"), "must open as an apology"
    assert text.endswith("."), "must end as a finished sentence"
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    return text


def main():
    text = validate_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
