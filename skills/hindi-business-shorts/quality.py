"""Check actual shot metadata, then require human signoffs. No publication calls."""
import json,sys,hashlib,subprocess
from pathlib import Path
from fractions import Fraction
def frames(rows,n,w,h):
    issues={}
    def flag(i,key): issues.setdefault(key,i)
    count=0
    for i,row in enumerate(rows):
        count+=1
        if row.get('frame')!=i:flag(i,'missing or repeated frame index')
        ids=set(); designs=set()
        for actor in row['cast']:
            k=actor['id']
            if k in ids:flag(i,'duplicate actor '+k)
            if actor['design'] in designs:flag(i,'reused likeness '+actor['design'])
            ids.add(k);designs.add(actor['design'])
            x,y,X,Y=actor['head']
            if not (.065*w<=x<X<=.88*w and .10*h<=y<Y<=.78*h):flag(i,'head outside safe area '+k)
        if not row.get('shot'):flag(i,'missing shot')
        if row.get('caption'):
            x,y,X,Y=row['caption']
            if not (.065*w<=x<X<=.88*w and .12*h<=y<Y<=.78*h):flag(i,'caption outside safe area')
    if count!=n:flag(count,'wrong frame count')
    return issues
def review(report,digest):
    issues=[]
    if report.get('sha256')!=digest:issues.append('stale review')
    for k in ['opening','setback','turn','payoff','performance','continuity','sound','facts']:
        r=report.get(k,{})
        if r.get('rating')!=2 or not str(r.get('evidence','')).strip():issues.append(k)
    for k in ['heard_verbatim','numbers_checked','silent_review','native_listener','rights','owner_review']:
        if report.get(k) is not True:issues.append(k)
    return issues
def main():
    movie,log,report=map(Path,sys.argv[1:])
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',movie]))
    v=next(x for x in info['streams'] if x['codec_type']=='video')
    a=next(x for x in info['streams'] if x['codec_type']=='audio')
    problems=[]
    if (v['width'],v['height'])!=(1080,1920) or Fraction(v['avg_frame_rate'])<24:problems.append('format')
    if not 60<=float(v['duration'])<=120 or abs(float(a['duration'])-float(v['duration']))>.10:problems.append('duration')
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',movie,'-f','null','-'],check=True)
    with log.open() as f:bad=frames(map(json.loads,f),int(v['nb_frames']),v['width'],v['height'])
    key=hashlib.sha256(movie.read_bytes()).hexdigest()
    pending=review(json.loads(report.read_text()) if report.exists() else {},key)
    print(json.dumps(dict(sha256=key,frames=v['nb_frames'],technical=problems,framing=bad,review=pending),indent=2))
    return 1 if bad or problems else 2 if pending else 0
if __name__=='__main__':sys.exit(main())
