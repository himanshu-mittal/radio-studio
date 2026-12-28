"""Original lesson scripts. Age is a suggested starting point, never a placement test."""
IB='https://www.ibo.org/programmes/primary-years-programme/'
sources={
 'pyp':(IB+'curriculum/','PYP framework for inquiry and learning across subjects'),
 'play':(IB+'curriculum/the-learner/','Early years, ages 3–6. Learning through play and exploration'),
 'math':('https://www.ibo.org/globalassets/new-structure/brochures-and-infographics/pdfs/common-core-math-en.pdf#page=10','IB mathematics comparison, modelling number with objects. Historical background, not an age syllabus'),
 'map':('https://surveyofindia.gov.in/UserFiles/files/26m_india_N.pdf','Survey of India outline map. Used for coast and island observation only'),
 'un':('https://www.un.org/en/about-us/history-of-the-un/','UN history, the end of World War II and founding of the United Nations in 1945')}
topics=['addition','multiplication','india','transport','wars']
def plan(topic,age,level=None):
 if type(age)!=int or not 4<=age<=12:raise ValueError('Choose an age from 4 to 12')
 if topic not in topics:raise ValueError('Choose '+', '.join(topics))
 tier=level if level is not None else min(3,age-3)
 if tier not in (1,2,3): raise ValueError('Choose level 1, 2 or 3')
 refs=['pyp']+(['play'] if age<=6 else [])
 if topic in topics[:2]:refs+=['math']
 if topic=='india':refs+=['map']
 if topic=='wars' and age>=8:refs+=['un']
 shots=[]
 def add(title,visual,voice,wait=0):shots.append(dict(title=title,visual=visual,voice=voice,wait=wait))
 if topic=='addition':
  if tier==1:
   goal='Count all'
   add('How many apples?', 'two','Two red apples are waiting for a picnic. Can you point to each one?',2)
   add('One more arrives!', 'join','Here comes one green apple. How many are there now?',3)
   add('Count with me', 'count','One. Two. Three! Three apples altogether.')
   add('Your turn', 'try','Find two toys. Put one more beside them. How many toys do you have?',4)
   add('Three together!', 'three','Three! The toys changed, but the number stayed the same.')
  elif tier==2:
   goal='Count on'
   add('Start with four','four','You already have four apples. Do you have to start counting at one again?',2)
   add('Three more apples','seven','Three more join the picnic. Keep four in your head. Show three fingers.',2)
   for n in range(1,4):add(['One hop','Two hops','Three hops'][n-1],'hop'+str(n),['Start at four. Hop once to five.','One more hop takes us to six.','The last hop lands on seven.'][n-1])
   add('4 + 3 = 7','hop3','Four plus three equals seven. Can you start at four and add just two?',3)
   add('4 + 2 = 6','hop2','Five, six. Two hops take us to six!')
  else:
   goal='Make ten'
   add('Eight in the tray','eight','This tray holds ten apples. Eight spaces are full. How many are empty?',3)
   add('8 + 5 = ?','five','Five more apples arrive. Which ones could fill the two empty spaces?',2)
   add('Split 5 into 2 and 3','move','Move two into the tray. Five is two and three, so three stay outside.')
   add('10 + 3 = 13','full','Eight and two make ten. Ten and three make thirteen. Did we lose any apples?',2)
   add('9 + 4 = ?','nine','Try nine plus four. How many would you move to make ten?',3)
   add('10 + 3 = 13','solve','Move one. There are still three outside. Both sums make thirteen!')
 elif topic=='multiplication':
  goal=['Matching groups','Count in twos','Equal groups'][tier-1]
  n=tier+1
  add('Are the groups equal?',f'pairs{n}','Look at each plate. Is there the same number of apples on every plate?',2)
  add('Two on every plate',f'pairs{n}','Each plate has two. Count along with me. '+['Two, four.','Two, four, six.','Two, four, six, eight.'][tier-1])
  add(['Four apples','2 + 2 + 2 = 6','4 × 2 = 8'][tier-1],f'pairs{n}',f'{n} groups of two make {2*n}. What if we add another plate of two?',3)
  add(f'{2*n+2} apples',f'pairs{n+1}',f'Two more! Now there are {2*n+2} apples. Can you make equal groups with socks?')
 elif topic=='india':
  goal=['Spot a shape','Land and water','Read a map'][tier-1]
  add('Look at India','map','This is a map of India. Can you trace the outline in the air?',2)
  add('Find the southern tip','south','On this map, south is down. Look for the tip of the mainland. There is water on both sides.',2)
  add('Can you spot islands?','islands','Look to the right of the mainland. Can you see a chain of tiny islands?',3)
  add(['Land in water','An island has water all around','East of the mainland'][tier-1],'islands',['The little islands are land with water all around. Draw one in the air.','How would you travel to an island? Could you go by boat?','With north at the top, right is east. These islands are east of the mainland. Which way is west?'][tier-1])
 elif topic=='transport':
  goal=['Where can it go?','Choose a route','Design a journey'][tier-1]
  add('A river to cross','river','How can we get across this river? There is no bridge.',2)
  add('Wheels or a boat?','boat','A bus needs a road. A boat floats on water. Which would you choose?',3)
  add('Across we go','cross','We can take the boat across. What if we build a bridge?',2)
  add('Now there is a road','bridge',['The bus can cross on the bridge! What do its wheels roll on?','The bridge gives the bus a road over water. Which way would you like to travel?','The bus can cross now. If the bridge closes, design another route using a bus and a boat.'][tier-1])
 elif age<8:
  goal='Conflict and peace'
  add('One bridge, two buses','meet','Both drivers need the narrow bridge. Can they cross at the same time?',2)
  add('Listen to both sides','meet','Both want to go first. How could they decide fairly?',3)
  add('Take turns','turn','One waits while the other crosses. Then they swap. What words could help them agree?')
 else:
  goal='War and peace'
  add('What is war?','world','War is armed conflict between countries or groups. People may lose homes or have to stop going to school. What could help families feel safe?',3)
  add('1945','year','The Second World War ended in nineteen forty five. That year, countries created the United Nations.')
  add('Why work together?','peace','One aim was to protect peace. Talking can help countries settle disputes, but it does not always prevent war.',2)
  add('Whose voice is missing?','world','How might a child and a leader describe the same war differently? What evidence would you look for?',4)
 return dict(topic=topic,age=age,level=tier,goal=goal,shots=shots,sources=[dict(url=sources[k][0],use=sources[k][1]) for k in refs],status='Original lesson informed by IB PYP. Age and examples are editorial suggestions. No IB endorsement.')
