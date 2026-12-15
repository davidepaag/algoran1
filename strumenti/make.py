import subprocess,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.chdir('/tmp/w3/tr'); FPS=30; W,H=720,1280
V='/tmp/w3/site/vid/'; C='/tmp/w3/site/img/'
B=ImageFont.truetype('bricolage-grotesque-latin-700-normal.ttf',150)
I=lambda s:ImageFont.truetype('inter-tight-latin-500-normal.ttf',s)
RED=(215,20,30)
shots=[('black',.4),('card','WAIREN',1.0),('v','io-non-esisto',1.0,.8),('v','strumento',2.0,.7),('i','c1',.7),('v','ragiona',1.5,.8),
('card','IO NON ESISTO',1.2),('v','ragiona',4.2,.7),('i','c6',.6),('v','cartone',2.3,.7),('i','c2',.6),('v','strumento',3.0,.7),
('i','c10',.5),('v','strumento',4.0,.6),('card','GUARDA COSA HO FATTO',1.4),('v','io-non-esisto',4.0,.6),('i','c5',.5),('i','c9',.5),('logo',2.0)]
cache={}
def vframes(name,start,dur):
  k=(name,start,dur)
  if k in cache:return cache[k]
  d=f'f_{name}_{start}';os.makedirs(d,exist_ok=True)
  subprocess.run(['ffmpeg','-v','error','-y','-ss',str(start),'-i',V+name+'.mp4','-t',str(dur+.1),'-vf',f'fps={FPS},scale={W}:{H}:flags=lanczos',d+'/%04d.png'])
  fs=sorted(os.listdir(d));cache[k]=[d+'/'+f for f in fs];return cache[k]
def cover(name):
  im=Image.open(C+name+'.webp').convert('RGB')
  bg=im.resize((W,int(W*im.height/im.width)*2)).crop((0,0,W,H)).resize((W,H)).filter(ImageFilter.GaussianBlur(40))
  bg=Image.eval(bg,lambda v:int(v*.35))
  return bg,im
def spaced(d,txt,font,y,fill=(240,240,240),sp=.32):
  ws=[d.textlength(c,font=font) for c in txt];tw=sum(ws)+font.size*sp*(len(txt)-1);x=(W-tw)/2
  for c,w in zip(txt,ws):d.text((x,y),c,font=font,fill=fill);x+=w+font.size*sp
frames=[]
for s in shots:
  kind=s[0]
  if kind=='black':
    n=round(s[1]*FPS);frames+=[Image.new('RGB',(W,H))]*n
  elif kind=='card':
    n=round(s[2]*FPS);txt=s[1];f=I(46 if len(txt)<14 else 36)
    for k in range(n):
      im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);a=min(1,k/6)
      spaced(d,txt,f,H/2-f.size/2,fill=tuple(int(240*a) for _ in range(3)))
      frames.append(im)
  elif kind=='v':
    n=round(s[3]*FPS);fs=vframes(s[1],s[2],s[3])
    for k in range(n):
      im=Image.open(fs[min(k,len(fs)-1)]).convert('RGB');z=1+.06*k/n
      im=im.resize((int(W*z),int(H*z)),Image.LANCZOS);x=(im.width-W)//2;y=(im.height-H)//2;frames.append(im.crop((x,y,x+W,y+H)))
  elif kind=='i':
    n=round(s[2]*FPS);bg,c=cover(s[1])
    for k in range(n):
      z=1+.05*k/n;cw=int(W*.92*z);ch=int(cw*c.height/c.width);im=bg.copy();im.paste(c.resize((cw,ch),Image.LANCZOS),((W-cw)//2,(H-ch)//2));frames.append(im)
  elif kind=='logo':
    n=round(s[1]*FPS)
    for k in range(n):
      im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);a=min(1,k/10);tw=d.textlength('wairen',font=B);x=(W-tw-40)/2;y=H/2-110
      d.text((x,y),'wairen',font=B,fill=tuple(int(245*a) for _ in range(3)))
      if k>8:r=17;cx=x+tw+20;cy=y+B.size*0.93;d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED)
      frames.append(im)
print('frames',len(frames),len(frames)/FPS)
os.makedirs('out',exist_ok=True)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-preset','slow','-movflags','+faststart','out/trailer-m.mp4'],stdin=subprocess.PIPE)
for f in frames:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
# 16:9: tre pannelli, centro = scatto, lati = scatti vicini sfalsati; cartelli e logo a tutto schermo
DW,DH=1280,720;pw=int(DH*9/16);gap=14;x0=(DW-3*pw-2*gap)//2
kinds=[];[kinds.extend([s[0]]*round((s[1] if s[0] in('black','logo') else s[2] if s[0] in ('card','i') else s[3])*FPS)) for s in shots]
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{DW}x{DH}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-preset','slow','-movflags','+faststart','out/trailer-d.mp4'],stdin=subprocess.PIPE)
N=len(frames)
for i,f in enumerate(frames):
  k=kinds[i] if i<len(kinds) else 'v'
  if k in('card','logo','black'):
    im=Image.new('RGB',(DW,DH));sm=f.crop((0,(H-W*DH//DW)//2,W,(H-W*DH//DW)//2+W*DH//DW)).resize((DW,DH));im=sm
    # rifare cartello largo: scala il centro verticale
    c=f.crop((0,H//2-200,W,H//2+200));c=c.resize((int(c.width*DH/700),int(c.height*DH/700)));im=Image.new('RGB',(DW,DH));im.paste(c,((DW-c.width)//2,(DH-c.height)//2))
  else:
    im=Image.new('RGB',(DW,DH))
    for j,off in enumerate([-12,0,12]):
      jj=i+off
      while 0<=jj<N and jj<len(kinds) and kinds[jj] in('card','logo','black'):jj+=1 if off>0 else -1
      if jj<0 or kinds[max(0,min(N-1,jj))] in('card','logo','black'):
        jj=i+24
        while jj<N-1 and kinds[jj] in('card','logo','black'):jj+=1
      jj=max(0,min(N-1,jj));src=frames[jj].resize((pw,DH),Image.LANCZOS)
      if j!=1:src=Image.eval(src,lambda v:int(v*.55))
      im.paste(src,(x0+j*(pw+gap),0))
  q.stdin.write(im.tobytes())
q.stdin.close();q.wait();print('fatto')
