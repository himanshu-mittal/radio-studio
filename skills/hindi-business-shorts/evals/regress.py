from evaluate import *
verify()
rows=[]
def sample(name,track,c):rows.append(dict(name=name,track=track,candidate=c))
sample('generic','topic',dict(hook='दुकान कैसे बढ़ाएँ?'))
sample('repeated','topic',dict(hook='किस लाइन में लगूँ?',prop='ticket',decision='open a hatch',mechanism='queue',recent=['queue']))
sample('revision','topic',dict(hook='दस गुलदस्ते बिके, तो दो हज़ार में से तीन सौ ही क्यों बचे?',prop='delivery invoice',decision='price delivery separately',mechanism='fulfilment cost',recent=['queue']))
sample('first pass','writing',dict(opening='बीस आए, बारह बिल बने।',test='दूसरी खिड़की खोली।',unit='bills',comparison_unit='meals'))
b=read('lunch-full.json')['beats']
sample('revised pilot','writing',dict(zip(['opening','clue','test','limit','action'],[b[i]['say'] for i in (0,1,4,6,7)]),unit='meals per 20 people per hour',comparison_unit='meals per 20 people per hour',balance=[[20,[12,8]],[20,[18,2]]]))
sample('wrong costs','writing',dict(rows[-1]['candidate'],balance=[[2000,[1400,300,600]]]))
sample('missing question','production',dict(id='rental',transcript='सौ कुर्सियाँ थीं। पच्चीस अभी शादी से वापस नहीं आई थीं। तो आज दे कितनी सकते थे? पचहत्तर।'))
sample('retake','production',dict(id='rental',transcript='सौ कुर्सियाँ थीं। पच्चीस अभी शादी से वापस नहीं आई थीं। तो आज दे कितनी सकते थे? पचहत्तर। अस्सी का वादा कैसे करते?',prices=True,pronunciation=True))
assert [check(x['track'],x['candidate'])==[] for x in rows[:6]]==[False,False,True,False,True,False]
assert 'spoken text differs or missing' in check('production',rows[6]['candidate'])
assert 'spoken text differs or missing' not in check('production',rows[7]['candidate'])
print('8 regression expectations passed')
Path('cases.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
