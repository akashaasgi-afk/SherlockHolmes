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
world_bulgaria:["Tonight, Gaia travels to Bulgaria.", 2.29],
world_tanzania:["Tonight, Gaia travels to Tanzania.", 2.39],
world_india:["Tonight, Gaia travels to India.", 2.12],
world_japan:["Tonight, Gaia travels to Japan.", 2.19],
world_ireland:["Tonight, Gaia travels to Ireland.", 2.2],
world_egypt:["Tonight, Gaia travels to Egypt.", 2.2],
world_turkey:["Tonight, Gaia travels to Turkey.", 2.15],
world_greece:["Tonight, Gaia travels to Greece.", 2.07],
world_mali:["Tonight, Gaia travels to Mali.", 2.1],
world_ghana:["Tonight, Gaia travels to Ghana.", 2.09],
world_cuba:["Tonight, Gaia travels to Cuba.", 2.09],
world_brazil:["Tonight, Gaia travels to Brazil.", 2.17],
world_argentina:["Tonight, Gaia travels to Argentina.", 2.44],
world_peru:["Tonight, Gaia travels to Peru.", 2.06],
world_mexico:["Tonight, Gaia travels to Mexico.", 2.28],
world_spain:["Tonight, Gaia travels to Spain.", 2.07],
world_china:["Tonight, Gaia travels to China.", 2.14],
world_mongolia:["Tonight, Gaia travels to Mongolia.", 2.29],
world_indonesia:["Tonight, Gaia travels to Indonesia.", 2.35],
world_iran:["Tonight, Gaia travels to Iran.", 2.07],
world_armenia:["Tonight, Gaia travels to Armenia.", 2.24],
world_georgia:["Tonight, Gaia travels to Georgia.", 2.25],
world_hungary:["Tonight, Gaia travels to Hungary.", 2.19],
world_romania:["Tonight, Gaia travels to Romania.", 2.36],
world_serbia:["Tonight, Gaia travels to Serbia.", 2.19],
world_scotland:["Tonight, Gaia travels to Scotland.", 2.32],
world_sweden:["Tonight, Gaia travels to Sweden.", 2.12],
world_ethiopia:["Tonight, Gaia travels to Ethiopia.", 2.42],
world_morocco:["Tonight, Gaia travels to Morocco.", 2.25],
world_zimbabwe:["Tonight, Gaia travels to Zimbabwe.", 2.38],
world_colombia:["Tonight, Gaia travels to Colombia.", 2.29],
world_korea:["Tonight, Gaia travels to Korea.", 2.13],
world_italy:["Tonight, Gaia travels to Italy.", 2.04],
world_poland:["Tonight, Gaia travels to Poland.", 2.18],
world_ukraine:["Tonight, Gaia travels to Ukraine.", 2.2],
world_portugal:["Tonight, Gaia travels to Portugal.", 2.28],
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

// DJ Gaia. Every sound except the voice phrases is calculated here; no recordings of other people.
// The same hour, style and taste always give the same music, so everyone on air hears the same thing.
const BARS=96, MIX=16, STEP=BARS-MIX;     // a track is 96 bars; its last 16 are mixed into the next one
// The hour is told in five chapters of 12 minutes. Each one gives the same style another feeling; the last is the peak of the hour.
const CHAPTER=720,FEELS={roots:['pure',{}],deep:['deep',{dark:18,echo:14,melody:-8,perc:10}],melodic:['melodic',{melody:28,dark:-18,echo:8}],raw:['raw',{perc:25,drums:14,bass:10,echo:-10}],peak:['peak',{drums:16,bass:14,melody:18,perc:16,dark:-14}]};
const OTHER={minimal:['donk','roll'],techhouse:['sub','acid'],deep:['sub','roll'],afro:['donk','roll'],techno:['roll','acid'],acid:['rumble','acid'],progressive:['sub','donk'],trance:['sub','acid'],dnb:['reese','sub'],breaks:['donk','reese'],electro:['sub','acid'],garage:['reese','sub']};
const feelAt=(key,sec)=>{const r=rng(hash(key+'feel')),m=['deep','melodic','raw'];for(let i=2;i>0;i--){const j=Math.floor(r()*(i+1));[m[i],m[j]]=[m[j],m[i]]}return['roots',...m,'peak'][Math.min(4,Math.max(0,Math.floor(sec/CHAPTER)))]};
const colour=(p,style,feel)=>{const q={...p,feel,style},[,d]=FEELS[feel];for(const k in d)q[k]=Math.min(100,Math.max(0,p[k]+d[k]));const o=OTHER[style];if(feel==='deep'){q.bt=o[0];q.mood='hypnotic'}if(feel==='melodic'){q.mt=p.mt==='keys'?'arp':'keys';q.mood=p.mood==='happy'?'happy':'warm'}if(feel==='raw'){q.bt=o[1];q.mt='stab';q.mood='dark'}return q};
// Where the peaks fall inside a track; every track has three or four, never the same way twice in a row
const FORMS=[[24,48,64],[32,48,72],[24,40,64],[24,40,56,72],[32,56,72],[24,48,68]];
const where=(t,b)=>{const D=t.drops,i=D.findIndex(d=>d>b),nd=i<0?null:D[i],pd=i<0?D.length-1:i-1,len=i===0?8:4,build=nd!==null&&nd-b<=len&&b<STEP,since=pd<0?-1:b-D[pd];
  return{S:b>=STEP?5:build?1:pd<0?0:since<16?2:4,up:!build&&pd>=0&&b<STEP,still:build&&nd-b<=(i===0?2:1),nd,len,left:nd===null?99:nd-b,pd,since,kind:pd<0?null:t.dk[pd]}};
const part=b=>b<32?0:b<40?1:b<64?2:b<68?3:b<STEP?4:5, tight=b=>b===38||b===39||b===66||b===67;
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hash=s=>{let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
const F4='x...x...x...x...',BK='....x.......x...',OF='..x...x...x...x.',A16='xxxxxxxxxxxxxxxx',A8='x.x.x.x.x.x.x.x.';
// name, beats a minute, kick, clap or snare, open hat, closed hat, kind of bass, kind of melody, swing, darkness
const STYLES={
  minimal:{n:'Minimal',speed:126,kick:F4,clap:BK,open:OF,hat:A16,bt:'sub',mt:'stab',swing:35,dark:60,mood:'hypnotic'},
  techhouse:{n:'Tech house',speed:127,kick:F4,clap:BK,open:OF,hat:A16,bt:'donk',mt:'stab',swing:45,dark:40,mood:'hypnotic'},
  deep:{n:'Deep house',speed:122,kick:F4,clap:BK,open:OF,hat:'x.xxx.xxx.xxx.xx',bt:'donk',mt:'keys',swing:50,dark:45,mood:'warm'},
  afro:{n:'Afro house',speed:121,kick:F4,clap:'....x..x....x...',open:OF,hat:'xx.xxx.xxx.xxx.x',bt:'sub',mt:'keys',swing:40,dark:35,mood:'warm',perc:80},
  techno:{n:'Techno',speed:135,kick:F4,clap:BK,open:OF,hat:A16,bt:'rumble',mt:'stab',swing:0,dark:75,mood:'dark',grit:45},
  acid:{n:'Acid',speed:131,kick:F4,clap:BK,open:OF,hat:A16,bt:'acid',mt:'none',swing:10,dark:35,mood:'dark',grit:35},
  progressive:{n:'Progressive house',speed:125,kick:F4,clap:BK,open:OF,hat:A16,bt:'roll',mt:'arp',swing:15,dark:45,mood:'warm'},
  trance:{n:'Trance',speed:138,kick:F4,clap:BK,open:OF,hat:A16,bt:'roll',mt:'arp',swing:0,dark:20,mood:'happy'},
  dnb:{n:'Drum and bass',speed:174,kick:'x.........x.....',clap:BK,open:'..............x.',hat:A8,bt:'reese',mt:'keys',swing:0,dark:50,mood:'dark',snare:1},
  breaks:{n:'Breakbeat',speed:132,kick:'x.x.......xx....',clap:'....x..x.x..x..x',open:'......x.......x.',hat:A8,bt:'acid',mt:'stab',swing:20,dark:35,mood:'dark',snare:1},
  electro:{n:'Electro',speed:129,kick:'x..x..x...x..x..',clap:BK,open:'..x.......x.....',hat:A16,bt:'donk',mt:'arp',swing:0,dark:40,mood:'dark',snare:1},
  garage:{n:'UK garage',speed:132,kick:'x......x..x.....',clap:BK,open:'..x...x...x...x.',hat:'x.xxx.xxx.xxx.xx',bt:'donk',mt:'keys',swing:75,dark:30,mood:'warm',snare:1},
  world:{n:'Music of the world',speed:112,kick:'................',clap:'................',open:'................',hat:'................',bt:'sub',mt:'none',swing:0,dark:30,mood:'warm',world:1}};
const ORDER=['minimal','techhouse','deep','afro','progressive','breaks','electro','garage','acid','trance','techno','dnb'];
const BASE={bass:60,drums:55,echo:45,melody:50,vocal:55,grit:15,perc:45,swing:0,voice:'all'};
const MOOD={dark:[[0,3,7],[0,3,7,10],[0,1,7]],hypnotic:[[0,3,7,10],[0,5,10],[0,7,12,15]],warm:[[0,3,7,10,14],[0,4,7,11],[0,3,7,10]],happy:[[0,4,7,12],[0,5,9,12],[0,4,7,11]]};
const isPat=s=>typeof s==='string'&&/^[x.]{16}$/.test(s);
// Only known fields inside their limits are accepted, wherever the taste comes from
function taste(style,x={}){const s=STYLES[style],o={...BASE,...s};for(const k of['bass','drums','echo','melody','vocal','grit','perc','swing','dark'])if(Number.isFinite(x[k]))o[k]=Math.min(100,Math.max(0,Math.round(x[k])));
  if(Number.isFinite(x.speed))o.speed=Math.min(s.speed+15,Math.max(s.speed-15,Math.round(x.speed)));for(const k of['kick','clap','open','hat','bassline'])if(isPat(x[k]))o[k]=x[k];
  if(MOOD[x.mood])o.mood=x.mood;if(['all','whisper','talk','robot','choir',...KINDS].includes(x.voice))o.voice=x.voice;return o}

function plan(key,k,p){
  const r=rng(hash(key+'#'+k)),pick=a=>a[Math.floor(r()*a.length)];
  const some=(from,n)=>{const a=[...from],o=[];while(o.length<n&&a.length)o.push(a.splice(Math.floor(r()*a.length),1)[0]);return o.sort((x,y)=>x-y)};
  const bs={sub:()=>some([2,3,5,6,7,10,11,13,14],3+Math.round(p.bass/25)),donk:()=>some([0,3,6,7,10,11,14],4+Math.round(p.bass/50)),rumble:()=>[1,2,3,5,6,7,9,10,11,13,14,15],roll:()=>pick([[2,6,10,14],[2,3,6,7,10,11,14,15]]),acid:()=>some([...Array(16).keys()],10+Math.round(p.bass/25)),reese:()=>pick([[0,6,10],[0,8],[0,3,10]])}[p.bt]();
  const lines=isPat(p.bassline)?[...p.bassline].flatMap((c,i)=>c==='x'?[i]:[]):bs, ch=pick(MOOD[p.mood]);
  const kinds=KINDS.includes(p.voice)?[p.voice]:p.vocal>4?KINDS:[],h0=hash(key),kd=kinds.length?kinds[(h0+k)%kinds.length]:null;
  // languages take turns, and inside an hour no story of one kind comes back before the others have been told
  const tongue=['en','bg','en','sw','en','ga','en','bg','en','sux','sw','en','ga'][(h0+k*5)%13],all=kd?Object.keys(STORIES).filter(x=>STORIES[x][0]===kd):[],own=all.filter(x=>STORIES[x][1]===tongue),from=own.length?own:all.filter(x=>STORIES[x][1]==='en');
  const sid=kd&&r()*100<p.vocal+40?from[(hash(key+kd)+Math.floor(k/4)*3+k)%from.length]:null,story=sid?[...'abcd'].map(c=>sid+c):null;
  const names=Object.keys(VOICES).filter(v=>p.voice==='all'||KINDS.includes(p.voice)||VOICES[v].kind===p.voice);
  if(p.nation)return folkPlan(k,r,p.nation);
  const drops=FORMS[(hash(key+'form')+k*(1+hash(key)%5))%FORMS.length],bag=['slam','double','cut','tribal','half'];
  return{k,drops,dk:drops.map((_,i)=>i===drops.length-1?'slam':bag[(hash(key+'d')+k*3+i*2)%5]),calls:drops.map((_,i)=>i?CALLS[(hash(key+'c')+k*3+i)%CALLS.length]:null),root:43.65*2**(((hash(key)%12)+7*k)%12/12),kick:p.bt==='reese'?52:43+r()*5,kd:p.grit>40?.2:.14+r()*.05,bs:lines.length?lines:[0],bn:[0,0,pick([0,3,-2]),pick([0,7,-5]),0,pick([-2,3,5]),12,0],
    ps:some([1,3,4,6,7,9,11,14,15],1+Math.round(p.perc/14)),pf:[0,1,2,3].map(()=>(p.perc>65?170:280)+r()*560),fm:1.3+r()*.9,ch,sn:pick(p.feel==='melodic'||p.feel==='peak'?[[0,-4,3,-2],[0,3,-2,5],[0,-4,-2,3],[0,5,3,-2]]:[[0,0,-2,3],[0,5,-2,0],[0,-2,-4,-2],[0,0,3,-2],[0,-4,3,-2]]),
    ss:p.mt==='arp'?[...Array(16).keys()].filter(()=>r()<.8):p.mt==='keys'?some([0,3,6,8,10,11,14],3):some([1,3,6,9,10,14],2),ar:[...Array(16)].map(()=>Math.floor(r()*ch.length)+(r()<.3?ch.length:0)),story,hook:[pick(names),pick(names)],bs2:some([1,3,5,7,9,11,13,15],2),oct:[...Array(16)].map(()=>r()<.25),ld:[...Array(32)].map((_,i)=>r()<(i%4===0?.75:i%2?.18:.42)?ch[Math.floor(r()*ch.length)]+(r()<.25?12:0):null),lk:pick(['lead','pluck']),seed:Math.floor(r()*1e9)};
}
// A tune in the spirit of a country: its scale, its bar and its drum; the tune itself is new each time
function folkPlan(k,r,N){
  const pick=a=>a[Math.floor(r()*a.length)],S=N.sc.length,tone=i=>N.sc[((i%S)+S)%S]+12*Math.floor(i/S);
  const phrase=(from,to)=>{let x=from;const o=[];for(let b=0;b<2;b++)N.g.forEach((g,j)=>{const e=N.g[j+1]??N.len,cut=e-g>3&&r()<.65?[g,g+2*Math.floor((e-g)/4)]:[g];cut.forEach((c,q)=>{x+=pick([-2,-1,-1,0,1,1,2]);if(x<-1)x+=2;if(x>S+3)x-=3;o.push({at:b*N.len+c,d:(cut[q+1]??e)-c,x})})});o[o.length-1].x=to;return o};
  const A=phrase(pick([0,2,4]),2),A2=A.map(n=>({...n})),B=phrase(S,4),C=phrase(4,0);A2[A2.length-1].x=0;
  return{k,N,tone,form:[A,A2,A,A2,B,C,A,A2],root:43.65*2**(Math.floor(r()*6)/12),kd:.2,kick:45,pf:[200,300,400,500],fm:1.5,ch:[0,7],hook:[],seed:Math.floor(r()*1e9)};
}
function folkEvents(out,t,b,s,p,r,hi,first,y){
  const N=t.N,L=N.len,c=N.d[s],S=part(b),full=b>=16||first,push=1.35+.4*(S===2||S===4)+(S===3?-.15:0);
  if(c==='D')out.push(['dum',.62*hi*push,-.1]);if(c==='T')out.push(['tek',.36*hi*push,.2]);if(c==='t'&&r()<.85)out.push(['tek',.13*hi*(.7+.6*r()),.3]);
  if((S===2||S===4)&&b%4===3&&s>=L-4&&c==='.')out.push(['tek',.2*hi,.3]);
  if(N.dr&&s===0)out.push(['drone',.15*hi,0,[0,L]]);
  if(N.g.includes(s))out.push(['strl',.5*hi,-.3,[N.g.indexOf(s)%2?t.tone(4):0,4]]);
  else if(s%2===0&&b>=24&&r()<.55)out.push(['strm',.2*hi,-.2,[t.tone([2,4,0][s%3]),3]]);
  if(full){const f=t.form[(b>>1)%8],q=f.find(n=>n.at===(b%2)*L+s);
    if(q&&b>=(first?4:16)){const v={reed:.15,flu:.24,str:.34,bell:.2},i=N.i,a=N.a,o=S===4?1:0;out.push([i,v[i]*hi*push,.12,[t.tone(q.x),q.d]]);
      if(q.d>=4&&r()<.4)out.push([i,v[i]*.4*hi,.12,[t.tone(q.x+1),1]]);
      if(b>=40)out.push([a,v[a]*.8*hi,-.4,[t.tone(q.x+(b%16>=8?2:0))+(o&&a!=='str'?12:0),q.d]])}}
  if(b===2&&s===0&&(first||t.k%3===0))out.push(['voice',1.15,0,['world_'+N.n.toLowerCase(),9]]);
  return out;
}
// What sounds on one sixteenth note: [sound, volume, side, extra]
function events(t,b,s,p,first,last){
  const len=p.len||16,out=[],r=rng(t.seed+b*32+s),x=(b+s/len)/MIX,y=(b+s/len-STEP)/MIX,go=first||b>=MIX;
  const hi=(first||x>=1?1:Math.sin(x*Math.PI/2))*(y>0?Math.cos(y*Math.PI/2):1),low=(first||b>=8)&&b<STEP+8,on=k=>p[k][s]==='x';
  if(last){if(s%2===0)out.push(['snare',.12+.02*s,0]);if(s%4===0)out.push(['kick',.8,0]);return out}      // one bar of build-up before a new style
  if(s===0&&b%16===0&&(first||b>=MIX)&&y<0)out.push(['crash',b?.12:.24,0]);
  if(p.nation)return folkEvents(out,t,b,s,p,r,hi,first,y);
  const W=where(t,b),{S,up,still}=W,bar=16*15/p.speed,big=p.feel==='peak'?1.15:1,gap=still&&W.left===1&&s>=14&&t.dk[t.drops.indexOf(W.nd)]==='cut';
  // the way into a peak: the kick stops for two bars, noise rises, the snare runs faster
  if(s===0&&W.left===4&&b<STEP)out.push(['riser',.42*big,0]);
  if(s===0&&W.since===0){out.push(['boom',.85*big,0]);out.push(['crash',.28,0])}
  if(gap)return out;                                   // the trick of holding the breath: an eighth of silence before the hit
  if(still){const q=W.left===1;if(q?s%2===0||s>=8:s%4===0)out.push([p.snare?'snare':'clap',.3+.013*(s+(q?16:0)),0]);if(s%4===0&&(!q||s<8))out.push(['kick',.7,0]);if(s%4===2)out.push(['bass',.36,0,0,900+(q?500:0)])}
  if(low&&on('kick')&&!still&&!(b%8===7&&s>=14)&&!(b%16===11&&s>=12)&&!(W.kind==='half'&&W.since<4&&s>=8&&s<14))out.push(['kick',.85,0]);
  if(low&&W.kind==='double'&&W.since>=0&&W.since<8&&!p.snare&&(s===6||s===14||(b%4===3&&s===10)))out.push(['kick',.5,0]);
  if(W.kind==='tribal'&&W.since>=0&&W.since<8&&!still&&'x..x..x.x..x.xx.'[s]==='x')out.push(['tom'+(s*7+b)%3,.3*hi,s%2?-.4:.4]);
  if(low&&!still&&(t.bs.includes(s)||(up&&b%8>=4&&t.bs2.includes(s)))){const j=t.bs.indexOf(s),i=j<0?s:j,a=p.bt==='acid'||p.bt==='donk';out.push(['bass',(.2+.3*p.bass/100)*(a&&r()<.3?1.25:1)*(j<0?.8:1),0,t.bn[(i+(b%4===3?3:0))%8]+(up&&t.oct[s]&&p.bt!=='reese'?12:0),500+(100-p.dark)*18*(.5-.5*Math.cos(b*Math.PI/8))+(p.bt==='acid'?500:150)+(up?450:S===1?(W.len-W.left)*180:0)])}
  const d=(.55+.8*p.drums/100)*(up?1.12:S===0&&b<16&&!first?.85:1)*big;
  if(on('open')&&!still)out.push(['open',.16*d*hi*(up?1.2:1),.15]);
  if(on('hat'))out.push(['hat',(s%4?.09:.05)*d*hi*(.7+.6*r()),-.25,[s%3]]);
  if(r()<.16&&go&&!still)out.push([p.snare?'snare':'hat',.05*d*hi,.35,p.snare?undefined:[1]]);   // ghost notes, as a drummer's hand leaves them
  if(up&&s%4===2)out.push(['ride',.07*d*hi,.3]);
  if(on('clap')&&!still)out.push([p.snare?'snare':'clap',(p.snare?.42:.27)*d*hi,0]);
  if(b%8===7&&s>=12&&go&&!still)out.push([p.snare?'snare':'clap',.07*(s-10)*d*hi,.2]);
  if((t.ps.includes(s)||(up&&b%4===3&&s>=10))&&r()<.88){const j=Math.max(0,t.ps.indexOf(s))%4;out.push(['perc'+j,(.07+.14*p.perc/100)*hi*(up?1.2:1),j%2?-.5:.5])}
  if(p.mt!=='none'&&t.ss.includes(s)&&(p.mt!=='stab'||b%2===0||r()<.5)){const c=700+(100-p.dark)*32+900*(.5-.5*Math.cos(b*Math.PI/16))+(S===1?(W.len-W.left)*420:up?900:0),n=t.sn[(b>>1)%4];
    out.push(p.mt==='arp'?['pluck',.17*p.melody/100*hi,r()-.5,[n+t.ch[t.ar[s]%t.ch.length]+(t.ar[s]>=t.ch.length?12:0),c]]:['chord',(p.mt==='keys'?.17:.2)*p.melody/100*hi,.1,[n,c]])}
  // a melody of its own that appears only in the peaks, and answers itself the second time
  if(up&&(W.since>=8||W.pd===t.drops.length-1||p.feel==='melodic')){const q=t.ld[(b%2)*16+s];if(q!==null&&!(b%8>=6&&S===2)&&p.melody>5)out.push([t.lk,(t.lk==='lead'?.15:.13)*(.4+p.melody/80)*hi,s%2?-.35:.35,[q+t.sn[(b>>1)%4]+((S===4||W.pd===t.drops.length-1)&&b%4>=2?12:0),2200+(100-p.dark)*25]])}
  // the message: three lines on the way up, and the fourth lands exactly on the first peak; short calls lead into the others
  if(t.story){const d0=t.drops[0],at=[(d0-14)*16,(d0-10)*16,(d0-6)*16].concat(d0*16-Math.ceil(LINES[t.story[3]][1]/(bar/16))),i=at.indexOf(b*16+s);if(i>=0)out.push(['voice',.8,0,[t.story[i],9],i===3])}
  if(W.left<=4&&W.pd>=0&&b<STEP&&hash(t.seed+'q'+W.nd)%100<p.vocal+15){const c=t.calls[W.pd+1];if(b*16+s===W.nd*16-Math.ceil(LINES[c][1]/(bar/16)))out.push(['voice',.8,0,[c,9],true])}
  // a short phrase that keeps coming back, sometimes chopped
  if(go&&y<0&&t.hook[0]&&(!t.story||b>=t.drops[0]+2)&&!still&&(W.kind!=='half'||W.since>4)&&hash(t.seed+'v'+(b>>1))%100<p.vocal){const h=t.hook[(b>>3)%2];if(b%2===1&&s===0)out.push(['voice',.5,0,[h,3]]);if(b%8===6&&[8,11,14].includes(s))out.push(['voice',.42,s===11?-.4:.4,[h,.17]])}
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
  const bass=n=>{const f=t.root*2**(n/12),bt=p.bt,L=bt==='reese'?.62:bt==='rumble'?.13:bt==='acid'?.15:.21,g=u=>Math.min(1,u/.005)*Math.min(1,(L-u)/.02);
    return make(L,bt==='acid'?u=>.6*saw(2*f*u)*g(u):bt==='reese'?u=>.4*(saw(f*.993*u)+saw(f*1.007*u+.3)+Math.sin(T*f*u))*g(u):bt==='donk'?u=>Math.tanh(1.5*Math.sin(T*f*u+2.4*Math.exp(-u/.05)*Math.sin(T*f*2*u))*Math.exp(-u/.2))*g(u):bt==='roll'?u=>.7*(.6*saw(f*u)+.7*Math.sin(T*f*u))*Math.exp(-u/.16)*g(u):u=>Math.tanh(1.3*(Math.sin(T*f*u)+.35*Math.sin(2*T*f*u+.4)+.12*Math.sin(3*T*f*u))*Math.exp(-u/.28))*g(u))};
  const chord=n=>{const k=p.mt==='keys';return make(k?.7:.55,u=>{let x=0;for(const c of t.ch){const f=t.root*4*2**((c+n)/12);if(k)x+=Math.sin(T*f*u+1.6*Math.exp(-u/.12)*Math.sin(T*f*2*u));else for(const z of[.996,1.004])x+=saw(f*z*u+c*.13)}return x*(k?.9:.6)*Math.exp(-u/(k?.2:.11))*Math.min(1,u/.003)})};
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
  return(name,x)=>{const id=name+(x??'');if(folk[name])return store[id]??=folk[name](...x);if(name==='lead')return store[id]??=lead(x);if(name.startsWith('tom'))return store[id]??=tom(+name[3]);return store[id]??=recipe[name]?.()??(name[0]==='p'&&name!=='pluck'?perc(+name[4]):name==='bass'?bass(x):name==='chord'?chord(x):pluck(x))};
}
// Where we are in the day's program at the time ms
const whereAt=(ms,get,order,force)=>{const h=Math.floor(ms/HOUR),style=force||styleAt(ms,order),p=taste(style,get(style)),N=style==='world'?nationAt(h*HOUR):null;if(N)Object.assign(p,{speed:N.speed,len:N.len,nation:N,grit:0,swing:0});const len=p.len||16,st=15/p.speed,n=(ms-h*HOUR)/1000/st,bar=Math.floor(n/len),total=Math.floor(3600/st/len);
  return{h,style,p,st,n,bar,k:Math.floor(bar/STEP),key:h+style,len,last:!force&&bar>=total-1}};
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
  kit(w,k){const id=w.key+k;if(!this.kits.has(id)){if(this.kits.size>4)this.kits.delete(this.kits.keys().next().value);const col=j=>w.p.nation?w.p:colour(w.p,w.style,feelAt(w.key,(j*STEP+MIX)*16*w.st)),p=col(k),t=plan(w.key,k,p);this.kits.set(id,{t,p,o:sounds(this.R,t,p)});this.need?.([...(t.story||[]),...(t.calls||[]),...(plan(w.key,k+1,col(k+1)).story||[])].filter(Boolean))}return this.kits.get(id)}
  // lay out every sound that starts before `until`
  notes(until){
    let ms=this.next??this.from;
    while(ms<until){const w=whereAt(ms+.01,this.get,this.order,this.force),i=this.next===null?Math.ceil(w.n-1e-6):Math.round(w.n),h0=w.h*HOUR,at=h0+i*w.st*1000,s=((i%w.len)+w.len)%w.len;
      if(at>=h0+HOUR-1){this.next=ms=h0+HOUR;continue}
      if(at>=until&&this.next===null){this.next=at;return}
      w.bar=Math.floor(i/w.len);w.k=Math.floor(w.bar/STEP);const f=Math.round((at-this.from)/1000*this.R);
      {const j=w.k>0&&w.bar-w.k*STEP<MIX?w.k-1:w.k,b=w.bar-j*STEP,t=this.kit(w,j).t,W=t.drops&&where(t,b);this.set.push([f,Math.round(3*w.st*this.R),.76+w.p.grit/600,.12+w.p.echo/55,W&&W.left<=W.len&&b<STEP?(1-(W.left-s/16)/W.len)**2*(W.pd<0?140:95):0])}
      const sw=s%2?w.st*w.p.swing/260:0;
      for(const j of[w.k-1,w.k]){const b=w.bar-j*STEP;if(j<0||b>=BARS||(w.last&&j<w.k))continue;const k=this.kit(w,j);for(const e of events(k.t,b,s,k.p,j===0,w.last)){const loose=e[0]==='hat'||e[0]==='open'||e[0]==='chord'||e[0]==='pluck'||e[0]==='str'||(e[0][0]==='p')?(hash(e[0]+b+','+s+k.t.seed)%1000/1000-.5)*.009:0;this.add(k,e,Math.max(0,f+Math.round((sw+loose)*this.R)),k.p)}}
      this.next=ms=at+w.st*1000}
  }
  add(k,[name,vol,pan,x,cut],f,p){
    if(name==='voice'&&LINES[x[0]])this.tell?.(x[0],f);
    const v={f,i:0,vol,lp:null,hp:null,rate:1,l:1,r:1,wet:{chord:1,pluck:.8,lead:.7,voice:.45,clap:.3,snare:.12,str:.35,strm:.3,flu:.6,reed:.4,bell:.5,riser:.4}[name]??(name[0]==='p'?.3:0),bus:['kick','bass','snare','voice','boom','dum'].includes(name)?0:1};
    if(name==='voice'){v.b=this.vox[x[0]];if(!v.b)return;if(LINES[x[0]]){v.rate=24000/this.R;v.wet=cut===true?1:/divine/.test(x[0])?.7:.4;this.says.push([f,f+Math.floor(v.b.length/v.rate)])}const kd=VOICES[x[0]]?.kind;if(kd==='choir'||kd==='robot'){let q=k.t.root*2/130.81;if(q<.75)q*=2;v.rate=q}v.n=Math.min(Math.floor((v.b.length-1)/v.rate),x[1]<1?Math.round(x[1]*this.R/v.rate):1e9);v.cut=x[1]<1}
    else if(name==='bass'){
      // one bass at a time: the old note lets go when the new one comes, otherwise they rattle against each other
      for(const o of this.live)if(o.bass&&o.f<f&&o.f+o.n>f){o.n=f-o.f+Math.round(.006*this.R);o.cut=true;o.fade=.006}
      v.bass=true;v.b=k.o('bass',x);v.lp={q:p.bt==='acid'?9:1.5,a:cut*2.2,z:Math.max(120,cut*.6),s:[0,0,0,0]}}
    else if(name==='chord'||name==='pluck'||name==='lead'){v.b=k.o(name,x[0]);v.lp={q:2,a:x[1],z:x[1],s:[0,0,0,0]};v.hp=[0,0,0,0]}
    else v.b=k.o(name,Array.isArray(x)?x:undefined);
    v.n??=v.b.length;if(pan){const a=(pan+1)*Math.PI/4;v.l=Math.cos(a);v.r=Math.sin(a)}
    if(name==='kick')this.kicks.push(f);this.live.push(v);
  }
  filt(type,f,q){const w=2*Math.PI*Math.min(f,this.R*.49)/this.R,c=Math.cos(w),al=Math.sin(w)/2/10**(q/20),a0=1+al,g=type==='lp'?(1-c)/2:(1+c)/2;return[g/a0,(type==='lp'?2*g:-2*g)/a0,g/a0,-2*c/a0,(1-al)/a0]}
  render(N){
    const R=this.R,F=this.frame,A=[0,1].map(()=>new Float32Array(N)),D=[0,1].map(()=>new Float32Array(N)),E=new Float32Array(N);
    this.set=this.set?.slice(-1)||[];this.kicks=(this.kicks||[]).filter(k=>k>=F);this.notes(this.from+(F+N)/R*1000);this.kicks.sort((a,b)=>a-b);
    const hp=this.filt('hp',200,1),tmp=new Float32Array(N);
    for(const v of this.live){
      const s=Math.max(0,v.f+v.i-F),m=Math.min(N-s,v.n-v.i);if(m<=0)continue;const b=v.b;
      if(v.rate===1)for(let j=0;j<m;j++)tmp[j]=b[v.i+j]*v.vol;else for(let j=0;j<m;j++){const p=(v.i+j)*v.rate,a=p|0;tmp[j]=(b[a]+(b[a+1]-b[a])*(p-a))*v.vol}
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
    for(let j=0;j<N;j++){while(si<st.length&&st[si][0]<=F+j){this.dn=st[si][1];this.mt=st[si][2];this.sg=st[si][3];this.cutTo=st[si][4];si++}
      this.mg+=((this.mt??this.mg)-this.mg)*.001;mg[j]=this.mg;const x=E[j]*this.sg;E[j]=x;const y=g*(x-x2)-a1*y1-a2*y2;x2=x1;x1=x;y2=y1;y1=y;
      const r=(this.dp-this.dn+Z)%Z,l=this.dl[r],q=this.dr[r];this.dl[this.dp]=y+q*.5;this.dr[this.dp]=l;this.dp=(this.dp+1)%Z;
      D[0][j]+=l*pl[0]+q*pl[1];D[1][j]+=l*pl[1]+q*pl[0]}
    this.bz=[x1,x2,y1,y2];this.room(E,D,N);
    // everything soft steps back for a moment under each kick
    let ki=0;const h=Math.round(.02*R),dec=Math.exp(-1/(.08*R));
    for(let j=0;j<N;j++){if(ki<this.kicks.length&&this.kicks[ki]<=F+j){this.dk=0;ki++}const t=this.dk<h?.42:1-(1-this.duck)*dec;this.duck=this.dk<h?this.duck+(t-this.duck)*.03:t;this.dk++;
      const talk=this.says.some(q=>F+j>=q[0]&&F+j<q[1]);this.vg+=((talk?.5:1)-this.vg)*.0003;for(const c of[0,1])A[c][j]=(A[c][j]+D[c][j]*this.duck*this.vg)*mg[j]}
    this.says=this.says.filter(q=>q[1]>F);this.sweep(A,N);this.listen(A,N);
    this.frame+=N;return A;
  }
  // the high-pass sweep over the whole mix, spoken words included only a little
  sweep(A,N){const R=this.R,st=this.set;let si=0,to=this.hz;for(let j=0;j<N;j++){while(si<st.length&&st[si][0]<=this.frame+j){to=st[si][4];si++}this.hz+=(to-this.hz)*(to<this.hz?.02:.0006);if(this.hz>1){const a=1-Math.exp(-6.2832*this.hz/R);for(const c of[0,1]){this.lo[c]+=a*(A[c][j]-this.lo[c]);A[c][j]-=this.lo[c]}}else for(const c of[0,1])this.lo[c]*=.99}this.hz=this.hz<1&&!to?0:this.hz}
  // Gaia's ear: she measures what is really playing and slowly corrects its loudness, so no style is too weak or too harsh
  listen(A,N){let e=0;for(let j=0;j<N;j+=4)e+=A[0][j]*A[0][j]+A[1][j]*A[1][j];e=e/(N/2);const w=Math.min(1,N/this.R/12);this.ear=this.ear?this.ear+(e-this.ear)*w:e||.08;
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
