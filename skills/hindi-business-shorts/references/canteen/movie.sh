set -eo pipefail
node render.cjs film | ffmpeg -v error -y -f image2pipe -framerate 24 -vcodec mjpeg -i - -i voice.wav -af loudnorm=I=-16:TP=-2:LRA=8 -c:v libx264 -threads 3 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart Meena.mp4
