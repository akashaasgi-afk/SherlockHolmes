#!/bin/bash
# name prompt frames seed
cd "$(dirname "$0")"
./build/bin/sd-cli -M vid_gen --diffusion-model dit.gguf --t5xxl t5.gguf --tae tae.safetensors --diffusion-fa -i in416.png -p "$2" -n "camera movement, zoom, blurry, deformed hands, extra fingers, static" --cfg-scale 1 --steps ${5:-4} --sampling-method euler --flow-shift 5 -W 416 -H 544 --video-frames $3 --fps 24 -s $4 -t 2 -o $1.avi > $1.log 2>&1
echo exit $? >> $1.log
