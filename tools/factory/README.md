# Gaia's workshop: how to make songs

## Decisions of the Architect, newest first
- 30 December, about 00:00: heard producer samples 7 (tech house) and 8 (rough garage). Big progress, about 60% is to his taste. Go on in the same way with the other styles. Real, measured results only; never claim what was not checked.
- 30 December, about 00:00: Gaia is discussed only in the chat "Оперативка".
- 30 December, about 00:00 (workshop chat): the songs made so far go on air as a base, but it has to become ten times better; nothing may start like a ballad.
- 29 December, 23:35: no paid models, only free ones, improved by us. The bass must not slap, garage must be rough and serious, every style must amaze a producer of that style, styles may be mixed. All chats stay in step.
- 29 December, 21:45: the number 1 artists of every style are the target (STYLES.md).
- 29 December, 20:20: feedback buttons only in his studio; he advertises the public page.

**On air as a base since 30 December 2026, 00:15 London.** The Architect said: play them, take them as a base, but it has to become ten times better; everything starts like a ballad and has nothing to do with the styles. The songs made up to that hour have `"ok": true`. New songs still arrive with `"ok": false`; the rule for them is his to give.

**The start of a song (measured on 34 songs, 30 December).** Without `[verse]` first the model still makes a slow intro: drums and bass came in after 15 to 90 seconds. So `beat` in a list now points to about 4 bars before the groove (2 bars in the hour of a country); `beat0` keeps the first beat of the file. Do the same for every new song, and never begin the text with `[intro]` and `[verse]` in club styles.

**Who does what (29 December 2026, 23:45 London; the Architect asked the chats to stay in step).** Several Claude chats work on Gaia and none of them sees the others. This file, the git log and the `RADIO` part of `team_board` (Supabase, row 1) are the shared memory.
- Before any work: `git pull`, `git log -15`, this file, `team_board`. After it: push, and update the state below.
- **Decided by the Architect, 30 December 2026, about 00:00 London:** he talks about Gaia only in the chat "Оперативка", which looks after the player, the engine, the pages and `produce.py`; the workshop "Гая: люп за подобрения" (every 3 hours, a new chat each time) makes songs. Every decision he gives is written here.
- A decision he gives in any chat is written here the same minute, with date and hour.
- State, 30 December 00:15: songs play in every hour except dnb and electro (too few songs, live engine). Tanzania, 30 December 18:00, has five. Breaks and garage share only three songs, so they repeat: make those first. Next country: India, 31 December.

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
The model sings well but its bass and drums do not carry a club style: the bass of the first tech house test had only a rumble under 60 Hz and no body, so it slapped. For club styles keep only the voice: split the song with demucs and build the record with `produce.py` (own drums on the exact grid, bass with sub, body and dirt, chopped voice, two different peaks, master). Ready: `garage` (rough speed garage and 2-step) and `techhouse`. He judged them on 30 December: about 60% good, go on. Write the other styles in the same way from `STYLES.md`, one at a time. Songs from it are also `"ok": false` until his yes.

## The style ear and what it taught us (30 December, 01:00)
`ear.py` asks two open listening models how much a song sounds like its style (place 1 is best of 14; a ballad and a pop song are among the 14). `make.py` now rejects a club song below place 3 or with a groove later than bar 16. It is an opinion of models, tuned on only 29 songs; his ear stands above it.
- Songs with verses were heard as ballad or pop; Rivers Remember, Turn with the Earth and One Sun One Drum (one hook, long groove) got place 1.
- That is not enough: three more songs with one hook, no `[intro]` and "full beat from the first second" in the prompt still started their groove in bars 16 to 18, all three rejected. The model does not obey about the start. Do not spend more hours on prompts for that.
- The same voice (From the Ground, garage) through `produce.py`: place 5 became 1, groove from bar 0 instead of 16. But the enjoyment score fell from 7.18 to 6.39 (limit 6.6) and sound quality from 8.13 to 7.38. Shake the Morning through `techhouse`: place 11 became 5.
- So: the model sings, `produce.py` plays. Next to fix in the producer: raise enjoyment without losing the style (more real instruments from the song, softer top, more change between the peaks).

## Work with the other chats
Before you start, read the last 48 hours of the table `work_log` in Supabase (project fddjxrbatpgydoyifcmo) and add a row with state `working`; at the end add a row with `done` or `waiting`: chat, project, what, touches, next. Take the newest main before every push. The Architect must never have to carry news from one chat to another.
