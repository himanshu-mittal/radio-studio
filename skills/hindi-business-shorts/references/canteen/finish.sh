set -e
ffmpeg -v error -y -i Meena.mp4 -i improved/insert.mp4 -i ledger/ledger.mp4 -filter_complex "[1:v]setpts=PTS-STARTPTS+1095/24/TB[in];[2:v]setpts=PTS-STARTPTS+1344/24/TB[book];[0:v][in]overlay=enable='between(n,1095,1343)'[partial];[partial][book]overlay=enable='between(n,1344,1566)'[v]" -map '[v]' -map 0:a -c:v libx264 -threads 4 -crf 16 -preset veryfast -c:a copy -movflags +faststart Meena-final.mp4
ffmpeg -v error -y -ss 45.625 -i Meena.mp4 -ss 45.625 -i Meena-final.mp4 -filter_complex '[0:v][1:v]hstack,scale=1080:960[v]' -map '[v]' -map 0:a -t 10.33 -c:v libx264 -threads 3 -preset veryfast -crf 15 -c:a aac -movflags faststart animation-comparison.mp4
python ../../check.py Meena-final.mp4
