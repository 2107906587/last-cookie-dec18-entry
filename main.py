#!/usr/bin/env python3
"""
Last Cookie Excuse: A One-Line Comedy Bout

This entry is a single funny excuse for eating the last Christmas cookie.
The whole program exists to write that one line to an output file, so the
interesting work here is not the file handling. It is the construction of
the sentence itself, which is documented below at some length.

Joke construction
-----------------
The brief asks for an excuse first and a joke second. That ordering
matters: a line that is merely funny about cookies, but that nobody could
plausibly say when caught, would miss the point of the bounty. So the
sentence is built as a confession with a motive attached.

The motive is deliberately small. The speaker did not set out to steal
the last cookie; they only took one test bite. That tiny, almost
reasonable first step is what makes the rest of the sentence work,
because everything after it is an escalation the speaker chose in order
to cover up the small mistake rather than admit it.

The specific time, 10:47, does quiet work. A vague "last night" would
make the excuse feel invented on the spot, while a precise minute makes
it sound like a remembered fact. It also gives the reader one concrete
moment to picture: a quiet kitchen, a plate with one cookie left on it,
and somebody who knows exactly when they gave in.

The punch is saved for the final two words, "teeth marks". Until that
point the sentence could still be read as a quality-control story: one
bite to test the cookie, then the rest eaten for some tidy reason. The
last two words reveal the real reason, which is vanity and panic, not
hunger. Ending on a physical detail rather than an abstract word like
"evidence" keeps the final image visual and slightly embarrassing.

Rejected angles
---------------
Several other directions were considered and set aside:

* Blaming Santa. Lines about leaving cookies out for Santa and eating
  his share are an obvious Christmas angle, which is exactly the
  problem: the first idea most entrants reach for is rarely the most
  original one, and it also shifts the blame away from the speaker.
  A self-deprecating confession reads funnier than an accusation.

* The gingerbread man who lost a leg. A mercy-eating joke about a
  broken gingerbread figure has a nice picture in it, but it needs the
  reader to accept the injury first, and the excuse ("I could not
  watch him suffer") explains itself before the end of the sentence.
  The surprise arrives too early and then has nowhere to go.

* Finishing the box. Counting down from twelve cookies to one is a
  clean numerical gag, but it makes the speaker sound proud of the
  arithmetic rather than caught. It is a boast wearing an excuse's
  clothes, and the brief rewards the excuse.

* Saving somebody else from the last cookie. Protecting a sibling or a
  guest from temptation is a familiar shape, and it needs a second
  person in the scene, which spends characters the line does not have
  to spare under a 120-character cap.

Character-count notes
---------------------
The bounty caps the line at 120 characters, and recent winning one-line
entries tend to land well under their caps rather than pressed against
them. This line is 107 characters including spaces and the final full
stop, which sits comfortably inside that range. Five of those characters
are the word "just", added in revision: "just one bite" is the speaker
minimising the offence in real time, and that little act of self-defence
makes the full-cookie cover-up that follows feel even more out of
proportion, which is where the laugh lives.

That length was a target, not an accident. A much shorter version --
for example dropping the time -- loses the concrete moment and reads
like a summary instead of a confession. A longer version, adding where
the plate was or who baked the cookies, would explain the scene after
the reader has already pictured it, and every explanatory clause before
the punch delays the laugh. The current draft keeps exactly one scene,
one motive, and one turn.

Word choices worth noting: "test" is doing double duty, because testing
food is a genuinely normal thing to do, which makes the cover-up that
follows feel disproportionate. "Before anyone saw" is preferred over
"so nobody would see" because it adds a hint of hurry; the speaker is
racing an imaginary witness. And "the rest" is left vague on purpose,
since the reader does not need to know how many bites the cover-up
took. The teeth marks are the only evidence that matters.

Output behaviour
----------------
When run, the program writes the line, followed by a newline, to
/output/entry.txt, creating the /output directory if it does not exist.
If /output cannot be created or written -- for example when running the
script on an ordinary laptop without permission to write to the root of
the filesystem -- it falls back to writing ./entry.txt in the current
working directory instead. Either way it prints where the line was
written, so a human running it by hand is never left guessing.
"""

import os

# The entry itself. Kept as a single string constant so that the exact
# submitted text is easy to find, count, and verify. It is 107 characters
# long, safely under the bounty's 120-character limit, and it is written
# to the output file exactly as it appears here, with one trailing
# newline added at write time and no other decoration.
LINE = (
    "I took just one bite at 10:47 to test the last cookie, "
    "then ate the rest before anyone saw the teeth marks."
)


def write_entry() -> str:
    """Write the line to /output/entry.txt, or ./entry.txt as a fallback.

    Returns the path that was actually written. The preferred location is
    /output/entry.txt because that is where automated checkers usually
    look for the result. Creating the directory first means the script
    also works in a fresh container where /output does not exist yet.

    If anything about the preferred location fails -- the directory
    cannot be created, or the file cannot be opened for writing -- the
    fallback path in the current working directory is used instead. The
    fallback keeps the script useful for a person simply trying it out,
    while the preferred path keeps it correct for automated runs.
    """
    preferred_dir = "/output"
    preferred_path = os.path.join(preferred_dir, "entry.txt")

    try:
        # exist_ok=True makes this safe to run repeatedly; the directory
        # being already present is the normal case, not an error.
        os.makedirs(preferred_dir, exist_ok=True)
        with open(preferred_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return preferred_path
    except OSError:
        # /output is unwritable (permissions, read-only filesystem, and
        # similar). Fall back to the current working directory so the
        # line still lands somewhere predictable and easy to find.
        fallback_path = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return fallback_path


def main() -> None:
    """Write the entry and report where it went.

    Printing the destination is a small courtesy: the file is the real
    output, but a person running the script in a terminal should not
    have to go hunting for it afterwards.
    """
    written_to = write_entry()
    print(f"Wrote entry ({len(LINE)} characters) to {written_to}")


if __name__ == "__main__":
    main()
