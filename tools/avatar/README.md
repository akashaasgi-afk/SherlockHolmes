# DJ Gaia's avatar
Chosen by the Architect on 30 December 2026: Canva image MAHfMxKYTEM (orange jumper), crop in radio/dj.jpg. Crowd behind her, none in front. The room must never move, only she and the crowd.
1. run.sh makes a short clip from the picture with Wan 2.2 TI2V 5B Turbo (Q4_0) in stable-diffusion.cpp on the processor: about 18 minutes for 25 frames at 416x544. Use the tiny decoder (taew2_2). Nothing heavy may run beside it: 8 GB of memory is just enough.
2. prep.py: colour, cut-out (MODNet), sharper face (GFPGAN 1.4), and one still room without her (`prep.py room dance wave heart kiss`, then `prep.py heart 25`).
3. bake2.py puts her in front of the still room, makes the crowd jump on the beat and orders the good frames so that every extreme of a movement lands on a beat (15 frames a beat, 30 fps, 8 beats, first pose = last pose).
   dance 0,16,2,17,1,14,3,16,0 | wave 0,12,9.5,16,10,16.5,10.5,14,0 | heart 0,12,20,17.5,22,18,21,11,0 with hearts .5,.36,2,6 | kiss 0,14,18,10,16,9.5,17,9,0 with hearts .5,.33,2.6,6.4
4. radio/dj.js: eight beats of a sign, eight beats of dance. A new sign = a file dj-NAME.mp4 and its name in SIGNS.
