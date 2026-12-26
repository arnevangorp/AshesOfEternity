"""Where you can walk in the last arena. Adds the outline and the gate to Game/assets/environment/void/void.json (after build_void.py)."""
import json,os,numpy as np,cv2
A0=(112,554);A1=(470,382);sl=(A1[1]-A0[1])/(A1[0]-A0[0]);Lx=A0[0]-46;Ly=A0[1]-sl*46;CX,CY=700,384; base=lambda x:Ly+(x-Lx)*sl; m=np.zeros((680,1040),np.uint8)
cv2.fillPoly(m,[np.array([(Lx+20,base(Lx+20)+20),(470,base(470)+16),(470,base(470)+61),(Lx+62,Ly+36)],np.int32)],1); cv2.ellipse(m,(CX,392),(258,149),0,0,360,1,-1); cv2.rectangle(m,(CX-60,200),(CX+60,285),0,-1)
gy0=base(374)+2; gs=40/62.; b=(380,gy0+8*gs); f=(436,gy0+66*gs); [cv2.circle(m,(int(p[0]),int(p[1])+d),8,0,-1) for p,d in((b,0),(f,2))]
c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); p=cv2.approxPolyDP(c,1.2,True)[:,0]
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','environment','void','void.json'); j=json.load(open(F)); j.update(outline=p.tolist(),gate_back_y=round(b[1]+3,1),gate_front_y=round(f[1]+4,1),bar=[[round(b[0]+8),round(b[1]+6)],[round(f[0]),round(f[1]-4)]]); json.dump(j,open(F,'w'),separators=(',',':')); print(len(p))
