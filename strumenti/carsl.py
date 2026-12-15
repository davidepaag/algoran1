import os,subprocess,json
from PIL import Image
B='/mnt/project-files/espandity-marketing/wairen-notizie/'
M={'c1':'carosello-04-duet/v2','c2':'carosello-05-citta-3d/v2','c3':'carosello-02-claude-higgsfield/v6-scene','c4':'carosello-03-ricercatori/v1','c10':'carosello-11-storyboard/v1','c5':'carosello-06-cartone/v2','c6':'carosello-07-cambia-posto/v3','c7':'carosello-08-skill/v1','c8':'carosello-08-email-ia/v1','c9':'carosello-10-logica-inversa/v2'}
out={}
for k,d in M.items():
  od=f'/tmp/w3/site/car/{k}';os.makedirs(od,exist_ok=True);L=[]
  for n in range(1,10):
    j=f'{B}{d}/slide-{n}.jpg';v=f'{B}{d}/slide-{n}-video.mp4'
    if os.path.exists(v):
      subprocess.run(['ffmpeg','-y','-loglevel','error','-i',v,'-an','-vf','scale=720:-2','-c:v','libx264','-crf','28','-preset','slow','-movflags','+faststart','-t','12',f'{od}/{n}.mp4'],check=True)
      subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','0.5','-i',v,'-frames:v','1','-vf','scale=720:-2',f'{od}/{n}.webp'],check=True)
      L.append([n,'v'])
    elif os.path.exists(j):
      im=Image.open(j).convert('RGB');im=im.resize((720,round(im.height*720/im.width)),Image.LANCZOS);im.save(f'{od}/{n}.webp','WEBP',quality=80,method=6);L.append([n,'i'])
  out[k]=L
json.dump(out,open('/tmp/w3/carsl.json','w'));print(out)
