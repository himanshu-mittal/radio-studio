from speak import *
style="ये किस्सा दिल्ली की रोज़मर्रा वाली सहज हिंदी में एक दोस्त को सुनाओ। बातों बातों में, थोड़ी तेज़ रफ़्तार में, जैसे अभी अपनी आँखों से देख के आए हो। अपनी आवाज़ में हैरानी आने दो। लड़के के सवाल में हल्की शिकायत है। वाक्य जोड़कर बोलो। सिर्फ़ दिया गया पाठ पढ़ो।"
lines=Path('lunch.txt').read_text().splitlines()
for v in (sys.argv[1:] if __name__=="__main__" else []):
 for i,(a,b) in enumerate([(0,2),(2,4),(4,6),(6,8)]):
  say(v,' '.join(lines[a:b]),'runs/'+v+str(i),style)
