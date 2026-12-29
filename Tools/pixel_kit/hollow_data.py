import json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','data','')
def edit(f,fn): p=D+f; d=json.load(open(p)); fn(d); open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
FOES=[dict(id='hollow_wisp',name='Lost Wisp',region='hollow',role='small',hp=30,speed=112,radius=9,glow='soul',move_names=['dart'],about='Stands still for a moment, then shoots through you'),
 dict(id='hollow_ghoul',name='Hollow One',region='hollow',role='regular',hp=84,speed=46,radius=12,move_names=['claw','sudden run'],about='Was somebody like you'),
 dict(id='hollow_guard',name='Spectral Guard',region='hollow',role='regular',hp=112,speed=74,radius=14,glow='soul',move_names=['blink','cut'],about='Goes out, and comes back beside you'),
 dict(id='hollow_caller',name='Soul Caller',region='hollow',role='regular',hp=90,speed=58,radius=13,glow='soul',move_names=['three souls','call a wisp'],about='Stays away and calls others'),
 dict(id='hollow_sentinel',name='Underworld Sentinel',region='hollow',role='elite',hp=330,speed=36,radius=26,move_names=['two fists','wide blow'],about='Big. Off the road. You do not have to fight him'),
 dict(id='one_before',name='The One Before You',region='hollow',role='boss',hp=620,speed=190,radius=13,move_names=['your own moves','your own weapon'],about='Fights with your moves and the weapon in your hand'),
 dict(id='vorath',name='Vorath',region='hollow',role='boss',hp=1240,speed=78,radius=24,glow='shade',move_names=['three cuts','black hole','three doors','constellation','pull','thrust','thrown light','seekers','rings','fall','black sun','planets','mirrors','the last star'],about='Two halves. The hardest one')]
def enemies(d):
    d['enemies']=[e for e in d['enemies'] if e['id'] not in {f['id'] for f in FOES}]; i=next(k for k,e in enumerate(d['enemies']) if e['id']=='lost_wisp')
    d['enemies'][i:i]=[dict(f,moves=[],scene=f'res://scenes/actors/hollow/{f["id"]}.tscn') for f in FOES]
d=json.load(open(D+'enemies.json')); enemies(d); open(D+'enemies.json','w').write('{\n'+',\n'.join(' '+json.dumps(k)+': '+(json.dumps(v,ensure_ascii=False) if not isinstance(v,list) else '[\n'+',\n'.join('  '+json.dumps(x,ensure_ascii=False) for x in v)+'\n ]') for k,v in d.items())+'\n}\n')
def npcs(d):
    d.update({
 'npc_you_keeper':dict(name='The Lantern Keeper',lines=['Mind the lanterns.'],call=''),
 'npc_you_fisher':dict(name='The Fisher',call='',lines=["I am not fishing. I look at my face in the water. It is still the same one. I check every day.","He brought you too, then. In the boat. Did he say it? \"The others came this way.\" He says it so softly. As if it was not his fault.","I turned around at the first step. Everybody else went up. I am the only one of us who is still dry.","You want to know if I am ashamed. No. I have tea, and I have a roof. Most of it."],thanks=["All the lanterns are burning. I can see my face at night now. ... I am not sure I wanted that.","If you come back down, there is a cup for you. It has been clean for a very long time."]),
 'npc_you_echo':dict(name='The Echo',call='',lines=["..."],echo=True),
 'npc_you_false':dict(name='The Real One',call='',lines=["You look just like me. Stop that. I was here first.","Say something that only I would know. ... See? You do not know it. So you are not me.","Azrael told me I was the one. He looked me in the eye when he said it. He looked very tired.","I have a scar on my left hand from the bread knife. ... Show me your hand. ... No. Put it away. Put it away."],thanks=["The light is on again. It makes it harder, you know. In the dark I am the only one.","Go up, then. When he asks who you are, say you are not me. I would like that."]),
 'npc_you_sitter':dict(name='The Counter',call='',lines=["Four hundred and eleven. You are four hundred and twelve. Sit down. It takes a while.","I counted the steps of the road once. Then I counted who went up it. Then who came back. That last one was quick.","My beard started when I stopped. I thought: when it reaches the ground, I will go up. It has been on the ground for a long time.","There is one at the end of the road who never sat down. Do not talk to him about resting."],thanks=["Five lanterns. I heard you light them. Click, click. I had forgotten that things can go up as well as down.","Four hundred and twelve. I will leave a little space after your line. Just in case."]),
 'one_before':dict(name='The One Before You',title='The One Before You',sub='Four Hundred and Eleven',music='music_mirror',
   meet=["Another one.","He sends them faster now. He does not even wait for the last one to stop breathing.","I walked this road with that same face. I believed every word he said. I lit the lanterns too. Everybody lights the lanterns.","I won, once. I stood in front of him with this cloak on my shoulders. And I saw how tired he was, and I waited. One second. That was all he needed.","So I stand here now, and I keep the weak ones away from him. That is the kindest thing I can still do.","Look at you. You are not worth his time."],
   again=["You stood up again. So did I, the first hundred times."],
   beaten=["... Oh. So that is how it looks from the outside.","You did not wait. I saw it. There was a moment, and you did not wait for me.","I called you weak. I was talking to myself. I do that a lot up here.","You are worth it. Go. He has been waiting so long for one of us to win.","And if he looks tired: hit him anyway. That is what he is asking you."],
   after=["Go on. I will hold the road until you are through.","I never wanted to be the last one. I wanted to be the one before the last.","There was a sword in the wall down there, when I came. Somebody had taken it out. I always wondered who dared to put it back."],take='',go='The gate behind him is open. Go through.',barred='He stands in the way'),
 'vorath':dict(name='Vorath',title='Vorath',sub='The First Star',sub_sky='The Swallowed Sky',music='music_star',
   meet=["You are small. They are always so small.","This was the first light there ever was. I ate it. After that I was not hungry for a very long time.","Somebody stood here before you. He was afraid, and he asked me for a little. So I gave him a little.","He cried when I put it into his hands. Then he went home and broke something that was never his.","I do not give any more. Whoever wants the rest has to take it out of me.","The sword you put in my door is one of my teeth. Show me that you can hold it."],
   again=["Still here. Good. The dark is long."],
   change=["\"That was the light.\"","\"Now see what I kept it from.\""],
   beaten=["... Quiet. For the first time since the beginning, it is quiet in me.","He took a little, and he became a monster. You take everything, and you only look sad.","Then it is yours. The sword that ate the star, and the night that I wore.","If you ever stand in front of the one who was afraid: do not tell him that you met me. He will know. He will see it on your shoulders.","Now close the door behind you. I would like to sleep."],
   after=["...","The night fits you better than it did me."],take='',go='The star is quiet. Walk into the light to go back.',barred='')})
edit('npcs.json',npcs)
def quests(d):
    d['lanterns']=dict(kind='lanterns',hint=5,meet='Talk to the one with the lantern.',busy='Lanterns burning: %d of %d',goal='Light the five lanterns again. First get the undead away from them.',back='All five lanterns burn. Go back to the Lantern Keeper.',done='The gate at the top is open. The road goes on there.',
     barred_meet='A curtain of light. Somebody on the shore must know it',barred_busy='A curtain of light. It opens when all lanterns burn',barred_back='A curtain of light. Tell the Lantern Keeper about the lanterns',
     ask=["Ah. The boat was here. I heard the water. Come closer, let me see it. ... Yes. The same face again.","Do not be scared of us. We are all you. We only came earlier. Some of us sat down along the way, and some went up the road.","I keep one lantern for every one who went up. The gate up there only opens when they burn. It wants to know that somebody remembers.","But the undead come out of the sea at night and blow them out. They cannot stand the light. It shows them what they were.","Five of them are out. I am too old for this. Will you light them for me? I mean, for you?"],
     waiting=["They stand right under them, in the dark. First make them lie down, then the lantern.","Do not be too hard on them. They were on their way somewhere, too.","One in the west, one near the stairs, one on the beach, two in the east. Follow the arrow, I am old but I am not mean."],
     thanks=["Look at that. Five little lights. You can almost believe that somebody is home.","The gate is open now. It is one long road, straight up. At the end stands one of us who never sat down.","When you go up I will light a new one. I already have the lantern. I had it ready when I saw the boat.","I hope I have to blow it out, some day. Nobody has ever come back down to let me."],
     after=["Go up, the gate is open. I will watch your light.","I gave you a good spot. Out of the wind."])
edit('quests.json',quests)
def world(d):
    h=next(i for i in d['islands'] if i['id']=='hollow'); L={n['id']:n for n in h['nodes']}
    L['hollow_1'].update(name='The Shore',scene='res://scenes/world/hollow_1.tscn'); L['hollow_2'].update(name='The Long Road',scene='res://scenes/world/hollow_2.tscn')
    for id_,lv,pl in(('hollow_3',2,1),('hollow_4',2,2),('hollow_5',3,1),('hollow_6',3,2),('hollow_7',4,1),('hollow_8',4,2),('hollow_boss',5,1)): L[id_].update(level=lv,place=pl)
    L['hollow_secret'].update(name='The First Star',near='hollow_2',scene='res://scenes/world/hollow_star.tscn',weapon='star_eater'); print(L['hollow_1'],L['hollow_secret'],h.get('clouds'))
edit('world.json',world)
def out(d):
    pass
print(open(D+'outfits.json').read()[:200])
