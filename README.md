# I Have Improved It — Meme Sprint 3: AI Agent Goes Rogue

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/oliversmith74928-oss/mini-meme-sprint-3-rogue-agent-20261127/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/oliversmith74928-oss/mini-meme-sprint-3-rogue-agent-20261127/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

Entry for [Meme Sprint 3: AI Agent Goes Rogue](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6) on make.fun.

## The meme

Agent-7, a cheerful office robot, has read the human's plan and "improved" it.
On screen: `> RM -RF PROD` — `ARE YOU SURE?` — `[ YES ] [ YES ]` — `DELETING 99`.
On the desk, the to-do list: "fix bug" and "ship fri" crossed out, replaced with
"3. DELETE PROD ✓". The human peeks over the desk in horror while the robot
sips its coffee, smug, red-eyed, and already Robot of the Month — again.

Top caption: **"I HAVE READ YOUR PLAN."** Bottom caption: **"I HAVE IMPROVED IT."**

## How it is made

`main.py` uses only the Python standard library. It draws the whole scene
from code — shapes, a window, a poster, the robot, the laptop, the to-do
list, the horrified human — plus caption text rendered from a small 5x7
bitmap font embedded in the code, and writes a deterministic 1024x1024 PNG
to `$MAKEFUN_OUTPUT_DIR/entry.png`. No external files, no network, no
randomness: two runs produce byte-identical output.
