# DJ Gaia's avatar
Chosen by the Architect on 30 December 2026: Canva image MAHfMxKYTEM (orange jumper), crop in radio/dj.jpg. Crowd behind her, none in front. The room must never move, only she and the crowd. Signs must be exact: a true heart with an open gap between the hands; the kiss is kissed on the hand and then sent forward. No on and off button.
All free, on the processor (8 GB of memory: one heavy thing at a time).
1. pose.sh: an exact pose as a still picture, FLUX.2 klein 4B in stable-diffusion.cpp (Apache 2.0), about 25 minutes. Best for hands: the small video model cannot make exact fingers.
2. run.sh: a short moving clip with Wan 2.2 TI2V 5B Turbo, 25 frames in about 20 minutes, tiny decoder (taew2_2). Best for turns and dancing. Frames after about 20 get worse.
3. prep.py (clips) and pose_prep.py (poses): colour, cut-out (MODNet), sharper face (GFPGAN 1.4), one still room. recut.py for fast turns and raised arms, where the cut-out loses hair or hands; look at the result every time.
4. bake2.py (clips) and bake3.py (poses that move on the beat): 8 beats, 15 frames a beat, 30 fps, every extreme on a beat, first pose = last pose.
   dance 0,16,2,17,1,14,3,16,0 | wave 0,12,9.5,16,10,16.5,10.5,14,0 | spin2 0,9,18,28,32,26,16,7,0 | groove2 0,12,21,15.5,23,16,22,11,0
   bake3 heart: "heart:0>10,@heart x7,heart:0>10" .5,.52,1.4,6 | peace: "wave:0>11,@peace x7,wave:0>11" | kiss: "kiss:0,kiss:14,kiss:17,@blow x5,kiss:0>9" .53,.42,3,7,1
5. radio/dj.js: eight beats of a sign, eight beats of dance. A new sign = a file dj-NAME.mp4 and its name in SIGNS.
6. New moves (31 December 2026): the list is radio/moves.json, `{"n":"NAME","w":WEIGHT}`; dj.js finds the file dj-NAME.mp4 by itself. "Looks down at the mixer" (dj-down.mp4): Wan would not lower the head (she kept smiling at the camera, and the jumper turned pink), so it is a pose: `pose.sh down "...her head is bowed forward and her face is turned down..." 51` (20 minutes), `pose_prep.py down`, `bake3.py dj-down.mp4 "dance:0>5,@down x7 with commas,dance:0>5"`. In bake3 the table `head` says how far the head travels, so no double face is seen. This way is the best for every new move with a clear pose.
