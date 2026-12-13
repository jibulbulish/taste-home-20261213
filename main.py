# SPDX-License-Identifier: MIT
"""Write one home recipe line: a dish and the trick that makes it taste like home."""

import os

ENTRY = (
    "Mum's meatballs: soak breadcrumbs in milk, grate in the onion, "
    "and they'll stay pillowy inside sizzling deep-brown crusts — "
    "make double; half vanish for 'quality control' before the sauce bubbles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
