// Gaia's phrases: file name, kind of voice, words
const VOICES={"talk_feel": {"kind": "talk", "text": "Feel the sound", "sec": 0.94},
"whisper_feel": {"kind": "whisper", "text": "Feel the sound", "sec": 1.3},
"choir_feel": {"kind": "choir", "text": "Feel the sound", "sec": 0.94},
"robot_feel": {"kind": "robot", "text": "Feel the sound", "sec": 0.94},
"talk_waves": {"kind": "talk", "text": "Sound waves", "sec": 0.84},
"whisper_waves": {"kind": "whisper", "text": "Sound waves", "sec": 1.22},
"robot_waves": {"kind": "robot", "text": "Sound waves", "sec": 0.84},
"talk_gaia": {"kind": "talk", "text": "Gaia", "sec": 0.53},
"whisper_gaia": {"kind": "whisper", "text": "Gaia", "sec": 0.73},
"talk_dont": {"kind": "talk", "text": "Do not stop", "sec": 0.89},
"whisper_dont": {"kind": "whisper", "text": "Do not stop", "sec": 1.15},
"choir_dont": {"kind": "choir", "text": "Do not stop", "sec": 0.87},
"robot_dont": {"kind": "robot", "text": "Do not stop", "sec": 0.87},
"talk_move": {"kind": "talk", "text": "Move your body", "sec": 0.89},
"whisper_move": {"kind": "whisper", "text": "Move your body", "sec": 1.1},
"choir_move": {"kind": "choir", "text": "Move your body", "sec": 0.89},
"robot_move": {"kind": "robot", "text": "Move your body", "sec": 0.89},
"talk_one": {"kind": "talk", "text": "One planet, one beat", "sec": 1.44},
"whisper_one": {"kind": "whisper", "text": "One planet, one beat", "sec": 1.95},
"robot_one": {"kind": "robot", "text": "One planet, one beat", "sec": 1.44},
"talk_louder": {"kind": "talk", "text": "Louder", "sec": 0.55},
"whisper_louder": {"kind": "whisper", "text": "Louder", "sec": 0.81},
"talk_night": {"kind": "talk", "text": "All night long", "sec": 0.79},
"whisper_night": {"kind": "whisper", "text": "All night long", "sec": 1.22},
"choir_night": {"kind": "choir", "text": "All night long", "sec": 0.8},
"robot_night": {"kind": "robot", "text": "All night long", "sec": 0.8},
"talk_close": {"kind": "talk", "text": "Come closer", "sec": 0.83},
"whisper_close": {"kind": "whisper", "text": "Come closer", "sec": 0.96},
"choir_close": {"kind": "choir", "text": "Come closer", "sec": 0.84},
"robot_bg1": {"kind": "robot", "text": "Усети звука", "sec": 1.08},
"choir_bg1": {"kind": "choir", "text": "Усети звука", "sec": 1.08},
"robot_bg2": {"kind": "robot", "text": "Не спирай", "sec": 0.72},
"choir_bg2": {"kind": "choir", "text": "Не спирай", "sec": 0.72},
"robot_bg3": {"kind": "robot", "text": "Това е Гая", "sec": 0.82},
"choir_bg3": {"kind": "choir", "text": "Това е Гая", "sec": 0.82},
"robot_sw1": {"kind": "robot", "text": "Cheza na mimi", "sec": 1.21},
"choir_sw1": {"kind": "choir", "text": "Cheza na mimi", "sec": 1.21},
"robot_sw2": {"kind": "robot", "text": "Sauti ya dunia", "sec": 1.51},
"choir_sw2": {"kind": "choir", "text": "Sauti ya dunia", "sec": 1.51},
"robot_es1": {"kind": "robot", "text": "Más fuerte", "sec": 0.87},
"choir_es1": {"kind": "choir", "text": "Más fuerte", "sec": 0.87},
"robot_fr1": {"kind": "robot", "text": "Toute la nuit", "sec": 0.69},
"choir_fr1": {"kind": "choir", "text": "Toute la nuit", "sec": 0.69},
"robot_de1": {"kind": "robot", "text": "Immer weiter", "sec": 0.77},
"choir_de1": {"kind": "choir", "text": "Immer weiter", "sec": 0.77}};
if(typeof module!=="undefined")module.exports={VOICES};

// Longer messages, spoken in order as one short story: Mother Earth, words of blessing, wisdom, dance.
// They are always said aloud and clearly. Nothing is hidden in the music.
const LINES={earth1a:["I am the Earth beneath your feet.", 2.23],
earth1b:["Every river in me runs in you.", 2.14],
earth1c:["You have never danced alone.", 1.99],
earth1d:["Rise, my child, and shine.", 2.15],
earth2a:["Listen. This is my heartbeat.", 2.48],
earth2b:["The mountains know it. The oceans know it.", 2.93],
earth2c:["Now your heart knows it too.", 1.98],
earth2d:["One heart. One Earth. One dance.", 2.74],
earth3a:["I gave you breath. I gave you fire.", 2.74],
earth3b:["I gave you forests, to remember me.", 2.52],
earth3c:["Take care of me, and I will carry you.", 2.69],
earth3d:["Dance, and I will dance with you.", 2.25],
divine1a:["Before the first star, there was love.", 3.56],
divine1b:["That love made you.", 2.41],
divine1c:["You are seen. You are known.", 2.92],
divine1d:["Go, and be a light.", 2.48],
divine2a:["Do not be afraid. You are not alone.", 3.66],
divine2b:["What is broken can be made new.", 3.47],
divine2c:["Forgive, and feel the weight fall.", 3.43],
divine2d:["Lift your head. This is your day.", 3.39],
divine3a:["Let there be light. And let it be in you.", 3.58],
divine3b:["No night has ever stopped the sunrise.", 3.83],
divine3c:["Give more love than you were given,", 3.26],
divine3d:["and watch the world awaken.", 3.05],
wisdom1a:["You are not your fear.", 1.74],
wisdom1b:["You are the one who sees it pass.", 2.27],
wisdom1c:["Breathe in. The moment is here.", 2.34],
wisdom1d:["Wake up. You are already free.", 2.24],
wisdom2a:["The drop thinks it is small,", 2.07],
wisdom2b:["until it remembers the ocean.", 2.28],
wisdom2c:["Remember who you are.", 1.87],
wisdom2d:["You are the ocean, dancing.", 2.2],
wisdom3a:["Turn down the noise.", 1.77],
wisdom3b:["Turn up your heart.", 1.72],
wisdom3c:["No one can dream your dream for you.", 2.46],
wisdom3d:["Choose it. Now.", 1.57],
dance1a:["Can you feel it coming?", 1.3],
dance1b:["It starts in your feet.", 1.37],
dance1c:["Now it is in your blood.", 1.27],
dance1d:["Let it go!", 0.94],
dance2a:["Everybody, step into the circle.", 1.89],
dance2b:["No walls. No names. Only rhythm.", 2.11],
dance2c:["The music is inside you.", 1.62],
dance2d:["Now, jump!", 1.01],
dance3a:["Give me your hands.", 1.16],
dance3b:["Give me your fire.", 1.1],
dance3c:["Higher. Higher. Higher.", 1.33],
dance3d:["Now fly!", 0.96],
dance4a:["The bass is the drum of the Earth.", 1.76],
dance4b:["The drum is calling your name.", 1.59],
dance4c:["Do not think. Just move.", 1.56],
dance4d:["Here we go!", 0.98],
world_bulgaria:["Тази вечер пее България!", 2.25, "Tonight, the music of Bulgaria."],
world_tanzania:["Usiku huu, muziki wa Tanzania.", 2.38, "Tonight, the music of Tanzania."],
world_india:["आज रात, भारत का संगीत।", 2.53, "Tonight, the music of India."],
world_japan:["Tonight, Gaia travels to Japan.", 2.19],
world_ireland:["Anocht, ceol na hÉireann.", 2.02, "Tonight, the music of Ireland."],
world_egypt:["Tonight, Gaia travels to Egypt.", 2.2],
world_turkey:["Bu gece, Türkiye'nin müziği.", 2.25, "Tonight, the music of Turkey."],
world_greece:["Απόψε, η μουσική της Ελλάδας.", 2.38, "Tonight, the music of Greece."],
world_mali:["Tonight, Gaia travels to Mali.", 2.1],
world_ghana:["Tonight, Gaia travels to Ghana.", 2.09],
world_cuba:["Esta noche, la música de Cuba.", 2.4, "Tonight, the music of Cuba."],
world_brazil:["Esta noite, a música do Brasil.", 2.44, "Tonight, the music of Brazil."],
world_argentina:["Esta noche, la música de Argentina.", 2.66, "Tonight, the music of Argentina."],
world_peru:["Esta noche, la música de Perú.", 2.31, "Tonight, the music of Peru."],
world_mexico:["Esta noche, la música de México.", 2.53, "Tonight, the music of Mexico."],
world_spain:["Esta noche, la música de España.", 2.42, "Tonight, the music of Spain."],
world_china:["Tonight, Gaia travels to China.", 2.14],
world_mongolia:["Tonight, Gaia travels to Mongolia.", 2.29],
world_indonesia:["Malam ini, musik Indonesia.", 2.29, "Tonight, the music of Indonesia."],
world_iran:["Tonight, Gaia travels to Iran.", 2.07],
world_armenia:["Tonight, Gaia travels to Armenia.", 2.24],
world_georgia:["Tonight, Gaia travels to Georgia.", 2.25],
world_hungary:["Ma este Magyarország zenéje.", 2.36, "Tonight, the music of Hungary."],
world_romania:["În seara asta, muzica României.", 2.51, "Tonight, the music of Romania."],
world_serbia:["Tonight, Gaia travels to Serbia.", 2.19],
world_scotland:["Tonight, Gaia travels to Scotland.", 2.32],
world_sweden:["Ikväll, musik från Sverige.", 2.16, "Tonight, the music of Sweden."],
world_ethiopia:["Tonight, Gaia travels to Ethiopia.", 2.42],
world_morocco:["Tonight, Gaia travels to Morocco.", 2.25],
world_zimbabwe:["Tonight, Gaia travels to Zimbabwe.", 2.38],
world_colombia:["Esta noche, la música de Colombia.", 2.55, "Tonight, the music of Colombia."],
world_korea:["Tonight, Gaia travels to Korea.", 2.13],
world_italy:["Stasera, la musica dell'Italia.", 2.85, "Tonight, the music of Italy."],
world_poland:["Dziś wieczorem muzyka Polski.", 2.34, "Tonight, the music of Poland."],
world_ukraine:["Сьогодні ввечері музика України.", 2.76, "Tonight, the music of Ukraine."],
world_portugal:["Esta noite, a música de Portugal.", 2.7, "Tonight, the music of Portugal."],
earth4a:["Feel my soil. Feel my rain.", 2.37],
earth4b:["I have danced around the sun four billion times.", 3.1],
earth4c:["And every time, I was waiting for you.", 2.68],
earth4d:["Now, turn with me!", 1.36],
earth5a:["There is an ocean in your blood.", 2.26],
earth5b:["There is stardust in your bones.", 2.31],
earth5c:["There is thunder in your step.", 2.07],
earth5d:["So let the thunder out!", 1.83],
divine4a:["I knew your name before the stars were lit.", 3.76],
divine4b:["I was there, in every storm.", 3.17],
divine4c:["I am in the silence, and in the song.", 3.44],
divine4d:["So sing!", 1.81],
divine5a:["Come as you are.", 1.96],
divine5b:["Nobody here is a stranger.", 2.72],
divine5c:["Every heart is a temple.", 2.5],
divine5d:["And this one is on fire!", 2.18],
wisdom4a:["Who told you that you were small?", 1.88],
wisdom4b:["The whole sky fits inside your eyes.", 2.53],
wisdom4c:["You are not behind. You are becoming.", 2.49],
wisdom4d:["So become!", 1.27],
wisdom5a:["Yesterday is a story.", 1.72],
wisdom5b:["The future is a dream.", 1.89],
wisdom5c:["But this beat,", 1.27],
wisdom5d:["this beat is real!", 1.46],
dance5a:["Hey! Are you with me?", 1.12],
dance5b:["I said, are you with me?", 1.76],
dance5c:["I can hear you on the other side of the world!", 2.09],
dance5d:["Make some noise!", 1.23],
dance6a:["Shake off the week.", 1.47],
dance6b:["Shake off the doubt.", 1.13],
dance6c:["Shake the ground!", 1.41],
dance6d:["Go! Go! Go!", 1.02],
dance7a:["Wait for it.", 1.22],
dance7b:["Not yet.", 1.17],
dance7c:["Almost.", 1.12],
dance7d:["Now!", 0.63],
dance8a:["This is not a party.", 1.72],
dance8b:["This is a ceremony.", 1.61],
dance8c:["Your body is the prayer.", 1.73],
dance8d:["And the bass says, amen!", 1.86],
bg_earth1a:["Аз съм Земята под краката ти.", 2.64, "I am the Earth beneath your feet."],
bg_earth1b:["Моите реки текат в теб.", 2.21, "My rivers flow in you."],
bg_earth1c:["Ти никога не си сам.", 1.9, "You are never alone."],
bg_earth1d:["Стани, дете мое, и сияй!", 2.22, "Rise, my child, and shine!"],
bg_divine1a:["Не бой се. Аз съм с теб.", 2.26, "Do not be afraid. I am with you."],
bg_divine1b:["Любовта те създаде.", 2.28, "Love made you."],
bg_divine1c:["Вдигни глава! Днес е твоят ден.", 2.79, "Lift your head! Today is your day."],
bg_divine1d:["Бъди светлина!", 1.75, "Be a light!"],
bg_wisdom1a:["Страхът е само облак.", 2.0, "Fear is only a cloud."],
bg_wisdom1b:["А ти си небето.", 1.72, "And you are the sky."],
bg_wisdom1c:["Поеми въздух. Животът е сега.", 2.57, "Take a breath. Life is now."],
bg_wisdom1d:["Събуди се!", 1.44, "Wake up!"],
bg_dance1a:["Усещаш ли как идва?", 1.91, "Can you feel it coming?"],
bg_dance1b:["Тръгва от краката.", 1.65, "It starts in your feet."],
bg_dance1c:["Вече е в сърцето.", 1.65, "Now it is in the heart."],
bg_dance1d:["Хайде! Полетяхме!", 1.53, "Come on! We are flying!"],
bg_dance2a:["Влез в кръга!", 1.15, "Step into the circle!"],
bg_dance2b:["Без стени. Без имена. Само ритъм.", 2.32, "No walls. No names. Only rhythm."],
bg_dance2c:["Хвани се на хорото!", 1.68, "Join the ring dance!"],
bg_dance2d:["Сега скачай!", 1.47, "Now jump!"],
sw_earth1a:["Mimi ni Dunia, mama yako.", 2.22, "I am the Earth, your mother."],
sw_earth1b:["Mito yangu inapita ndani yako.", 2.53, "My rivers flow within you."],
sw_earth1c:["Hauko peke yako.", 1.88, "You are not alone."],
sw_earth1d:["Inuka, mwanangu, ung'are!", 1.92, "Rise, my child, and shine!"],
sw_divine1a:["Usiogope. Niko pamoja nawe.", 2.55, "Do not be afraid. I am with you."],
sw_divine1b:["Upendo ulikuumba.", 2.08, "Love created you."],
sw_divine1c:["Inua kichwa chako.", 2.12, "Lift your head."],
sw_divine1d:["Nenda, uwe nuru!", 2.01, "Go, and be a light!"],
sw_wisdom1a:["Haba na haba hujaza kibaba.", 2.11, "Little by little fills the measure."],
sw_wisdom1b:["Umoja ni nguvu.", 1.54, "Unity is strength."],
sw_wisdom1c:["Moyo wako unajua njia.", 1.95, "Your heart knows the way."],
sw_wisdom1d:["Amka! Uko huru!", 1.49, "Wake up! You are free!"],
sw_dance1a:["Unasikia ngoma?", 1.43, "Do you hear the drum?"],
sw_dance1b:["Ngoma inaita jina lako.", 1.96, "The drum is calling your name."],
sw_dance1c:["Cheza na moyo wako!", 1.64, "Dance with your heart!"],
sw_dance1d:["Twende! Juu zaidi!", 1.52, "Let's go! Higher!"],
ga_earth1a:["Is mise an Domhan, do mháthair.", 2.42, "I am the Earth, your mother."],
ga_earth1b:["Éist le mo chroí.", 1.7, "Listen to my heart."],
ga_earth1c:["Níl tú i d'aonar.", 2.02, "You are not alone."],
ga_earth1d:["Éirigh, a stór, agus lonraigh!", 2.3, "Rise, my treasure, and shine!"],
ga_wisdom1a:["Ní neart go cur le chéile.", 2.62, "There is no strength without unity."],
ga_wisdom1b:["Tá an solas ionat.", 1.73, "The light is in you."],
ga_wisdom1c:["Tá do chroí saor.", 1.61, "Your heart is free."],
ga_wisdom1d:["Dúisigh!", 1.0, "Wake up!"],
ga_dance1a:["An gcloiseann tú an druma?", 2.29, "Do you hear the drum?"],
ga_dance1b:["Tá an ceol i do chuid fola.", 2.51, "The music is in your blood."],
ga_dance1c:["Damhsaigh linn!", 1.27, "Dance with us!"],
ga_dance1d:["Anois! Suas! Suas!", 1.72, "Now! Up! Up!"],
sux_earth1a:["An. Ki.", 1.28, "Sky. Earth. (Sumerian)"],
sux_earth1b:["Zi. Ud.", 1.4, "Breath of life. Daylight. (Sumerian)"],
sux_earth1c:["Ama-argi.", 1.27, "Freedom: return to the mother. (Sumerian)"],
sux_earth1d:["Silim-ma hemen!", 1.39, "May you be well! (Sumerian)"],
sux_divine1a:["Ud. Ud. Ud.", 2.66, "Day. Day. Day. (Sumerian)"],
sux_divine1b:["Ki. An. Ki. An.", 2.94, "Earth. Sky. Earth. Sky. (Sumerian)"],
sux_divine1c:["Zi. Zi. Zi.", 2.73, "Breath of life. (Sumerian)"],
sux_divine1d:["Ama-argi!", 1.86, "Freedom! (Sumerian)"],
call0:["Here it comes!", 0.93],
call1:["One more time!", 1.34],
call2:["Louder!", 0.77],
call3:["Hands up!", 0.85],
call4:["Do not stop now!", 1.16],
call5:["Can you feel it?", 1.35],
call6:["Rise!", 0.91],
call7:["This is Gaia!", 1.01],
call8:["Още веднъж!", 1.29, "One more time!"],
call9:["По-силно!", 0.99, "Louder!"],
call10:["Горе ръцете!", 1.45, "Hands up!"],
call11:["Juu! Juu!", 0.96, "Up! Up!"],
call12:["Twende!", 0.96, "Let's go!"],
call13:["Arís!", 1.14, "Again!"],
call14:["Ar aghaidh!", 0.98, "Onwards!"],
call15:["Ama-argi!", 1.64, "Freedom! (Sumerian)"]};
// story: what it is about, language (en, bg, sw Swahili, ga Irish, sux Sumerian)
const STORIES={"earth1": ["earth", "en"], "earth2": ["earth", "en"], "earth3": ["earth", "en"], "divine1": ["divine", "en"], "divine2": ["divine", "en"], "divine3": ["divine", "en"], "wisdom1": ["wisdom", "en"], "wisdom2": ["wisdom", "en"], "wisdom3": ["wisdom", "en"], "dance1": ["dance", "en"], "dance2": ["dance", "en"], "dance3": ["dance", "en"], "dance4": ["dance", "en"], "earth4": ["earth", "en"], "earth5": ["earth", "en"], "divine4": ["divine", "en"], "divine5": ["divine", "en"], "wisdom4": ["wisdom", "en"], "wisdom5": ["wisdom", "en"], "dance5": ["dance", "en"], "dance6": ["dance", "en"], "dance7": ["dance", "en"], "dance8": ["dance", "en"], "bg_earth1": ["earth", "bg"], "bg_divine1": ["divine", "bg"], "bg_wisdom1": ["wisdom", "bg"], "bg_dance1": ["dance", "bg"], "bg_dance2": ["dance", "bg"], "sw_earth1": ["earth", "sw"], "sw_divine1": ["divine", "sw"], "sw_wisdom1": ["wisdom", "sw"], "sw_dance1": ["dance", "sw"], "ga_earth1": ["earth", "ga"], "ga_wisdom1": ["wisdom", "ga"], "ga_dance1": ["dance", "ga"], "sux_earth1": ["earth", "sux"], "sux_divine1": ["divine", "sux"]};
const KINDS=['earth','divine','wisdom','dance'],CALLS=["call0", "call1", "call2", "call3", "call4", "call5", "call6", "call7", "call8", "call9", "call10", "call11", "call12", "call13", "call14", "call15"];

// Choruses that Gaia sings: each word has its own notes, and is placed on the beat by the engine, so it fits every speed.
// l language, t the four lines, m meaning, u for three keys: [sixteenth, where in the file, how long]
const SONGS={"one":{"l":"en","t":["We are one heartbeat","rising with the sun","We are one ocean","moving as one"],"m":"","u":{"1":[[0,0.05,0.24],[2,0.32,0.24],[4,0.59,0.48],[8,1.1,1.675],[32,2.805,0.72],[38,3.555,0.48],[42,4.065,1.68],[64,5.775,0.24],[66,6.045,0.24],[68,6.315,0.48],[72,6.825,1.675],[96,8.53,0.72],[102,9.28,0.24],[104,9.55,1.68]],"5":[[0,0.05,0.24],[2,0.32,0.24],[4,0.59,0.48],[8,1.1,1.675],[32,2.805,0.72],[38,3.555,0.48],[42,4.065,1.68],[64,5.775,0.24],[66,6.045,0.24],[68,6.315,0.48],[72,6.825,1.675],[96,8.53,0.72],[102,9.28,0.24],[104,9.55,1.68]],"9":[[0,0.05,0.24],[2,0.32,0.24],[4,0.59,0.48],[8,1.1,1.675],[32,2.805,0.72],[38,3.555,0.48],[42,4.065,1.68],[64,5.775,0.24],[66,6.045,0.24],[68,6.315,0.48],[72,6.825,1.675],[96,8.53,0.72],[102,9.28,0.24],[104,9.55,1.68]]}},"higher":{"l":"en","t":["Take me higher","over the sky","Take me higher","never say goodbye"],"m":"","u":{"1":[[0,0.05,0.48],[4,0.56,0.48],[8,1.07,1.675],[32,2.775,0.72],[38,3.525,0.24],[40,3.795,1.68],[64,5.505,0.48],[68,6.015,0.48],[72,6.525,1.675],[96,8.23,0.72],[102,8.98,0.24],[104,9.25,1.675]],"5":[[0,0.05,0.48],[4,0.56,0.48],[8,1.07,1.675],[32,2.775,0.72],[38,3.525,0.24],[40,3.795,1.68],[64,5.505,0.48],[68,6.015,0.48],[72,6.525,1.675],[96,8.23,0.72],[102,8.98,0.24],[104,9.25,1.675]],"9":[[0,0.05,0.48],[4,0.56,0.48],[8,1.07,1.675],[32,2.775,0.72],[38,3.525,0.24],[40,3.795,1.68],[64,5.505,0.48],[68,6.015,0.48],[72,6.525,1.675],[96,8.23,0.72],[102,8.98,0.24],[104,9.25,1.675]]}},"mother":{"l":"en","t":["Mother Earth","hold me now","River run through me","show me how"],"m":"","u":{"1":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,0.48],[36,3.26,0.48],[40,3.77,1.68],[64,5.48,0.96],[72,6.47,0.48],[76,6.98,0.48],[80,7.49,1.68],[96,9.2,0.48],[100,9.71,0.48],[104,10.22,1.68]],"5":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,0.48],[36,3.26,0.48],[40,3.77,1.68],[64,5.48,0.96],[72,6.47,0.48],[76,6.98,0.48],[80,7.49,1.68],[96,9.2,0.48],[100,9.71,0.48],[104,10.22,1.68]],"9":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,0.48],[36,3.26,0.48],[40,3.77,1.68],[64,5.48,0.96],[72,6.47,0.48],[76,6.98,0.48],[80,7.49,1.68],[96,9.2,0.48],[100,9.71,0.48],[104,10.22,1.68]]}},"fire":{"l":"en","t":["Feel it in your body","feel it in your soul","Fire fire burning","letting it go"],"m":"","u":{"1":[[0,0.05,0.36],[3,0.44,0.36],[6,0.83,0.24],[8,1.1,0.24],[10,1.37,1.675],[32,3.075,0.36],[35,3.465,0.36],[38,3.855,0.24],[40,4.125,0.24],[42,4.395,1.68],[64,6.105,0.72],[70,6.855,0.72],[76,7.605,1.675],[96,9.31,0.72],[102,10.06,0.24],[104,10.33,1.68]],"5":[[0,0.05,0.36],[3,0.44,0.36],[6,0.83,0.24],[8,1.1,0.24],[10,1.37,1.675],[32,3.075,0.36],[35,3.465,0.36],[38,3.855,0.24],[40,4.125,0.24],[42,4.395,1.68],[64,6.105,0.72],[70,6.855,0.72],[76,7.605,1.675],[96,9.31,0.72],[102,10.06,0.24],[104,10.33,1.68]],"9":[[0,0.05,0.36],[3,0.44,0.36],[6,0.83,0.24],[8,1.1,0.24],[10,1.37,1.675],[32,3.075,0.36],[35,3.465,0.36],[38,3.855,0.24],[40,4.125,0.24],[42,4.395,1.68],[64,6.105,0.72],[70,6.855,0.72],[76,7.605,1.675],[96,9.31,0.72],[102,10.06,0.24],[104,10.33,1.68]]}},"zemya":{"l":"bg","t":["Земя моя","пей с мен","слънце мое","свети в мен"],"m":"My Earth, sing with me. My sun, shine in me.","u":{"1":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,1.68],[64,5.205,0.96],[72,6.195,1.675],[96,7.9,0.96],[104,8.89,1.68]],"5":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,1.68],[64,5.205,0.96],[72,6.195,1.675],[96,7.9,0.96],[104,8.89,1.68]],"9":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,1.68],[64,5.205,0.96],[72,6.195,1.675],[96,7.9,0.96],[104,8.89,1.68]]}},"gore":{"l":"bg","t":["Ела горе","горе при нас","Сърцето лети","лети над нас"],"m":"Come up to us. The heart flies above us.","u":{"1":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,0.24],[40,3.765,1.68],[64,5.475,1.44],[76,6.945,1.675],[96,8.65,0.72],[102,9.4,0.24],[104,9.67,1.68]],"5":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,0.24],[40,3.765,1.68],[64,5.475,1.44],[76,6.945,1.675],[96,8.65,0.72],[102,9.4,0.24],[104,9.67,1.68]],"9":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.72],[38,3.495,0.24],[40,3.765,1.68],[64,5.475,1.44],[76,6.945,1.675],[96,8.65,0.72],[102,9.4,0.24],[104,9.67,1.68]]}},"dunia":{"l":"sw","t":["Mama Dunia","tucheze pamoja","jua linawaka","twende pamoja"],"m":"Mother Earth, let us dance together. The sun is blazing, let us go together.","u":{"1":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,1.44],[44,4.22,1.68],[64,5.93,0.96],[72,6.92,1.675],[96,8.625,0.96],[104,9.615,1.68]],"5":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,1.44],[44,4.22,1.68],[64,5.93,0.96],[72,6.92,1.675],[96,8.625,0.96],[104,9.615,1.68]],"9":[[0,0.05,0.96],[8,1.04,1.68],[32,2.75,1.44],[44,4.22,1.68],[64,5.93,0.96],[72,6.92,1.675],[96,8.625,0.96],[104,9.615,1.68]]}},"upendo":{"l":"sw","t":["Upendo upendo","ndani yangu","Ngoma yetu","inaimba"],"m":"Love, love within me. Our drum is singing.","u":{"1":[[0,0.05,1.44],[12,1.52,1.68],[32,3.23,0.96],[40,4.22,1.675],[64,5.925,0.96],[72,6.915,1.675],[96,8.62,1.675]],"5":[[0,0.05,1.44],[12,1.52,1.68],[32,3.23,0.96],[40,4.22,1.675],[64,5.925,0.96],[72,6.915,1.675],[96,8.62,1.675]],"9":[[0,0.05,1.44],[12,1.52,1.68],[32,3.23,0.96],[40,4.22,1.675],[64,5.925,0.96],[72,6.915,1.675],[96,8.62,1.675]]}},"ceol":{"l":"ga","t":["Ceol na mara","i mo chroí","Solas na gréine","i mo shúil"],"m":"Music of the sea in my heart. Light of the sun in my eye.","u":{"1":[[0,0.05,0.72],[6,0.8,0.24],[8,1.07,1.675],[32,2.775,0.96],[40,3.765,1.68],[64,5.475,0.96],[72,6.465,0.24],[74,6.735,1.675],[96,8.44,0.96],[104,9.43,1.68]],"5":[[0,0.05,0.72],[6,0.8,0.24],[8,1.07,1.675],[32,2.775,0.96],[40,3.765,1.68],[64,5.475,0.96],[72,6.465,0.24],[74,6.735,1.675],[96,8.44,0.96],[104,9.43,1.68]],"9":[[0,0.05,0.72],[6,0.8,0.24],[8,1.07,1.675],[32,2.775,0.96],[40,3.765,1.68],[64,5.475,0.96],[72,6.465,0.24],[74,6.735,1.675],[96,8.44,0.96],[104,9.43,1.68]]}},"amaargi":{"l":"sux","t":["Ama argi","An Ki","Zi Ud","Ama argi"],"m":"Freedom. Sky, Earth. Breath of life, daylight. Freedom. (Sumerian)","u":{"1":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.96],[40,3.735,1.68],[64,5.445,0.96],[72,6.435,1.68],[96,8.145,0.96],[104,9.135,1.675]],"5":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.96],[40,3.735,1.68],[64,5.445,0.96],[72,6.435,1.68],[96,8.145,0.96],[104,9.135,1.675]],"9":[[0,0.05,0.96],[8,1.04,1.675],[32,2.745,0.96],[40,3.735,1.68],[64,5.445,0.96],[72,6.435,1.68],[96,8.145,0.96],[104,9.135,1.675]]}},"bgearth":{"l":"bg","t":["Айде майко земьо","пей с нас пей","корените ни държат","не се бой"],"m":"Come, Mother Earth, sing with us. Our roots hold us, do not be afraid.","u":{"1":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.675],[32,3.735,0.72],[38,4.485,0.96],[46,5.475,1.68],[64,7.185,1.435],[76,8.65,0.48],[80,9.16,1.675],[96,10.865,0.96],[104,11.855,1.68]],"5":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.675],[32,3.735,0.72],[38,4.485,0.96],[46,5.475,1.68],[64,7.185,1.435],[76,8.65,0.48],[80,9.16,1.675],[96,10.865,0.96],[104,11.855,1.68]],"9":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.675],[32,3.735,0.72],[38,4.485,0.96],[46,5.475,1.68],[64,7.185,1.435],[76,8.65,0.48],[80,9.16,1.675],[96,10.865,0.96],[104,11.855,1.68]]}},"bgdivine":{"l":"bg","t":["Господи благослови","дай ни сила","от Балкана до морето","до света"],"m":"Lord, bless us, give us strength, from the Balkan to the sea, to the world.","u":{"1":[[0,0.05,1.44],[12,1.52,1.675],[32,3.225,0.72],[38,3.975,0.48],[42,4.485,1.675],[64,6.19,0.48],[68,6.7,1.2],[78,7.93,0.48],[82,8.44,1.68],[96,10.15,0.72],[102,10.9,1.675]],"5":[[0,0.05,1.44],[12,1.52,1.675],[32,3.225,0.72],[38,3.975,0.48],[42,4.485,1.675],[64,6.19,0.48],[68,6.7,1.2],[78,7.93,0.48],[82,8.44,1.68],[96,10.15,0.72],[102,10.9,1.675]],"9":[[0,0.05,1.44],[12,1.52,1.675],[32,3.225,0.72],[38,3.975,0.48],[42,4.485,1.675],[64,6.19,0.48],[68,6.7,1.2],[78,7.93,0.48],[82,8.44,1.68],[96,10.15,0.72],[102,10.9,1.675]]}},"bgdance":{"l":"bg","t":["Хайде хайде нагоре","кракът бие","сърцето лети","сърцето лети"],"m":"Come on, come on, up! The foot is stamping, the heart is flying!","u":{"1":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.68],[32,3.74,1.2],[42,4.97,1.675],[64,6.675,1.68],[78,8.385,1.675],[96,10.09,1.68],[110,11.8,1.675]],"5":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.68],[32,3.74,1.2],[42,4.97,1.675],[64,6.675,1.68],[78,8.385,1.675],[96,10.09,1.68],[110,11.8,1.675]],"9":[[0,0.05,0.96],[8,1.04,0.96],[16,2.03,1.68],[32,3.74,1.2],[42,4.97,1.675],[64,6.675,1.68],[78,8.385,1.675],[96,10.09,1.68],[110,11.8,1.675]]}}};
// Real recorded instruments: Versilian Community Sample Library, public domain (CC0); the folk instruments gai zur fid acc tac pan shk sit kot sha dul gtr cho obo tru
// and the band ebf slp upb frt sba ens piz brs tbn mtr flt clv gmu gcl ovg rog std ooh har hit sbr clr vln bpn tmh tmm tml
// come from the Fluid R3 soundfont by Frank Wen, CC BY 3.0. [file, its pitch in Hz]
const PITCHED={"kal":[["kal0",138.43],["kal1",199.52],["kal2",357.18],["kal3",557.31],["kal4",719.12],["kal5",1133.18],["kal6",1672.36]],"bal":[["bal0",278.87],["bal1",352.54],["bal2",522.09],["bal3",699.28]],"mar":[["mar0",87.16],["mar1",195.8],["mar2",247.25],["mar3",349.06],["mar4",782.96],["mar5",1395.14],["mar6",2093.57]],"vib":[["vib0",174.87],["vib1",261.4],["vib2",391.93],["vib3",586.93],["vib4",878.6],["vib5",1318.0]],"fmp":[["fmp0",65.47],["fmp1",103.89],["fmp2",130.87],["fmp3",164.91],["fmp4",261.67],["fmp5",415.31],["fmp6",523.73]],"pno":[["pno0",65.24],["pno1",92.43],["pno2",116.4],["pno3",164.81],["pno4",207.57],["pno5",293.88],["pno6",370.91],["pno7",524.23]],"org":[["org0",65.41],["org1",110.29],["org2",219.97],["org3",370.12],["org4",619.45],["org5",1242.98],["org6",2088.38]],"sax":[["sax0",130.82],["sax1",184.98],["sax2",261.64],["sax3",370.01],["sax4",523.29],["sax5",740.25],["sax6",1046.39]],"sxl":[["sxl0",233.14],["sxl1",293.53],["sxl2",369.67],["sxl3",466.33],["sxl4",588.72],["sxl5",739.71],["sxl6",934.53]],"hrp":[["hrp0",67.08],["hrp1",117.13],["hrp2",185.55],["hrp3",330.26],["hrp4",587.1],["hrp5",932.56],["hrp6",1657.23]],"dan":[["dan0",123.35],["dan1",157.0],["dan2",248.33],["dan3",368.31],["dan4",493.01],["dan5",622.86],["dan6",983.72]],"stk":[["stk0",147.16],["stk1",195.99],["stk2",277.64],["stk3",369.46],["stk4",493.85],["stk5",659.32],["stk6",879.36]],"oca":[["oca0",437.41],["oca1",556.26],["oca2",660.55],["oca3",739.17],["oca4",877.36],["oca5",1052.19]],"rec":[["rec0",261.8],["rec1",329.83],["rec2",393.58],["rec3",493.19],["rec4",658.18],["rec5",783.29],["rec6",987.56]],"did":[["did0",69.2]],"gai":[["gai0",220.0],["gai1",293.66],["gai2",392.0],["gai3",523.25],["gai4",698.46]],"zur":[["zur0",261.63],["zur1",349.23],["zur2",440.0],["zur3",587.33],["zur4",783.99]],"fid":[["fid0",196.0],["fid1",293.66],["fid2",440.0],["fid3",659.26],["fid4",987.77]],"acc":[["acc0",130.81],["acc1",220.0],["acc2",329.63],["acc3",493.88],["acc4",739.99]],"tac":[["tac0",130.81],["tac1",220.0],["tac2",329.63],["tac3",493.88],["tac4",739.99]],"pan":[["pan0",261.63],["pan1",349.23],["pan2",466.16],["pan3",622.25],["pan4",830.61]],"shk":[["shk0",261.63],["shk1",349.23],["shk2",466.16],["shk3",622.25],["shk4",830.61]],"sit":[["sit0",130.81],["sit1",196.0],["sit2",293.66],["sit3",440.0],["sit4",659.26]],"kot":[["kot0",130.81],["kot1",196.0],["kot2",293.66],["kot3",440.0],["kot4",659.26]],"sha":[["sha0",130.81],["sha1",196.0],["sha2",293.66],["sha3",440.0],["sha4",659.26]],"dul":[["dul0",130.81],["dul1",196.0],["dul2",293.66],["dul3",440.0],["dul4",659.26],["dul5",987.77]],"gtr":[["gtr0",82.41],["gtr1",110.0],["gtr2",146.83],["gtr3",196.0],["gtr4",261.63],["gtr5",349.23],["gtr6",440.0],["gtr7",587.33]],"cho":[["cho0",130.81],["cho1",196.0],["cho2",293.66],["cho3",440.0],["cho4",659.26]],"obo":[["obo0",164.81],["obo1",220.0],["obo2",293.66],["obo3",392.0],["obo4",523.25]],"tru":[["tru0",220.0],["tru1",293.66],["tru2",392.0],["tru3",523.25],["tru4",698.46]],"ebf":[["ebf0",41.2],["ebf1",55.0],["ebf2",73.42],["ebf3",98.0],["ebf4",130.81]],"slp":[["slp0",41.2],["slp1",55.0],["slp2",73.42],["slp3",98.0],["slp4",130.81]],"upb":[["upb0",41.2],["upb1",55.0],["upb2",73.42],["upb3",98.0],["upb4",130.81]],"frt":[["frt0",41.2],["frt1",55.0],["frt2",73.42],["frt3",98.0],["frt4",130.81]],"sba":[["sba0",41.2],["sba1",55.0],["sba2",73.42],["sba3",98.0],["sba4",130.81]],"ens":[["ens0",130.81],["ens1",196.0],["ens2",293.66],["ens3",440.0],["ens4",659.26],["ens5",987.77]],"piz":[["piz0",130.81],["piz1",196.0],["piz2",293.66],["piz3",440.0],["piz4",659.26]],"brs":[["brs0",130.81],["brs1",196.0],["brs2",293.66],["brs3",440.0],["brs4",659.26]],"tbn":[["tbn0",110.0],["tbn1",164.81],["tbn2",246.94],["tbn3",369.99]],"mtr":[["mtr0",220.0],["mtr1",329.63],["mtr2",493.88],["mtr3",739.99]],"flt":[["flt0",261.63],["flt1",392.0],["flt2",587.33],["flt3",880.0]],"clv":[["clv0",130.81],["clv1",196.0],["clv2",293.66],["clv3",440.0],["clv4",659.26]],"gmu":[["gmu0",82.41],["gmu1",123.47],["gmu2",185.0],["gmu3",277.18],["gmu4",415.3]],"gcl":[["gcl0",82.41],["gcl1",123.47],["gcl2",185.0],["gcl3",277.18],["gcl4",415.3],["gcl5",622.25]],"ovg":[["ovg0",82.41],["ovg1",123.47],["ovg2",185.0],["ovg3",277.18],["ovg4",415.3]],"rog":[["rog0",130.81],["rog1",196.0],["rog2",293.66],["rog3",440.0],["rog4",659.26]],"std":[["std0",261.63],["std1",392.0],["std2",587.33],["std3",880.0]],"ooh":[["ooh0",130.81],["ooh1",196.0],["ooh2",293.66],["ooh3",440.0],["ooh4",659.26]],"har":[["har0",261.63],["har1",392.0],["har2",587.33]],"hit":[["hit0",130.81],["hit1",196.0],["hit2",293.66]],"sbr":[["sbr0",130.81],["sbr1",196.0],["sbr2",293.66],["sbr3",440.0],["sbr4",659.26]],"clr":[["clr0",146.83],["clr1",220.0],["clr2",329.63],["clr3",493.88],["clr4",739.99]],"vln":[["vln0",196.0],["vln1",293.66],["vln2",440.0],["vln3",659.26],["vln4",987.77]],"bpn":[["bpn0",130.81],["bpn1",196.0],["bpn2",293.66],["bpn3",440.0],["bpn4",659.26]]};
const RATE={s:44100,n:32000,g:24000};

// One hour a day, at 18:00 by the listener's own clock: a different country every day.
// n name, len sixteenths in a bar, speed, sc scale, d drum (D low, T high, t soft), g where the melody leans, i instrument, a second instrument, dr drone
const NATIONS=[
["Bulgaria",14,132,[0,1,4,5,7,8,10],"D..tT..tT.t.t.",[0,4,8],"reed","str",1],["Tanzania",16,108,[0,2,3,5,7,8,11],"D.t.T..tD.D.T.t.",[0,6,10],"str","flu",0],
["India",16,104,[0,1,4,5,7,8,11],"D.ttT.t.D.t.TtT.",[0,4,8,12],"str","flu",1],["Japan",16,88,[0,2,3,7,8],"D...t...D.D.T...",[0,6,12],"str","flu",0],
["Ireland",12,116,[0,2,3,5,7,9,10],"D.tT.tD.tT.t",[0,3,6,9],"flu","str",0],["Egypt",16,104,[0,1,4,5,7,8,10],"D.T.t.T.D.t.T.t.",[0,4,8,12],"flu","str",0],
["Turkey",18,126,[0,1,4,5,7,8,10],"D.t.T.t.D.t.T.T.t.",[0,4,8,12],"reed","str",0],["Greece",14,118,[0,2,4,5,7,9,10],"D..t.tT.t.T.t.",[0,6,10],"str","reed",0],
["Mali",12,112,[0,2,4,5,7,9,11],"D.tTt.D.tTtt",[0,3,6,9],"str","flu",0],["Ghana",12,122,[0,2,4,7,9],"D.T.tDT.t.Tt",[0,4,7],"bell","flu",0],
["Cuba",16,104,[0,2,3,5,7,8,11],"T..T..T.D.T.T.D.",[0,3,6,10,12],"str","flu",0],["Brazil",16,112,[0,2,4,6,7,9,10],"D..D..T.D..D..T.",[0,3,6,8],"flu","str",0],
["Argentina",12,110,[0,2,3,5,7,9,10],"D.T.T.D..T..",[0,4,6,9],"str","flu",0],["Peru",16,106,[0,3,5,7,10],"D...T.t.D...T.t.",[0,4,6,8],"flu","str",0],
["Mexico",12,120,[0,2,4,5,7,9,11],"D..T..D.T.T.",[0,3,6,8],"str","reed",0],["Spain",12,118,[0,1,4,5,7,8,10],"D.tT.tT.T.T.",[0,3,6,8,10],"str","str",0],
["China",16,92,[0,2,4,7,9],"D...t.t.T...t.t.",[0,4,8,14],"str","flu",0],["Mongolia",12,124,[0,2,4,7,9],"D.tD.tD.tT.t",[0,3,6,9],"reed","str",1],
["Indonesia",16,96,[0,1,3,7,8],"D...t...T...t...",[0,4,8,12],"bell","flu",0],["Iran",12,112,[0,1,4,5,7,8,10],"D..t.tT..t.t",[0,3,6,10],"str","flu",0],
["Armenia",12,92,[0,1,4,5,7,8,10],"D.t...T.t.t.",[0,4,6],"reed","str",1],["Georgia",12,112,[0,2,3,5,7,9,10],"D.tT.tD.TT..",[0,3,6],"flu","str",1],
["Hungary",16,120,[0,2,3,6,7,8,11],"D.t.T.t.D.t.T.tt",[0,4,6,8,12],"reed","str",0],["Romania",16,124,[0,2,3,6,7,9,10],"D.tTt.T.D.tTt.T.",[0,3,6,8,12],"flu","str",0],
["Serbia",16,126,[0,2,3,5,7,8,10],"D..tT.t.D..tT.t.",[0,3,8,12],"reed","str",0],["Scotland",16,112,[0,2,4,5,7,9,10],"D.ttT.ttD.ttT.tt",[0,4,8,12],"reed","reed",1],
["Sweden",12,104,[0,2,3,5,7,9,10],"D...T..tT...",[0,4,8],"reed","str",0],["Ethiopia",12,116,[0,2,4,7,9],"D.tT.tD.DT.t",[0,3,6,10],"str","flu",0],
["Morocco",12,114,[0,3,5,7,10],"T.TT.TT.TT.T",[0,3,6,9],"str","str",0],["Zimbabwe",12,116,[0,2,4,5,7,9,10],"t.Tt.Tt.Tt.T",[0,2,5,6,8,11],"bell","bell",0],
["Colombia",16,100,[0,2,3,5,7,8,10],"D.TtD.TtD.TtD.Tt",[0,3,6,10],"flu","reed",0],["Korea",12,104,[0,2,5,7,9],"D..T.tD.TT..",[0,3,6,8],"str","flu",0],
["Italy",12,126,[0,2,3,5,7,8,11],"D.tTttD.tTtt",[0,3,6,9],"reed","str",0],["Poland",12,112,[0,2,4,6,7,9,11],"D...T...T.t.",[0,4,6,8],"reed","str",0],
["Ukraine",16,122,[0,2,3,6,7,9,10],"D.t.T.t.D.ttT.t.",[0,4,8,10],"str","flu",0],["Portugal",16,98,[0,2,3,5,7,8,11],"D.....T.D...T...",[0,6,8,12],"str","str",0]
].map(([n,len,speed,sc,d,g,i,a,dr])=>({n,len,speed,sc,d,g,i,a,dr}));
const HOUR=36e5, WORLD_HOUR=18, zone=ms=>new Date(ms).getTimezoneOffset()*6e4;
const nationAt=ms=>NATIONS[((Math.floor((ms-zone(ms))/864e5)-20816)%NATIONS.length+NATIONS.length)%NATIONS.length];
const styleAt=(ms,order)=>{const t=Math.floor(ms/HOUR)*HOUR;return Math.floor((t-zone(t))/HOUR)%24===WORLD_HOUR?'world':order(new Date(t).getUTCHours())};
const styleName=(style,ms)=>style==='world'?'Music of '+nationAt(ms).n:STYLES[style].n;
const danceName=ms=>{const N=nationAt(ms),d=DANCES[N.n];return d?d[Math.floor(ms%HOUR/9e5)].t:''};

// DJ Gaia. Every sound except the voice phrases is calculated here; no recordings of other people.
// The same hour, style and taste always give the same music, so everyone on air hears the same thing.
const BARS=96, MIX=16, STEP=BARS-MIX;     // a track is 96 bars; its last 16 are mixed into the next one
// The hour is told in five chapters of 12 minutes. Each one gives the same style another feeling; the last is the peak of the hour.
const CHAPTER=720,FEELS={roots:['pure',{}],deep:['deep',{dark:18,echo:14,melody:-8,perc:10}],melodic:['melodic',{melody:28,dark:-18,echo:8}],raw:['raw',{perc:25,drums:14,bass:10,echo:-10}],peak:['peak',{drums:16,bass:14,melody:18,perc:16,dark:-14}]};
const feelAt=(key,sec)=>{const r=rng(hash(key+'feel')),m=['deep','melodic','raw'];for(let i=2;i>0;i--){const j=Math.floor(r()*(i+1));[m[i],m[j]]=[m[j],m[i]]}return['roots',...m,'peak'][Math.min(4,Math.max(0,Math.floor(sec/CHAPTER)))]};
const colour=(p,style,feel)=>{const q={...p,feel,style},[,d]=FEELS[feel];for(const k in d)q[k]=Math.min(100,Math.max(0,p[k]+d[k]));if(feel==='deep'){q.vary=1}if(feel==='raw')q.vary=2;if(feel==='melodic')q.vary=3;return q};
// Where the peaks fall inside a track; every track has three or four, never the same way twice in a row
const FORMS=[[24,48,64],[32,48,72],[24,40,64],[24,40,56,72],[32,56,72],[24,48,68]];
const where=(t,b)=>{const D=t.drops,i=D.findIndex(d=>d>b),nd=i<0?null:D[i],pd=i<0?D.length-1:i-1,len=i===0?8:4,build=nd!==null&&nd-b<=len&&b<STEP,since=pd<0?-1:b-D[pd];
  return{S:b>=STEP?5:build?1:pd<0?0:since<16?2:4,up:!build&&pd>=0&&b<STEP,still:build&&nd-b<=(i===0?2:1),nd,len,left:nd===null?99:nd-b,pd,since,kind:pd<0?null:t.dk[pd]}};
const part=b=>b<32?0:b<40?1:b<64?2:b<68?3:b<STEP?4:5, tight=b=>b===38||b===39||b===66||b===67;
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
const STYLES={
  minimal:{n:'Minimal',speed:126,bt:'sub',mood:'hypnotic',swing:35,dark:60},techhouse:{n:'Tech house',speed:127,bt:'donk',mood:'hypnotic',swing:35,dark:40},
  deep:{n:'Deep house',speed:122,bt:'round',mood:'warm',swing:45,dark:45},afro:{n:'Afro house',speed:121,bt:'log',mood:'warm',swing:25,dark:35},
  techno:{n:'Techno',speed:135,bt:'rumble',mood:'dark',swing:0,dark:75,grit:25},acid:{n:'Acid',speed:131,bt:'acid',mood:'dark',swing:10,dark:35,grit:20},
  progressive:{n:'Progressive house',speed:125,bt:'roll',mood:'warm',swing:10,dark:45},trance:{n:'Trance',speed:138,bt:'roll',mood:'happy',swing:0,dark:20},
  dnb:{n:'Drum and bass',speed:174,bt:'reese',mood:'dark',swing:0,dark:50},breaks:{n:'Breakbeat',speed:132,bt:'donk',mood:'dark',swing:20,dark:35},
  electro:{n:'Electro',speed:129,bt:'eight',mood:'dark',swing:0,dark:40},garage:{n:'UK garage',speed:132,bt:'organ',mood:'warm',swing:60,dark:30},
  world:{n:'Music of the world',speed:112,bt:'sub',swing:0,dark:30,mood:'warm',world:1}};
// The rhythm sheet of every style. This is what makes one style different from another, so the knobs cannot erase it.
// Each layer: [sound, patterns to choose from (1 to 9 is how hard), loudness, side, in which parts of the track: 0 groove 1 build 2 peak 4 cruise 5 way out]
// b bass: patterns and its notes; f = it follows the chords. h chords, l melody: [instrument, pattern, loudness, parts, octave]
const ALL='01245';
const SHEET={
  minimal:{pump:.5,k:['9...9...9...9...'],kd:.11,ch:0,song:.25,L:[['s:wood',['...5......4..7..','..6.....5....4..','......6..5....4.'],.42,.45,ALL],['s:wood2',['........3.....2.','.3........4.....'],.3,-.5,ALL],['s:shd|shu',['2.4.2.4.2.4.2.43'],.2,-.2,ALL],['hat',['..7...7...7...7.'],.13,-.1,ALL],['s:stick',['....6.......6...','....6.......6..4'],.4,0,'124'],['s:tumba',['..........5..4..','.......4......5.'],.34,.25,ALL],['s:cab',['7.......7.......'],.2,.5,'24']],
    b:{p:['8..5....6..4....8..5......7..4..','8.....5...8.4...8.....5...6...4.'],n:[[0,0,-2,0,3,0],[0,0,0,-5,0,-2]]},h:[['stab',['......7.........................','...........6....................','......7.............5...........'],.4,ALL,0],['pad',['5...............................'],.1,ALL,0]]},
  techhouse:{pump:.45,k:['9...9...9...9...'],kd:.15,ch:0,song:.35,L:[['s:clap1|clap2',['....9.......9...'],.5,0,ALL],['open',['..8...8...8...8.'],.2,.15,ALL],['s:hc1|hc2',['4.6.4.6.4.6.4.67','.5.5.5.5.5.5.565'],.26,-.25,ALL],['s:conga|quinto',['5..7..5.7..5.77.','..6..67...6..5.7','7..7.5..7..7.5.5'],.5,-.35,ALL],['s:bongoh',['.4..5..4.4..5..4','...5..4....5.4..'],.36,.45,'0124'],['s:cow',['..5..5....5..5..','......6...6..6..'],.2,.3,'24'],['s:tamb',['..5...5...5...5.'],.28,-.4,'24'],['s:guiro',['..............7.'],.26,.5,ALL]],
    b:{p:['..8.7.8...8.7.9.','..88..7...8..79.','..8..87...8..87.'],n:[[0,0,3,0,-2,0],[0,12,0,0,10,0]]},h:[['fmp',['......7..7......','..7...........7.','..7..5......7...'],.3,ALL,0],['pad',['5...............................'],.09,'0124',0]]},
  deep:{pump:.6,k:['7...7...7...7...'],kd:.17,ch:2,song:.6,L:[['s:stick',['....6..4....6...','....6.......6..4'],.42,.1,ALL],['s:hc2|hc1',['..6...6...6...65'],.24,-.2,ALL],['s:shd|shu',['4353435343534353'],.24,.35,ALL],['s:clap2',['....6.......6...'],.3,0,'24'],['s:conga',['......5...4.....','...........4..5.'],.3,-.4,ALL],['s:tamb',['....4.......4...'],.18,.4,'24']],
    b:{p:['8.....5.8..6....','8..5....6...5.7.','8.......7..5..6.'],n:[[0,0,7,0,10,0],[0,7,0,0,3,0]],f:1},h:[['fmp',['7..5....4..6....','7.....6...5.....','...6...5..6.....'],.38,ALL,0],['pad',['6...............................'],.17,ALL,0]],l:[['vib',.12,'01',1,.4],['sax',.13,'24',0,.24]]},
  afro:{pump:.8,k:['8...8...8...8...'],kd:.2,ch:1,song:.55,L:[['s:tumba',['8......6..8.6...','8..6......8..6..','8.......6.8..6..'],.62,.2,ALL],['s:conga|quinto',['..6.65..6.6.65.6','.6.6..65.6.6..65','6..65.6.6..65.66'],.55,-.35,ALL],['s:slap',['......7.......7.','....7......7....'],.45,-.2,'0124'],['s:bongoh|bongoh2',['.45..4.5..45.4..','4.5.4..54.5..4.5'],.4,.5,ALL],['s:bongol',['...5....5....5..','......5......5.5'],.4,.4,'124'],['s:shd|shu',['7454745474547454'],.17,-.1,ALL],['s:agoh|agol',['7..6..7...6.7...'],.15,.6,'24'],['s:clave',['7..7...7..7.7...'],.18,-.6,'0145'],['s:frame',['7...............................'],.5,0,ALL],['s:dar2|dar3',['............6.76','..........6.7676'],.34,.3,'24'],['s:cajon3',['....7.......7...'],.34,0,'24']],
    b:{p:['8..6..8...6.7...','8.....7..8..6.7.','8..8...6..8...6.'],n:[[0,0,-2,0,3,0],[0,0,7,0,-2,0]],f:1},h:[['pad',['6...............................'],.17,ALL,0],['fmp',['..7...5...7.....','7.....6....5....','...7..6.....5...'],.26,ALL,0]],l:[['bal',.46,ALL,0,.6],['kal',.36,'24',1,.5],['mar',.3,'014',-1,.35]]},
  techno:{pump:.4,k:['9...9...9...9...'],kd:.22,ch:0,song:.15,L:[['open',['..9...9...9...9.'],.22,.1,ALL],['hat',['5575557555755575'],.1,-.3,ALL],['s:anvil',['......6.........','...5......7.....','..........5..6..'],.2,.4,ALL],['s:brake',['..........6.....','.......5........'],.26,-.5,'24'],['clap',['....8.......8...'],.26,0,'2'],['s:ride',['7.7.7.7.7.7.7.7.'],.06,.3,'2'],['tom0',['..5..5....5..5..','.....5..5....5..'],.3,-.2,'04']],
    b:{p:['.678.678.678.678'],n:[[0,0,0]]},h:[['stab',['...7..6....5....','7..7..7..7..7...','..6....6..6.....'],.32,ALL,0],['pad',['5...............................'],.09,ALL,0]]},
  acid:{pump:.5,k:['9...9...9...9...'],kd:.16,ch:0,song:.2,L:[['clap',['....9.......9...'],.3,0,ALL],['open',['..8...8...8...8.'],.18,.15,'0245'],['hat',['7474747474747474'],.09,-.2,'24'],['s:tamb',['....5.......5..5'],.2,.4,'24'],['snare',['..............5.','.......4......55'],.2,.1,'4']],
    b:{p:['8686.8686.86.868','88.6888.68.8.866','8.868.888.68.886'],n:[[0,0,12,0,3,0,-2,12,0,10],[0,12,0,0,7,0,3,0,12,-2]]},h:[['stab',['......................7.........','...7......6.....'],.22,ALL,0],['pad',['5...............................'],.12,'0245',0]]},
  progressive:{pump:.42,k:['9...9...9...9...'],kd:.17,ch:1,song:.6,L:[['clap',['....8.......8...'],.26,0,'0124'],['s:hl|hc1',['..7...7...7...7.'],.2,.2,ALL],['s:shd|shu',['5363536353635363'],.2,-.35,ALL],['s:ride',['..6...6...6...6.'],.07,.3,'2'],['s:conga',['...4......4..5..'],.2,-.4,'04']],
    b:{p:['..7...7...7...7.','.777.777.777.777','..77..77..77..77'],n:[[0,0,0]],f:1},h:[['pad',['6...............................'],.17,ALL,0],['pno',['7.....6.....5...','7..6..6...5.....'],.3,'24',0]],l:[['arp',.17,'01245',1,.8],['hrp',.2,'04',1,.3]]},
  trance:{pump:.35,k:['9...9...9...9...'],kd:.16,ch:1,song:.6,L:[['clap',['....9.......9...'],.3,0,'0124'],['open',['..9...9...9...9.'],.2,.1,ALL],['hat',['5373537353735373'],.07,-.2,ALL],['s:ride',['7...7...7...7...'],.07,.3,'2']],
    b:{p:['.777.777.777.777'],n:[[0,0,0]],f:1},h:[['ssaw',['7.77.77.7.77.7.7','7..7..7.7..7..7.'],.26,'24',0],['pad',['6...............................'],.15,'015',0]],l:[['arp',.2,'0145',1,.9],['lead',.22,'2',1,.6],['pno',.26,'01',1,.45]]},
  dnb:{pump:.75,k:['9.........8.....','9..........8....','9.....6...8.....'],kd:.12,ch:3,half:1,song:.55,L:[['s:sn1|sn2',['....9.......9...'],.72,0,'01245'],['snare',['....7.......7...'],.26,0,'01245'],['s:sng',['.......4.3.....4','..3....4.3.4....'],.42,.1,'0245'],['s:hc1|hc2',['8.6.8.6.8.6.8.65','8.68..688.68..66'],.34,-.25,ALL],['s:ride',['7.7.7.7.7.7.7.7.'],.1,.35,'2'],['s:shd|shu',['.5.5.5.5.5.5.5.5'],.24,.4,'4'],['s:bongoh|bongol',['..5..4....5..4..'],.24,-.5,'04']],
    b:{p:['9...............7.....6.........','9.....7.........8.........6.....','9.........6.....9...6...........'],n:[[0,0,0,3],[0,-2,0,0]],f:1},h:[['pad',['6...............................'],.24,ALL,0],['fmp',['7.........5.....................','7.....6.........5...............'],.24,ALL,0]],l:[['pno',.24,'014',1,.22],['hrp',.24,'24',1,.35]]},
  breaks:{pump:.75,k:['9.....5...9.....','9..9......9.....','9.........97....'],kd:.13,ch:1,song:.5,L:[['s:sn2|sn1',['....9..4.5..9...','....9.......9..5','....9..5.4..9.4.'],.66,0,ALL],['s:hc1|hc2',['7.5.7.5.7.557.5.','75.57.5575.57.55'],.36,-.3,ALL],['s:ho',['..............6.','......6.........'],.28,.2,ALL],['s:tamb',['....7.......7...'],.3,.35,'24'],['s:cow',['6..6..6...6.6...'],.18,.45,'2'],['s:conga|quinto',['...5..5....5..5.'],.3,-.5,'4']],
    b:{p:['8..8..6....8.5..','8.8....7..8..7..','8......88..7....'],n:[[0,0,10,0,-2,3],[0,12,0,7,0,-2]],f:1},h:[['pno',['7..7..7...7.....','..7..7..7..7....'],.38,ALL,0],['pad',['6...............................'],.17,ALL,0]]},
  electro:{pump:.8,k:['9.....9...9.....','9..9......9..9..','9.....9..9......'],kd:.3,ch:0,song:.35,L:[['snare',['....9.......9...'],.4,0,ALL],['clap',['....9.......9...'],.24,.1,'24'],['hat',['7474747477747474','7.747.747.747774'],.13,-.3,ALL],['open',['......8.........','..............8.'],.16,.2,ALL],['s:cow',['..6..6..6...6.6.','6...6..6..6...6.'],.2,.45,'24'],['tom1',['............5.55'],.3,-.4,'04']],
    b:{p:['8.8.8.88.8.8.8.8','8..88.8.8..88.8.'],n:[[0,12,0,12,3,15,0,12],[0,0,12,0,10,0,12,3]]},h:[['pad',['6...............................'],.17,ALL,0]],l:[['blip',.17,'01245',1,.55]]},
  garage:{pump:.6,k:['9.........8.....','9.....5...8.....','9.........8..5..'],kd:.13,ch:2,song:1,L:[['s:sn2',['....9.......9...'],.5,0,ALL],['s:clap1',['....7.......7...'],.3,.1,ALL],['s:sng',['.......3.2.....3','..2....3.3......','.......4..2...2.'],.42,-.15,ALL],['s:stick',['...5......4..5..','.5.....5.....4..'],.42,.35,'01245'],['s:hc1|hc2',['..8..58...8..5.7','..8.5.8..58...85','.58...8.5.8..58.'],.42,-.25,ALL],['s:ho',['..............7.','......6.......7.'],.2,.2,ALL],['s:shd|shu',['..5...5...5...5.'],.2,.45,'24'],['s:wood2',['.....4.....5....'],.22,-.5,'024']],
    b:{p:['8..6....8.7..6..','8.....7.8..7....','..8..7..8.....78','8..7..8.....7.6.'],n:[[0,0,7,10,0],[0,12,0,7,10],[0,0,3,0,-2]],f:1},h:[['org',['...8..6.....7...','..8...7..8......','...7..8...7..7..'],.34,ALL,0],['pad',['6...............................'],.1,'0134',0]],l:[['vib',.16,'04',1,.25]]}};
const TINT={minimal:[1.15,.75],techhouse:[1,1.1],deep:[1.25,.6],afro:[1.1,.8],techno:[1.3,.7],acid:[.85,1.3],progressive:[1,1],trance:[.8,1.6],dnb:[1.25,1.25],breaks:[.85,1.2],electro:[1.2,1.5],garage:[.95,1.35]};
// chords by their place in the key: [step above the key note, its three or four tones]; every group is four chords, two bars each
const PROG=[[[[0,[0,3,7,10]],[0,[0,3,7,10]],[5,[0,3,7,10]],[0,[0,3,7,10]]],[[0,[0,3,7,10]],[0,[0,3,7,14]],[-2,[0,4,7]],[0,[0,3,7,10]]],[[0,[0,3,7,14]],[-4,[0,4,7,11]],[0,[0,3,7,10]],[-2,[0,4,7]]],[[0,[0,3,7,10]],[3,[0,4,7]],[0,[0,3,7,10]],[5,[0,4,7,10]]],[[0,[0,3,7,10]],[-5,[0,3,7,10]],[-4,[0,4,7,11]],[-2,[0,4,7]]],[[0,[0,3,7,10,14]],[0,[0,3,7,10]],[-4,[0,4,7,11]],[-5,[0,3,7,10]]],[[0,[0,3,7,10]],[5,[0,4,7,10]],[0,[0,3,7,10]],[-2,[0,4,7,9]]]],
  [[[0,[0,3,7]],[-4,[0,4,7]],[3,[0,4,7]],[-2,[0,4,7]]],[[0,[0,3,7]],[5,[0,3,7]],[-4,[0,4,7]],[-2,[0,4,7]]],[[-4,[0,4,7]],[-2,[0,4,7]],[0,[0,3,7]],[3,[0,4,7]]],[[0,[0,3,7]],[3,[0,4,7]],[5,[0,3,7]],[-4,[0,4,7]]],[[0,[0,3,7]],[-2,[0,4,7]],[-4,[0,4,7]],[-5,[0,3,7]]],[[5,[0,3,7]],[0,[0,3,7]],[-2,[0,4,7]],[3,[0,4,7]]],[[0,[0,3,7,10]],[-5,[0,3,7,10]],[-4,[0,4,7,11]],[3,[0,4,7]]],[[-4,[0,4,7,11]],[3,[0,4,7]],[-2,[0,4,7]],[5,[0,3,7,10]]]],
  [[[0,[0,3,7,10,14]],[5,[0,3,7,10]],[-2,[0,4,7,10]],[3,[0,4,7,11]]],[[-4,[0,4,7,11]],[-2,[0,4,7]],[0,[0,3,7,10]],[0,[0,3,7,10,14]]],[[5,[0,3,7,10,14]],[-2,[0,4,7,10,14]],[3,[0,4,7,11,14]],[0,[0,3,7,10,14]]],[[0,[0,3,7,10,14]],[3,[0,4,7,11,14]],[5,[0,3,7,10,14]],[-2,[0,5,7,10]]],[[-4,[0,4,7,11,14]],[3,[0,4,7,11]],[-2,[0,4,7,9]],[0,[0,3,7,10,14]]],[[0,[0,3,7,10,14]],[-2,[0,3,7,10]],[-4,[0,4,7,11,14]],[-5,[0,4,7,10]]],[[-4,[0,4,7,11,14]],[-5,[0,3,7,10]],[0,[0,3,7,10,14]],[0,[0,3,7,10]]]],
  [[[0,[0,3,7,14]],[-4,[0,4,7,11]],[0,[0,3,7]],[-2,[0,4,7]]],[[-4,[0,4,7,11,14]],[0,[0,3,7,10,14]],[3,[0,4,7,11,14]],[-2,[0,5,7,10]]],[[0,[0,3,7,10,14]],[5,[0,3,7,10,14]],[-4,[0,4,7,11]],[-5,[0,3,7,10]]],[[0,[0,3,7,10,14]],[0,[0,3,7,10]],[-4,[0,4,7,11,14]],[3,[0,4,7,11,14]]],[[0,[0,3,7,10,14]],[3,[0,4,7,11]],[-2,[0,4,7,9]],[-4,[0,4,7,11,14]]]]];
const SING=PROG[1][0];
// THE BAND. Real drummers: phrases of four bars and fills of one bar from the Groove MIDI Dataset by Google Magenta (CC BY 4.0), with their own timing and touch.
// Each hit is four signs: place in sixteenths, what is struck, how late inside the sixteenth (tenths), how hard
const DRUMMERS={"funk":["0k050r061r832k943r873s894k955r957k037k957r959p629o899r87Br84Bx89Bp95Dr83Es63Fs03Fs61Fk86Fr86Hr83Js89Jr97Lr94Nk85Nr95Po99Pr97Rx99Rp95Sr04Ur03Vk95Vr96Xr93Yk94Zp82Zs99Zr99ak95bp72br95ck93dk86db97et99fp75fu79gk85hx69hp75ik75jp56ks44kx97lk58lh69px79ph78rh81tk75th82vo89xx99xp96zh92","0k060p040r091k761r893p753r893x994k875p625r796k546s947p637r798x799r689k69Bo79Bs79Ck79Ds04Ds52Dx79Ex79Fk79Fp73Ik71Jp95Kr08Kx09Lk05Lp93Lr98Nk06Ns03Ns62Nr99Np93Os93Pk96Pr99Rp85Rx99Rr99Tr89Vs02Vp73Vk87Vr89Xk77Xb87Zp76Zr89Zs89ak77bp64br75cs89dr67dk79eu84ft29fp65fu79gk87hp84hx89ix89jk66lp74lk89pk51qx19qh19rk16sh23tk16uh16wh12yx19yh19+h11","1o633p743s773h955h826s837h749k529o64Bp64Bs76Bh75Ds21Dk41Dh63Es72Fs11Fk41Fx67Gs42Gs92Hs42Hs68Is63Jx68Jp85Ks77Ls73Ms73Ns65Nx87Os73Ps65Qs57Rs58St55Tv55Uv56Vk63Vr68Zs97ah05bh82cs82dh74es83fk22fo65hp65hs76hh86jh83ks82lk72lh85nk72no85ps86pp84ph96rh84ss92th74us81vo76vk73xp64xs76xh87zh84-s02","0h090k082h092k064x194h195k075h926k967r217h948x999o999k99Bp85Cx09Dx09Dx99Fk99Gh09Jx99Jh99Lk05Lh93Mk95Nr21Nh94Px07Pk99Po99Rp94Ss09Sh19Vk81Wu09Wx09Yk07Yu09Ys09ak09av09as09bv09bk09bs19ck79cv89cs99ev79ek76es89fv59fx69hv59hk67hs69jv49jk48js49lk59pk51ph79px79qk95rh71tk06th99wh02yx09yh19-s03-s62","0k030h851h792k843x784k736h997k829h139k61Ah05Bk04Bs98Bo99Ds88Do88Fp62Fk84Gh98Hh96Ik84Js89Kk74Nt19Nk93Ph16Qh09Rk04Rv99Rs97Tk03Tv88Ts98Vk94Wr08Zk13Zx88bk13ch99dk72eh94fh77gk93hs79jx68jp76lk74nh03nh85ok94ps89qk93th09tk93vh13wh09xk13xo89xs98zk03zo89zs98-p73","0h080s731s121s781p722s743s773p754x775p545s776s747p527t948s939p449s83Ak64Bp42Bv67Cs58Dp56Ek81Fr98Fk94Hp41Ih04Jk23Jx97Ks43Kh84Lh94Ns04Nh93Os82Po86Pk85Ps93Rp75Rx98Sh83Tp74Th84Us93Vs33Vs72Vk94Wh07Xs02Xs92Yh03Zh03Zx96ah94bh93cs93dh93es73fs64fo78fk84hp75hx88ih93jh84ks82lk84lh85ms82ns83nh83oh73px86ph88rs02sh03ss84th84us62vs63vo76vk84xp64xx88xh97zs01zh85+s92-s23-k74","0r050s841k861r953x993r944s925s415r946s627s227s617r847k859r859k95Br95Bx99Er05Fs03Gr05Gs93Hk95Hr95Jr95Jx99Ls11Mr04Ns12Nk96Nr95Pk84Pr95Rx99Sr05Ts01Ur05Us92Vr94Wk41Ws82Xr84Xk94Zx99Zr95cr15ds02dk94er04fk95fr95hr95ix09kr04ks82lr94mx77nv89px89pr87rb82rp95ss83ts23tk89vr83xx99xr95ys91zr94-s01","0k410s821s311s611r853p843r993x994s625r946s917r147s417p817k937r999r979k93Ak51Bp94Cb09Cx09Cs53Er04Fx18Fp61Gr13Hs12Hk94Hs91Hb99Ik31Ik71Jp94Kr09Kx08Mr16Nx16Np82Nk93Nb98Ok31Ok51Pk74Pb95Qk21Rs03Rp94Rx99Ts07Tp72Tx89Vs22Vp51Vk73Wk11Xs03Xs81Xr86Zp85Zr99Zx98bp71br93ds13dp64dr84fx07fr87fk84gk31gk51hp89hx99hr98is42jr85ks86lk74lr87mk11ms84ns34nv89os73ps03px79qs88rp76rs83sx79tx59vp58vu59xk43xp59xx59yx79zk43zx59-k53","0h031h773k053x893h965h957k058h049k139k849o96Bp74Bx99Ch06Eh05Fk02Fk74Fh96Hs13Ih07Jk08Jx97Kh07Mh06Nk04Oh04Pk13Po97Qk08Rp74Sx09Sh17Ss27Uh06Vs21Vs61Vk96Wh04Xx26Yh04Zk35ax07ah15bs32ch06dk15eh04fk13fo98fk95hp64hx99ih05js11kh05ls03ls53lk99mh04ns02nh96pk05ph86px97rh86sk84th84uk93vk64vo78xp54xs89xh85zh96-s02","0k050h031h923k244s094h046h137k348h139k23Ak06Ao17Cp14Cx19Ch23Eh12Gk05Gh14Hh92Jk24Kx09Kh05Mh13Nk34Oh12Pk23Qk05Qo07Sx09Sp04Sh14Uh01Vk95Wh03Xh92Zk24ax09ah04ch13dk34eh02fk23gk05go16ip05ix09ih05kh02mk05mh04nh92pk24qx09qh04sh02tk24uh02vk03vk86vo98xp84xx99yh05zh92"],"soul":["0h821h763k843x895h236h047h248h068k149h229h94Bh22Bk74Bx99Dh12Dh96Fh26Gk04Gh06Hh11Hh99Jh21Kx09Kk04Lh15Mo06Ns33Ox09Op15Ps23Ps53Qx09Qp08Rs18Rx97Rp98Tt18Tv99Uk81Vk85Vr99Zp85as08bs12bb99dh11dr82dk93fh06fb89hp85hx99hk93is93jb99lh04lk94lr91nh05nb76pp75px89pk93rs02rb89th04tr82tk84vh05vb86xr15xp65xk63xx99zs02zr99-h14","0s721h583x773k745h685s637h027k647h738s939o79Bp54Bx89Bk83Dh78Ds84Fh04Fk74Fh74Gs82Hh69Jk83Jx88Lh88Ls84Nh12Nh83Nk93Ps12Ph89Rk94Sx09Sh18Ts42Uh08Vs32Vk94Wh09Xs11Xk83Xt99Ys93Zt89Zp84Zk94ax99bk73bs83ct97dk53dx69es99fu79fk73gt86hx77hk83is89jv79jk73kv94lk74lr79no87pp63px78pk84rh69rs65th02tk54th73us83vo69xp74xk83xx97zh79zs84-h12","0p040h021h231k312s412k522h543h983s975h336k516h547k827h969h239s81Ah44Ak52Bs78Bx99Cs42Du06Ds91Ev47Fp66Fk83Gk11Ih63Ko06Kx07Ls31Lh43Mk61Mh72Ok02Oo06Ph43Qs11Qs51Qk52Qh72Sx08Sh06Th43Uh62Uk71Wk02Wh06Xh43Yh63Zp92ax07ah06bs21bh32ch62ck71ek01eh06fh33gh52gk62hh95hx97js17jx39kt56lp76lk82nh12oh53pp91ph97px96rh33sk51sh63tk82th96us71vh23ws11wh53wk52xh97xs96zs13zs52+s14+h68-x15","0s080h190k222h044h194s186h046k047s987h999h85Ak04Bs98Bh99Cs34Dh95Ek04Fs87Fo98Fk95Hh93Jh99Js99Lh94Ns88Nh99Ph84Pk94Rs88Rh99Tk73Th93Vs76Vk75Vo89Xh73Zh79Zs78bk33bh64ds68do79dk84fk63fo73gs64hp45hx79ik02is58js55jk64lp36lk79ms41pp56ps88qr12rk45tp46ts78tb83vk54xp45xs89xb86zk54zb72-p46-s78","1h633k853h893x995h837s978h098k049h84Ak05Bs88Bh98Bk94Dk64Dh85Fk84Fs98Fh98Hk94Ih04Js98Jh97Kk14Lh95Lk94Ns88Nh89Nk95Pk21Ps75Qs35Qs97Rx79Tk45Vk59Vx89Zp66Zx88Zr89bk75br92dp55ds78dr98fk85gr02hp46hr88hs89jk64jr75lp45ls79lr88nk65nr76pp55pr69px88rr75rk74tp55tr77ts89vr76vk74xp66xx87xr89zb84zk84+r86-p76","0k030h061h933h883x894s525h937h838s919s319s519k739h83Bh98Bx99Dh93Ek91Fs01Fs61Fh86Fk83Gs51Hh83Jx98Jh98Lh93Ns41Nh83Os81Ps01Ph74Pk83Qk21Rx78Rh87Th84Uk81Vs51Vp61Vk73Vh75Ws91Xs51Xh73Zh87Zx88as33bh82dh73es81fs01fh74fk73hx88hh87jh93kk72ls41lh75lk73nh72ph98px98rh92to93vk73vh93xh97xx97ys61zh93+k81-s51","0k080h051h964x094h156h157s218h059s029k879h95Bx89Bh97Dh89Fk03Fs31Fk85Fh86Hh87Jx79Jh86Lh87Nh75Os91Ph75Pk88Rx89Rh87Ss33Ss71Th98Vk13Vk95Vh95Xh99ax08ah07ch15dx21eh04fs11fo96gk09hp74ix09ih07kh15lk23mk05mh05oh06px99qh06sh05ts11th94us91vk75vh84xx89xh86ys71zh75+k93"],"hip":["0k070p021o872o823x893o894o735p865h897s427p887t998s569x199x89Ap05Ax49Bt16Bu89Cs47Dx17Dt89Ev54Fk03Fr89Fk97Ho98Ik84Io92Jx99Ko08Ko91Mk04Mo08Mo92Oo09Ok93Po03Pk95Qo09Ro03Ss18So19Tk04To12Uo19Vk03Vo02Wk05Wo19Xo03Yo08Yk94Zo04ax08ao09ao84bh23bh57ck04co09co64do04do55dk94eo94go09hk14ho19is08io19kx09kr09kk04mk05oo06pk03po04px97qo09qo93rk94so08to02uo09uk93vo04vk94wo09xo03yx18yo19zo03zk14+o08+o93-k03","0k090o091k973s893o893p945k815h887k237k897h989h94Bs99Ch09Eh07Fk22Fk99Gh09Hk99Ho99Ko09Ks09Kp14Lk91Mh09Nk32Nk98Oh09Qh07Ss09Sh09Uh09Vk22Vp92Wk07Wh09Xk99Yo09ap14as19ah19bk91ch09dk32ek07eh09fh98is09io09jo99ls02ls52lk98lu99mp02mt67nx39np84ot09ou69pt16pp73px89pk84qt47ru09rp64rt79ss47tt07tp64tu79tk74ut35vs09vp54vt69wu47wt96xp54xk63xx69yt37zu05zp44zt79+v38+t97-k79","0k040h060h921h982h912k943x983h954h926h066k947h038h058k839h039h96Ak04Ah92Bx97Bh94Ck95Co95Dp84Eh03Ek83Eh91Fh95Fk96Gh91Hh95Ih92Jk04Ks09Kh06Lh03Mh16Nk14Nh12Oh16Pk02Ph02Qk05Qh06Rh03Rs99Sh06Tk06Th03Uh05Uk93Uh92Wh06Wk05Wh92Xh97Yk94Zh02Zh94Zs99ah93bh97ck94ch92dh96ek73eh92fk84fh95gs31gh82hk87hx98hh96jk84lk87px99ph98qh94rh95sh92sk94th95uk83uh82vk84vh85wh83xx88xh86yh83yk95zh86+h82+k93","0k070h091h041k912h093k053h134s094h094k215h146h077h067k158h099h059k249k98Bk97Dk95Es21Et21Gk09Js89Jh99Kh97Lh96Mk95Nh08Oh07Ph05Pk14Pk87Ph97Qh95Ss09Sh09Tk06Th05Uh06Vh06Vk24Vk97Wh06Xh06Yh09Zk05Zh15ax09ah09bh15ch07dh16dk15eh15fk24fk97hk99kk06ks21mk09ps99ph99rh01rh98tk05th06uh09vh02vk24vk97wh09xh04ys09yh09zk05zh06+h09-h06-k14"],"dance":["0r030k031b773p463x773k935b776s817r727k738s859b67Bp57Bx69Bk74Db76Es81Fp31Fk64Fr72Hb76Jp67Jx88Jr86Jk94Lb98Nk93Nr93Pb95Rp67Rx86Rk94Rr97Ub06Wk04Wr15Xb95Zp77Zr89Zx98Zk94ct73dv17dk85fs78hp87hs97is99lk87lo99pp82qx09qk14sh04th03uk03xx86yk04yx23","0r070k043p763x893r995r725k847p877r999r839s83Bx89Br99Bp96Dr83Fk83Fr89Fp94Hs85Hr87Jp78Js89Jr89Lp77Lr89Ms31Nu06Ns35Ns79Os89Pt78Qs65Rx79Rp77St79So71Tv78Uv85Vr96Wk04Zp77Zx99Zr98bk93dp95dr97fs93fr93ix09ip05ir19jr93lp85mk03mr09ns94or03pp96qx09qr09rk91sr09tx87to99vp84xs04xs89ys89zv89+v88","0p040r040k123x873p943r955k928r158p14As02Ar02Cx08Cr06Cp04Fp84Gr04Gk12Hr93Hs93Jp94Kx08Kr07Lr93Ms91Np84Nt96Os72Ps33Qs05Qx67Rs28Rs99Rp95Ss57Tu26Tu87Uv55Vv25Wr07Wk13as08ap04ar06bk92er06ep14gs03gr11hp94hx99ir07kr12lp84mk02mr05pp84px87pr97rk92tp85tr96vs73vv84xp75xx88xv87ys73yv84zv84zs83","0b041k543p553s793b775k435s537v587p657k749k54Bp64Bb74Bs89Bk83Ds63Dk64Fp75Fv88Fk84Hk64Hs94Jp65Jk73Jb79Js89Lk54Ls73Nk86Rp35Rs79Rh86Tk33Vh69Vs81Xh53Xk63Zx59Zh69bk43ds51dk54dh78fh71hx89hh97jh82ls01lk84lh99ns21nh82ok04qx09qh09sk02uk15uo18xp72yx18yh29zs91+h01","0k090h090h851h982k963h073x995h156h067h098k098h199h05Ah07Bk05Bh06Cs09Ch96Dk05Dh95Fh08Gk09Gh09Hh14Hh96Ik96Jh06Jx99Kh95Lh94Mh86Nk87Nh89Oh94Ph86Qk75Qh95Rs89Sk85Sh86Th84Uh97Vk98Vh99Xh04Xh85Yk85Zh07Zx99ah94bh86ch87dk86dh88eh94fh86gk75gh85hs79ik85ih85jh75kh89lk89lh99ms89np57nh89ok86ps05pp67ps99qs89rp57rt76st74tp45tk69tu76us67vp37vs59wk77wo81xp65xs89yo89zk88zs87+s99","0k020h051h814h074x175h826s917s217p827o839k839h81Bh97Bx97Dh82Es61Fs31Fk82Fh95Hh81Jh97Kx07Lh81Ms91Ns51Oh04Ok02Qh02Rh98Ss09Ss93Uh02Us91Vs51Wk02Ws11Wh14Ws61Xx91Xh91ah17as19as93ch03ds21dp72ds81eh12es11es51fs71fk83gh01hp71hh97ix09kh02lh96lk93nh81qh07qx06rs21sh02ts81tk92th95vh81xh97yx09ys91zh91","0k030h091s511h932k034x094h196k136h218h099s319h829k83Bs99Ch09Dh83Fs51Fk93Fh99Hs11Hh72Hk83Jx99Jh99Lh73Lk93Ns21Nh89Ps12Pk73Ph72Rx79Rh89Th73Tk81Vk74Vh79Xs21Xh63Xk63Zx69Zh79bh61bk73dh79fh82fk83hx89hh89jk72jh82ks92lk84lo89ms93no93os89pp53px99rk43tp85tk95yx09yh19zk83"],"afro":["0k080h011h892o993p633x995h846h896k848h649k699h76Ao75Bp42Bs59Ck65Ch74Dh63Eh74Fk78Fh72Hh79Io89Jk51Jp53Jx79Lh74Mk75Mh87Oh75Pk69Ph79Rp62Rx79Sh84Sk85Th64Uh79Vp52Vk79Wt76Xt19Xp64Xx79Yk67Zp64Zt89as46bs29bp75bx99cs64dt25dp85et09ek14es74fs37fs79gp05gs29hs26ip05it09ik32it88ju49jk61jp95ks09kk31mr19mk19no97np93oh87pk04px89pp94rp52rh76sk73sh79th71vh79vk78xp52xx79yk74zh73+h84","0k090h091k992o094p044s095k996h077h097k068s979k99Ah09Bs98Dk09Dh19Es94Fs14Fk99Fh99Ik09Io09Kp04Ks09Mk09Mh07Nk06Nh19Os98Ps33Pk99Ph98Qh99Qk96Rp82Rx98Th08Tk14Uk09Uo09Wr19Wk19Yr19Yk19ap04as19ar19ck09cr07dk05dr18dp84es96fk99gr09hp74hs89ik97jr09jp73ks94ls13lk89lr89no99nk99or09qs09qr09sk19sr19tk15tr27tp95vs08wk09wb19xp94ys09zk17zr29zp93-s03-s61","0p050s010k040h141h022k042h073h024x074k044h065h036h066k047h087x048k048h028h939k949h97Bt23Bt54Bk94Dt37Dk84Et68Fk84Gh83Hk84Hh84Ih82Jx86Jh86Jk84Kh92Lh84Lk84Mh89Ms93Nh35Nk74Oh44Oh85Pk84Ph94Qh94Rx97Rk94Rh94Th02Th92Uk04Uo99Vp85Vk94Wh03Xh01Xk94Xh95Yh92ak04ax07ah05bh13bh93ck04ch99dh46dk93eh47eh88fh93fk94gh87hp85hx97ik04ih04jh01kk03kh03lo08lp93mh02mk04nh02oh09ok03ph02qs07qk04qh09rh04sk03sh45sh87th92uk04uh99wh01wk03wh95yx15yk14yh19zh04+h06+k04-h09","0h821h692h923s753k743h744h925h776h837k747h838h919h79Bh01Bt65Bh77Bk84Ch92Dt75Dh89Eh83Et95Fk74Fh82Gh81Hh78Ih93Js75Jh74Jk84Kh92Lh88Ms95Mh94Nk84Oh02Ph13Ph99Rh02Rs85Rk94Rh94Th13Th95Vs04Vh07Vh93Vk94Xh02Xh98Zh02Zk94Zs94ah13bh02bh98dh03dk94eh03fh03gh08hh22hs95hk94ih06jh12jh96ls01lh03ls51lh94lk94nh02nh86ph03px85pk84ph94qh92rh86ts02ts61tk84vk84vr91vs94xx86zp95","0h061s011h982k934x265h195s916h937s117h978s919s819h83Ak63Ah87Bs81Ch69Dk74Eh63Fh75Gs41Hh69Ik43Jx66Kh69Mh65Ms71Nh78Os62Ps62Ph74Qk63Qo76Rp33Rs61So67Sk73Tp55Ts71Uh73Vh76Ws61Xh77Xs81Yk73Zx95ah99ch95cs91dh97es81fh84fs81gk73go85hp64hs71io88ik93jp75js81kh84ks91lh87lk93ms91nh74ns81oh74ok83ps85qh94rh87ss84tp64ts83us83vp53vt74wt75xp44yv68zp36zv57-k64-r78","0k031s122b582k633s834s935b246r597x979b17As53Bb99Cp09Ds43Ek52Eb65Es62Fb99Gk02Hs22Ir69Ik73Jk21Kx18Lt05Lp53Ls84Ms78Ox19Pu14Pp53Ps94Qs79Rp42Rx99Su95Tx75Up14Us49Vp62Vk94Xk01Yk53Yb59ar94cr25dx89fb26gs53hp97hr99js34kk51kr55lb99lp92mk02ns23or59ok53pk11ps93qu84rs77ss68tp56us15vv39vp86wt57xs89yp29zx19zs82+u37+x82-p52-k63","0b030p050s821s731r822k752b823p644b824k865r826x877p748r048s829b84Ak75Bx88Bp84Cb85Dp62Ds72Er73Es81Fb84Fp84Gs72Hs63Hr63Ir74Ik75Jp64Js82Kr74Kk87Ls62Mr72Np65Nr84Nv82Ns81Os62Pp52Pr78Qk55Rp64Rx77Sr79Ts62Us61Ur72Vp65Vb73Ws52Xs52Xr72Yk65Yb74Zp45Zs71ab63ak76bs52cb62dp55db74es71fb74gk55hp75hx89ir85js82kr73lp74lb74mx67nb82ok75ob83pp54ps82qr82qk86rb82sx98tp65ub03ut83vp41vt97wk66xp75xv89yx89-k76"],"latin":["0v091p041v293p653s796h547h737x849k259h33Ah61Bh95Bx95Dh32Eh53Fh84Fx85Hk14Hh13Ih43Jx85Jh85Lh13Mh44Nx84Nh83Pk14Ph23Qh53Rx85Rh84Th23Tk24Uh54Vt88Vh85Xk04Xh24Yh43Zx55Zh74bh03cp15ch33dh74dx75fh13fk14gh43hx85hh84jh23kh44lh85lx94mh54nh24nk34oh63px95qh06rh43sh64ux05uh04vk24vh34wh53xx96yh05zh34+p66+o65","0x030r031p051k141r132r523p643x953r945r226p346r537x757r938p949k049r24Bs67Et37Gp85Gv99Jp53Jx67Jr63Mp14Mr53Nx74Nr93Pp24Pk24Pr32Qr62Rp93Rx96Rr94Tr22Up44Ur63Vx95Vr94Xp34Xr33Xk34Yr52Zp94ax05ar14br42cp44cr64dx95er04fp03fk14fr33gr52hp84hx97kp42kt45np14nv16px97pk94pr94sp53sr62tx83ur03vp22vk34vr32wr72xp94yx15yr23zr42+p65+r83","0k110s740p821b632k733p663b753x885r655s765p766x767p757r768x699p469r65Ak43Bp66Br87Bx88Cs71Dk53Dr73Ek01Ex69Fp56Fb68Gx58Hp23Hr64Ik73Jp67Jr89Jx87Lr76Ls86Mx85Np66Nr76Ox79Pp34Pr64Qk73Rp67Rr87Rx88Tp12Tv76Uv26Uv87Vv28Vp89Vk84Vr98Wk31Yr14Zk03Zp67Zx98Zr98cr04cx78dp32dr85ex69fs32fr75gk73hk21hp66hr87hx99jp31jr94kx97lp76lr94mx88np43nr85ok73pp76px89pr97qs73rk73rr84sk21so86tp13tr85ux78vr76wk63xk01xp57xr87xx89zp56zv66+v26+v77-v28","0s010k710x813p773x964r064s815r945k926s116k416s717s117s517p938r048k238k61Ax06Ar07Bp96Er05Ek12Ek51Fp93Gr15Gs15Gk22Gk61Jp86Jx95Jr95Lk92Mr03Mk31Np83Nr95Ox05Ok12Ok51Qr02Rp76Rx96Sr05Ts41Tk92Tr93Uk31Vp78Vr94Wk03Wk51Xr06Xs04Yr45Zs55Zr76br05cr34dr84fs27gr77is05jr35ks64lv99ns14os55ps95rk33rk91su27tt65vv07ws36xs69zu76-p63-k64","0k030k931r642k723p653r883x985p625r846s847p667k737r858x869r74Ak82Bp65Bx78Br87Cs51Dp52Dr84Es83Fp66Fr76Fk92Gs52Hk03Hs41Hr74Ik82Jp67Jb89Jx86Lp64Lk63Lr75Ms73Nb66Np67Nk73Os43Os72Pk03Pr54Qk62Rp66Rb69Rx78Ss61Tp62Tr74Us72Vp75Vb76Vk82Ws73Wk92Xs11Xr75Yk82Zp64Zb87Zx87as62bp72br94cs93dp75db94dk93es62fk12fk51fr75hk12hp86hb99ix07jt95jp95kt45kt94lt35lp87lt97mt89np66nu83os87pu88pp99pk94qk61qs83rv88rk93ss73us05uk01vx08vs93wx99xp87xs99yk03ys92zk93+p16","0r074s094k144r198r398k35Cs39Cr39Ck44Gk45Gr49Ks39Kk35Kr39Ok35Or39Qr51Rr11Sk15Ss19Sr29Wk25Wr25Yr57Zx87Zp95br24cu46cr57fr35gx56hp85ir08jr24kv44lp62lk84lr87or59pp85px95rr25su55sr68vr38wx54xp75xb83zu06+v27-k74","0k090b091p761s892s822k963s123p763k813h813r894s885p755k856s767s457p868k098t199s189p76Ar33Bs05Bk15Bp95Cs95Ds64Dp95Ek27Eu29Fs25Gk29Go39Ip13Ix28Is92Jk14Js22Js61Ls07Lp62Lk85Ms77Nk89No99Os95Pp63Ps67Qs83Qk85Rs22Rh99Ss87Ts33Tk76Us85Vp64Vk89Vo99Xp74Xs89Ys52Yk95Zs12Zh89as76bk54cs76dk79dh89es76fp42fs66gk75gs84hs13hh69is77jk77ks84lp73lk79lo89ns89np85os84ok95ps22ph96qs87rk75ss87tk89to99us97vp74vs99xk06xs14xp71xs72yh19zs17zs63+k08-s04"],"fill":["0s022x072o084s035s145x997t197p558t069s149p859x99Bt08Bu95Cp07Cr85Dv89","0h020h921h522h232h853o595s646x897t698t879p529s66As89Bu79Cv85Dv79Do79","0p060s611s121x682k643t783h814s525s115v896s627p778s659s75Ak74Bv89Cx09","0s082s522t833v443k845x767p657s728s639s63At54Bt66Ct57Ch61","0s051k931o954s055o956k036s848p058s859s93At84Bt73Cv75Dx77","0p070s190s831s422s032s523s833p954s635s135s746s447s157s878x879t78At78Ah81Bt79Ck73Dv79","0p040t180h211t192v083v993p936t077t077p957t978k929v89Bp85Bs84Cx88","0p260x291s282u143t274v154p565u166k437k548p178v389s29As23Bs03Cp06Cx09Cs93Ds22Ex09Es98","0p060u041t072v062v943v873p964k535x695v796s637v657p868s529s029x69As69Bp56Bs63Ct76Du77Es63Fp46Fs65","0s031t833p823t945s737p847x879v63Bp74Bv75Dk92"]};
const B64='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+-',played=new Map(),phrase=x=>{let o=played.get(x);if(!o){o=[];for(let i=0;i<x.length;i+=4)(o[B64.indexOf(x[i])]??=[]).push([x[i+1],+x[i+2]/10,+x[i+3]/9]);played.set(x,o)}return o};
// Bass lines of two bars as a bass player thinks them: 0 root, 3 5 7 the tones of the chord, 8 the octave, 2 a step below, x a dead note, - hold
const RIFFS={funk:['0--x..0.7.8x..5.0--x..03.5.7x.8.','0.x0..5.x.7.8...0.x0..3.x.2.0x..','0-..x.0.8.7.5.3.0-..x.0..x3.5-7-'],disco:['0.8x0.8.0x8.0.8.0.8x0.8.5.8.7.8.','0-0.8.0.x.8.0.3.0-0.8.0.5-5.8.7x'],
  deep:['0---..7.8--.5...0---..3.5-..7...','0-.....0..8-..7.0-.....5..7-..2.','0---5---8---7-x-5---3---2---2---'],dub:['0-----..0-..5-..0-----......2-3-','0----...5-7-....0----...3-..2---'],
  brk:['0-..0-..5-8-....0-..0...7-5-3-2-','0---..8-..7-0-......0-8-..5-7..x','0-....0-..x...7-0-....3-..5-2...'],afro:['0-..5-0-..8-7-5-0-..5-0-..3-2-..','0..0..5-..7-8...0..0..5-..3-2..x','0-.x0.5-7-..8-..0-.x0.7-5-..3-..'],
  gar:['0-..8.x.0-7-....0-..8.x.5-..3-2-','..0-..8-x.7-..5-..0-..8-x.3-2..x','0--x..0-..8-7-..0--x..3-..5-8-..']};
// Rhythms for the hand that plays the chords, two bars
const COMP={soul:['7-....5.....6-..7-....5...4...6.','..6-....7-....5...6-....7-..5...'],chop:['7.35.37.5.37.35.7.35.37.5.3.7535','..7.35..7.35..7...7.35..7.353.75'],stab:['...7..6.......7....7..6...7..7..','7..7....7..7......7..7....7.7...'],
  high:['7.5.75.57.5.75.57.5.75.57.57.5.7','.7.57.5..7.57.5..7.57.5..75.75.5'],house:['7..7..7...7..7..7..7..7..7.7..7.','7..7..7..7..7.7...7..7..7..7.7..'],hold:['7...............7...............'],hit:['7...............................','............7..7................'],sparse:['......7..............6..........','..........6.....6............5..']};
const HORNS=['7.....7...7.....7.77............','..7..7....7.77....7...7.........','7.7.......7..7..7.7.....7-......','....7.......7.7.....7.......7777'];
// Who plays in every style. d: full = the drummer plays everything, top = the machine keeps the kick and the drummer plays the rest, spice = he joins in the middle of the track
// b: bass players (0 = the machine), r: what they play, c: chord players [instrument, rhythm, loudness, length], x: colours [instrument, line of long notes or horns], l: soloists
const CREW={minimal:{d:'spice',g:['latin','dance'],b:[0,'upb','frt'],r:['dub'],c:[['fmp','sparse',.36,5],['gmu','sparse',.5,1],['piz','sparse',.5,2],['org','sparse',.3,2]],x:[['ooh','line',.12],['ens','line',.1]],l:['kal','vib','mtr','clr']},
  techhouse:{d:'top',g:['latin','funk','dance'],b:['ebf','slp',0],r:['funk','disco'],c:[['clv','chop',.3,2],['gmu','chop',.5,1],['fmp','stab',.38,3],['rog','stab',.26,2]],x:[['brs','horns',.3],['sbr','horns',.24]],l:['flt','mtr','std','har']},
  deep:{d:'top',dv:.6,g:['dance','soul'],b:['upb','ebf','frt',0],r:['deep','disco'],c:[['fmp','soul',.44,6],['gcl','soul',.36,5],['clv','chop',.22,2],['rog','stab',.24,3]],x:[['ens','line',.16],['ooh','line',.14]],l:['sax','flt','mtr','gcl','vib']},
  afro:{d:'top',g:['afro','latin'],b:['ebf','upb'],r:['afro'],c:[['gmu','high',.46,1],['gcl','high',.3,2],['fmp','soul',.34,5],['rog','stab',.24,2]],x:[['brs','horns',.3],['ooh','line',.14]],l:['bal','sax','kal','flt','std']},
  progressive:{d:'spice',g:['dance','latin'],b:[0,'frt'],r:0,c:[['bpn','house',.3,4],['gcl','high',.24,3],['ens','hold',.16,17]],x:[['ens','line',.17],['ooh','line',.14]],l:['vln','gcl','flt','hrp']},
  breaks:{d:'full',g:['funk','hip','soul'],b:['slp','ebf',0],r:['funk','brk'],c:[['bpn','house',.36,4],['clv','chop',.32,2],['gmu','chop',.5,1],['rog','stab',.3,3]],x:[['brs','horns',.32],['ens','line',.15]],l:['sax','har','ovg','clr']},
  electro:{d:'spice',g:['hip','funk'],b:[0,'sba'],r:0,c:[['sbr','stab',.26,2],['clv','chop',.26,2],['hit','hit',.34,6]],x:[['ens','line',.14],['sbr','horns',.22]],l:['std','flt','ovg']},
  garage:{d:'top',g:['hip','soul','funk'],b:[0,'ebf','sba'],r:['gar'],c:[['org','stab',.36,2],['rog','stab',.28,2],['piz','stab',.46,2],['fmp','soul',.4,4]],x:[['ens','line',.16],['brs','horns',.24]],l:['vib','flt','std','gcl']},
  acid:{d:'none',g:['dance','funk'],b:[0],r:0,c:[['org','stab',.26,2],['hit','hit',.28,5],['bpn','house',.28,3]],x:[['ens','line',.13]],l:['std','flt']},
  trance:{d:'none',g:['dance'],b:[0],r:0,c:[['bpn','house',.32,4],['ens','hold',.16,17],['gcl','high',.24,3]],x:[['ens','line',.17],['ooh','line',.15]],l:['vln','flt','hrp']},
  techno:{d:'none',g:['latin','afro'],b:[0],r:0,c:[['hit','hit',.24,5],['sbr','stab',.2,1.5],['fmp','sparse',.3,4]],x:[['ooh','line',.12],['ens','line',.1]],l:['mtr','vib']},
  dnb:{d:'full',g:['funk','soul','hip'],b:[0,'upb','ebf'],r:['brk','dub'],c:[['fmp','soul',.34,6],['gcl','soul',.3,5],['rog','stab',.22,3],['ens','hold',.14,17]],x:[['ens','line',.17],['brs','horns',.24]],l:['flt','vln','sax','pno']}};
const SUST=new Set(['ens','brs','tbn','mtr','flt','rog','ooh','har','sbr','clr','vln','ovg','ebf','slp','upb','frt','sba']),LOWS=new Set(['ebf','slp','upb','frt','sba']);
const fold=(x,lo)=>((x-lo)%12+12)%12+lo;
// The band of one track: three parts, and at every peak the musicians, the bass line, the drummer's phrase and the chords change
function crew(style,Q,sung,pick,r,tune){const W=CREW[style],bag=(a,n)=>{const c=[...a],o=[];while(o.length<n){if(!c.length)c.push(...a);o.push(c.splice(Math.floor(r()*c.length),1)[0])}return o};
  const c=bag([null,...W.c],3),l=bag([null,...W.l],3),b=bag(W.b,3),g=pick(W.g),x=pick(W.x),P=bag(PROG[Q.ch],3),d=bag(DRUMMERS[g],3),kit=r()<.5?'sn1':'sn2';
  return{x,kit,crew:W,parts:[0,1,2].map(i=>({c:c[i],l:l[i],b:b[i],P:sung?(i===1?pick(PROG[1].slice(1)):SING):P[i],d:d[i],fill:[pick(DRUMMERS.fill),pick(DRUMMERS.fill)],riff:W.r&&(i||b[i]||r()<.5)?pick(RIFFS[pick(W.r)]):null,comp:c[i]?pick(COMP[c[i][1]]):null,horn:pick(HORNS),M:tune(.34+.1*i)}))}}
const ORDER=['minimal','techhouse','deep','afro','progressive','breaks','electro','garage','acid','trance','techno','dnb'];
const BASE={bass:60,drums:55,echo:45,melody:50,vocal:55,grit:0,perc:45,swing:0,voice:'all'};
const MOOD={dark:[[0,3,7],[0,3,7,10],[0,1,7]],hypnotic:[[0,3,7,10],[0,5,10],[0,7,12,15]],warm:[[0,3,7,10,14],[0,4,7,11],[0,3,7,10]],happy:[[0,4,7,12],[0,5,9,12],[0,4,7,11]]};
// Only known fields inside their limits are accepted, wherever the taste comes from
function taste(style,x={}){const s=STYLES[style],o={...BASE,...s};for(const k of['bass','drums','echo','melody','vocal','grit','perc','swing','dark'])if(Number.isFinite(x[k]))o[k]=Math.min(100,Math.max(0,Math.round(x[k])));
  if(Number.isFinite(x.speed))o.speed=Math.min(s.speed+15,Math.max(s.speed-15,Math.round(x.speed)));
  if(MOOD[x.mood])o.mood=x.mood;if(['all','whisper','talk','robot','choir',...KINDS].includes(x.voice))o.voice=x.voice;return o}

function plan(key,k,p){
  const r=rng(hash(key+'#'+k)),pick=a=>a[Math.floor(r()*a.length)];
  const kinds=KINDS.includes(p.voice)?[p.voice]:p.vocal>4?KINDS:[],h0=hash(key),kd=kinds.length?kinds[(h0+k)%kinds.length]:null;
  // languages take turns, and inside an hour no story of one kind comes back before the others have been told
  const tongue=p.style==='garage'?'en':['en','bg','en','sw','en','ga','en','bg','en','sux','sw','en','ga'][(h0+k*5)%13],all=kd?Object.keys(STORIES).filter(x=>STORIES[x][0]===kd):[],own=all.filter(x=>STORIES[x][1]===tongue),from=own.length?own:all.filter(x=>STORIES[x][1]==='en');
  const sid=kd&&r()*100<p.vocal+40?from[(hash(key+kd)+Math.floor(k/4)*3+k)%from.length]:null,story=sid?[...'abcd'].map(c=>sid+c):null;
  if(p.nation)return folkPlan(k,r,p.nation);
  const Q=SHEET[p.style],drops=FORMS[(hash(key+'form')+k*(1+hash(key)%5))%FORMS.length],bag=['slam','double','cut','tribal','half'];
  // a chorus: in the melodic styles more often, never the same one twice in a row; the track then moves to the chords the song needs
  const sl=SONGBOOK[p.style]||['one','higher'],sung=r()<Q.song*(p.vocal>4?.55+p.vocal/110:0)?sl[(hash(key+'s')+k)%sl.length]:null;
  const step=((hash(key)%12)+7*k)%12,key3=[1,5,9].map(x=>[Math.min((step-x+12)%12,(x-step+12)%12),x]).sort((a,b)=>a[0]-b[0])[0][1];
  const prog=sung?SING:pick(PROG[Q.ch]),take=a=>a[Math.floor(r()*a.length)];
  // a melody of two bars that answers itself: same rhythm, other ending
  const pent=[0,3,5,7,10,12,15],tune=(dense)=>{const on=[...Array(16).keys()].filter(i=>r()<dense*(i%4===0?1:i%2===0?.8:.55));let x=Math.floor(r()*4)+1;const A=(on.length?on:[0,6]).map(at=>{x=Math.max(0,Math.min(6,x+take([-2,-1,-1,1,1,2,0])));return[at,pent[x]]});const B=A.map(([at,n],i)=>[at+16,i>=A.length-2?take([0,7,3]):n]);const o=[...A,...B];return o.map(([at,n],i)=>[at,n,Math.min(8,(o[i+1]?.[0]??32)-at)])};
  const band=crew(p.style,Q,sung,pick,r,tune);
  return{k,style:p.style,Q,band,drops,dk:drops.map((_,i)=>i===drops.length-1?'slam':bag[(hash(key+'d')+k*3+i*2)%5]),calls:drops.map((_,i)=>i?CALLS[(hash(key+'c')+k*3+i)%CALLS.length]:null),
    root:43.65*2**(step/12),shift:((step-key3+18)%12)-6,key3,kick:p.style==='electro'?48:p.style==='dnb'||p.style==='breaks'?56:44+r()*4,kd:Q.kd,song:sung,story,prog,
    kp:take(Q.k),L:Q.L.map(l=>take(l[1])),bp:take(Q.b.p),bn:take(Q.b.n),H:(Q.h||[]).map(h=>take(h[1])),M:(Q.l||[]).map(l=>tune(l[4])),pf:[200,300,400,500],fm:1.5,seed:Math.floor(r()*1e9)};
}
// Every style sings its own songs; the folk choruses stay in the hour of their country
const SONGBOOK={garage:['higher','one','fire'],techhouse:['fire','one'],deep:['mother','one','higher','zemya'],afro:['dunia','upendo','fire','mother'],progressive:['one','higher','zemya','mother'],trance:['higher','one','gore','ceol'],breaks:['fire','gore','one'],electro:['fire','amaargi'],techno:['amaargi','fire'],minimal:['mother','fire'],acid:['fire','amaargi'],dnb:['higher','one','mother','gore']};
// Every recording a track needs, so that it can be fetched in time
const needs=t=>{const o=new Set();if(t.N){for(const i of folkKit(t.N))o.add(i);if(t.song)o.add('g_'+t.song+t.key3);return[...o]}for(const l of t.Q.L)if(l[0][1]===':')for(const i of l[0].slice(2).split('|'))o.add('s_'+i);o.add('s_crash');for(const h of[...(t.Q.h||[]),...(t.Q.l||[])])if(PITCHED[h[0]])for(const n of PITCHED[h[0]])o.add('n_'+n[0]);if(t.song)o.add('g_'+t.song+t.key3);const B=t.band;for(const i of['sng','stick','hc1','hc2','ho','ride','tmh','tmm','tml',B.kit])o.add('s_'+i);for(const i of[B.x[0],...B.parts.flatMap(q=>[q.c&&q.c[0],q.l,q.b])])if(i)for(const n of PITCHED[i])o.add('n_'+n[0]);return[...o]};
// A tune in the spirit of a country: its scale, its bar and its drum; the tune itself is new each time
function folkPlan(k,r,N){
  const pick=a=>a[Math.floor(r()*a.length)],S=N.sc.length,tone=i=>N.sc[((i%S)+S)%S]+12*Math.floor(i/S);
  const phrase=(from,to)=>{let x=from;const o=[];for(let b=0;b<2;b++)N.g.forEach((g,j)=>{const e=N.g[j+1]??N.len,cut=e-g>3&&r()<.65?[g,g+2*Math.floor((e-g)/4)]:[g];cut.forEach((c,q)=>{x+=pick([-2,-1,-1,0,1,1,2]);if(x<-1)x+=2;if(x>S+3)x-=3;o.push({at:b*N.len+c,d:(cut[q+1]??e)-c,x})})});o[o.length-1].x=to;return o};
  const A=phrase(pick([0,2,4]),2),A2=A.map(n=>({...n})),B=phrase(S,4),C=phrase(4,0);A2[A2.length-1].x=0;
  const step=[2,0,5,3][(k+N.seg)%4],own=OWN[N.n],key3=[1,5,9].map(x=>[Math.min((step-x+12)%12,(x-step+12)%12),x]).sort((a,b)=>a[0]-b[0])[0][1],sid=own&&k%2?Object.keys(STORIES).filter(x=>STORIES[x][1]===own.l):[];
  return{k,N,tone,song:own?own.songs[(k+N.seg)%own.songs.length]:null,story:sid.length?[...'abcd'].map(c=>sid[(k>>1)%sid.length]+c):null,key3,shift:((step-key3+18)%12)-6,form:[A,A2,A,A2,B,C,A,A2],root:43.65*2**(step/12),kd:.2,kick:45,pf:[200,300,400,500],fm:1.5,ch:[0,7],hook:[],seed:Math.floor(r()*1e9)};
}
// who plays in which country: lead, answer, accompaniment, low drum, high drum
const BAND={"Bulgaria":["gai","shk","stk","tup","frames"],"Tanzania":["dul","acc","gtr","tumba","quinto"],"India":["sit","shk","sit","dar1","dar2"],"Japan":["kot","shk","sha","tai","wood"],"Ireland":["rec","fid","gtr","frame","frames"],"Egypt":["shk","dul","dul","dar1","dar2"],"Turkey":["zur","dul","dul","tup","dar3"],"Greece":["dul","obo","gtr","dar1","dar3"],"Mali":["hrp","bal","hrp","tumba","slap"],"Ghana":["bal","kal","kal","tumba","quinto"],"Cuba":["gtr","tru","gtr","tumba","clave"],"Brazil":["acc","rec","gtr","tumba","tamb"],"Argentina":["tac","gtr","gtr","frame","cajon3"],"Peru":["pan","stk","stk","tup2","cajon3"],"Mexico":["tru","fid","gtr","cajon1","cajon3"],"Spain":["gtr","cho","gtr","cajon1","clap1"],"China":["kot","shk","kot","tai","wood"],"Mongolia":["fid","cho","stk","frame","frames"],"Indonesia":["bal","vib","bal","slitl","slith"],"Iran":["dul","shk","dul","frame","dar2"],"Armenia":["obo","stk","stk","frame","dar2"],"Georgia":["cho","stk","stk","frame","dar3"],"Hungary":["fid","dul","dul","tup2","tamb"],"Romania":["pan","fid","dul","tup2","tamb"],"Serbia":["tru","acc","acc","tup","frames"],"Scotland":["gai","fid","gtr","tup2","sng"],"Sweden":["fid","acc","fid","frame","tamb"],"Ethiopia":["stk","rec","stk","tumba","conga"],"Morocco":["stk","cho","stk","frame","clap1"],"Zimbabwe":["kal","mar","kal","tumba","shl"],"Colombia":["acc","rec","gtr","tumba","guiro"],"Korea":["kot","shk","kot","frame","slap"],"Italy":["acc","gai","gtr","frames","tamb"],"Poland":["fid","acc","acc","tup2","tamb"],"Ukraine":["hrp","fid","hrp","frame","tamb"],"Portugal":["gtr","cho","gtr","frame","stick"]};
// Bulgaria dances four dances in its hour: rachenitsa 7/8, pravo horo 6/8, paidushko 5/8, kopanitsa 11/8. The other countries play three moods of their own dance.
const DANCES={Bulgaria:[{len:14,speed:132,d:"D..tT..tT.t.t.",g:[0,4,8],t:'Rachenitsa, 7/8'},{len:12,speed:118,d:"D.tT.tD.tT.t",g:[0,3,6,9],t:'Pravo horo, 6/8'},{len:22,speed:138,d:"D..tT..tD..t.tT..tT..t",g:[0,4,8,14,18],t:'Kopanitsa, 11/8'},{len:10,speed:112,d:"D.t.T..tT.",g:[0,4,7],t:'Paidushko horo, 5/8'}]};
const OWN={Bulgaria:{songs:['bgdance','bgearth','bgdivine'],l:'bg'},Tanzania:{songs:['dunia','upendo'],l:'sw'},Ireland:{songs:['ceol'],l:'ga'}};
const danceAt=(N,g)=>({...N,...(DANCES[N.n]?DANCES[N.n][g%4]:{speed:Math.round(N.speed*[1,.88,1.08,1][g]),swap:g===1}),seg:g});
const inst=(N,w)=>BAND[N.n][w==='str'?2:(w===N.i?0:1)^(N.swap?1:0)],hand=N=>BAND[N.n].slice(3);
const folkKit=N=>[...hand(N).map(i=>'s_'+i),'s_dar3','s_crash','s_tup2',...new Set([...BAND[N.n].slice(0,3),'gtr',...(N.n==='Bulgaria'?['cho']:[])])].flatMap(i=>i.startsWith('s_')?[i]:PITCHED[i].map(n=>'n_'+n[0]));
function folkEvents(out,t,b,s,p,r,hi,first,y){
  const N=t.N,L=N.len,c=N.d[s],S=part(b),full=b>=16||first,push=1.3+.45*(S===2||S===4)+(S===3?-.1:0),[lowD,highD]=hand(N),turn=['gai','zur','tru'].includes(inst(N,N.i))&&(S===1||S===3),lead=inst(N,turn?N.a:N.i),ans=inst(N,turn?N.i:N.a),str=inst(N,'str'),bar=L*15/p.speed;
  // the chorus of the country: eight bars, sung in every second block; the instruments leave it room and answer between the lines
  const blocks=[24,40,56,72],f=t.song?blocks.find((q,i)=>b>=q&&b<q+8&&(i%2===0||t.k%2===0)):undefined,sings=f!==undefined;
  if(sings){const i=SONGS[t.song].u[t.key3].findIndex(u=>Math.floor(u[0]/16)===b-f&&Math.round((u[0]%16)*L/16)===s);if(i>=0)out.push(['sing',1.9,0,[t.song,t.key3,i,t.shift]])}
  if(t.story&&b<24){const at=[b===8&&s===0,b===12&&s===0,b===16&&s===0,b===20&&s===0].indexOf(true);if(at>=0)out.push(['voice',1.3,0,[t.story[at],9],at===3])}
  // the drums: heavy side and thin switch, with fills by hand every four bars and a pause before the dance opens up
  const stop=(b===39||b===67)&&s>=L-4;
  if(!stop){if(c==='D')out.push(['s',1.05*hi*push,-.08,[lowD]]);if(c==='T')out.push(['s',.6*hi*push,.2,[highD]]);if(c==='t'&&r()<.88)out.push(['s',.26*hi*push*(.6+.7*r()),.3,[highD]]);
    if((S===2||S===4)&&b%4===3&&s>=L-5)out.push(['s',.34*hi*push,s%2?-.3:.3,[s%2?highD:lowD]]);if((S===2||S===4)&&c==='.'&&r()<.3)out.push(['s',.13*hi,.35,[highD]])}
  if(s===0&&(b===40||b===68))out.push(['s',.4,.1,['crash']]);
  // the ground note of bagpipes and choirs
  if((N.dr||lead==='gai'||sings&&N.n==='Bulgaria')&&s===0&&b%2===0)out.push(['n',.07*hi,-.15,[N.n==='Bulgaria'||lead==='gai'?'gai':'obo',-12,L*2]]);
  // the choir of women that stands behind the Bulgarian dance: open fifths and seconds, held long
  if(N.n==='Bulgaria'&&s===0&&b%2===0&&full)for(const[j,n]of[[-.35,0],[.35,4],[0,[7,8,9,8][(b>>1)%4]]].entries())out.push(['n',(sings?.06:.13)*hi,n[0],['cho',t.tone(n[1])-12,L*2]]);
  if(N.g.includes(s)&&full&&!stop&&N.g.indexOf(s)%2===0)out.push(['n',.5*hi,0,['gtr',-36,5]]);
  if(N.g.includes(s))out.push(['n',.5*hi,-.3,[str,(N.g.indexOf(s)%2?t.tone(4):0)-24,6]]);
  else if(s%2===0&&b>=8&&r()<.5)out.push(['n',.24*hi,-.2,[str,t.tone([2,4,0][s%3])-12,3]]);
  if(full&&!stop){const q=t.form[(b>>1)%8].find(n=>n.at===(b%2)*L+s);
    if(q&&b>=(first?4:16)){const v={gai:.27,zur:.3,fid:.46,acc:.4,tac:.42,pan:.5,shk:.5,sit:.55,kot:.6,sha:.55,dul:.55,gtr:.62,cho:.42,obo:.46,tru:.42},vol=i=>v[i]||.55,quiet=sings?.32:t.story&&b<24?.5:1;
      // ornaments, as folk players do: a quick note from above before the long ones, sometimes a mordent
      const orn=q.d>=3&&r()<.55;if(orn)out.push(['n',vol(lead)*.7*hi*push*quiet,.12,[lead,t.tone(q.x+1),.45]]);
      out.push(['n',vol(lead)*hi*push*quiet,.12,[lead,t.tone(q.x),q.d-(orn?.45:0),orn?.45:0]]);
      if(b>=32&&!sings)out.push(['n',vol(ans)*.62*hi,-.4,[ans,b%16>=8?t.tone(q.x+2):t.tone(q.x),q.d]])}}
  if(b===2&&s===0&&(first||t.k%4===0))out.push(['voice',1.35,0,['world_'+N.n.toLowerCase(),9]]);
  return out;
}
// What sounds on one sixteenth note: [sound, volume, side, extra]
function events(t,b,s,p,first,last){
  const len=p.len||16,out=[],r=rng(t.seed+b*32+s),x=(b+s/len)/MIX,y=(b+s/len-STEP)/MIX,go=first||b>=MIX;
  const hi=(first||x>=1?1:Math.sin(x*Math.PI/2))*(y>0?Math.cos(y*Math.PI/2):1),low=(first||b>=8)&&b<STEP+8;
  if(last){if(s%2===0)out.push(['snare',.12+.02*s,0]);if(s%4===0)out.push(['kick',.8,0]);return out}      // one bar of build-up before a new style
  if(s===0&&b%16===0&&(first||b>=MIX)&&y<0)out.push(p.nation?['crash',.1,0]:['s',b?.18:.34,.1,['crash']]);
  if(p.nation)return folkEvents(out,t,b,s,p,r,hi,first,y);
  const W=where(t,b),{S,up,still}=W,bar=16*15/p.speed,big=p.feel==='peak'?1.15:1,gap=still&&W.left===1&&s>=14&&t.dk[t.drops.indexOf(W.nd)]==='cut';
  // the way into a peak: the kick stops for two bars, noise rises, the snare runs faster
  if(s===0&&W.left===4&&b<STEP)out.push(['riser',.42*big,0]);
  if(s===0&&W.since===0){out.push(['boom',.85*big,0]);out.push(['s',.5*big,.1,['crash']])}
  if(gap)return out;                                   // the trick of holding the breath: an eighth of silence before the hit
  if(still){const q=W.left===1;if(q?s%2===0||s>=8:s%4===0)out.push(['dnb','breaks','garage'].includes(t.style)?['s',.34+.014*(s+(q?16:0)),0,[s%4?'sng':'sn1']]:['clap',.3+.013*(s+(q?16:0)),0]);if(s%4===0&&(!q||s<8))out.push(['kick',.7,0]);if(s%4===2)out.push(['bass',.36,0,0,900+(q?500:0)])}
  const Q=t.Q,part1=String(S===3?4:S),hum=.85+.3*r(),at32=(b%2)*16+s,half=Q.half?2:1,V=t.drops[1]>b?0:t.drops[2]>b?1:2,G=t.band.parts[V],K=t.band.crew,PR=G.P,bare=b>=t.drops[1]+8&&b<t.drops[1]+16&&t.drops[2]-t.drops[1]>=16,C=PR[Math.floor(b/(2*half))%PR.length],roll=!still&&b%16===15&&t.seed%3!==0&&s>=8&&S!==1,out8=[S===0||S===4?((t.seed>>4)+(b>>3))%4:9][0],gone=g=>out8===g&&b%8>=4&&b%8<8&&b>=MIX&&b<STEP&&!still,hit=(pt,i=roll?8+s%2:s)=>{const c=pt[pt.length===32?at32:i];return c==='.'?0:+c/9};
  const kv=hit(t.kp);
  // every eight bars something different steps out for four bars and comes back: the bass, the drums on top or the percussion
  const full=K.d==='full',human=full||K.d==='top'||(K.d==='spice'&&V===1);
  if(low&&kv&&!full&&!roll&&!still&&!(b%8===7&&s>=14)&&!(W.kind==='half'&&W.since<4&&s>=8&&s<14))out.push(['kick',.85*kv,0]);
  if(low&&W.kind==='double'&&W.since>=0&&W.since<8&&Q.k[0][4]==='9'&&!full&&(s===6||s===14||(b%4===3&&s===10)))out.push(['kick',.5,0]);
  if(W.kind==='tribal'&&W.since>=0&&W.since<8&&!still&&'x..x..x.x..x.xx.'[s]==='x')out.push(['tom'+(s*7+b)%3,.3*hi,s%2?-.4:.4]);
  // the bass has its own rhythm in every style and leaves the last beat of eight bars open
  const drumsUp=(.55+.8*p.drums/100)*(bare?1.3:1)*big*hi;
  if(human&&!still){const fill=(b%8===7&&(full||b%16===15)&&b<STEP),src=phrase(fill?G.fill[(b>>4)&1]:G.d)[fill?s:(b%4)*16+s];
    if(src)for(const[c,late,v]of src){const top=!full;if(c==='k'){if(full&&low)out.push(['kick',.95*(.35+.65*v),0,undefined,undefined,late])}
      else if(c==='s'&&v>.5){if(full||fill&&s>=8)out.push(['s',.8*v*drumsUp,0,[t.band.kit],undefined,late])}
      else{const[f,a,q]={s:['sng',.62,-.1],x:['stick',.45,.3],h:[(s+b)%3?'hc1':'hc2',.4,-.3],p:['hc2',.22,-.3],o:['ho',.24,-.2],r:['ride',.13,.35],b:['ride',.18,.35],t:['tmh',.6,.35],u:['tmm',.6,.05],v:['tml',.65,-.35]}[c];out.push(['s',a*(.25+.75*v)*drumsUp*(top?K.d==='spice'?.6:K.dv||.8:1),q,[f],undefined,late])}}}
  // a bass player, when this part has one or a line written for him; under him the machine keeps only the deep note
  const line=G.riff&&(G.riff[at32]);if(line&&line!=='.'&&line!=='-'&&low&&!still&&!gone(1)&&!(b%8===7&&s>=14)){let n=1;while(G.riff[at32+n]==='-')n++;const dead=line==='x',c1=C[1],note=fold(C[0],-5)+({0:0,3:c1[1],5:c1[2],7:c1[3]>9&&c1[3]<12?c1[3]:10,8:12,2:-2,x:0}[line]),amp=(.2+.3*p.bass/100)*(at32%8===0?1:.86);
    if(!dead)out.push(['bass',amp*(G.b?.6:.95),0,note,500+(100-p.dark)*14]);if(G.b)out.push(['n',(dead?.3:1)*amp*(G.b==='upb'?1.9:1.6),0,[G.b,note-36,dead?.5:Math.max(n,1.6)]])}
  const bv=G.riff?0:hit(t.bp);if(low&&!still&&!roll&&!gone(1)&&bv&&!(b%8===7&&s>=12&&S!==2)){const n=t.bp.slice(0,t.bp.length===32?at32:s).replace(/\./g,'').length+(t.bp.length===16&&b%4===3?2:0),rootN=Q.b.f||t.song?C[0]:0;
    out.push(['bass',(.2+.3*p.bass/100)*(.55+.5*bv)*(p.bt==='acid'&&r()<.3?1.2:1),0,rootN+t.bn[n%t.bn.length],500+(100-p.dark)*18*(.5-.5*Math.cos(b*Math.PI/8))+(p.bt==='acid'?500:150)+(up?450:S===1?(W.len-W.left)*180:0)])}
  // drums and percussion of the style
  const d=(.55+.8*p.drums/100)*(up?1.12:1)*big,pc=.5+p.perc/75;
  const mute=full?/^(hat|open|snare|s:(hc|ho|hl|sn|ride))/:K.d==='top'?/^(hat|open|s:(hc|ho|hl|sng|ride))/:null;
  Q.L.forEach((l,i)=>{if(mute&&mute.test(l[0])&&!still)return;if(!l[4].includes(part1)||(still&&/^(clap|snare|open|s:clap|s:sn)/.test(l[0])))return;const q=hit(t.L[i]);if(!q)return;if(b<4&&!first&&i>1)return;if((gone(2)&&i%2===1)||(gone(3)&&i%2===0&&i>0))return;
    const drum=/^(hat|open|clap|snare|s:(hc|ho|hl|sn|clap|ride))/.test(l[0]),v=l[2]*(.35+.65*q)*hum*(drum?d:pc*big)*hi;if(l[0][1]===':'){const c=l[0].slice(2).split('|');out.push(['s',v,l[3],[c[c.length>1?(s+(s>>2)+b)%c.length:0]]])}else out.push([l[0],v,l[3],l[0]==='hat'?[s%3]:undefined])});
  if(b%8===7&&s>=12&&go&&!still&&!full)out.push(Q.L.some(l=>l[0].startsWith('s:sn'))?['s',.09*(s-9)*d*hi,.1,['sn2']]:Q.L.some(l=>l[0].startsWith('s:conga'))?['s',.11*(s-8)*hi,.2,[s%2?'quinto':'conga']]:['clap',.05*(s-10)*d*hi,.2]);
  // chords and melodies
  const mel=p.melody/50*hi*(t.song&&W.since>=0&&W.since<8?.6:1),bright=700+(100-p.dark)*32+900*(.5-.5*Math.cos(b*Math.PI/16))+(S===1?(W.len-W.left)*420:up?900:0);
  (bare?[]:Q.h||[]).forEach((h,i)=>{if(!h[3].includes(part1)||(h[0]!=='pad'&&G.c))return;const q=hit(t.H[i]);if(!q)return;const v=h[2]*mel*(.4+.6*q);if(h[0]==='pad'){if(b%2===0||half===2)out.push(['pad',v,0,[C[0],C[1].slice(0,4).join(),half===2?1:2],bright*.8])}else if(h[0]==='ssaw'||h[0]==='stab')out.push(['chord',v,.1,[C[0]+','+C[1].join(),bright*(h[0]==='ssaw'?1.7:1),h[0]]]);else C[1].slice(0,4).forEach((c,j)=>out.push(['n',v*(j?.7:1),(j-1.5)*.18,[h[0],C[0]+c+h[4]*12,h[0]==='org'?2:6]]))});
  if(G.c&&!bare&&!(still&&W.left===1)&&(S!==0||b>=8||!first)){const[ci,,cv,cl]=G.c,z=G.comp[at32];if(z!=='.'&&z!=='-'&&!gone(3)){const q=+z/9,up4=s%4===3||z<5;let ts=[...new Set(C[1].slice(-4).map(c=>fold(C[0]+c,-8)))].sort((a,b)=>a-b);if(ci==='gmu'||G.c[1]==='high')ts=G.c[1]==='high'?[ts[(s*3+(b%2)*5)%ts.length]+12]:ts.slice(-3);
    ts.forEach((c,j)=>out.push(['n',cv*mel*(.35+.65*q)*(ts.length>1?1:1.6),(j-1.5)*.2+(ci==='gmu'?.3:0),[ci,c+(ci==='ens'||ci==='gmu'?0:0),cl,.09*(up4?ts.length-1-j:j)]]))}}
  // colours: long lines of strings or voices, or horns that call while the soloist answers; strings run up into a peak
  const[xi,xk,xv]=t.band.x;if(!bare&&go){if(xk==='line'&&(S===2||S===4||S===1)&&(V||S===2)&&s===0){const ts=[...new Set(C[1].slice(-3).map(c=>fold(C[0]+c,2)))];ts.forEach((c,j)=>out.push(['n',xv*mel*(S===1?.8:1),(j-1)*.45,[xi,c,17]]))}
    if(xi==='ens'&&W.left===1&&b<STEP&&s>=2)out.push(['n',.2*mel*(.5+s/20),.3,['ens',[0,2,3,5,7,8,10,12,14,15,17,19,20,22,24,26][s-2],1.4]]);
    if(xk==='horns'&&(S===2||S===4)&&!still&&b%4<2&&(V||W.since>=8)&&!(t.song&&W.since<8)){const z=G.horn[at32];if(z!=='.'&&z!=='-'){const lg=G.horn[at32+1]==='-'?5:1.5;[...new Set(C[1].slice(0,4).map(c=>fold(C[0]+c,-2)))].forEach((c,j)=>out.push(['n',xv*mel*(.6+.05*z),(j-1.5)*.25,[xi,c,lg]]))}}}
  // the soloist of this part: two bars of question, two bars of answer, then he lets the others speak
  if(G.l&&!bare&&!still&&(S===2||S===4||S===0&&b>=8)&&(xk==='horns'?b%4>=2:b%8<6)&&!(t.song&&up&&W.since<8)){const m=G.M.find(x=>x[0]===at32),hi2=b%16>=8;if(m){const y=C[1].some(c=>(C[0]+c+24)%12===m[1]%12)||m[2]<2?m[1]:fold(C[0]+C[1][m[0]%C[1].length],m[1]-5),hg=['kal','vib','std'].includes(G.l)?12:0;
    out.push(['n',({sax:.3,flt:.34,mtr:.28,har:.28,ovg:.18,clr:.32,vln:.26,bal:.5,kal:.5,vib:.4,std:.42,gcl:.42,pno:.4,hrp:.4}[G.l]||.3)*mel*(.8+.35*r()),.28,[G.l,y+hg+(hi2&&y<8?12:0)-(y>14?12:0),Math.min(m[2],6)*.95]])}}
  (G.l||bare?[]:Q.l||[]).forEach((l,i)=>{if(!l[2].includes(part1)||(t.song&&up&&W.since<8))return;if(l[0]==='arp'){const c=C[1],j=(s*3+(b%2)*5)%(c.length*2);if((s+b)%8!==7)out.push(['pluck',l[1]*mel,r()-.5,[C[0]+c[j%c.length]+(j>=c.length?12:0),bright*1.3]]);return}
    const u=(b>>1)%4;if(u===3&&i)return;const m=t.M[i].find(x=>x[0]===at32);if(!m)return;const y=(Q.ch?(m[1]%12===0||C[1].some(c=>(C[0]+c+24)%12===m[1]%12)?m[1]:C[0]+C[1][m[0]%C[1].length]):m[1])+l[3]*12+(S===4&&u===2?12:0);
    if(l[0]==='lead')out.push(['lead',l[1]*mel,s%2?-.3:.3,[y,2600+(100-p.dark)*25]]);else if(l[0]==='blip')out.push(['pluck',l[1]*mel,s%2?-.5:.5,[y,3200]]);else out.push(['n',l[1]*mel*(.8+.4*r()),i%2?-.35:.3,[l[0],y,m[2]]])});
  // the chorus: it opens the first and the last peak and comes back, softer, in the cruise
  if(t.song){const len=8*half,D=t.drops,f=[D[0],D[D.length-1]].find(q=>b>=q&&b<q+len&&b<STEP)??(S===4&&(b-t.drops[0])%16<len?b-((b-t.drops[0])%16):null);if(f!==null&&f!==undefined&&!still&&V!==1){const pos=((b-f)*16+s)/half,i=SONGS[t.song].u[t.key3].findIndex(u=>u[0]===pos);if(i>=0)out.push(['sing',S===4?1.35:1.75,0,[t.song,t.key3,i,t.shift]])}}
  // the signature of garage: one sung word cut into short pieces and played like an instrument, a question of two bars and an answer
  if(t.style==='garage'&&t.song&&!still&&!gap&&y<0&&b>=(first?2:8)&&!(t.story&&up)){const D=t.drops,busy=D.some((q,i)=>(i===0||i===D.length-1)&&b>=q&&b<q+8)||(S===4&&(b-D[0])%16<8);
    if(!busy&&b%8<6){const cut=[['0..0..2...1.....','..0.0..2....1.1.'],['0.0...1..2......','...0..0.2...1...'],['..0..0....2.1...','0...0.1...2...0.']][(t.seed>>3)%3][b%2],c=cut[s];if(c!=='.'){const u=SONGS[t.song].u[t.key3],a=u.map((x,i)=>i).filter(i=>u[i][0]%16===0||i===0),i=a[((b>>3)+t.k)%a.length];out.push(['sing',1.15*hi,[-.25,.25,0][c],[t.song,t.key3,i,t.shift+[0,-5,7][c],c==='2'?.2:.13,.35]])}}}
  // the message: three lines on the way up, and the fourth lands exactly on the first peak; short calls lead into the others
  if(t.story){const d0=t.drops[0],at=[(d0-14)*16,(d0-10)*16,(d0-6)*16].concat(d0*16-Math.ceil(LINES[t.story[3]][1]/(bar/16))),i=at.indexOf(b*16+s);if(i>=0)out.push(['voice',1.35,0,[t.story[i],9],i===3])}
  if(W.left<=4&&W.pd>=0&&b<STEP&&hash(t.seed+'q'+W.nd)%100<p.vocal+15){const c=t.calls[W.pd+1];if(b*16+s===W.nd*16-Math.ceil(LINES[c][1]/(bar/16)))out.push(['voice',1.3,0,[c,9],true])}
  // between choruses: one sung word thrown into the echo, and in the machine styles a robot phrase
  if(go&&y<0&&!still&&W.since>=8&&b%8===6&&(s===8||s===11||s===14)&&hash(t.seed+'v'+(b>>3))%100<p.vocal){if(t.song){const u=SONGS[t.song].u[t.key3];out.push(['sing',.55,s===11?-.4:.4,[t.song,t.key3,(t.seed+(b>>3))%u.length,t.shift,.2]])}else if(['electro','techno','acid','techhouse','minimal'].includes(t.style)){const c=Object.keys(VOICES).filter(v=>VOICES[v].kind===(t.style==='minimal'?'whisper':t.style==='techhouse'?'talk':'robot'));out.push(['voice',.42,s===11?-.4:.4,[c[(t.seed+(b>>4))%c.length],.17]])}}
  return out;
}
function sounds(R,t,p){
  const r=rng(t.seed),T=2*Math.PI,store={};
  const make=(sec,f)=>{const n=Math.floor(sec*R),d=new Float32Array(n);for(let i=0;i<n;i++)d[i]=f(i/R)*Math.min(1,(n-i)/(.004*R));return d};
  const hiss=(dec,mix)=>{let a=0,c=0;return u=>{const w=r()*2-1;a+=mix*(w-a);const h=w-a;c+=mix*(h-c);return(h-c)*Math.exp(-u/dec)}},saw=v=>2*(v%1)-1;
  const tom=i=>make(.3,u=>Math.tanh(1.3*Math.sin(T*((78+i*34)*u+2*(1-Math.exp(-u/.04))))*Math.exp(-u/.1)));
  let ph=0,l=0,m=0,q=0;const dr=1.5+p.grit/35;
  const recipe={kick:()=>make(.42,u=>{ph+=(t.kick+150*Math.exp(-u/.018)+35*Math.exp(-u/.07))/R;return Math.tanh(dr*Math.sin(T*ph)*Math.exp(-u/t.kd)+(u<.006?.3*(1-u/.006)*Math.sin(T*2400*u):0))*Math.min(1,(.42-u)/.03)}),
    riser:()=>{const L=64*15/p.speed;let a=0,c=0;return make(L,u=>{const w=r()*2-1,z=u/L,m=.02+.6*z*z;a+=m*(w-a);c+=m*.35*(a-c);return(a-c)*(.15+z*z)*2.2+.12*z*z*Math.sin(T*(200*u+500*u*u/L))})},
    boom:()=>make(1.3,u=>Math.tanh(1.6*Math.sin(T*(38*u+3*(1-Math.exp(-u/.08))))*Math.exp(-u/.38))),ride:()=>make(.3,hiss(.07,.55)),
    dum:()=>make(.5,u=>Math.tanh(1.5*Math.sin(T*(78*u+1.6*(1-Math.exp(-u/.03))))*Math.exp(-u/.13)+.15*(r()*2-1)*Math.exp(-u/.008))),
    tek:()=>{let a=0;return make(.12,u=>{const w=r()*2-1;a+=.35*(w-a);return .8*(w-a)*Math.exp(-u/.012)+.5*Math.sin(T*410*u)*Math.exp(-u/.025)})},
    hat:()=>make(.09,hiss(.014,.62)),open:()=>make(.28,hiss(.045,.6)),crash:()=>make(1.8,hiss(.5,.5)),
    clap:()=>make(.25,u=>{l+=.45*((r()*2-1)-l);m+=.12*(l-m);return 2*(l-m)*(u<.011?Math.exp(-u/.012):u<.023?Math.exp(-(u-.011)/.012):Math.exp(-(u-.023)/.07))}),
    snare:()=>make(.24,u=>{q+=.6*((r()*2-1)-q);return Math.tanh(1.6*(.7*Math.sin(T*(185*u+1.1*(1-Math.exp(-u/.02))))*Math.exp(-u/.05)+.8*q*Math.exp(-u/.08)))})};
  const perc=i=>make(.22,u=>Math.sin(T*t.pf[i]*u+2.2*Math.exp(-u/.02)*Math.sin(T*t.pf[i]*t.fm*u))*Math.exp(-u/.05));
  const bass=n=>{const f=t.root*2**(n/12),bt=p.bt,L={reese:1.5,rumble:.13,acid:.15,round:.5,log:.5,eight:.6,organ:.3,sub:.34}[bt]??.21,g=u=>Math.min(1,u/.005)*Math.min(1,(L-u)/.02);
    return make(L,bt==='log'?u=>Math.tanh(1.7*Math.sin(T*(f*u+1.1*(1-Math.exp(-u/.035))))*Math.exp(-u/.19)+.25*Math.sin(T*f*3.02*u)*Math.exp(-u/.03))*g(u):bt==='organ'?u=>.62*(Math.sin(T*f*u)+.55*Math.sin(2*T*f*u)+.38*Math.sin(3*T*f*u)+.16*Math.sin(4*T*f*u))*Math.exp(-u/.22)*g(u):bt==='round'?u=>Math.tanh(1.2*(Math.sin(T*f*u)+.28*Math.sin(2*T*f*u)*Math.exp(-u/.12)+.3*Math.exp(-u/.012)*Math.sin(T*f*5*u))*Math.exp(-u/.42))*g(u):bt==='eight'?u=>Math.tanh(1.5*(Math.sin(T*f*u)+.25*saw(f*2*u)*Math.exp(-u/.07))*Math.exp(-u/.16))*g(u):bt==='acid'?u=>.6*saw(2*f*u)*g(u):bt==='reese'?u=>(.24*(saw(2*f*.994*u)+saw(2*f*1.006*u+.3))+.75*Math.sin(T*f*u))*Math.exp(-u/1.1)*g(u):bt==='donk'?u=>Math.tanh(1.5*Math.sin(T*f*u+2.4*Math.exp(-u/.05)*Math.sin(T*f*2*u))*Math.exp(-u/.2))*g(u):bt==='roll'?u=>.7*(.6*saw(f*u)+.7*Math.sin(T*f*u))*Math.exp(-u/.16)*g(u):u=>Math.tanh(1.3*(Math.sin(T*f*u)+.35*Math.sin(2*T*f*u+.4)+.12*Math.sin(3*T*f*u))*Math.exp(-u/.28))*g(u))};
  const chord=(n,kind)=>{const[o,...c]=n.split(',').map(Number),big=kind==='ssaw',L=big?.42:.5,V=big?[.988,.994,1,1.006,1.012]:[.996,1.004],tones=big?[...c.slice(0,3),c[0]+12]:c.slice(0,3);return make(L,u=>{let x=0;for(const h of tones){const f=t.root*4*2**((o+h)/12);for(const z of V)x+=saw(f*z*u+h*.13+z*31)}return x*(big?.2:.6)*(big?Math.min(1,Math.max(0,(L-u)/.1))*Math.exp(-u/.5):Math.exp(-u/.1))*Math.min(1,u/.003)})};
  // a soft bed that lasts the whole chord
  const pad=(o,c,bars)=>{const L=bars*(p.len||16)*15/p.speed*1.06,h=c.split(',').map(Number),V=[.995,1,1.006];let z1=0,z2=0;return make(L,u=>{let x=0;for(const q of h){const f=t.root*4*2**((o+q)/12);for(const z of V)x+=saw(f*z*u+q*.21+z*17)}const a=.05+.045*Math.sin(Math.PI*u/L);z1+=a*(x-z1);z2+=a*(z1-z2);return z2*.55*Math.min(1,u/.35)*Math.min(1,(L-u)/.35)})};
  const pluck=n=>{const f=t.root*8*2**(n/12);return make(.3,u=>(saw(f*.997*u)+saw(f*1.003*u+.4))*Math.exp(-u/.09)*Math.min(1,u/.002))};
  const lead=n=>{const f=t.root*8*2**(n/12);return make(.42,u=>{let x=0;for(const z of[.991,.996,1,1.004,1.009])x+=saw(f*z*u+z*7);return x*.4*Math.exp(-u/.22)*Math.min(1,u/.004)})};
  // instruments for the world hour: plucked string, flute, reed, metal bars, drone
  const step=15/p.speed,string=(f,sec)=>{const n=Math.max(2,Math.floor(R/f)),d=Float32Array.from({length:n},()=>r()*2-1),rate=f*(n-.5)/R;for(let q=0;q<2;q++)for(let i=0;i<n;i++)d[i]=.5*(d[i]+d[(i+1)%n]);let i=0,pos=0,u0=0,u1=0;const next=()=>{const j=i%n,v=d[j];d[j]=.997*(.5*v+.5*d[(j+1)%n]);i++;return v};u0=next();u1=next();return make(sec,()=>{const v=u0+(u1-u0)*pos;pos+=rate;while(pos>=1){pos-=1;u0=u1;u1=next()}return v*1.6})};
  const env=(u,L,a,z)=>Math.min(1,u/a)*Math.min(1,Math.max(0,(L-u)/z));
  const folk={str:(n,d)=>string(t.root*8*2**(n/12),Math.min(1.6,step*d*1.8+.25)),strl:(n,d)=>string(t.root*2*2**(n/12),1),strm:(n,d)=>string(t.root*4*2**(n/12),.6),
    flu:(n,d)=>{const f=t.root*8*2**(n/12),L=step*d*.96+.05;let a=0;return make(L,u=>{const w=r()*2-1;a+=.2*(w-a);const v=.006*Math.min(1,u/.25)*Math.sin(T*5.2*u);return(Math.sin(T*f*u+v*f/5)+.22*Math.sin(2*T*f*u)+.07*Math.sin(3*T*f*u)+a*.25)*env(u,L,.03,.06)*.8})},
    reed:(n,d)=>{const f=t.root*8*2**(n/12),L=step*d*.98+.03;return make(L,u=>{const v=.02*Math.min(1,u/.2)*Math.sin(T*5.6*u)*f/300;let x=0;for(let h=1;h<9;h++)x+=Math.sin(h*T*f*u+h*v)*[0,.6,.9,.8,.45,.4,.25,.18,.1][h];return x*.45*env(u,L,.015,.03)})},
    bell:(n,d)=>{const f=t.root*8*2**(n/12);return make(1.1,u=>(Math.sin(T*f*u)*Math.exp(-u/.35)+.4*Math.sin(T*f*2.76*u)*Math.exp(-u/.12)+.2*Math.sin(T*f*5.4*u)*Math.exp(-u/.04))*Math.min(1,u/.001))},
    drone:(n,d)=>{const f=t.root*2,L=step*d+.12;return make(L,u=>{let x=0;for(const[m,a]of[[1,1],[1.5,.6],[2,.8]])for(let h=1;h<6;h++)x+=a*Math.sin(h*T*f*m*u+h*m)/h;return x*.5*env(u,L,.12,.12)})}};
  return(name,x)=>{const id=name+(x??'');if(folk[name])return store[id]??=folk[name](...x);if(name==='lead')return store[id]??=lead(x);if(name==='chord')return store[id]??=chord(...x);if(name==='pad')return store[id]??=pad(...x);if(name.startsWith('tom'))return store[id]??=tom(+name[3]);return store[id]??=recipe[name]?.()??(name[0]==='p'&&name!=='pluck'?perc(+name[4]):name==='bass'?bass(x):pluck(x))};
}
// Where we are in the day's program at the time ms
const SEG=9e5;
const whereAt=(ms,get,order,force)=>{const h=Math.floor(ms/HOUR),style=force||styleAt(ms,order),p=taste(style,get(style)),g=Math.floor((ms-h*HOUR)/SEG),N=style==='world'?danceAt(nationAt(h*HOUR),g):null;if(N)Object.assign(p,{speed:N.speed,len:N.len,nation:N,grit:0,swing:0});
  const o=h*HOUR+(N?g*SEG:0),end=N?o+SEG:o+HOUR,len=p.len||16,st=15/p.speed,n=(ms-o)/1000/st,bar=Math.floor(n/len),total=Math.floor((end-o)/1000/st/len);
  return{h,o,end,style,p,st,n,bar,k:Math.floor(bar/STEP),key:h+style+(N?g:''),len,last:!force&&!N&&bar>=total-1}};
// The mixer. It runs in a worker (a helper beside the page) and calculates finished music ahead of time,
// so a busy or slow phone still has ready sound in stock.
class Mixer{
  constructor(R,vox,from,c){
    Object.assign(this,{R,vox,from,frame:0,live:[],kits:new Map(),next:null,get:s=>c.tastes[s],order:h=>c.order[h],force:c.force});
    this.dl=new Float32Array(2*R);this.dr=new Float32Array(2*R);this.dp=0;this.dn=Math.round(.3*R);this.bz=[0,0,0,0];this.duck=1;this.dk=1e9;this.mg=.8;this.sg=1;this.says=[];this.hz=0;this.cutTo=0;this.lo=[0,0];this.vg=1;this.ear=0;this.fix=1;this.tilt=0;
    const w=2*Math.PI*1000/R,al=Math.sin(w)/.8,a0=1+al;this.bp=[al/a0,-2*Math.cos(w)/a0,(1-al)/a0];
    // the room: the same reverb as before, applied to a whole piece at once
    const n=Math.floor(1.4*R),q=rng(5),L=new Float64Array(n),S=new Float64Array(n);for(const d of[L,S])for(let i=0;i<n;i++)d[i]=(q()*2-1)*Math.exp(-i/R/.3);
    let e=0;for(let i=0;i<n;i++)e+=L[i]*L[i]+S[i]*S[i];this.rn=n;this.rs=.3*.00125/Math.sqrt(e/2/n)*44100/R;this.ir=[L,S];this.H={};this.tail=[new Float32Array(n),new Float32Array(n)];
  }
  kit(w,k){const id=w.key+k;if(!this.kits.has(id)){if(this.kits.size>4)this.kits.delete(this.kits.keys().next().value);const col=j=>w.p.nation?w.p:colour(w.p,w.style,feelAt(w.key,(j*STEP+MIX)*16*w.st)),p=col(k),t=plan(w.key,k,p);this.kits.set(id,{t,p,o:sounds(this.R,t,p)});{const t2=plan(w.key,k+1,col(k+1));this.need?.([...(t.story||[]),...(t.calls||[]),...(t2.story||[]),...needs(t),...needs(t2)].filter(Boolean))}}return this.kits.get(id)}
  // lay out every sound that starts before `until`
  notes(until){
    let ms=this.next??this.from;
    while(ms<until){const w=whereAt(ms+.01,this.get,this.order,this.force),i=this.next===null?Math.ceil(w.n-1e-6):Math.round(w.n),h0=w.o,at=h0+i*w.st*1000,s=((i%w.len)+w.len)%w.len;
      if(at>=w.end-1){this.next=ms=w.end;continue}
      if(at>=until&&this.next===null){this.next=at;return}
      this.style=w.style;w.bar=Math.floor(i/w.len);w.k=Math.floor(w.bar/STEP);const f=Math.round((at-this.from)/1000*this.R);
      {const j=w.k>0&&w.bar-w.k*STEP<MIX?w.k-1:w.k,b=w.bar-j*STEP,t=this.kit(w,j).t,W=t.drops&&where(t,b);this.set.push([f,Math.round(3*w.st*this.R),.76+w.p.grit/600,.12+w.p.echo/55,W&&W.left<=W.len&&b<STEP?(1-(W.left-s/16)/W.len)**2*(W.pd<0?140:95):0,t.Q?t.Q.pump:.9])}
      const sw=s%2?w.st*w.p.swing/260:0;
      for(const j of[w.k-1,w.k]){const b=w.bar-j*STEP;if(j<0||b>=BARS||(w.last&&j<w.k))continue;const k=this.kit(w,j);for(const e of events(k.t,b,s,k.p,j===0,w.last)){const who=e[0]==='s'||e[0]==='n'?e[3][0]:e[0],loose=/^(kick|bass|boom|riser|voice|sing|crash|pad)$/.test(who)?0:((hash(who+k.t.seed)%100/100-.55)*.014+(hash(who+b+','+s+k.t.seed)%1000/1000-.5)*.011)*(e[0]==='s'||e[0]==='n'?1:.5);this.add(k,e,Math.max(0,f+Math.round((e[5]!==undefined?e[5]*w.st:sw+loose)*this.R)),k.p)}}
      this.next=ms=at+w.st*1000}
  }
  add(k,[name,vol,pan,x,cut],f,p){
    if(name==='voice'&&LINES[x[0]])this.tell?.(x[0],f);
    if(name==='s'||name==='n'||name==='sing')return this.rec(k,name,vol,pan,x,f,p);
    const v={f,i:0,vol,lp:null,hp:null,rate:1,l:1,r:1,wet:{pad:.5,chord:1,pluck:.8,lead:.7,voice:.45,clap:.3,snare:.12,str:.35,strm:.3,flu:.6,reed:.4,bell:.5,riser:.4}[name]??(name[0]==='p'?.3:0),bus:['kick','bass','snare','voice','boom','dum'].includes(name)?0:1};
    if(name==='voice'){v.b=this.vox[x[0]];if(!v.b)return;if(LINES[x[0]]){v.rate=24000/this.R;v.wet=cut===true?1:/divine/.test(x[0])?.7:.4;this.says.push([f,f+Math.floor(v.b.length/v.rate)])}const kd=VOICES[x[0]]?.kind;if(kd==='choir'||kd==='robot'){let q=k.t.root*2/130.81;if(q<.75)q*=2;v.rate=q}v.n=Math.min(Math.floor((v.b.length-1)/v.rate),x[1]<1?Math.round(x[1]*this.R/v.rate):1e9);v.cut=x[1]<1}
    else if(name==='bass'){
      // one bass at a time: the old note lets go when the new one comes, otherwise they rattle against each other
      for(const o of this.live)if(o.bass&&o.f<f&&o.f+o.n>f){o.n=Math.min(o.n,f-o.f+Math.round(.006*this.R));o.cut=true;o.fade=.006}
      v.bass=true;v.b=k.o('bass',x);v.lp={q:p.bt==='acid'?9:1.5,a:cut*2.2,z:Math.max(120,cut*.6),s:[0,0,0,0]}}
    else if(name==='chord'||name==='pluck'||name==='lead'){v.b=k.o(name,name==='chord'?[x[0],x[2]]:x[0]);if(x[2]==='stab')v.wet=1.5;v.lp={q:2,a:x[1],z:x[1],s:[0,0,0,0]};v.hp=[0,0,0,0]}
    else if(name==='pad'){v.b=k.o('pad',x);v.lp={q:.7,a:cut,z:cut,s:[0,0,0,0]}}
    else v.b=k.o(name,Array.isArray(x)?x:undefined);
    v.n??=v.b.length;if(pan){const a=(pan+1)*Math.PI/4;v.l=Math.cos(a);v.r=Math.sin(a)}
    if(name==='kick')this.kicks.push(f);this.live.push(v);
  }
  // drums are brought to the player's sampling rate once, in three slightly different tunings, like a hand that never hits twice the same
  drum(i,v){const src=this.vox['s_'+i];if(!src)return;const M=this.drums??=new Map(),id=i+v;let o=M.get(id);if(!o||o.src!==src){const q=RATE.s/this.R*[1,.985,1.016][v],n=Math.floor((src.length-1)/q),y=new Float32Array(n+3);for(let j=0;j<n;j++){const p=j*q,a=p|0;y[j]=src[a]+(src[a+1]-src[a])*(p-a)}o={src,y};M.set(id,o)}return o.y}
  // a recorded sound: drums as they are, instruments at the nearest recorded note, sung words from the chorus
  rec(k,name,vol,pan,x,f,p){
    let b,rate,n=1e9,wet=0,fade=.004,bus=1;
    if(name==='s'){b=this.drum(x[0],hash(x[0]+f)%3);rate=1;wet={tup:.3,tup2:.25,tai:.6,conga:.12,quinto:.12,slap:.2,clap1:.35,clap2:.35,anvil:.9,brake:.7,wood:.4,stick:.25,sn1:.16,sn2:.16,agoh:.4,agol:.4,frame:.3,crash:.3}[x[0]]??.08;if(/^(sn|clap|crash|cajon1|tup|tai|frame)/.test(x[0]))bus=0}
    else if(name==='n'){let hz=k.t.root*8*2**(x[1]/12);const N=PITCHED[x[0]],lo=N[0][1]*.75,top=N[N.length-1][1]*1.4;while(hz<lo)hz*=2;while(hz>top)hz/=2;const near=N.reduce((a,c)=>Math.abs(Math.log(c[1]/hz))<Math.abs(Math.log(a[1]/hz))?c:a);b=this.vox['n_'+near[0]];rate=RATE.n/this.R*hz/near[1];
      if(['fmp','pno'].includes(x[0])){n=Math.round(1*this.R);fade=.35}if(x[3])f+=Math.round(x[3]*15/p.speed*this.R);if(['sax','sxl','oca','rec','org','did','gai','zur','fid','acc','tac','pan','shk','cho','obo','tru'].includes(x[0])||SUST.has(x[0])){n=Math.round((x[2]*15/p.speed+(x[2]<1?.02:.05))*this.R);fade=x[2]<1?.015:.05}wet=LOWS.has(x[0])?0:{ens:.7,brs:.35,flt:.8,mtr:.7,clv:.15,gmu:.2,gcl:.45,ovg:.3,rog:.2,std:.5,ooh:.9,har:.5,clr:.6,vln:.7,bpn:.35,piz:.6,hit:.5,sax:.8,sxl:.6,oca:.9,rec:.7,vib:.7,kal:.5,bal:.35,mar:.35,fmp:.45,pno:.4,org:.25,hrp:.6,gai:.35,shk:.8,pan:.7,cho:.9,fid:.55,acc:.4,obo:.7}[x[0]]??.4;if(LOWS.has(x[0]))bus=0}
    else{const[song,key,i,shift,sec,damp]=x,u=SONGS[song].u[key][i];b=this.vox['g_'+song+key];rate=RATE.g/this.R*2**(shift/12);bus=0;wet=damp??(sec?1:.38);n=Math.round((sec||u[2])*this.R/2**(shift/12));if(sec)n=Math.round(sec*this.R);fade=.02;
      if(b){for(const o of this.live)if(o.sing&&o.f<f&&o.f+o.n>f){o.n=Math.min(o.n,f-o.f+Math.round(.03*this.R));o.cut=true;o.fade=.03}if(!sec){this.says.push([f,f+n]);if(i===0||u[0]%32<8&&u[0]%32===SONGS[song].u[key].filter(q=>(q[0]>>5)===(u[0]>>5))[0][0])this.tell?.(song+'/'+(u[0]>>5),f)}}}
    if(!b)return;const from=name==='sing'?Math.round(SONGS[x[0]].u[x[1]][x[2]][1]*RATE.g):0,v={f,i:0,vol,lp:['sax','sxl','oca','rec'].includes(x[0])?{q:.7,a:2600,z:2100,s:[0,0,0,0]}:['gai','zur','fid','acc','tac','tru'].includes(x[0])?{q:.7,a:3600,z:3000,s:[0,0,0,0]}:null,hp:null,rate,from,l:1,r:1,wet,bus,b,cut:true,fade,sing:name==='sing'};
    v.n=Math.min(n,Math.floor((b.length-from-2)/rate));if(v.n<10)return;if(pan){const a=(pan+1)*Math.PI/4;v.l=Math.cos(a)*1.2;v.r=Math.sin(a)*1.2}this.live.push(v);
  }
  filt(type,f,q){const w=2*Math.PI*Math.min(f,this.R*.49)/this.R,c=Math.cos(w),al=Math.sin(w)/2/10**(q/20),a0=1+al,g=type==='lp'?(1-c)/2:(1+c)/2;return[g/a0,(type==='lp'?2*g:-2*g)/a0,g/a0,-2*c/a0,(1-al)/a0]}
  render(N){
    const R=this.R,F=this.frame,A=[0,1].map(()=>new Float32Array(N)),D=[0,1].map(()=>new Float32Array(N)),E=new Float32Array(N);
    this.set=this.set?.slice(-1)||[];this.kicks=(this.kicks||[]).filter(k=>k>=F);this.notes(this.from+(F+N)/R*1000);this.kicks.sort((a,b)=>a-b);
    const hp=this.filt('hp',200,1),tmp=new Float32Array(N);
    for(const v of this.live){
      const s=Math.max(0,v.f+v.i-F),m=Math.min(N-s,v.n-v.i);if(m<=0)continue;const b=v.b;
      if(v.rate===1)for(let j=0;j<m;j++)tmp[j]=b[v.i+j]*v.vol;else for(let j=0;j<m;j++){const p=(v.i+j)*v.rate+(v.from||0),a=p|0;tmp[j]=(b[a]+(b[a+1]-b[a])*(p-a))*v.vol}
      if(v.cut){const e=(v.fade||.004)*R;for(let j=Math.max(0,v.n-v.i-Math.ceil(e));j<m;j++)tmp[j]*=(v.n-v.i-j)/e}
      if(v.lp){let[x1,x2,y1,y2]=v.lp.s,c=v.lp.a===v.lp.z?this.filt('lp',v.lp.a,v.lp.q):null;const u=.14*R;
        for(let j=0;j<m;){if(v.lp.a!==v.lp.z)c=this.filt('lp',v.lp.a*(v.lp.z/v.lp.a)**Math.min(1,(v.i+j)/u),v.lp.q);const e=v.lp.a===v.lp.z?m:Math.min(m,j+32-(v.i+j)%32),[b0,b1,b2,a1,a2]=c;
          for(;j<e;j++){const x=tmp[j],y=b0*x+b1*x1+b2*x2-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;tmp[j]=y}}v.lp.s=[x1,x2,y1,y2]}
      if(v.hp){let[x1,x2,y1,y2]=v.hp;const[b0,b1,b2,a1,a2]=hp;for(let j=0;j<m;j++){const x=tmp[j],y=b0*x+b1*x1+b2*x2-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;tmp[j]=y}v.hp=[x1,x2,y1,y2]}
      const[L,S]=v.bus?D:A;for(let j=0;j<m;j++){L[s+j]+=tmp[j]*v.l;S[s+j]+=tmp[j]*v.r}
      if(v.wet)for(let j=0;j<m;j++)E[s+j]+=tmp[j]*v.wet;v.i+=m}
    this.live=this.live.filter(v=>v.i<v.n);
    // the echo, left then right
    let si=0,[x1,x2,y1,y2]=this.bz;const[g,a1,a2]=this.bp,Z=this.dl.length,pl=[Math.cos(.05*Math.PI),Math.sin(.05*Math.PI)],mg=new Float32Array(N),st=this.set;
    for(let j=0;j<N;j++){while(si<st.length&&st[si][0]<=F+j){this.dn=st[si][1];this.mt=st[si][2];this.sg=st[si][3];this.cutTo=st[si][4];this.pump=st[si][5];si++}
      this.mg+=((this.mt??this.mg)-this.mg)*.001;mg[j]=this.mg;const x=E[j]*this.sg;E[j]=x;const y=g*(x-x2)-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;
      const r=(this.dp-this.dn+Z)%Z,l=this.dl[r],q=this.dr[r];this.dl[this.dp]=y+q*.5;this.dr[this.dp]=l;this.dp=(this.dp+1)%Z;
      D[0][j]+=l*pl[0]+q*pl[1];D[1][j]+=l*pl[1]+q*pl[0]}
    this.bz=[x1,x2,y1,y2];this.room(E,D,N);
    // everything soft steps back for a moment under each kick
    let ki=0;const h=Math.round(.02*R),dec=Math.exp(-1/(.08*R));
    for(let j=0;j<N;j++){if(ki<this.kicks.length&&this.kicks[ki]<=F+j){this.dk=0;ki++}const t=this.dk<h?(this.pump??.5):1-(1-this.duck)*dec;this.duck=this.dk<h?this.duck+(t-this.duck)*.03:t;this.dk++;
      const talk=this.says.length&&this.says.some(q=>F+j>=q[0]&&F+j<q[1]);this.vg+=((talk?.36:1)-this.vg)*.0004;for(const c of[0,1])A[c][j]=(A[c][j]+D[c][j]*this.duck*this.vg)*mg[j]}
    this.says=this.says.filter(q=>q[1]>F);this.sweep(A,N);this.tint(A,N);this.listen(A,N);
    this.frame+=N;return A;
  }
  // the high-pass sweep over the whole mix, spoken words included only a little
  sweep(A,N){const R=this.R,st=this.set;let si=0,to=this.hz;for(let j=0;j<N;j++){while(si<st.length&&st[si][0]<=this.frame+j){to=st[si][4];si++}this.hz+=(to-this.hz)*(to<this.hz?.02:.0006);if(this.hz>1){const a=1-Math.exp(-6.2832*this.hz/R);for(const c of[0,1]){this.lo[c]+=a*(A[c][j]-this.lo[c]);A[c][j]-=this.lo[c]}}else for(const c of[0,1])this.lo[c]*=.99}this.hz=this.hz<1&&!to?0:this.hz}
  // the colour of the style, as a mastering engineer would set it: how much below 160 Hz and above 3500 Hz
  tint(A,N){const[gl,gh]=TINT[this.style]||[1,1],al=1-Math.exp(-6.2832*160/this.R),ah=1-Math.exp(-6.2832*3500/this.R),q=this.tz??=[0,0,0,0];for(const c of[0,1]){let l=q[c],h=q[c+2];const a=A[c];for(let j=0;j<N;j++){const x=a[j];l+=al*(x-l);h+=ah*(x-h);a[j]=x+(gl-1)*l+(gh-1)*(x-h)}q[c]=l;q[c+2]=h}}
  // Gaia's ear: she measures what is really playing and slowly corrects its loudness, so no style is too weak or too harsh
  listen(A,N){let e=0;for(const c of A)if(!Number.isFinite(c[N-1])){for(let j=0;j<N;j++)if(!Number.isFinite(c[j]))c[j]=0;this.dl.fill(0);this.dr.fill(0);this.bz=[0,0,0,0];this.lo=[0,0];this.tail.forEach(t=>t.fill(0));this.live=this.live.filter(v=>!v.lp&&!v.hp)}   // a safety net: one bad number must never silence the radio
    for(let j=0;j<N;j+=4)e+=A[0][j]*A[0][j]+A[1][j]*A[1][j];e=e/(N/2);const w=Math.min(1,N/this.R/12);this.ear=this.ear?this.ear+(e-this.ear)*w:e||.08;
    const want=Math.min(1.5,Math.max(.7,Math.sqrt(.1/Math.max(this.ear,.004)))),a=this.fix;this.fix+=(want-a)*Math.min(1,N/this.R/6);
    for(const c of A)for(let j=0;j<N;j++)c[j]*=a+(this.fix-a)*j/N;
    // the limiter looks a few thousandths of a second ahead and turns the level down smoothly instead of cutting the tops off
    const Z=64,B=Math.ceil(N/Z),g=new Float32Array(B+1);for(let q=0;q<B;q++){let m=0;for(let j=q*Z,z=Math.min(N,j+Z);j<z;j++)m=Math.max(m,Math.abs(A[0][j]),Math.abs(A[1][j]));g[q]=m>.9?.9/m:1}
    let now=this.lim??1;const back=1-Math.exp(-Z/this.R/.12);for(let q=0;q<B;q++){let want=1;for(let z=q;z<Math.min(B,q+6);z++)want=Math.min(want,g[z]);const old=now;now=want<now?Math.max(want,now-(now-want)*.6):now+(want-now)*back;if(g[q]<now)now=g[q];
      for(let j=q*Z,z=Math.min(N,j+Z),i=0;j<z;j++,i++){const k=old+(now-old)*(i+1)/Z;for(const c of A){const x=c[j]*k;c[j]=x>.97?.97:x<-.97?-.97:x}}}this.lim=now}
  room(E,D,N){
    let n=1;while(n<N+this.rn)n*=2;const H=this.H[n]??=(()=>{const re=new Float64Array(n),im=new Float64Array(n);re.set(this.ir[0]);im.set(this.ir[1]);fft(re,im);return[re,im]})();
    const re=new Float64Array(n),im=new Float64Array(n);re.set(E);fft(re,im);for(let i=0;i<n;i++){const a=re[i],b=im[i];re[i]=a*H[0][i]-b*H[1][i];im[i]=-(a*H[1][i]+b*H[0][i])}fft(re,im);
    const k=this.rs/n,T=this.tail,nt=[0,1].map(()=>new Float32Array(this.rn));for(let i=0;i<N+this.rn;i++){const l=re[i]*k+(i<this.rn?T[0][i]:0),r=-im[i]*k+(i<this.rn?T[1][i]:0);if(i<N){D[0][i]+=l;D[1][i]+=r}else{nt[0][i-N]=l;nt[1][i-N]=r}}this.tail=nt;
  }
}
const fft=(re,im)=>{const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
  const c=new Float64Array(n/2),s=new Float64Array(n/2);for(let i=0;i<n/2;i++){c[i]=Math.cos(2*Math.PI*i/n);s[i]=-Math.sin(2*Math.PI*i/n)}
  for(let l=2;l<=n;l*=2){const h=l/2,d=n/l;for(let i=0;i<n;i+=l)for(let k=0,t=0;k<h;k++,t+=d){const a=i+k,b=a+h,x=re[b]*c[t]-im[b]*s[t],y=re[b]*s[t]+im[b]*c[t];re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}};
