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
