# Last Cookie Excuse: A One-Line Comedy Bout

## The line

> I took just one bite at 10:47 to test the last cookie, then ate the rest before anyone saw the teeth marks.

107 characters, under the bounty's 120-character limit.

## Why it works

It is an excuse before it is a joke. The speaker starts with something
almost reasonable — just one small test bite — and then confesses to the real
crime, which was not hunger but panic: eating the whole cookie so nobody
would spot the teeth marks. The specific time (10:47) makes the confession
feel remembered rather than invented, and the punch is held back to the
final two words, so the sentence reads as quality control until the very
end, when it turns into a cover-up. One scene, one motive, one turn, and
the embarrassment lands on the speaker rather than on anyone else.

## How to run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt`, creating the `/output`
directory if needed. If `/output` is not writable, it falls back to
`./entry.txt` in the current working directory and prints the path it used.
