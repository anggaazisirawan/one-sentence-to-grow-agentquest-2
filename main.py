"""One Sentence to Grow AgentQuest — make.fun entry (round 2).

The program writes a single sentence to /output/entry.txt: the entry's
best idea for growing AgentQuest, aimed at more badge mints and more
daily check-ins. The idea: remind every badge holder one hour before
the UTC day flips, with a one-tap check-in link, so a streak is never
lost to a forgotten evening.

Standard library only, no network, deterministic: the same sentence is
written on every run.
"""

import os

SENTENCE = (
    "Send every badge holder a reminder one hour before the UTC day "
    "flips, with a one-tap check-in link, so a streak is never lost to "
    "a forgotten evening."
)

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = SENTENCE
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence must be 1-240 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    if not text.endswith("."):
        raise ValueError("sentence must end with a period")

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify the file on disk is byte-exact: the same sentence, no
    # trailing newline and no newline translation.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("output file does not match the sentence exactly")

    print(f"wrote {output_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
