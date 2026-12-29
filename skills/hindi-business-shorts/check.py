"""Run before manual viewing. Does not check narrative quality or rights."""
import json, subprocess, sys
from fractions import Fraction
def errors(meta):
    streams=meta['streams']
    v=next((x for x in streams if x['codec_type']=='video'),None)
    e=[]
    if not v or v['width']*16!=v['height']*9:e.append('Expected 9 by 16 portrait video')
    if v and not 23.9<=float(Fraction(v['avg_frame_rate']))<=60:e.append('Check frame rate')
    if not any(x['codec_type']=='audio' for x in streams):e.append('Missing audio')
    if not 60<=float(meta['format']['duration'])<=120:e.append('Outside requested 60–120 seconds')
    return e
if __name__=='__main__':
    path=sys.argv[1]
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path]))
    issues=errors(meta)
    if issues:sys.exit('\n'.join(issues))
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',path,'-f','null','-'],check=True)
    print('Streams and decode passed. Check the story, captions, mix and rights manually.')
