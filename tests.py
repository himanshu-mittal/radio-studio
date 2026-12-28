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
