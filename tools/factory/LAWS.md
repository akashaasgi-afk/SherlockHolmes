# The laws of music, for Gaia and for everyone who makes or checks a song
31 December 2026. The Architect: "Take textbooks on how to become a DJ and a producer, learn them, give them to Gaia. These are your laws. Without them we cannot go on evolving." Read this before every song. A law marked **M** was measured by scientists or is a standard; **C** is the common practice of the books; **O** is one producer's opinion: try it, keep it only if the numbers agree. `python3 tools/factory/laws.py STYLE` measures laws 1, 2, 3, 5 and the key.

## The laws
1. **M Clean peak.** True peak at most -1 dBTP in the finished mp3 [EBU]. The mp3 adds up to 1 dB, so the last step aims at -2.
2. **O Bass in the middle.** Under 120 Hz left and right are the same (`mono` 0.9 or more), and only kick and bass live there: everything else is cut below about 120 Hz.
3. **C Changes on the line.** Phrases are 2 bars, periods 4 bars. A new part begins on the first beat of a period, and it is heard: more or fewer hits, louder, another colour or another chord [Cue points].
4. **C Energy has an order.** Opening low and thin, build rising, peak with the full rhythm and bass, break with melody and little rhythm, ending falling [EDMFormer]. A build always gains energy and leans away from the home chord; the peak gives the home chord back [OMT, prechorus and chorus].
5. **M Middle syncopation.** People want to dance most when the rhythm surprises a little: too straight is dull, too broken stops the feet (50 drum breaks, a hill-shaped curve) [Witek]. The kick still comes on the first beat of the bar; the kick may be syncopated, the snare on 2 and 4 holds [OMT, drumbeats].
6. **M No false "human" slips.** Notes exactly on the grid groove as well as the real timing of a drummer; exaggerated slips groove worse [Senn]. Life comes from loud and soft, from different samples and from swing, not from random lateness.
7. **C Swing is a pattern, not a slip.** 50% is straight; one part always stays straight. At 125 beats a minute 60% puts the off sixteenth 24 ms later.
8. **C Loud and soft.** Hats and shakers are never equally loud: the weak sixteenths 20 to 30% softer (O).
9. **C The hook does not change.** The chorus keeps its words and its tune every time; verses change. Chorus: thicker, higher, more voices [OMT].
10. **C Four chords are enough.** vi IV I V turns without a clear home: good for a long loop. For a clear arrival use a chord that asks for the home. A fragile home chord (not in root position) sounds lonely: not for a peak [OMT].
11. **C Five notes travel everywhere.** The pentatonic has no half steps, so it can hardly sound wrong; good for hooks and for the hour of a country when its own scale allows it [OMT].
12. **C Three against four.** A riff in groups of 3 over a straight 4 gives movement without more notes; it must fall back on the first beat after 2 or 4 bars [OMT].
13. **O The voice.** Cut below 100 Hz, look for harshness at 5 to 8 kHz, one delay or reverb on its own channel.

## The laws of the DJ (measured on 1,557 real sets, 20,765 changes [Mixes])
14. **M A mix lasts whole blocks of 32 beats** (8 bars).
15. **M Tempo is changed by less than 5%** (86% of all tracks; 95% stay under 10%).
16. **M The key is left alone** (only 2.5% of tracks are moved, and then by one semitone). So the ORDER must fit: the same Camelot number, one up or down, or A to B; plus 2 as a rare lift (O).
17. **M Good places to enter are places of the song itself.** Different DJs choose the same one within 8 bars in 74% of cases.
18. **M About 4 minutes a track** on average.

## What the laws found in our songs (31 December, 104 songs on air)
- 84 of 104 go over the clean peak, middle about -0.5 dBTP. Fixed for new songs in make.py, ngoma.py, guest.py.
- 84 of 104 have half or more of their big changes away from the 4-bar line. This is what he hears as "it wanders, it does not hit". The measure is new and rough: use it to compare, not to condemn.
- 32 of 104 have a bass that is not in the middle, most in Ireland, India, Turkey.
- Keys: many songs are 7A, 8A, 7B, 8B, so a set in key is possible now, but the order does not use it.

## Upgrades, in this order (loop 2 takes ONE at a time, before and after, with laws.py, energy.py and check.py)
1. Changes on the line: cut or stretch a part to whole 4 bars, and put a fill and a new sound exactly there. Goal: `grid` 0.5 or more.
2. Order by key and energy in the player (laws 15, 16): add the Camelot key to every song in the lists.
3. Bass in the middle for the songs with `mono` under 0.9.
4. New sounds: `sounds/808`, `sounds/linn`, `sounds/cr78`, `sounds/bass` (a real bass guitar), all free. Electro and techno first.

## The desk and the mixes (31 December, 13:00, after his "I danced, this is what we were looking for; only clean the bass, clearer")
19. **O The desk.** `master.py` measures every song on air and writes `radio/master.json`: level, sub, bass, mud, key. The player turns these knobs while it plays, so nothing is saved again and nothing is lost. **Run `python3 tools/factory/master.py` after every batch** and push the file. A song without a line plays with the middle settings.
20. **C One bass in the middle.** The player makes everything under 120 Hz the same left and right (law 2 is now kept for every song by itself). Measured: the bass loses at most 1 dB in the worst song.
21. **C Mixes are not always the same.** `WAYS` in `radio/radio.js`: 0 long blend, 1 filter, 2 echo, chosen by style (blend: minimal, deep; echo: breaks, garage, electro, tech house; filter: acid, techno, trance). The change of the two basses stays in all three.
22. **C The order follows the key** (law 16): among the songs heard least that day, one that fits the last one. Mixes in key 48% to 69% (24 hours of 31 December).
23. **C What makes each style itself** (he wants them clearly apart before any blending): tech house four kicks, rolling bass between them, talking or shouted hook; minimal 125 to 130, few sounds, the middle more than deep bass; deep house warm chords and round bass, 118 to 124; afro house hand drums in many layers; progressive long melodic growth; breakbeat and electro have NO four even kicks (electro: 808, syncopated kick, machine voice); UK garage about 130, shuffled hats, 2-step without the second and fourth kick; acid the squelching 303 leads; trance 136 to 140, big melody and long build; techno 130 to 140, dark and driving; drum and bass 170 to 176, fast broken drums over a slow heavy bass. A song that Gaia's ears take for another style waits.
24. **C Kick and bass share 20 to 160 Hz**: short kick, bass notes between the kicks or ducked by them [iZotope].

## THE GREAT LAW: never the same again (the Architect, 31 December 2026, about 14:00, live)
His words: "A song, a voice, a style that was played must never be played again on air. What has passed is only the base for the next one. We build higher. Where is the building higher?" It stands above every other law here.
25. **What he heard and why.** Until 14:20 of 31 December the club hours had about 195 minutes of music for 23 hours: the middle song came back after 50 minutes, and 527 times in 24 hours a song came back in less than two hours, also inside an hour of another style. Three pairs of songs had the same words. He was right.
26. **THE FIRST LAW, his words, 31 December, 17:27: "One hour is only that one style. Different texts, voices, rhythms, alive, but never a mix of all styles."** The player plays only the style of the hour. Laws 1 to 25 and 27 to 31 bend for this one: when a style has too few songs, the answer is more songs of that style, never a loan from another. `node tools/ears/onestyle.js` must say OK before every push of `radio/radio.js`, `core.js` or a list in `radio/t`.
27. **The way to his law is quantity.** A day needs about 23 hours of music, about 400 songs. Every new song makes the rest longer by itself, no code has to change. Every run: as many good new songs as the time allows, the smallest styles first, and new styles.
28. **No words twice.** `norepeat.py` stands before the singer in `make.py`: two lines that were already sung = the recipe is refused. Songs with the same words carry one `voice` in the lists and count as one song for the player. A new take of an old song: `"remake": "ID"`, and the old one leaves the air.
29. **Build higher.** Every new song names in its recipe one thing that no song of its style had before (`"new"`: an instrument, a rhythm, a language, a form, a kind of voice). Same prompt words, same key and same voice as one of the last three of the style = write it again.
30. **New styles** (`disco`, `latin`, `funk`, `house`) have no hour yet, so they are not heard. With 60 minutes of music of its own a style may ask the Architect for an hour.
31. **When a style has more than 60 minutes, its oldest songs leave first.**

## THE SECOND GREAT LAW: no false voice (the Architect, 1 January 2027, 02:15, live, on the deep hour)
His words: "Pure rubbish. I told you to take the electronic vocal away, it is very false. It does not fit the style at all. Who watches, who approved?"
32. **No voice made by a machine in a club style**: no singing model, no cut syllables. The only voice is his own recording, seldom.
33. **Who approved it: the machine ears.** They had given the sung deep songs 7 to 10 of 10 for style. So `gaia_hear` and `ear.py` may find faults, they may never approve. The lesson and the numbers decide before the air, his ear after it.
34. **What was read must be heard.** Every run turns one lesson into code and writes it here.

## THE THIRD GREAT LAW: the sounds define the style, and the drums lead (the Architect, 1 January 2027, 11:05, live, on the drum and bass hour)
His words: "Electronic beeping, no sync, no rhythm, no bass, no life, no vocals. Who made it, who approved it? I want a very clear difference between the styles: the sounds must define the style as a whole. That is the criterion."
35. **M Drums in front.** Share of the energy above 250 Hz that is drums (`share` in `rhythm.py`). He liked: techno 70, minimal of 30 December 76, tech house 66, garage 65, breaks 53, drum and bass 35. That hour had drum and bass 25, minimal 48, deep and progressive 22, trance 16. Lowest for the air: techno, garage, minimal, tech house 60; breaks, acid, electro, afro 50; drum and bass 42; deep 35; progressive 30; trance 25. Below it = mix again with `rhythm.py STYLE out.wav SEED`.
36. **M The bass has a body.** Of the whole sound at most about 65% lies under 120 Hz and at least 20% at 120 to 400 Hz. With more than that under 120 Hz a phone or a laptop plays only the tunes: that was the beeping.
37. **Five seconds.** Somebody who hears five seconds names the style. The sound that leads: drum and bass a rolling acoustic break; breaks a chopped one; techno the kick with its rumble; tech house the rolling bass and dry percussion; minimal the small percussion, never a bleep; garage the swung two-step; electro the 808; acid the 303; trance the big tune; deep the warm chord; afro the hand drums; progressive the slowly opening sound.
38. **One complaint is about what he hears, not about everything.** His word on the false voice was about the deep hour; we took the voices off twelve styles, also records he had praised himself. A record he praised carries `"human"` in its list and leaves the air only on his own word.

39. **M The bass belongs to the chord** (the Architect, 1 January 2027, 12:38: "complete dissonance, no life, I do not approve them"). Never dice for the bass. `harmony.py` corrects it, `notes.py STYLE SEED` proves it: bass outside the key 0%, bass a half tone against the chord 0%. Read in: Open Music Theory (chord tones on strong beats, scales). Before: deep up to 30%, electro up to 65%.
40. **One record first.** No new batches. One model record of a style, from one lesson, until the Architect says yes; then more in its spirit. Approved by him so far: techno (`technoset.py`, 31 December) and the records marked `"human"`. Numbers only find faults.

### Used: what was read, what it became, where to hear it
| Read | Became (file) | Hear it |
|---|---|---|
| Laws 3, 14, 17: changes on the line of 8 bars, a mix is 32 beats | every form in `floor.py`, `nightset.py` changes only on bars 8, 16, 24...; the player mixes over 32 beats | every club hour |
| Law 5 (Witek): a little surprise makes people dance | kick straight, chords and bass off the beat | deep 14:00: the chord never falls on the kick |
| Law 7: swing is a pattern | deep 57 to 60, minimal 55 to 62, garage 58 to 62, electro 50 | deep against electro |
| Law 8: weak sixteenths softer | shaker and hats in four loudnesses | afro 15:00 |
| Law 10: four chords are enough | deep and progressive walk two or four chords with sevenths and ninths | deep, progressive 16:00 |
| Law 12: three against four | hand drums in circles of 3, 5, 7 steps over 16 | minimal, afro, all rests |
| Laws 2, 20, 24: bass in the middle, between the kicks | `bassline`, side chain in `P.master`, mono under 120 Hz in the player | everywhere |
| Law 23: what makes each style | electro 808 and a broken kick; breaks a live drummer pattern; garage without the second and fourth kick | electro 18:00 or 06:00, breaks 17:00, garage 19:00 |
| His word on techno: a rest never sleeps | `awake()` in `nightset.py`: hands roll, a low heart goes on, a snare climbs for four bars | the break in the middle of every record |

## The books
- [OMT] Open Music Theory, version 2, CC BY-SA 4.0: https://viva.pressbooks.pub/openmusictheory/ (PDF: /open/download?type=pdf, about 355,000 words). Read so far: drumbeats, form in popular music, four-chord schemas, pentatonic, metrical dissonance. Next: modal schemas, melody.
- [Witek] Syncopation, body-movement and pleasure in groove music, 2014, CC BY: https://pmc.ncbi.nlm.nih.gov/articles/PMC3989225/
- [Senn] Microtiming and groove, 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC5050221
- [Mixes] A computational analysis of real-world DJ mixes, 2020: https://arxiv.org/abs/2008.10267
- [Cue points] Automatic detection of cue points for DJ mixing: https://arxiv.org/abs/2007.08411
- [EDMFormer] https://arxiv.org/html/2603.08759v1
- [EBU] R 128: https://tech.ebu.ch/publications/r128
- Recipes of single styles (read, link, never copy): https://www.attackmagazine.com/technique/beat-dissected/ ; keys: https://mixedinkey.com
- [iZotope] kick and bass: https://www.izotope.com/en/learn/how-to-mix-kick-and-bass.html ; styles: Wikipedia, UK garage, Electro, Breakbeat, Minimal techno, Afro house; harmonic mixing: https://mixedinkey.com/harmonic-mixing-guide/ . The numbers of law 23 for deep, trance, techno and drum and bass are common practice, not measured by a source.
- Not read, so no law from them: whole paid textbooks. No book was found with measured numbers for acid, minimal, breaks and electro.
| 1 January, run of 04:22. STYLES.md: "second drop changed"; Beat Kitchen, Arrangement and Energy (https://beatkitchen.io/guides/electronic-music/06-arrangement-and-energy/): the second drop gets another bass, another tune or another rhythm, and something changes every 8 bars; MusicTech, Drum and Bass part 2 (https://www.musictech.net/tutorials/dnb-2/): drum switch-ups, other bass tones over time | `dnb` in `floor.py`, `T(b)`: every 8 bars of the second drop are another story: the bass calls and a real instrument answers, a faster broken kick, eight bars in half time, then everything; the filter of the bass moves at another speed each time; a deep tone stays under every answer. Measured on seed 219, before and after: distance from drop 1 to drop 2 0.15 to 0.33, change from eight bars to eight bars inside drop 2 0.10 to 0.86; seed 220: 0.17 to 0.22 and 0.14 to 0.6. After the ears found a crowded low middle in 4 of 4, chords and tune are cut below 180 to 260 Hz and kick pushes the bass aside more: 120 to 500 Hz about 1 dB lower. Weak: 220, 226, 231 change less between the two drops | drum and bass 11:00 and 23:00 London |
| 1 January, run of 04:22. Laws 3, 9, 32 and countries/Japan.md | `nippon.py`: six kinds of music of Japan with no voice (festival, shamisen with band, New Year kotos, work dance, three drums, city evening). The tune is A A' B A', the flute slides into the note, the koto bends and runs down, half a bar of silence (ma) before the return. First version had the tune 10 dB over everything; now 3 to 5. Second version: soft strokes of the drum are dark and hard ones bright, a bigger hall, a real drummer's pattern in the band and the city pieces, because the ears called the drums synthetic in 5 of 6. Third version: breath in the flute, every stroke of a string a little different. Still weak: the recordings of koto and flute are short, four of six are still heard as a keyboard; the next step is longer free recordings (CC0 or CC-BY), not more effects | Japan, 1 January 18:00 |
| 1 January, run of 10:22. STYLES.md: "filter is the form", "new sound in drop 2"; Attack, Contrary motion (https://www.attackmagazine.com/technique/passing-notes/contrary-motion/): when the tune climbs, the other voice goes down in the same key; The Producer School, five bass patterns (https://theproducerschool.com/blogs/featured-blogs/5-essential-bass-patterns-that-define-hard-house-and-trance-music): offbeat, pairs on steps 3-4 and 7-8, rolling, octaves; Roland, Beyond Acid (https://articles.roland.com/beyond-acid-pushing-the-tb-303-into-new-sonic-territory/): several 303s with separate jobs, accents on the key notes | `story()` in `floor.py`, used by `acid`, `trance`, `techno`: the last drop changes every 8 bars, in another order for every record. Acid: two boxes call and answer, a third line with a bass in pairs, only accents and offbeats with the organ, then everything. Trance: bass in octaves with a counter voice in contrary motion, bass in pairs with a second saw under the tune, the saws ask and a real instrument answers, then everything. Techno: two stabs talk, a rumble in threes, drums lead under one long stab, then everything. `nightset.py techno SEED` now grows rows for `technoset.py`. Measured with `story.py`, seed 301 before and after, distance from the second drop to the last: acid 0.015 to 0.144, trance 0.194 to 0.509, techno 0.004 to 0.024; change inside the last drop: acid 0.07 to 0.14 and 0.85, trance 0.05 to 0.07 and 0.56. Weak: techno hardly differs in the numbers, its kick and hats cover the change; next time change its hats too | acid-n-302 to 305 at 20:00, trance-n-302 to 305 at 21:00, techno-n-302 to 305 at 22:00 London |
