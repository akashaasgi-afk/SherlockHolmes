#!/bin/bash
# name prompt seed : a new pose of the same woman in the same room (FLUX.2 klein 4B, Apache 2.0)
cd "$(dirname "$0")"
./build/bin/sd-cli --diffusion-model klein.gguf --llm qwen4b.gguf --tae taef2.safetensors --diffusion-fa -r ref.png -p "$2" --cfg-scale 1 --steps 4 -W 512 -H 672 -s $3 -t 2 -o k_$1.png > k_$1.log 2>&1; echo exit $? >> k_$1.log
