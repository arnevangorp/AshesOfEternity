"""The films of the last volcano level: times, words and layers. Used by build_films.py (writes films.gd); the pictures come from build_king_fx.py films.
Each picture is one sheet with everything in it that moves: frames, and cols x rows when they do not fit beside each other. size 1 = fine pixels."""
V=lambda x,y:('V',x,y)
KING=dict(
 castle={'music':'music_ash','wind':True,'shots':[
  {'time':13.5,'open':1.6,'lines':[[1.6,'Every road on this island goes up.'],[5.6,'Four hundred years nobody knocked on this door.'],[9.8,'Tonight, somebody will.']],'specks':['ember',50],'events':[[.4,'sound','thunder_far'],[8.6,'sound','thunder_far'],[8.8,'shake',.35]],
   'layers':[['k_castle',V(0,-287),V(0,-14),{'size':1,'frames':8,'fps':8.,'go':1.6,'at':9.4}]]}]},
 king_awake={'music':'','shots':[
  {'time':8.8,'open':.9,'lines':[[1.,'It is dark in the hall. And very warm.'],[5.4,'Somebody cracks his knuckles.']],'specks':['ember',20],'events':[[.3,'sound','slam'],[3.,'sound','gather'],[5.6,'sound','hit_heavy'],[5.6,'shake',.5],[6.5,'sound','hit_heavy'],[6.5,'shake',.5]],
   'layers':[['k_dark',V(0,0),V(0,0),{'size':1,'frames':4,'fps':5.}],['k_lit',V(0,0),V(0,0),{'size':1,'show':3.,'fade':1.8}]]}]},
 volcano={'music':'','shots':[
  {'time':3.3,'open':.12,'lines':[],'specks':['ember',60],'events':[[.1,'sound','thunder_far'],[.7,'shake',2.4],[.7,'sound','thunder_b'],[.7,'sound','slam'],[.75,'specks',140],[1.4,'sound','fire'],[1.5,'shake',1.8],[2.5,'flash','ffd9a0'],[2.5,'sound','slam']],
   'layers':[['k_volcano',V(0,0),V(0,0),{'size':1,'frames':48,'cols':23,'rows':3,'fps':15.,'once':True}]]}]},
 crossing={'music':'music_azrael','wind':True,'shots':[
  {'time':10.,'open':1.4,'lines':[[3.6,'"You took the long way."'],[6.8,'"Sit down."']],'specks':['ember',22],'events':[[.4,'sound','thunder_far']],
   'layers':[['s1_sky',V(-20,-14),V(-26,-14)],['s1_sea',V(-20,70),V(-26,70),{'frames':4,'fps':3.}],['s1_boat',V(-34,-16),V(-38,-16),{'frames':12,'fps':6.,'bob':1.5}],['s1_rock',V(-60,-20),V(-72,-20)],['s1_walk',V(252,14),V(136,14),{'frames':6,'fps':9.,'go':0.,'at':4.2,'ease':'line','hide':4.2}],['s1_stand',V(136,14),V(132,14),{'frames':4,'fps':4.,'show':4.2}]]},
  {'time':12.5,'join':'dark','lines':[[1.2,'"The others came this way too. The same boat. The same seat."'],[7.,'"All of them asked if it was far."']],'specks':['ember',16],'events':[[5.,'sound','thunder_far']],
   'layers':[['s2_sky',V(-60,-28),V(-40,-28)],['s2_isle',V(150,-28),V(132,-18),{}],['s2_glow',V(150,-28),V(132,-18),{'add':True,'beat':[.35,.5]}],['s2_sea',V(-60,68),V(-40,68),{'frames':4,'fps':3.}],['s2_boat',V(120,50),V(28,56),{'frames':8,'fps':5.,'bob':1.}]]},
  {'time':15.5,'join':'dark','lines':[[1.2,'"They are still on my island."'],[5.,'"I won, and they could not die. So they walk."'],[10.4,'"I know every one of them by his footsteps."']],'specks':['spray',20],'events':[],
   'layers':[['s3_sky',V(-150,-14),V(-188,-14)],['s3_sea',V(-150,78),V(-188,78),{'frames':4,'fps':3.}],['s3_far',V(-80,94),V(-130,94),{'frames':8,'fps':5.}],['s3_boat',V(8,-22),V(8,-22),{'frames':12,'fps':7.,'bob':1.5}],['s3_near',V(-10,112),V(-140,112),{'frames':8,'fps':6.}]]},
  {'time':16.5,'join':'cut','lines':[[1.,'"Somebody broke Death because he was afraid."'],[5.4,'"That is all it was. One man, who was afraid."'],[10.6,'"If you win, I can finally rest. If I win, I have to begin again."']],'specks':['spray',12],'events':[[5.4,'sound','souls']],
   'layers':[['s4_face',V(0,-30),V(0,-18)]]},
  {'time':10.,'join':'dark','lines':[],'title':'Hollow Crossing','sub':'the island of Azrael','title_at':4.4,'title_in':1.2,'low':True,'specks':['dust',30],'events':[[4.4,'sound','thunder_far']],
   'layers':[['s5_sky',V(-50,-22),V(-50,-18)],['s5_far',V(-50,-26),V(-50,-24)],['s5_sea',V(-50,78),V(-50,80),{'frames':4,'fps':3.}],['s5_isle',V(-50,-28),V(-50,-24)],['s5_mist0',V(-150,40),V(-60,44)],['s5_boat',V(80,58),V(94,44),{'frames':8,'fps':5.,'bob':1.}],['s5_mist1',V(-60,78),V(-200,86)]]},
  {'time':13.5,'join':'dark','lines':[[2.2,'"I hope to see you again."']],'specks':['dust',26],'events':[[6.3,'sound','gather'],[7.5,'sound','swing'],[7.5,'shake',.5],[7.5,'specks',50],[8.5,'sound','swing'],[9.5,'sound','swing']],
   'layers':[['s6_back',V(-60,-18),V(-66,-18)],['s6_mist',V(-160,56),V(-80,56)],['s6_boat',V(168,-4),V(162,-4),{'bob':1.}],['s6_sea',V(-60,78),V(-66,78)],['s6_you',V(10,46),V(8,46),{'frames':4,'fps':4.}],['s6_az',V(98,8),V(96,8),{'frames':12,'fps':7.,'hide':6.3}],['s6_open',V(96,8),V(96,8),{'frames':8,'fps':7.,'once':True,'start':6.3,'show':6.3,'hide':7.45}],['s6_fly',V(96,2),V(150,-150),{'frames':10,'fps':12.,'show':7.45,'go':7.45,'at':12.,'ease':'in'}]]}]})
