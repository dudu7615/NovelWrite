#!/bin/bash

# ffmpeg -i data/video/0.mp4 -vf fps=10 data/imgs/0/%d.png

mkdir -p data/imgs/${1}
ffmpeg -i "data/video/${1}" -vf fps=10 "data/imgs/${1}/%d.png"
