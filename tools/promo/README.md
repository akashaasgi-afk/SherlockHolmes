# Clips for the social networks
Rules of the Architect, 31 December 2026: one clip every day; the General makes and publishes them, he does not choose every time. Two loops: daily content, and upgrades for the next clips.
- make.py: a vertical clip of DJ Gaia on the beat of her own song, QR code, sound code. A spec is a small JSON file: v1-meet-gaia.json (published 31 December, Instagram and TikTok), v2-india.json (kept for later, he said so).
- Every clip has a QR code to its page with ?s=vN (counted in Supabase, table site_hits) and the yellow label "Sound code playing now" while the code sounds.
- The sound code is ggwave AUDIBLE_NORMAL (code-S02.wav). The high code of the radio does not survive the compression of the networks. Tested: read after AAC at 96 kbit/s with an echo.
- Look at frames of every clip before it goes out, read the QR code with OpenCV and the sound code with ggwave.
- Music: only our own songs (radio/t or tools/factory). Never the theme of the Pink Panther or any other known melody: it is protected and the networks silence it. For Sherlock: our own sly detective jazz.
- Do not use the spin clip in a first scene: her face is away.
- Buffer: Instagram akashasgi, TikTok gaiaspeak6, YouTube (automatic publishing is not in the free plan). Metricool brand 9191300 is free for YouTube and Facebook, up to 20 posts a month, once he connects them.
- UPGRADES: one line for each try, with a number before and after.
- wrap.py: a new clip from parts of an older film (src/): new voice (Kokoro am_onyx, one tone lower, for the man; bf_emma for the homes), our own music (src/music-*.mp3 from the factory), captions, "Ad", the name and address of the company, QR code and sound code that open the service. v3-heirs, v4-company, v5-homes.
- Every clip has its own code number: the list CLIPS in radio/radio.js says which page it opens. New clip = new line there, new v= in the two pages, new code-ID.wav.
- 31 December 2026: LILITH DECIDES. The Architect approves automatically what she approves. Send her the exact words (team_bridge, kind bell) and publish only after GO; correct by her lines and ask again.
- Never in a clip until it is open and checked: tickets, prizes and the rules of the property competition or the Grand Draw (may be an illegal lottery), GSG and GSS tokens (advertising of crypto needs approval in the UK), Legal Shield, "investigations by request".
- styles/: one clip for each of the 12 styles, 31 December 2026, with the strongest moment of Gaia's own song, its own colour and order of moves, link ?s=r-STYLE. Words approved by Lilith.
- THREE GATES: the maker, then Lilith, then **Cerberus** last: `select cerberus('exact words', 'clip');` in Supabase, about 15 seconds later `select result->>'text' from ai_jobs order by created_at desc limit 1`. He is Gemini on the free key, so he costs the Architect nothing. Send him only the final words, never files or data of clients. If he finds a true mistake, correct it; if he is silent (busy), try twice and go on with the word of Lilith.
- Buffer holds at most 10 waiting posts in a channel. When 2 clips are already waiting for a day, the daily loop makes none and stops at once: this saves his credits.
- tools/brand: logo, banners and texts for the profiles.
- STYLE CLIPS, ready in Buffer (attach by id, nothing to render; address for Metricool: https://buffer-media-uploads.s3.amazonaws.com/6b2be083b71f70aa39a24f78/ID): techhouse 6b35be56b7bc0dfc310665df, techno 6b35be56c0386f9d133097a5, afro 6b35be5735c3e8495655b9f2, dnb 6b35be57e91b07b2f630e352, trance 6b35be57b7bc0dfc310665e0, garage 6b35be58b7bc0dfc310665e2, deep 6b35be5835c3e8495655b9f3, acid 6b35be58b7bc0dfc310665e3, breaks 6b35be589f76bf9ccc54b196, progressive 6b35be59d4a4df948b054844, minimal 6b35be5935c3e8495655b9f8, electro 6b35be59a48f01aa3e2252ac. Waiting for Instagram and TikTok: 31 December 21:00 techhouse, 22:30 techno; 1 January 11:00 afro, 16:00 dnb, 20:00 trance; 2 January 11:00 garage, 16:00 deep, 20:00 acid. YouTube and LinkedIn: 1 January trance, 2 January deep. 3 January breaks 11:00, progressive 20:00; 4 January minimal 11:00, electro 20:00: scheduled on 1 January. ** and on YouTube and LinkedIn one style a day from 3 January.** Then the next round with new songs.

- greet.py: a spoken greeting of Gaia (Kokoro af_heart), big English words with small Bulgarian under them, the song steps back under her voice and lands its strongest moment on one word. v7-greeting.json, 31 December. The lips do not follow the words yet. Do not use the groove clip near the face: its blur looks like a moustache.
- v6-new-beginning.json: New Year clip, words approved by Lilith and Cerberus; Instagram and TikTok 31 December 16:30, YouTube and LinkedIn 17:00.

## Group lists for the daily Facebook task
- Radio: Supabase table `radio_waves`.
- Real 1 gram page (gold and silver, always together): Supabase table `gold_waves`, same columns and the same states. Use it for the service "the real gram" instead of searching from zero. Address: facebook.com/groups/ + group_key. Read the full rules first, write `rules` and `status`, one post per group, in the language of the group, link only to the gram page with `?s=fb-g-...`. Never tokens, never gold.gaiaspeakecosystem.com. Groups that sell gold dust or dore are out: too much fraud there.
- The pace of new groups stays the one in the task.
