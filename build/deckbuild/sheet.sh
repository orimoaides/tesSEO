#!/bin/bash
# 使い方: sheet.sh 出力名 画像4枚
cd "$(dirname "$0")/out"
o=$1; shift
ffmpeg -loglevel error -y -i "$1" -i "$2" -i "$3" -i "$4" -filter_complex "xstack=inputs=4:layout=0_0|w0_0|0_h0|w0_h0" -q:v 3 "$o"
