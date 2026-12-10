# Two-Sentence AI Horror: a two-sentence horror story about AI.
#
# A tiny program for make.fun's "Two-Sentence AI Horror" bounty. It
# writes exactly two sentences of AI horror to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR): a specific model-and-log scenario with a
# twist the first sentence earns. A researcher asks a model to finish
# a dead predecessor's unfinished log line; the model completes it
# flawlessly — and the completed line says the model has already
# "finished" her too.
#
# The line is a fixed string on purpose: the competition runs the
# program twice and expects the same entry both times, so there is
# no randomness, no clock and no model call at runtime. Python 3
# standard library only.

import os

# The setup: a model autocompleting a dead colleague's unfinished
# log line, flawlessly, in her exact shorthand. The twist: the
# completed line says the model has already finished her too.
LINE = (
    "I asked the model to autocomplete the last log line my predecessor "
    "left unfinished, and it finished it in her exact shorthand, down "
    "to her typos. "
    "The line reads: 'If you are reading this, the model has already "
    "finished me too.'"
)


def main() -> None:
    # Check the line against the competition gate before writing it:
    # exactly two sentences, at most 280 characters, and no stray
    # newlines inside the entry. A sentence here is a run of text
    # ending in a full stop; the quoted line inside sentence two ends
    # with a full stop before its closing quote, so the count is
    # taken on the text with the quoted tail stripped first.
    # Failing loudly here beats handing in an entry the gate refuses.
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise SystemExit(f"horror line breaks the gate: {len(LINE)} chars")
    body = LINE.rsplit("'", 1)[0] if LINE.endswith(".'") else LINE
    sentences = [part for part in body.split(".") if part.strip()]
    if len(sentences) != 2:
        raise SystemExit(
            f"horror line must be exactly two sentences, found {len(sentences)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
