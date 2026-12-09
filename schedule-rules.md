# Standing rules for the weekly Instagram tasks

Both weekly tasks must read this file every run and follow it. Bruno's rules; update this file (not the task prompts) when they change.

## Dates to skip (no post that day)
- 2026-12-25 (Christmas Day). Skip it every year: never plan or schedule a post on Dec 25.

## Music
- Every Reel gets an original track from tools/music.py. Never use copyrighted music.
- Presets (same vibe Bruno liked, different key/tempo/chords): sunny (104 BPM, the original), breeze (98), bounce (112), warm (100), focus (96).
- Rotate presets so consecutive Reels don't use the same one; note the preset used in coverage.md's Format column (e.g. "Reel (music: breeze)").
- Usage: python3 tools/music.py out.wav <seconds> <scene_change_times...> --preset <name>

## Plan limits
- Publora Starter: 15 posts/month. Count posts already published or scheduled this month (account_context) before planning; if the next batch would exceed 15, drop the lowest-value slot and tell Bruno.

## Design
- Always draw the top-left logo with tools/brand.py `logo(draw, x, y, scale, bg=<slide background color>)`. Never hand-draw it.
- It picks colors from the background so the icon never blends in: cream/white slides = orange document with white lines + dark wordmark; ORANGE slides = inverted (white document with orange lines + white wordmark); dark slides = orange document + white wordmark. (Bruno's rule, Dec 2026: the orange icon disappeared on an orange slide.)
- Same principle for any other element: never put an orange shape on an orange background or a dark shape on a dark background. Check contrast on every slide before sending.

## Quality checks before sending drafts (tools/ig-checks)
- For every caption: run `python3 -I tools/ig-checks/caption.py caption.txt --keywords "<tool keyword>"` and `python3 -I tools/ig-checks/humanize.py caption.txt --report` then `detect.py`. Fix any FAIL; fix invisible characters/em dashes automatically. Include a one-line result per post in the approval message (e.g. "caption: READY, human score 72").
- For every Reel and carousel cover: write 3 hook options, rank them with hookscore.py, and time the Reel script with beats.py (--target = Reel length).
- These scores are hints, not gates: they over-reward numbers and miss some asks. Bruno decides.
