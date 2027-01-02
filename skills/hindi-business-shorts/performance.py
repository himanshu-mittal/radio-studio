"""Offline Hindi Short checks for the final mix, timed transcript and planned motion."""
import argparse
import difflib
import hashlib
import json
import re
import subprocess
import unicodedata
from pathlib import Path

def words(text):
    raw = unicodedata.normalize('NFC', text)
    return ''.join(c if unicodedata.category(c)[0] in 'LMN' else ' ' for c in raw).split()

def seconds(stamp):
    if not re.fullmatch(r'\d{2,}:[0-5]\d:[0-5]\d\.\d{3}', stamp):
        raise ValueError('Expected HH:MM:SS.mmm in VTT')
    h, m, s = stamp.split(':')
    return int(h)*3600 + int(m)*60 + float(s)

def transcript(vtt, script, duration):
    """Simple timed WebVTT, one cue per block, without markup or cue settings."""
    header, *blocks = re.split(r'\n\s*\n', vtt.strip())
    if header.lstrip('\ufeff') != 'WEBVTT' or not blocks:
        raise ValueError('Missing WEBVTT header or timed cues')
    text, errors, end = [], [], 0
    for i, block in enumerate(blocks, 1):
        timing, *lines = block.splitlines()
        start, stop = map(seconds, timing.split(' --> '))
        tokens = words(' '.join(lines))
        if start < end or not start < stop <= duration+.001 or not tokens:
            errors.append(f'Cue {i} overlaps, is empty or out of range')
        end = stop
        text.extend(tokens)
    original = words(script)
    for tag,a,b,c,d in difflib.SequenceMatcher(None, original, text, autojunk=False).get_opcodes():
        if tag != 'equal':
            errors.append(dict(script=original[a:b],captions=text[c:d],word=a+1))
    return errors

def motion(path, beat, duration):
    """Decode the specified action region. A changing image alone cannot prove acting."""
    start, stop = beat['window']
    x,y,w,h = beat['roi']
    if not (0 <= start < stop <= duration and 0 <= x < x+w <= 1 and 0 <= y < y+h <= 1):
        raise ValueError('Action outside movie')
    filters = f'fps=8,crop=iw*{w}:ih*{h}:iw*{x}:ih*{y},scale=64:64,format=gray'
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(start),'-i',str(path),
          '-t',str(stop-start),'-vf',filters,'-f','rawvideo','-'])
    frames = [raw[i:i+4096] for i in range(0,len(raw),4096)]
    if len(frames)<3:
        raise ValueError('Action window too short')
    distances = [sum(abs(a-b)>18 for a,b in zip(frames[0],f))/4096 for f in frames[1:]]
    return dict(action=beat['action'],window=[start,stop],peak_change=round(max(distances),4),
                inspect_static=max(distances)<.025)

def framing(path):
    # Sample the middle of the filmed space, leaving out titles and subtitles.
    # Use areas, not edges, so that slight movement doesn't look like a cut.
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-an',
        '-vf','fps=2,crop=iw:ih*0.48:0:ih*0.23,scale=12:12:flags=area,format=rgb24',
        '-f','rawvideo','-'])
    frames = [raw[i:i+432] for i in range(0,len(raw),432)]
    if not frames:
        return {'advisory':['No visual samples available']}
    def changed(a,b):
        return sum(max(abs(a[j]-b[j]) for j in range(i,i+3))>30
                   for i in range(0,432,3))/144
    # Group by a fixed representative, so a slow drift cannot chain shots.
    groups=[]
    for i,f in enumerate(frames):
        match=next((g for g in groups if changed(g[0],f)<.30),None)
        if match is None:
            match=[f,[]]
            groups.append(match)
        match[1].append(i)
    largest=max(groups,key=lambda g:len(g[1]))[1]
    share=len(largest)/len(frames)
    return dict(samples=len(frames),dominant_fraction=round(share,3),
        inspect_seconds=[i/2+.25 for i in (largest[0],largest[len(largest)//2],largest[-1])],
        advisory=['Check for repeated staging across story beats'] if share>.50 else [])

def run():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('movie','story','subtitles','actions'):
        ap.add_argument(name,type=Path)
    args=ap.parse_args()
    secs=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_entries','stream=duration','-of','default=nw=1:nk=1',str(args.movie)]))
    script=' '.join(b.get('say','') for b in json.loads(args.story.read_text())['beats'])
    issues=transcript(args.subtitles.read_text(),script,secs)
    actions=[motion(args.movie,b,secs) for b in json.loads(args.actions.read_text())]
    print(json.dumps(dict(sha256=hashlib.sha256(args.movie.read_bytes()).hexdigest(),
        transcript_issues=issues,actions=actions,framing=framing(args.movie)),ensure_ascii=False,indent=2))
    return int(bool(issues) or not actions or any(a['inspect_static'] for a in actions))

if __name__=='__main__':
    raise SystemExit(run())
