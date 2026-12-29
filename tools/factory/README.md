# Gaia's workshop: how to make songs

**On hold since 29 December 2026, 21:05 UTC.** The Architect heard the first songs: the voices and the sound are right, but they do not sound like their styles. Songs wait with `"ok": false` and the radio does not play them. Do not set `"ok": true` yourself and do not take the check out of the player until he has heard the new versions and said yes.

The radio plays finished songs from `radio/t` on two decks and mixes them on the beat. A style with fewer than 3 songs (its own and those of its relatives) is played by the live engine `radio/core.js`; a country needs 3 songs of its own.

1. `python3 tools/factory/make.py setup` (about 5 minutes on a new computer).
2. Write `recipes.json` (format in `make.py`). At most 4 songs per style in one go.
3. `nohup python3 tools/factory/make.py make recipes.json > /tmp/make.log 2>&1 &` and look at the log every 8 to 9 minutes. One song takes about 7 minutes. Never run two at the same time: the memory is only enough for one. The session must keep waiting for it, a program left alone is stopped.
4. After every 2 good songs: `git add radio/t && git commit && git pull --rebase && git push origin HEAD:main`. Only files in `radio/t` belong to such a commit. Every style has its own list, so workers with different styles do not collide.
5. A rejected song: change the seed or simplify the text once; after that take another idea. Never lower the limits in `make.py` to let a song through.

## What makes a good recipe
- Prompt in English, 20 to 35 words: the style, 4 to 6 real instruments, who sings, the mood, "live musicians", "club mix". Different instruments, singers and moods in every song: that is the cure for monotony.
- Speed: always the speed of the style (SPEED in `make.py`), because the decks mix on the beat. Key: write one, and vary it.
- Text: 2 verses of 2 to 4 short lines and a chorus of 2 lines, 5 to 9 words a line, tags [intro] [verse] [build] [chorus] [drop] [instrumental ... solo] [outro]. Real words that lift people up: Mother Earth, God, wisdom, awakening, dance. No fear, money, politics, health or healing, never "close your eyes".
- Languages: mostly English; Bulgarian, Swahili, Irish, Spanish, Portuguese and others where they fit. In the hour of a country always its own language and its own instruments.
- Everything is written new. No names of artists or songs in the prompt, no borrowed lines.
- Radio and page say openly that Gaia is an artificial intelligence.
