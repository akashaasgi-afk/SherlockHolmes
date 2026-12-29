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
// come from the Fluid R3 soundfont by Frank Wen, CC BY 3.0. [file, its pitch in Hz]
const PITCHED={"kal":[["kal0",138.43],["kal1",199.52],["kal2",357.18],["kal3",557.31],["kal4",719.12],["kal5",1133.18],["kal6",1672.36]],"bal":[["bal0",278.87],["bal1",352.54],["bal2",522.09],["bal3",699.28]],"mar":[["mar0",87.16],["mar1",195.8],["mar2",247.25],["mar3",349.06],["mar4",782.96],["mar5",1395.14],["mar6",2093.57]],"vib":[["vib0",174.87],["vib1",261.4],["vib2",391.93],["vib3",586.93],["vib4",878.6],["vib5",1318.0]],"fmp":[["fmp0",65.47],["fmp1",103.89],["fmp2",130.87],["fmp3",164.91],["fmp4",261.67],["fmp5",415.31],["fmp6",523.73]],"pno":[["pno0",65.24],["pno1",92.43],["pno2",116.4],["pno3",164.81],["pno4",207.57],["pno5",293.88],["pno6",370.91],["pno7",524.23]],"org":[["org0",65.41],["org1",110.29],["org2",219.97],["org3",370.12],["org4",619.45],["org5",1242.98],["org6",2088.38]],"sax":[["sax0",130.82],["sax1",184.98],["sax2",261.64],["sax3",370.01],["sax4",523.29],["sax5",740.25],["sax6",1046.39]],"sxl":[["sxl0",233.14],["sxl1",293.53],["sxl2",369.67],["sxl3",466.33],["sxl4",588.72],["sxl5",739.71],["sxl6",934.53]],"hrp":[["hrp0",67.08],["hrp1",117.13],["hrp2",185.55],["hrp3",330.26],["hrp4",587.1],["hrp5",932.56],["hrp6",1657.23]],"dan":[["dan0",123.35],["dan1",157.0],["dan2",248.33],["dan3",368.31],["dan4",493.01],["dan5",622.86],["dan6",983.72]],"stk":[["stk0",147.16],["stk1",195.99],["stk2",277.64],["stk3",369.46],["stk4",493.85],["stk5",659.32],["stk6",879.36]],"oca":[["oca0",437.41],["oca1",556.26],["oca2",660.55],["oca3",739.17],["oca4",877.36],["oca5",1052.19]],"rec":[["rec0",261.8],["rec1",329.83],["rec2",393.58],["rec3",493.19],["rec4",658.18],["rec5",783.29],["rec6",987.56]],"did":[["did0",69.2]],"gai":[["gai0",220.0],["gai1",293.66],["gai2",392.0],["gai3",523.25],["gai4",698.46]],"zur":[["zur0",261.63],["zur1",349.23],["zur2",440.0],["zur3",587.33],["zur4",783.99]],"fid":[["fid0",196.0],["fid1",293.66],["fid2",440.0],["fid3",659.26],["fid4",987.77]],"acc":[["acc0",130.81],["acc1",220.0],["acc2",329.63],["acc3",493.88],["acc4",739.99]],"tac":[["tac0",130.81],["tac1",220.0],["tac2",329.63],["tac3",493.88],["tac4",739.99]],"pan":[["pan0",261.63],["pan1",349.23],["pan2",466.16],["pan3",622.25],["pan4",830.61]],"shk":[["shk0",261.63],["shk1",349.23],["shk2",466.16],["shk3",622.25],["shk4",830.61]],"sit":[["sit0",130.81],["sit1",196.0],["sit2",293.66],["sit3",440.0],["sit4",659.26]],"kot":[["kot0",130.81],["kot1",196.0],["kot2",293.66],["kot3",440.0],["kot4",659.26]],"sha":[["sha0",130.81],["sha1",196.0],["sha2",293.66],["sha3",440.0],["sha4",659.26]],"dul":[["dul0",130.81],["dul1",196.0],["dul2",293.66],["dul3",440.0],["dul4",659.26],["dul5",987.77]],"gtr":[["gtr0",82.41],["gtr1",110.0],["gtr2",146.83],["gtr3",196.0],["gtr4",261.63],["gtr5",349.23],["gtr6",440.0],["gtr7",587.33]],"cho":[["cho0",130.81],["cho1",196.0],["cho2",293.66],["cho3",440.0],["cho4",659.26]],"obo":[["obo0",164.81],["obo1",220.0],["obo2",293.66],["obo3",392.0],["obo4",523.25]],"tru":[["tru0",220.0],["tru1",293.66],["tru2",392.0],["tru3",523.25],["tru4",698.46]]};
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
const PROG=[[[[0,[0,3,7,10]],[0,[0,3,7,10]],[5,[0,3,7,10]],[0,[0,3,7,10]]],[[0,[0,3,7,10]],[0,[0,3,7,14]],[-2,[0,4,7]],[0,[0,3,7,10]]],[[0,[0,3,7,14]],[-4,[0,4,7,11]],[0,[0,3,7,10]],[-2,[0,4,7]]]],
  [[[0,[0,3,7]],[-4,[0,4,7]],[3,[0,4,7]],[-2,[0,4,7]]]],
  [[[0,[0,3,7,10,14]],[5,[0,3,7,10]],[-2,[0,4,7,10]],[3,[0,4,7,11]]],[[-4,[0,4,7,11]],[-2,[0,4,7]],[0,[0,3,7,10]],[0,[0,3,7,14]]]],
  [[[0,[0,3,7,14]],[-4,[0,4,7,11]],[0,[0,3,7]],[-2,[0,4,7]]]]];
const SING=PROG[1][0];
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
  return{k,style:p.style,Q,drops,dk:drops.map((_,i)=>i===drops.length-1?'slam':bag[(hash(key+'d')+k*3+i*2)%5]),calls:drops.map((_,i)=>i?CALLS[(hash(key+'c')+k*3+i)%CALLS.length]:null),
    root:43.65*2**(step/12),shift:((step-key3+18)%12)-6,key3,kick:p.style==='electro'?48:p.style==='dnb'||p.style==='breaks'?56:44+r()*4,kd:Q.kd,song:sung,story,prog,
    kp:take(Q.k),L:Q.L.map(l=>take(l[1])),bp:take(Q.b.p),bn:take(Q.b.n),H:(Q.h||[]).map(h=>take(h[1])),M:(Q.l||[]).map(l=>tune(l[4])),pf:[200,300,400,500],fm:1.5,seed:Math.floor(r()*1e9)};
}
// Every style sings its own songs; the folk choruses stay in the hour of their country
const SONGBOOK={garage:['higher','one','fire'],techhouse:['fire','one'],deep:['mother','one','higher','zemya'],afro:['dunia','upendo','fire','mother'],progressive:['one','higher','zemya','mother'],trance:['higher','one','gore','ceol'],breaks:['fire','gore','one'],electro:['fire','amaargi'],techno:['amaargi','fire'],minimal:['mother','fire'],acid:['fire','amaargi'],dnb:['higher','one','mother','gore']};
// Every recording a track needs, so that it can be fetched in time
const needs=t=>{const o=new Set();if(t.N){for(const i of folkKit(t.N))o.add(i);if(t.song)o.add('g_'+t.song+t.key3);return[...o]}for(const l of t.Q.L)if(l[0][1]===':')for(const i of l[0].slice(2).split('|'))o.add('s_'+i);o.add('s_crash');for(const h of[...(t.Q.h||[]),...(t.Q.l||[])])if(PITCHED[h[0]])for(const n of PITCHED[h[0]])o.add('n_'+n[0]);if(t.song)o.add('g_'+t.song+t.key3);return[...o]};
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
  const Q=t.Q,part1=String(S===3?4:S),hum=.85+.3*r(),at32=(b%2)*16+s,half=Q.half?2:1,C=t.prog[Math.floor(b/(2*half))%t.prog.length],roll=!still&&b%16===15&&t.seed%3!==0&&s>=8&&S!==1,out8=[S===0||S===4?((t.seed>>4)+(b>>3))%4:9][0],gone=g=>out8===g&&b%8>=4&&b%8<8&&b>=MIX&&b<STEP&&!still,hit=(pt,i=roll?8+s%2:s)=>{const c=pt[pt.length===32?at32:i];return c==='.'?0:+c/9};
  const kv=hit(t.kp);
  // every eight bars something different steps out for four bars and comes back: the bass, the drums on top or the percussion
  if(low&&kv&&!roll&&!still&&!(b%8===7&&s>=14)&&!(W.kind==='half'&&W.since<4&&s>=8&&s<14))out.push(['kick',.85*kv,0]);
  if(low&&W.kind==='double'&&W.since>=0&&W.since<8&&Q.k[0][4]==='9'&&(s===6||s===14||(b%4===3&&s===10)))out.push(['kick',.5,0]);
  if(W.kind==='tribal'&&W.since>=0&&W.since<8&&!still&&'x..x..x.x..x.xx.'[s]==='x')out.push(['tom'+(s*7+b)%3,.3*hi,s%2?-.4:.4]);
  // the bass has its own rhythm in every style and leaves the last beat of eight bars open
  const bv=hit(t.bp);if(low&&!still&&!roll&&!gone(1)&&bv&&!(b%8===7&&s>=12&&S!==2)){const n=t.bp.slice(0,t.bp.length===32?at32:s).replace(/\./g,'').length+(t.bp.length===16&&b%4===3?2:0),rootN=Q.b.f||t.song?C[0]:0;
    out.push(['bass',(.2+.3*p.bass/100)*(.55+.5*bv)*(p.bt==='acid'&&r()<.3?1.2:1),0,rootN+t.bn[n%t.bn.length],500+(100-p.dark)*18*(.5-.5*Math.cos(b*Math.PI/8))+(p.bt==='acid'?500:150)+(up?450:S===1?(W.len-W.left)*180:0)])}
  // drums and percussion of the style
  const d=(.55+.8*p.drums/100)*(up?1.12:1)*big,pc=.5+p.perc/75;
  Q.L.forEach((l,i)=>{if(!l[4].includes(part1)||(still&&/^(clap|snare|open|s:clap|s:sn)/.test(l[0])))return;const q=hit(t.L[i]);if(!q)return;if(b<4&&!first&&i>1)return;if((gone(2)&&i%2===1)||(gone(3)&&i%2===0&&i>0))return;
    const drum=/^(hat|open|clap|snare|s:(hc|ho|hl|sn|clap|ride))/.test(l[0]),v=l[2]*(.35+.65*q)*hum*(drum?d:pc*big)*hi;if(l[0][1]===':'){const c=l[0].slice(2).split('|');out.push(['s',v,l[3],[c[c.length>1?(s+(s>>2)+b)%c.length:0]]])}else out.push([l[0],v,l[3],l[0]==='hat'?[s%3]:undefined])});
  if(b%8===7&&s>=12&&go&&!still)out.push(Q.L.some(l=>l[0].startsWith('s:sn'))?['s',.09*(s-9)*d*hi,.1,['sn2']]:Q.L.some(l=>l[0].startsWith('s:conga'))?['s',.11*(s-8)*hi,.2,[s%2?'quinto':'conga']]:['clap',.05*(s-10)*d*hi,.2]);
  // chords and melodies
  const mel=p.melody/50*hi*(t.song&&W.since>=0&&W.since<8?.6:1),bright=700+(100-p.dark)*32+900*(.5-.5*Math.cos(b*Math.PI/16))+(S===1?(W.len-W.left)*420:up?900:0);
  (Q.h||[]).forEach((h,i)=>{if(!h[3].includes(part1))return;const q=hit(t.H[i]);if(!q)return;const v=h[2]*mel*(.4+.6*q);if(h[0]==='pad'){if(b%2===0||half===2)out.push(['pad',v,0,[C[0],C[1].slice(0,4).join(),half===2?1:2],bright*.8])}else if(h[0]==='ssaw'||h[0]==='stab')out.push(['chord',v,.1,[C[0]+','+C[1].join(),bright*(h[0]==='ssaw'?1.7:1),h[0]]]);else C[1].slice(0,4).forEach((c,j)=>out.push(['n',v*(j?.7:1),(j-1.5)*.18,[h[0],C[0]+c+h[4]*12,h[0]==='org'?2:6]]))});
  (Q.l||[]).forEach((l,i)=>{if(!l[2].includes(part1)||(t.song&&up&&W.since<8))return;if(l[0]==='arp'){const c=C[1],j=(s*3+(b%2)*5)%(c.length*2);if((s+b)%8!==7)out.push(['pluck',l[1]*mel,r()-.5,[C[0]+c[j%c.length]+(j>=c.length?12:0),bright*1.3]]);return}
    const u=(b>>1)%4;if(u===3&&i)return;const m=t.M[i].find(x=>x[0]===at32);if(!m)return;const y=(Q.ch?(m[1]%12===0||C[1].some(c=>(C[0]+c+24)%12===m[1]%12)?m[1]:C[0]+C[1][m[0]%C[1].length]):m[1])+l[3]*12+(S===4&&u===2?12:0);
    if(l[0]==='lead')out.push(['lead',l[1]*mel,s%2?-.3:.3,[y,2600+(100-p.dark)*25]]);else if(l[0]==='blip')out.push(['pluck',l[1]*mel,s%2?-.5:.5,[y,3200]]);else out.push(['n',l[1]*mel*(.8+.4*r()),i%2?-.35:.3,[l[0],y,m[2]]])});
  // the chorus: it opens the first and the last peak and comes back, softer, in the cruise
  if(t.song){const len=8*half,D=t.drops,f=[D[0],D[D.length-1]].find(q=>b>=q&&b<q+len&&b<STEP)??(S===4&&(b-t.drops[0])%16<len?b-((b-t.drops[0])%16):null);if(f!==null&&f!==undefined&&!still){const pos=((b-f)*16+s)/half,i=SONGS[t.song].u[t.key3].findIndex(u=>u[0]===pos);if(i>=0)out.push(['sing',S===4?1.35:1.75,0,[t.song,t.key3,i,t.shift]])}}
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
      for(const j of[w.k-1,w.k]){const b=w.bar-j*STEP;if(j<0||b>=BARS||(w.last&&j<w.k))continue;const k=this.kit(w,j);for(const e of events(k.t,b,s,k.p,j===0,w.last)){const who=e[0]==='s'||e[0]==='n'?e[3][0]:e[0],loose=/^(kick|bass|boom|riser|voice|sing|crash|pad)$/.test(who)?0:((hash(who+k.t.seed)%100/100-.55)*.014+(hash(who+b+','+s+k.t.seed)%1000/1000-.5)*.011)*(e[0]==='s'||e[0]==='n'?1:.5);this.add(k,e,Math.max(0,f+Math.round((sw+loose)*this.R)),k.p)}}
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
      if(['fmp','pno'].includes(x[0])){n=Math.round(1*this.R);fade=.35}if(x[3])f+=Math.round(x[3]*15/p.speed*this.R);if(['sax','sxl','oca','rec','org','did','gai','zur','fid','acc','tac','pan','shk','cho','obo','tru'].includes(x[0])){n=Math.round((x[2]*15/p.speed+(x[2]<1?.02:.05))*this.R);fade=x[2]<1?.015:.05}wet={sax:.8,sxl:.6,oca:.9,rec:.7,vib:.7,kal:.5,bal:.35,mar:.35,fmp:.45,pno:.4,org:.25,hrp:.6,gai:.35,shk:.8,pan:.7,cho:.9,fid:.55,acc:.4,obo:.7}[x[0]]??.4}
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
