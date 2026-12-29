"""python motion_qa.py motion.json
Consecutive frames with frame and actors. Each actor has planted (both ankles
fixed), ankle.L/R and wrist.L/R xyz in metres, knee.L/R and elbow.L/R
flexion in degrees. Use per-foot planted.L/R overrides during walking.
"""
import json, math, sys

def review(rows):
    if len(rows)<2 or not rows[0]['actors']:
        raise ValueError('Need consecutive samples')
    peaks={}
    anchors={}
    for i,row in enumerate(rows):
        prev=rows[max(i-1,0)]
        if (i and row['frame']!=prev['frame']+1) or row['actors'].keys()!=prev['actors'].keys():
            raise ValueError('Discontinuous samples')
        for name,a in row['actors'].items():
            b=prev['actors'][name]
            for side in ('.L','.R'):
                def record(key,value):
                    if not math.isfinite(value): raise ValueError('Nonfinite sample')
                    if key not in peaks or peaks[key][0]<value:
                        peaks[key]=[round(value,7),row['frame'],name+side]
                for joint in ('knee','elbow'):
                    k=joint+side
                    record(joint+'_step_deg',abs(a[k]-b[k]))
                k='wrist'+side
                record('wrist_step_m',math.dist(a[k],b[k]))
                key=name,side
                if a.get('planted'+side,a.get('planted',False)):
                    pos=a['ankle'+side]
                    record('plant_drift_m',math.dist(pos,anchors.setdefault(key,pos)))
                else: anchors.pop(key,None)
    return peaks

if __name__=='__main__':
    with open(sys.argv[1]) as f: print(json.dumps(review(json.load(f)),indent=2))
