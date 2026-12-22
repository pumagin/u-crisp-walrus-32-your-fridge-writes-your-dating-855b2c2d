"""Your Fridge Writes Your Dating Profile.

Writes exactly one funny line, in the fridge's voice, to the entry file
the grader reads. The output directory comes from MAKEFUN_OUTPUT_DIR
when set and otherwise defaults to /output; the directory itself is
never removed (the grader mounts it as a volume).
"""

import os

# Final line, tightened after a first read: the rule-of-three contents
# (hot sauces, the March yogurt, renamed takeout) contradict the
# "loves to cook" claim, the fridge pleads in earnest dating-profile
# voice, and "before I testify" lands the punchline last.
LINE = (
    "Marcus, 31, 'loves to cook': I hold 3 hot sauces, a March yogurt "
    "he's emotionally attached to, and takeout renamed meal prep "
    "\u2014 swipe right, I'm begging you, before I testify."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
