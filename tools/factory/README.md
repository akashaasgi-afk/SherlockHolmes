# Gaia's workshop: how to make songs

## Decisions of the Architect, newest first
- 30 December, 01:28 to 01:29 (studio): **Swahili only in the hour of afro.** Done at 05:00: relatives never lend a song with `lang` sw (`set` in `radio/radio.js`). Every song must therefore have its `lang`. In the same change: a song never follows itself.
- 30 December, about 03:05, **THE LOOP RUNS BY ITSELF. This replaces every earlier "ok:false until his yes".** He sleeps; the chats check, correct and put songs on air directly, without his approval. He listens afterwards and steps in when something is not to his taste. "Everything is a try and a growth." The loop for one song has an end: (1) make, (2) `check.py` + Lilith on the words, (3) correct what the numbers show, at most 3 rounds, (4) all passed = `"ok": true` at once, checked on the live page; not passed after 3 rounds = keep the best round, if it has quality 7.2, clear words and a groove in the first 4 bars it goes on air with its weak point written in `work_log`; otherwise it is dropped and the next song starts. (5) every song on air is looked at again: his buttons, his words and the weakest numbers decide which one is remade next. Never fatal, never silent: if a song breaks the page, revert at once.
- 30 December, about 03:05: the five songs of India and the three of Japan approved, on air in their hours (31 December and 1 January, 18:00).
- 30 December, about 01:15: he heard samples 12 to 16 (tech house, garage, techno, drum and bass, breakbeat) and is delighted: **this is the base, 85%, put them on air.** Voice, meaning, rhythm and drops are right. The chain is a loop: one makes, the next checks, back until it is right; the producer and Lilith check BEFORE he hears a record. The next records must reach 90 to 95%, be longer, and use everything learned. To try, in fitting places: nature in the background (rain, thunder, waves, river, birds, lions, tigers, bears, elephants, dolphins, whales), wordless angelic voices, a very old long trumpet of Egypt made from its description, a dark masked voice of our own. The next styles come to him hour by hour as finished versions: he approves them or they are improved. Until then `"ok": false`.
- 30 December, about 00:45 (workshop chat): sample B of From the Ground (our drums and bass) is better than A (the model alone). B still needs much more bass, more surprises, builds and drops; it has no life and no tension. One does one thing, another does another, one checks everything. He does not carry messages: he writes in whichever chat he likes and the chats pass it on. (This replaces "Gaia is discussed only in Оперативка".)
- 30 December, about 01:15: samples 12 tech house, 13 garage, 14 techno, 15 drum and bass, 16 breakbeat sent to him (they replace 7b to 11); waiting for his word.
- 30 December, about 00:00: heard producer samples 7 (tech house) and 8 (rough garage). Big progress, about 60% is to his taste. Go on in the same way with the other styles. Real, measured results only; never claim what was not checked.
- 30 December, about 00:00 (workshop chat): the songs made so far go on air as a base, but it has to become ten times better; nothing may start like a ballad.
- 29 December, 23:35: no paid models, only free ones, improved by us. The bass must not slap, garage must be rough and serious, every style must amaze a producer of that style, styles may be mixed. All chats stay in step.
- 29 December, 21:45: the number 1 artists of every style are the target (STYLES.md).
- 29 December, 20:20: feedback buttons only in his studio; he advertises the public page.

**On air as a base since 30 December 2026, 00:15 London.** The Architect said: play them, take them as a base, but it has to become ten times better; everything starts like a ballad and has nothing to do with the styles. The songs made up to that hour have `"ok": true`. The rule for new songs: the loop at the top.

**The start of a song (measured on 34 songs, 30 December).** Without `[verse]` first the model still makes a slow intro: drums and bass came in after 15 to 90 seconds. So `beat` in a list now points to about 4 bars before the groove (2 bars in the hour of a country); `beat0` keeps the first beat of the file. Do the same for every new song, and never begin the text with `[intro]` and `[verse]` in club styles.

## The line: one song, four steps, one owner for each step
Work is divided by STEP, never by style. Nobody does the step of another.
| Step | Owner | Does | Hands over |
|---|---|---|---|
| 1. Words | the workshop "Гая: люп за подобрения" writes, Lilith reads | texts, first for the next countries, then for styles with the fewest songs | recipe |
| 2. Voice | the workshop | sings with `make.py`; the hour of a country is finished here | club songs: mp3 + json in `tools/factory/voices/` |
| 3. Producer | the radio chat "Оперативка / Радио (Генерал)", the only one who edits `produce.py`, and also the player and pages | drums, bass, tension, master for ALL club styles | finished mp3, a row in `work_log` |
| 4. Check | the workshop, which did not make the production | the list below, then puts the song in `radio/t` or sends it back with numbers | one short report to the Architect |

**The queue** is the table `work_log`: a task is a row with state `waiting` whose `what` starts with TASK and the step (TASK PRODUCER, TASK VOICE, TASK CHECK). Whoever starts it adds a row `working` with the number of the task, and at the end `done`. A `working` row older than 3 hours without a push is free: then the workshop may take the producer step too, after writing its own `working` row, so that nothing waits for a sleeping chat.
**A decision he gives in any chat** is written at the top of this file and in `work_log` the same minute.

**The check** (`python3 tools/factory/check.py song.mp3 style bpm "line one|line two"`; the producer may run it too before handing over), **all must be true for a club song:** style place 1 to 3 (`ear.py`); kick and bass within the first 4 bars; enjoyment 6.6 (dnb, techno, acid, minimal 5.8) and quality 7.2; words heard; in the peaks 60 to 120 Hz carries at least 25% of the energy; the quietest 4 bars between two peaks are at least 9 dB below the peak; no 8 bars in a row the same. What happens after the check: see the loop at the top.

State, 30 December 00:55: songs play in every hour except dnb and electro (too few songs, live engine). Tanzania, 30 December 18:00, has five. Next country: India, 31 December.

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
- Irish is not known to whisper, so `make.py` says words None: check with `irish.py`. Deep, 30 December: two songs were heard as minimal (style place 4). With "classic deep house, lush warm minor ninth chords on Rhodes and soft analog pads" at the front of the prompt one of them came to place 3 and passed; Every Seed (organ, saxophone, male voice) failed twice and was dropped.
- Everything is written new. No names of artists or songs in the prompt, no borrowed lines.
- Radio and page say openly that Gaia is an artificial intelligence.

## The producer step (30 December): club styles get our own drums and bass
The model sings well but its bass and drums do not carry a club style: the bass of the first tech house test had only a rumble under 60 Hz and no body, so it slapped. For club styles keep only the voice: split the song with demucs and build the record with `produce.py` (own drums on the exact grid, bass with sub, body and dirt, chopped voice, two different peaks, master). Ready: `garage`, `techhouse`, `techno`, `dnb`, `breaks`. He judged the first two on 30 December: about 60% good, go on. Songs from it are also `"ok": false` until his yes.
- Order of work: `make.py` song (or one from radio/t), `demucs`, `produce.py STYLE STEMS out.wav`. Needs `scipy numba demucs kokoro-onnx phonemizer`, and the two Kokoro files in /tmp/gaia-kokoro.
- The words: the voice inside a finished song is blurred; even the split voice is hard to understand. So the leading line is spoken by Kokoro (`HOOKS`), each part on its sixteenth, and the sung voice lies under it only as colour. Asking the model for a voice without music did not work: it adds music anyway.
- Always check with numbers and say them as they are. 30 December, first place of the independent style judge (CLAP; weak judge, so only a hint): techno = techno, dnb = drum and bass, breaks = breakbeat; tech house and garage still land next to their neighbours. Words understood by the speech check: dnb, garage, tech house and breaks almost all, techno only in the quiet part. Enjoyment (CE) 6.0 to 6.5, lower than the model's own songs (7 and more): the next thing to raise.
- 30 December, 01:10: a filter in the master cancelled the bass around 120 Hz and the loudness step flattened the breaks. Both repaired. In the peaks 60 to 120 Hz now carries 34 to 43% of the energy (before 14 to 25%), and the breaks fall 8 to 15 dB (before 4 to 8).
- 30 December, 02:30: electro, acid and afro, about 3 minutes each. `check.py`: acid passes everything (style place 1). Electro: style place 3, enjoyment 6.34 (limit 6.6). Afro: enjoyment 7.48, the best so far, style place 5. Words heard 1.0 in all three.
- New tools in `produce.py`: `wild` (nature, `tools/factory/nature`, public domain, credits.json), `pharaoh` (the long trumpet of Egypt, rebuilt from its description), `angel` (a voice without words), `vocode` (robot), `dark` (a masked deep voice of our own; no actor's voice is ever copied).
- 30 December, about 02:15, the Architect decided: electro (I Am Electric) and acid (Every Step Is a Prayer) approved and on air. Afro (One Family) approved with one condition, done: **speech never lies on singing**. Where someone sings, nobody talks. This holds for every new song.
- Every song has `hot`: the second where its peak opens. Run `python3 tools/factory/hot.py` after adding songs; the page plays 16 seconds of it when a visitor taps an hour.
- New sounds in `nature/`: engines, shots, explosion, collapse, a soft sigh and a breath (all CC0), and `robot` and `limiter`, made by us with `ownsounds.py`. No moaning or sexual sounds: the radio is open to children. No sound of a known film robot: it belongs to its owner. Shots only as a short drum hit, never under a peaceful message.
- 30 December, about 03:00, the Architect decided: sound codes play inside the music at random moments, all the time, without an announcement; only a small word Code appears. `CODES` in `radio/radio.js` holds them (S01 to S08, all open Sherlock Holmes for now; later single sections). A code lasts 1.3 seconds, the music falls to 0.36 under it. Measured: 24 of 24 read with a simulated room echo; the faster kinds of the library failed, do not use them.
- Next: trance, deep, minimal, progressive, then longer versions of the first five, then mixed styles.

## New drums under a finished song: `redrum.py` (30 December, 08:50)
A drum and bass song that sings well is no longer thrown away because `make.py` says "style". Split it with demucs (a rejected song waits in `$GAIA_WORK`), then `redrum.py dnb STEMS out.wav 174 [seed]`, then `check.py`. The singer, the instruments and the bass line stay whole, the drums become ours. No spoken line, so speech never lies on singing. Measured: Hold On to the Light place 6 became 3, enjoyment 7.69 became 7.35 (Let the River, built by `produce.py`, has 6.53); Run Like the Rain place 2, 6.87. If the bass of the song comes in late, cut the file 4 bars before it. It did not save One Small Seed: its own bass comes only in bar 32.
Next: the same for deep (Deeper into the Love failed twice, place 5 and 6, enjoyment 7.86) and electro. Never run demucs, `redrum.py` or `check.py` while `make.py` sings: the memory is not enough and the song is lost.

## The style ear and what it taught us (30 December, 01:00)
`ear.py` asks two open listening models how much a song sounds like its style (place 1 is best of 14; a ballad and a pop song are among the 14). `make.py` now rejects a club song below place 3 or with a groove later than bar 16. It is an opinion of models, tuned on only 29 songs; his ear stands above it.
- Songs with verses were heard as ballad or pop; Rivers Remember, Turn with the Earth and One Sun One Drum (one hook, long groove) got place 1.
- That is not enough: three more songs with one hook, no `[intro]` and "full beat from the first second" in the prompt still started their groove in bars 16 to 18, all three rejected. The model does not obey about the start. Do not spend more hours on prompts for that.
- The same voice (From the Ground, garage) through `produce.py`: place 5 became 1, groove from bar 0 instead of 16. But the enjoyment score fell from 7.18 to 6.39 (limit 6.6) and sound quality from 8.13 to 7.38. Shake the Morning through `techhouse`: place 11 became 5.
- So: the model sings, `produce.py` plays. Next to fix in the producer: raise enjoyment without losing the style (more real instruments from the song, softer top, more change between the peaks).

## Work with the other chats
Before you start, read the last 48 hours of the table `work_log` in Supabase (project fddjxrbatpgydoyifcmo) and add a row with state `working`; at the end add a row with `done` or `waiting`: chat, project, what, touches, next. Take the newest main before every push. The Architect must never have to carry news from one chat to another.
