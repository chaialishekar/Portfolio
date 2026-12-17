from PIL import Image, ImageDraw, ImageFont
import subprocess, math, pathlib
P=pathlib.Path(__file__).parent.parent/'assets'
P.mkdir(parents=True,exist_ok=True)
W,H=720,406
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def f(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
def txt(d,x,y,s,n=20,c='#f7f2e5',b=False):d.text((x,y),s,font=f(n,b),fill=c)
def rr(d,box,fill,outline=None,r=10):d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=1)
def ease(x):return 1-(1-max(0,min(1,x)))**3
def base(title,subtitle,t):
 im=Image.new('RGB',(W,H),'#142e2a');d=ImageDraw.Draw(im)
 for y in range(0,H,28):d.line((0,y,W,y),fill='#1c3934')
 for x in range(0,W,28):d.line((x,0,x,H),fill='#1c3934')
 rr(d,(20,20,700,385),'#1b3933','#3e5b50',17)
 txt(d,42,38,title,17,'#e9d6af',True);txt(d,42,64,subtitle,13,'#b4c9bd')
 d.line((42,91,678,91),fill='#476458')
 return im,d
def render(kind,t):
 q=ease(t/2); im,d=base(*{
 'funnel':('GOOGLE MERCHANDISE STORE','Conversion diagnostics • GA4'),
 'roi':('ROI COMPASS','AI decision support • illustrative cost model'),
 'wolfpark':('WOLFPARK','Smart parking • conceptual system walkthrough'),
 'market':('YOUR CASE PLAN','Market entry • weighted prioritization')
 }[kind],t)
 if kind=='funnel':
  txt(d,42,108,'Conversion rate',17,'#b6c8bd')
  txt(d,42,135,'1.73%',42,'#f6ebd7',True);txt(d,203,147,'→',30,'#c2b889');txt(d,263,135,'0.89%',42,'#eec691',True)
  rr(d,(43,207,675,308),'#102822',None,9)
  for i,(label,val,col) in enumerate([('Sessions',1,'#a7c6aa'),('Product views',.23,'#dbc08e')]):
   y=220+i*43;txt(d,59,y,label,15);rr(d,(207,y+1,648,y+23),'#29483d',None,6);rr(d,(207,y+1,207+int(441*val*max(.01,q)),y+23),col,None,6)
  txt(d,42,332,'23% of sessions reach a product view',19,'#e9d6af',True)
 elif kind=='roi':
  txt(d,42,108,'Evaluate 12 use cases',19,'#f7f2e5',True)
  for i,(label,col) in enumerate([('Business value','#c5d6b3'),('Feasibility','#b0c8ba'),('Risk & readiness','#e5c391')]):
   y=145+i*43;txt(d,44,y,label,15);rr(d,(205,y,410,y+22),'#102822');rr(d,(205,y,205+int((150-i*24)*max(.02,ease((t-i*.2)/1.6))),y+22),col)
  rr(d,(435,110,675,281),'#f0e8d6',None,12);txt(d,450,123,'Modeled net savings',15,'#385146');txt(d,450,155,'$658K',42,'#163b30',True);txt(d,450,210,'4.7 months',23,'#163b30',True);txt(d,450,242,'Illustrative payback',13,'#385146')
  txt(d,42,330,'Compare AI with the no-AI baseline',20,'#e9d6af',True)
 elif kind=='wolfpark':
  txt(d,42,110,'Parking availability',19,'#f7f2e5',True)
  for row in range(3):
   for col in range(6):
    i=row*6+col; x=45+col*52; y=148+row*48
    avail=(i+int(t//1.5))%4!=0
    rr(d,(x,y,x+43,y+36),'#b1c8a4' if avail else '#d7ac86',None,5)
    txt(d,x+12,y+8,'P' if avail else '×',19,'#203b33',True)
  rr(d,(390,112,674,297),'#f0e8d6',None,12)
  txt(d,407,126,'Permit eligibility',16,'#315348',True)
  for i,label in enumerate(['User / permit','Parking lot','Space / occupancy']):
   y=161+i*42;rr(d,(409,y,654,y+32),'#d2dfcb');txt(d,422,y+6,label,15,'#24463b')
  txt(d,42,332,'5 personas  /  7-table database',20,'#e9d6af',True)
 elif kind=='market':
  txt(d,42,111,'Research inputs',19,'#f7f2e5',True)
  for i,(number,label) in enumerate([('500+','Survey responses'),('20+','States assessed'),('5','Priority markets')]):
   x=42+i*214;rr(d,(x,151,x+202,258),'#f0e8d6' if i==2 else '#294b3d',None,11)
   c='#214439' if i==2 else '#f5ead8';txt(d,x+13,163,number,37,c,True);txt(d,x+13,220,label,14,c)
  txt(d,42,280,'Demand',15,'#b4c9bd');txt(d,274,280,'Regulatory risk',15,'#b4c9bd');txt(d,535,280,'Launch sequence',15,'#b4c9bd')
  d.line((43,309,676,309),fill='#456457',width=4);d.line((43,309,43+int(632*q),309),fill='#dbc08e',width=4)
  for i in range(3):
   x=43+i*316;d.ellipse((x-5,304,x+5,314),fill='#e7c690' if q>=i/2 else '#52685b')
  txt(d,42,332,'Evidence → ranking → phased roadmap',20,'#e9d6af',True)
 return im
for k in ['funnel','roi','wolfpark','market']:
 render(k,3).save(P/(k+'.jpg'),quality=82,optimize=True)
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','12','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-preset','fast','-crf','26','-movflags','+faststart',str(P/(k+'.mp4'))]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(60):p.stdin.write(render(k,i/12).tobytes())
 p.stdin.close();assert p.wait()==0
