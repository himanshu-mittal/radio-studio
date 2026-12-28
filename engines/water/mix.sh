set -eu
ffmpeg -loglevel error -y -i silent.mp4 -i voice.wav -stream_loop -1 -i ../../engines/forest/forest.wav -i rain.wav -filter_complex "[1:a]volume=-2dB[a];[2:a]volume=28dB,afade=t=in:d=0.5,afade=t=out:st=90:d=3[b];[3:a]afade=t=in:d=1.8,afade=t=out:st=12:d=6,adelay=53900:all=1[c];[a][b][c]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.94[m]" -map 0:v -map "[m]" -c:v copy -c:a aac -b:a 160k -movflags +faststart water.mp4
cp captions.vtt water.vtt
cp test8.jpg water.jpg
