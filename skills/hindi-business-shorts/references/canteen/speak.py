import sys,json,os,urllib.request as u,urllib.error,wave
from pathlib import Path
class NoRedirect(u.HTTPRedirectHandler):
 def redirect_request(self,*args):return None
def post(route,data,mime='application/json'):
 req=u.Request('https://api.openai.com/v1/audio/'+route,data=data,headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'],'Content-Type':mime})
 try:
  with u.build_opener(u.ProxyHandler(),NoRedirect()).open(req,timeout=120) as r:return r.read()
 except urllib.error.HTTPError as e: print('HTTP',e.code,flush=True);raise SystemExit(1)
def say(voice,script,output,style=None):
 f=Path(output+'.wav')
 if f.exists():return
 direction='You grew up speaking conversational Hindi in Delhi. Tell a friend this story while you are both waiting for lunch. Keep the sentences connected and light, curious and slightly amused. Treat the customer quote like a real interruption. Let the thought carry across commas, with natural breaths. Native pronunciation, no announcer cadence or sales voice. Read only these words exactly once.'
 b=post('speech',json.dumps(dict(model='gpt-4o-mini-tts',voice=voice,input=script,instructions=style or direction,response_format='pcm')).encode())
 assert len(b)>24000
 with wave.open(str(f),'wb') as w:w.setparams((1,2,24000,0,'NONE',''));w.writeframes(b)
 print(output,len(b)/48000,flush=True)
if __name__=='__main__':
 for voice in sys.argv[1:]:say(voice,json.load(open('gold/production.json'))[0]['input']['script'],'runs/'+voice)
