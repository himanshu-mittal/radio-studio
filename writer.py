"""Content comes first. This module never imports renderers or selects tools."""
from pathlib import Path
import re,json,math
WATER=Path(__file__).parent/'engines/water'
def age_for(text,age):
 if age is None:
  m=re.search(r'(?:ages?\s*|for a?\s*)(\d{1,2})\b|\b(\d{1,2})[ -]years?[ -]old',text.lower())
  if m:age=int(m[1] or m[2])
 if age is not None and not 1<=age<=110:raise ValueError('Age out of range')
 return age

def review(story,age=None,teaching=True):
 for key in ('title','audience','objective'):
  if not str(story.get(key) or '').strip():raise ValueError('Missing '+key)
 if age is not None and story.get('age')!=age:raise ValueError('Rewrite for the requested age')
 sources=story.get('sources',[])
 ids={s['id'] for s in sources if s.get('url') and s.get('use') and s.get('id')}
 if len(ids)!=len(sources) or (teaching and not ids):raise ValueError('Supply unique source IDs, URLs and what they support')
 beats=story.get('beats',[])
 if len(beats)<2 or len({b.get('id') for b in beats})!=len(beats):raise ValueError('Give each story beat a unique ID')
 for b in beats:
  if not b.get('id') or not b.get('intent') or not (b.get('say') or b.get('action')):raise ValueError('Each beat needs intent and words or action')
  if (teaching and not b.get('refs')) or not set(b.get('refs',[]))<=ids:raise ValueError('Link beats to known sources')
  pause=b.get('pause',0)
  if not isinstance(pause,(int,float)) or not math.isfinite(pause) or pause<0:raise ValueError('Check pause length')
 if teaching and age and age<=6 and not any('?' in b.get('say','') and b.get('pause',0)>=1 for b in beats):raise ValueError('Include a question and time to answer')
 return story

def draft(brief,age,topics,preview):
 if not brief.strip():raise ValueError('Empty brief')
 q=brief.lower();age=age_for(q,age)
 if re.search(r'\bwater[ -]cycle\b',q) and age==5:
  return json.loads((WATER/'story.json').read_text())
 if age and 4<=age<=12:
  for topic,pattern in topics.items():
   if re.search(r'\b(?:'+pattern+r')\b',q) and not re.search(r'\d\s*[+×]|\bplus\b|world war|\bbattle\b',q):
    lesson=preview(topic,age)
    sources=[dict(s,id=str(i)) for i,s in enumerate(lesson['sources'])]
    return dict(title=lesson['goal'],age=age,audience=f'Age {age}',objective=lesson['goal'],sources=sources,
     beats=[dict(id=str(i),intent=b['title'],say=b['voice'],pause=b['wait'],refs=[s['id'] for s in sources]) for i,b in enumerate(lesson['shots'])],note=lesson['status'])
 return None
