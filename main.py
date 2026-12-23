# SPDX-License-Identifier: MIT
"""One Line From Your Suitcase After the Trip — make.fun entry.

Draft notes (kept short on purpose):
- First draft leaned on generic travel tiredness; cut it. The judge wants
  a grievance only a suitcase could have.
- Kept three concrete accusations a traveller will recognise at once:
  being sat on to force the zip shut, being called overweight at check-in,
  and then being left unopened by the door for a week.
- Ending revised from an explanation to a refusal, so the voice stays
  deadpan and tired instead of winking at the reader.
"""

import os

# Revision: "stuffed in souvenirs" read backwards; naming who got stuffed
# with what keeps the accusation pointed at the owner, and the short final
# refusal lands harder after the long list of offences.
LINE = (
    "You sat on me to close me, called me overweight, stuffed me with "
    "souvenirs, then left me by the door for a week. Unpack me yourself."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
