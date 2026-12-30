# DJ Gaia's avatar
Chosen by the Architect on 30 December 2026: Canva image MAHfMxKYTEM (orange jumper), crop in radio/dj.jpg. Crowd behind her, none in front.
1. run.sh makes a short clip from the picture with Wan 2.2 TI2V 5B Turbo (Q4_0) in stable-diffusion.cpp on the processor, about 23 minutes for 33 frames at 416x544. Use the tiny decoder (taew2_2); the full one takes an hour. Frames after about 18 get worse.
2. bake.py orders the good frames so that each extreme of the movement lands on a beat (15 frames a beat, 30 fps).
   dance: 0,16,2,17,1,14,3,16,0   wave: 0,12,9.5,16,10,16.5,10.5,14,0
3. radio/dj.js keeps the clips on the beat of the radio. She waves at the start and then every 64 beats.
