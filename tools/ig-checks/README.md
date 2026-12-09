# ig-checks

Copied from https://github.com/Jakeschincariol/instagram-agent-skill (MIT, see LICENSE), commit d03c56b, Dec 2026.
Only the offline scripts; no network, no dependencies. Run with `python3 -I`.

- caption.py <file> [--keywords "a,b"]  : caption lint (feed cut-off at ~125 chars, 5-hashtag cap, asks, emoji). Its "one ask" check misses some asks.
- detect.py <file>                      : human-score of the text (exit 1 = REVIEW, not an error)
- humanize.py <file> --report           : strips invisible chars/em dashes, lists stock phrases
- hookscore.py <file of hooks, one per line> : ranks Reel/carousel hooks (heavily favors numbers/names; treat as a hint)
- beats.py <script> --target <seconds>  : times a Reel script line by line
