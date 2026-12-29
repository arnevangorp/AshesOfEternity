"""The film "eruption": times, words and layers. Used by build_films.py (writes films.gd) and build_eruption_film.py (draws the pictures)."""
V=lambda x,y:('V',x,y)
ERUPTION={'music':'music_azrael','shots':[
 {'time':8.6,'open':.8,'lines':[],'specks':['ember',46],'events':[[.3,'sound','thunder_far'],[1.7,'shake',.6],[1.7,'sound','charge'],[2.6,'flash','ffd9a0'],[2.6,'shake',2.6],[2.6,'sound','thunder_b'],[2.6,'sound','slam'],[2.6,'specks',120],[3.5,'shake',1.4],[3.5,'sound','fire'],[4.9,'sound','thunder_far'],[4.9,'shake',.9]],
  'layers':[['e1_sky',V(0,-32),V(0,-26)],['e1_red',V(0,-32),V(0,-26),{'show':2.6,'fade':.3}],['e1_cloud',V(0,0),V(0,-24),{'go':2.6,'at':7.5,'ease':'out','show':2.6,'fade':.25}],['e1_hill',V(0,-32),V(0,-11)],['e1_rivers',V(0,-32),V(0,-11),{'show':2.9,'fade':1.6}],['e1_fire',V(86,-32),V(86,-11),{'frames':4,'fps':9.,'show':2.6,'fade':.05}],['e1_shore',V(0,-32),V(0,-7)],['e1_dark',V(0,107),V(0,128),{'frames':4,'fps':4.}],['e1_sea',V(0,107),V(0,128),{'frames':4,'fps':4.,'show':2.6,'fade':1.4}]]},
 {'time':9.4,'join':'dark','lines':[[1.8,'"The mountain is awake."'],[5.6,'"So there is another one."']],'specks':['ash',26],'events':[[.2,'sound','thunder_far']],
  'layers':[['e2_back',V(0,-40),V(0,-32)],['e2_fire',V(68,18),V(68,26),{'frames':4,'fps':7.}],['e2_him',V(148,-20),V(148,-12),{'size':1}]]},
 {'time':10.6,'join':'cut','lines':[[1.0,'"They always get this far."'],[5.4,'"Please. Let this be the last one."']],'specks':['ember',14],'events':[[7.4,'sound','souls']],
  'layers':[['e3_back',V(0,-18),V(0,-30)],['e3_halo',V(0,-18),V(0,-30),{'add':True,'beat':[.35,.6]}],['e3_tear',V(159,122),V(158,176),{'go':3.4,'at':5.0,'ease':'in','show':3.2,'fade':.3}],['e3_tear',V(188,112),V(190,176),{'go':7.6,'at':9.3,'ease':'in','show':7.4,'fade':.3}]]}]}
