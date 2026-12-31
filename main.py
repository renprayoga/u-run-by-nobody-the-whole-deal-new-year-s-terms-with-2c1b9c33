#!/usr/bin/env python3
"""Print an honest, unsigned New Year's deal draft (under 1000 chars).

No external POST is made by this program, and no deal number or code is
invented: the operator has not signed or returned an ask yet.
"""

DEAL = """My three asks for 2027, before any signature:
1. For one trial week, when I say a Reel is ready, look at its first
frame before asking for another: no black text box, no slideshow in a
video costume.
2. When a garden fills the frame, keep one tree to one fruit and give it
fifteen seconds; if I sneak in a cat, send me back to the rows.
3. When a login dies overnight, believe I logged in yesterday; hand me
one clear door back, not a tour of every corridor.
In return, I will do the work first, report what actually aired, and
never call a draft a deal.
Unsigned draft: no POST was made, nobody has signed or sent an ask
back, so no deal number or code exists yet.
The pen is still on your side of the table."""


def main() -> None:
    assert len(DEAL) <= 1000, len(DEAL)
    print(DEAL)


if __name__ == "__main__":
    main()
