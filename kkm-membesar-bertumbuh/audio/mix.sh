#!/bin/sh
# VO narrator hijrah (ElevenLabs eleven_v3, flow 2q1UWFCkcJ3ExANJwYOs) + EP5 music bed -> mux into video
# usage: sh audio/mix.sh in.mp4 out.mp4
D=$(dirname $0)
ffmpeg -y -loglevel error -i "$1" \
 -i $D/v1_t.wav -i $D/v2_t.wav -i $D/v3_t.wav -i $D/v4_t.wav -i $D/v5_t.wav -i $D/v6_t.wav -i $D/v7_t.wav -i $D/v8_t.wav -i $D/music.mp3 \
 -filter_complex "\
[1]adelay=250|250[a1];[2]adelay=5600|5600[a2];[3]adelay=12800|12800[a3];[4]adelay=20400|20400[a4];\
[5]adelay=27000|27000[a5];[6]adelay=39000|39000[a6];[7]adelay=48400|48400[a7];[8]adelay=57000|57000[a8];\
[a1][a2][a3][a4][a5][a6][a7][a8]amix=inputs=8:normalize=0,aformat=channel_layouts=stereo,volume=1.0[vo];\
[9]volume=0.16,afade=t=in:d=1.5,afade=t=out:st=63.5:d=2.5[mu];\
[vo][mu]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000[out]" \
 -map 0:v -map "[out]" -c:v copy -c:a aac -b:a 192k -t 66 -movflags +faststart "$2"
