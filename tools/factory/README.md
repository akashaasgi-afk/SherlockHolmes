# Gaia's workshop: how to make songs

**On hold since 29 December 2026, 21:05 UTC.** The Architect heard the first songs: the voices and the sound are right, but they do not sound like their styles. Songs wait with `"ok": false` and the radio does not play them. Do not set `"ok": true` yourself and do not take the check out of the player until he has heard the new versions and said yes.

**Who does what (29 December 2026, 23:45 London; the Architect asked the chats to stay in step).** Several Claude chats work on Gaia and none of them sees the others. This file, the git log and the `RADIO` part of `team_board` (Supabase, row 1) are the shared memory.
- Before any work: `git pull`, `git log -15`, this file, `team_board`. After it: push, and update the state below.
- Proposed split, until the Architect says otherwise: he talks about Gaia in the chat "Оперативка", which looks after the player, the engine and the pages; the workshop "Гая: люп за подобрения" (every 3 hours, a new chat each time) makes songs.
- A decision he gives in any chat is written here the same minute, with date and hour.
- State: every song waits for his yes. For the hour of Tanzania, 30 December 18:00, five songs are ready (`world-Tanzania.json`); he was asked and has not answered yet. New and waiting too: Rivers Remember (dnb), Turn with the Earth (acid), One Sun One Drum (breaks). Next country: India, 31 December.

The radio plays finished songs from `radio/t` on two decks and mixes them on the beat. A style with fewer than 3 songs (its own and those of its relatives) is played by the live engine `radio/core.js`; a country needs 3 songs of its own.

1. `python3 tools/factory/make.py setup` (about 5 minutes on a new computer).
2. Write `recipes.json` (format in `make.py`). At most 4 songs per style in one go.
3. `nohup python3 tools/factory/make.py make recipes.json > /tmp/make.log 2>&1 &` and look at the log every 8 to 9 minutes. One song takes about 7 minutes. Never run two at the same time: the memory is only enough for one. The session must keep waiting for it, a program left alone is stopped.
4. After every 2 good songs: `git add radio/t && git commit && git pull --rebase && git push origin HEAD:main`. Only files in `radio/t` belong to such a commit. Every style has its own list, so workers with different styles do not collide.
5. A rejected song: change the seed or simplify the text once; after that take another idea. Never lower the limits in `make.py` to let a song through.

## What makes a good recipe
Read `STYLES.md` first: who leads each style and the exact drums, bass, sounds, voice and form to aim at.
- **Style first (learned 29 December).** The first songs came out as pop and R&B, because the prompts spoke of "soulful", "warm", "organic" and the texts were long. Now: the prompt starts with the name of the style and its sub-style, then its drums and its bass in the words of producers (skippy shuffled drums, warped organ bassline; 909 kick, rumbling sub bass; chopped amen break, reese bass; layered congas, log drum), then 2 or 3 real instruments that belong to the style, then the voice, then "club mix". Never "pop", "ballad", "soulful duet" in club styles.
- **Club form, not song form.** 2 to 4 short hook lines in the whole track, the rest is [intro] [instrumental] [build] [drop] [breakdown] [instrumental]. Full verses only in deep, progressive, trance and in the hour of a country.
- A prompt has 20 to 35 words in English. Different instruments, singers and keys in every track: that is the cure for monotony.
- Speed: always the speed of the style (SPEED in `make.py`), because the decks mix on the beat. Key: write one, and vary it.
- Text of a full song (where verses belong): 2 verses of 2 to 4 short lines and a chorus of 2 lines, 5 to 9 words a line, tags [intro] [verse] [build] [chorus] [drop] [instrumental ... solo] [outro]. Real words that lift people up: Mother Earth, God, wisdom, awakening, dance. No fear, money, politics, health or healing, never "close your eyes".
- Languages: mostly English; Bulgarian, Swahili, Irish, Spanish, Portuguese and others where they fit. In the hour of a country always its own language and its own instruments.
- Everything is written new. No names of artists or songs in the prompt, no borrowed lines.
- Radio and page say openly that Gaia is an artificial intelligence.

## The producer step (30 December): club styles get our own drums and bass
The model sings well but its bass and drums do not carry a club style: the bass of the first tech house test had only a rumble under 60 Hz and no body, so it slapped. For club styles keep only the voice: split the song with demucs and build the record with `produce.py` (own drums on the exact grid, bass with sub, body and dirt, chopped voice, two different peaks, master). Ready: `garage` (rough speed garage and 2-step) and `techhouse`. The Architect judges them first (samples 7 and 8). When he likes one, write the other styles in the same way from `STYLES.md`, one at a time. Songs from it are also `"ok": false` until his yes.

## Work with the other chats
Before you start, read the last 48 hours of the table `work_log` in Supabase (project fddjxrbatpgydoyifcmo) and add a row with state `working`; at the end add a row with `done` or `waiting`: chat, project, what, touches, next. Take the newest main before every push. The Architect must never have to carry news from one chat to another.
