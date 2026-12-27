#!/bin/sh
set -eu
[ $# -eq 2 ] || { echo "usage: scripts/master.sh INPUT_AUDIO OUTPUT.mp3" >&2; exit 1; }
target="I=-19:TP=-1.5:LRA=11"
stats=$(ffmpeg -nostdin -hide_banner -i "$1" -map 0:a:0 -ac 1 -af "highpass=f=70,loudnorm=$target:print_format=json" -f null - 2>&1)
get() { printf '%s\n' "$stats" | sed -n "s/.*\"$1\" : \"\([^\"]*\)\".*/\1/p" | tail -1; }
measured="measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset)"
ffmpeg -nostdin -hide_banner -loglevel error -y -i "$1" -map 0:a:0 -ac 1 -ar 44100 \
  -af "highpass=f=70,loudnorm=$target:$measured,aresample=44100" -c:a libmp3lame -b:a 96k "$2"
ffmpeg -nostdin -hide_banner -i "$2" -map 0:a:0 -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E '^ +(I|Peak):'
