from director import *
from director import _route
cases=[
 ('A Maratha fort battle','history','3d','stylized','fort'),
 ('A realistic 3D Maratha siege','history','3d','realistic',None),
 ('Make a jungle river scene','nature','3d','realistic','stream'),
 ('Cartoon jungle in 2D','nature','2d','stylized',None),
 ('A 3D jungle, not realistic','nature','3d','stylized',None),
 ('Explain addition to a 4 year old','education','2d','stylized','lesson'),
 ('Realistic 3D river lesson for age 6','nature','3d','realistic',None),
 ('Make a housing society walkthrough','city','3d','stylized',None),
 ('Gurugram drone flyover','city','3d','stylized','flyover'),
 ('Explain world war II for age 9','education','2d','stylized','lesson'),
 ('A forest scene using Ashen','nature','3d','realistic',None),
 ('An animated title','graphics','2d','stylized',None)]
for brief,*expected in cases:
 r=_route(brief);actual=[r[k] for k in ('category','dimension','look','recipe')]
 assert actual==expected,(brief,actual,expected)
assert _route('realistic jungle',dimension='2d',look='stylized')['look']=='stylized'
assert _route('Explain addition to a 5 year old')['age']==5
print('passed',len(cases)+2)
brief='Explain the water cycle for children, age 5, in a realistic 3D jungle'
p=plan_video(brief)
assert p['recipe']=='water-cycle' and len(p['shots'])==10
assert not plan_video(brief,dimension='2d')['recipe']
assert plan_video('Children water cycle age 6')['stage']=='writing'
assert 'tools' not in plan_video('new scene in a coral reef')
assert plan_video('Explain addition for age 5')['recipe']=='lesson'
p['story']['beats'][2]['refs']=['unknown']
try:direct_story(brief,p['story'])
except ValueError:pass
else:raise AssertionError('unverified reference accepted')
print('Writer and director checks passed')
for subject in ('addition','multiplication','india map','transport','wars'):
 for years in (4,5,6,9):
  assert plan_video('Explain '+subject,years)['recipe']=='lesson'

# Hindi Shorts project limits are independent of the platform maximum.
import runpy
short_check=runpy.run_path('skills/hindi-business-shorts/check.py')['errors']
short_meta={'streams':[dict(codec_type='video',width=1080,height=1920,avg_frame_rate='24/1'),dict(codec_type='audio')],'format':{'duration':'90'}}
assert not short_check(short_meta)
for length in (59,121):
 assert short_check(dict(short_meta,format={'duration':str(length)}))
assert short_check(dict(short_meta,streams=short_meta['streams'][:1]))
print('Hindi Shorts checks passed')
quality=runpy.run_path('skills/hindi-business-shorts/quality.py')
box=dict(id='hero',design='apron',head=[200,410,440,660])
sample=dict(frame=0,shot='sale',cast=[box],caption=[100,1200,910,1390])
def check_cast(*cast):
 return quality['frames']([dict(sample,cast=cast)],1,1080,1920)
assert not check_cast(box)
assert 'duplicate actor hero' in check_cast(box,box)
assert 'reused likeness apron' in check_cast(box,dict(box,id='other'))
assert check_cast(dict(box,head=[950,410,1200,660]))
assert quality['frames']([sample],2,1080,1920)
assert 'stale review' in quality['review']({'sha256':'old'},'new')
assert 'native_listener' in quality['review']({},'new')
print('Shorts framing and review regressions passed')
from director import shorts_standard
standard=shorts_standard()
assert not standard['review']['owner_review']
assert 'opening' in standard['review'] and 'continuity' in standard['review']
print('Shorts MCP rubric loaded')
perf=runpy.run_path('skills/hindi-business-shorts/performance.py')
cue='WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nतीस रुपये।'
assert not perf['transcript'](cue,'तीस रुपये!',1)
assert perf['transcript'](cue,'तीन सौ रुपये!',1)
assert perf['transcript'](cue,'तीस रुपये',.9)
assert perf['transcript'](cue+'\n\n'+cue.split('\n\n')[1],'तीस रुपये तीस रुपये',2)
print('Hindi timed text regression checks passed')
